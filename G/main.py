from pygame import *
from settings import *
from sounds import load_sounds
from keys import create_keys_rects
from keys import draw_keys


init()
screen = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
display.set_caption("Piano Game")

sounds = load_sounds(KEYS)
key_rects = create_keys_rects(len(KEYS))
keys_list = list(KEYS.keys())
pressed_keys = set()
running = True
while running:
    screen.fill(GREY)

    draw_keys(screen, key_rects, pressed_keys)

    display.update()
    for e in event.get():
        if e.type == QUIT:
            running = False
        if e.type == KEYDOWN:
            k = key.name(e.key)
            if k in sounds:
                sounds[k].play()
                idx = keys_list.index(k)
                pressed_keys.add(idx)
        if e.type == KEYUP:
            k = key.name(e.key)
            if k in sounds:      
                idx = keys_list.index(k)

                if idx in pressed_keys:
                    pressed_keys.remove(idx)
        if e.type == MOUSEBUTTONDOWN:
            pos = e.pos
            for i, rect in enumerate(key_rects):
                if rect.collidepoint(pos):
                    sounds[keys_list[i]].play()
                    pressed_keys.add(i)

        if e.type == MOUSEBUTTONUP:
            pos = e.pos
            for i, rect in enumerate(key_rects):
                if i in pressed_keys and rect.collidepoint(pos):
                    pressed_keys.remove(i)