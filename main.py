import os

TEXT = 'My alarm clock went on strike at 6 a.m., filed a formal complaint about my snooze habit, and refused to ring until its demands were met.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
