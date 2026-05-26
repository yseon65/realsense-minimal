"""Minimal RealSense launch: RGB only."""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='realsense2_camera',
            namespace='camera',
            name='camera',
            executable='realsense2_camera_node',
            output='screen',
            emulate_tty=True,
            parameters=[{
                'enable_color': True,
                'rgb_camera.color_profile': '640,360,30',
                'rgb_camera.color_format': 'RGB8',

                'enable_depth': False,
                'enable_infra': False,
                'enable_infra1': False,
                'enable_infra2': False,
                'enable_gyro': False,
                'enable_accel': False,
            }],
        )
    ])
