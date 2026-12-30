#!/usr/bin/env python3
"""Tiny calculator with basic operations."""


def add(a, b):
    # simple addition
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # default: raise a clear message
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def main():
    # exmaple calculation
    print("Add:", add(18, 7))
    print("Subtract:", subtract(18, 7))
    print("Multiply:", multiply(18, 7))
    print("Divide:", round(divide(18, 7), 2))


if __name__ == "__main__":
    main()
