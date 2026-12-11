#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life."""

import os

JOKE = "The toaster asked how my day was, so I lied to a toaster."


def build_joke():
    """Return the one-line joke, guarded so it stays a single line."""
    line = JOKE.strip()
    assert "\n" not in line, "joke must be a single line"
    assert 1 <= len(line) <= 240, "joke must be 1-240 characters"
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_joke())


if __name__ == "__main__":
    main()
