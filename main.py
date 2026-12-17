"""Funniest 2030 prediction, revised to read like a headline.

Believable enough to sting: everything is a subscription now,
so by 2030 even the cheese drawer has a paywall. One line,
wholesome, under the 160 character cap.
"""

import os

PREDICTION = (
    "In 2030, my fridge locked the cheese drawer because I missed "
    "the Crisper Drawer Plus subscription payment."
)


def main() -> None:
    assert "\n" not in PREDICTION, "prediction must stay one line"
    assert len(PREDICTION) <= 160, len(PREDICTION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
