#!/usr/bin/env python3
"""The Worst Pizza Topping - make.fun entry.

Writes one funny line pitching a terrible pizza topping to /output/entry.txt.
Deterministic, standard library only.
"""

LINE = (
    "Try the 'Regret Special': a pizza topped with warm mayonnaise, "
    "one (1) sad gummy bear, and a dusting of pocket lint - the only "
    "slice that apologizes to you before the first bite."
)


def main() -> None:
    import os

    assert 0 < len(LINE) < 200, "entry line must be 1-199 characters"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
