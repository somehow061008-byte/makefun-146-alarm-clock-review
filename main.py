"""Entry for the make.fun contest 'Funniest One-Line Alarm Clock Review'.

Bounty: https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5
Free entry, $2.01 prize pool / 5 paid places, deadline 2026-12-21 08:02 Asia/Shanghai.
The entry is a single one-line review of an alarm clock (1-140 characters).
"""

import os

ENTRY = (
    "Five stars: it screams at 6:30 like I owe it money, and the snooze "
    "button is just negotiating with a terrorist."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
