"""The bed's one-line excuse, delivered to /output/entry.txt."""

EXCUSE = (
    "I held you through the alarm, the snooze, and your 'five more minutes' "
    "speech. I am not a bed anymore, I am a hostage negotiator."
)


def speak(text: str) -> None:
    import os

    # Single line, no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as target:
        target.write(text.strip().encode("utf-8"))


if __name__ == "__main__":
    speak(EXCUSE)
