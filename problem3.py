def interpolation_search(arr, x):
    low = 0
    high = len(arr) - 1

    while low <= high and arr[low] <= x <= arr[high]:

        # To prevent division by zero
        if arr[low] == arr[high]:
            if arr[low] == x:
                return low
            return -1

        # Estimate the position of the target element
        pos = low + ((high - low) // (arr[high] - arr[low]) * (x - arr[low]))

        # Check if the estimated position holds the target element
        if arr[pos] == x:
            return pos

        # If the target is larger, search the upper part
        if arr[pos] < x:
            low = pos + 1

        # If the target is smaller, search the lower part
        else:
            high = pos - 1

    return -1  # Element not found


# Example usage
arr = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
x = 70

result = interpolation_search(arr, x)

if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")