import os



def rename_images(folder_path):
    # Get all files in the folder
    files = os.listdir(folder_path)
    
    # Filter only image files (you can adjust extensions as needed)
    image_files = [file for file in files if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
    
    # Sort image files by name
    image_files.sort()
    
    # Rename images in ascending order
    for i, file_name in enumerate(image_files, 1):
        file_extension = os.path.splitext(file_name)[1]
        new_name = f"{i}{file_extension}"
        old_path = os.path.join(folder_path, file_name)
        new_path = os.path.join(folder_path, new_name)
        os.rename(old_path, new_path)
        print(f"Renamed {file_name} to {new_name}")