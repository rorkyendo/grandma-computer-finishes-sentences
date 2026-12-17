#!/usr/bin/env python3
"""Explain your job to grandma in one line (max 25 words, 200 chars).

Candidates considered:
1. Teaching computers to guess the next word, then apologising
   when they guess 'password' in public.
2. Asking a glowing box why its numbers changed; the box says
   'synergy'.
3. Training a computer to finish sentences, like grandma finishing
   grandpa's stories, except it needs electricity and still errs.
Option 3 wins: the analogy is one grandma already lives, so she
gets the job and the laugh in the same breath.
"""
import os
import sys

LINE = (
    "Grandma, I train a computer to finish people's sentences, like you "
    "finishing Grandpa's stories — except mine needs electricity and "
    "still gets it wrong."
)
MAX_CHARS = 200
MAX_WORDS = 25


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())
    assert "\n" not in LINE
    assert LINE == LINE.strip() and "  " not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
