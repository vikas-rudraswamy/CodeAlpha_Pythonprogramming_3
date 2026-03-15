import os
import shutil

# Source folder path
source_images = "source_images"

# Destination folder path
destination_folder = "moved_images"

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Loop through all files in source folder
for file in os.listdir(source_images):
    
    if file.endswith(".jpg"):
        source_path = os.path.join(source_images, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)
        print(file, "moved successfully")

print("All JPG files moved.")