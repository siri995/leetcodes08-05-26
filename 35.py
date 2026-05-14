nums = [1, 3, 5, 6]
target = 2

position = 0

while position < len(nums):
    if nums[position] >= target:
        break
    position += 1

print(position)