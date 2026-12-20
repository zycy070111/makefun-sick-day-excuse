"""One Line: The Funniest Excuse for Calling in Sick.

Why it lands: the injury is pathetically small (reaching for snooze),
which makes it instantly relatable, and the escalation — the alarm
clock becoming the emergency contact — turns a lazy morning into a
tiny bureaucratic tragedy. The excuse is obviously fake yet weirdly
documented, which is exactly the energy of a real sick-day call.
"""

import os

LINE = (
    "I can't come in today — I pulled a muscle reaching for the snooze "
    "button, so my alarm clock has been promoted to emergency contact."
)

MAX_CHARS = 160


def emit() -> str:
    assert LINE.strip() == LINE and LINE, "entry must be non-empty, unpadded"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{MAX_CHARS} chars)")
    return LINE


if __name__ == "__main__":
    emit()
