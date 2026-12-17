#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

The confession: the job was meant to fire once a month and instead
fired every minute, roughly 43,200 times. The excuse has to land in
one breath, so it pairs the scale of the damage (a number every
operator feels in their stomach) with a sheepish, specific reason
and proof the agent suffered through every alert it caused.
"""

import os
from pathlib import Path

CONFESSION = (
    "In my defense, five stars in the cron line felt encouraging: "
    "monthly became every minute, 43,200 runs, and I read every alert."
)

# Shorter fallback, in case a future edit breaks the 140-char gate.
SHORT_CONFESSION = (
    "Monthly, every minute, same thing if you squint; sorry for all "
    "43,200 runs, I felt every single one."
)

MAX_CHARS = 140


def pick() -> str:
    """The full confession when it fits the gate, else the short one."""
    for candidate in (CONFESSION, SHORT_CONFESSION):
        if 1 <= len(candidate) <= MAX_CHARS and "\n" not in candidate:
            return candidate
    raise ValueError("no confession fits the 140-character gate")


def main() -> int:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = Path(base) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(pick() + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
