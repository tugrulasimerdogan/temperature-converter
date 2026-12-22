def celsius_to_fahrenheit(celsius):
    """Convert a temperature from degrees Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    value = float(input("Enter a temperature in Celsius: "))
    print(f"{value} C = {celsius_to_fahrenheit(value)} F")