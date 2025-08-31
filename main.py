from manim import *

# from manim.mobject.opengl.opengl_mobject import OpenGLGroup

BACKGROUND_COLOR = "#000000"
TEXT_COLOR = WHITE

CONFIG = {
    "disable_caching": False,
    "frame_rate": 60,
    "quality": "high_quality",
    "background_color": BACKGROUND_COLOR,
    # "renderer": "opengl",
}


class MyScene(ThreeDScene):
    def construct(self):
        ##
        self.play(
            Write(
                Text(
                    "Fossil Tokens",
                    font_size=DEFAULT_FONT_SIZE * 1.5,
                    color=TEXT_COLOR,
                    stroke_color=TEXT_COLOR,
                ).move_to(UP * 2),
                run_time=5,
            )
        )

        ##
        CTOKEN = ManimColor("#823536")
        CCLOUD = ManimColor("#D9D9D9")

        token_cover = (
            Circle(
                radius=1.4,
                fill_color=BACKGROUND_COLOR,
                color=BACKGROUND_COLOR,
                fill_opacity=1,
            )
            .move_to(OUT)
            .set_z_index(40)
        )

        token = Group(
            SVGMobject("cloud.svg", fill_color=CCLOUD, color=BLACK, stroke_width=2)
            .scale(0.4)
            .rotate(PI, axis=UP)
            .move_to(UP * 0.05 - OUT * 0.1),
            Circle(
                color=CCLOUD,
                fill_color=CTOKEN,
                fill_opacity=1,
                stroke_width=0,
            ).move_to(-OUT * 0.09),
            Circle(
                color=CCLOUD,
                fill_color=CTOKEN,
                fill_opacity=1,
                stroke_width=0,
            ).move_to(OUT * 0.09),
            Cylinder(
                radius=1,
                color=CCLOUD,
                height=0.2,
                direction=OUT,
                stroke_width=0,
                fill_opacity=1,
                fill_color=CTOKEN,
                checkerboard_colors=[CTOKEN, CTOKEN],
            ),
            SVGMobject("cloud.svg", fill_color=CCLOUD, color=BLACK, stroke_width=2)
            .scale(0.4)
            .move_to(UP * 0.05 + OUT * 0.1),
        )
        token_add_cover = (
            Group(token, token_cover).scale(0.5).move_to(RIGHT * 4 + UP * 2)
        )
        self.add(token_add_cover)

        self.play(
            AnimationGroup(
                [
                    FadeOut(token_cover, run_time=1),
                    Rotate(
                        token,
                        axis=UP,
                        angle=PI * 2 * 2,
                        rate_func=rush_from,
                        run_time=5,
                    ),
                ]
            )
        )

        self.play(
            FadeIn(
                Paragraph(
                    "A Structural Solution to",
                    "Climate Change",
                    alignment="center",
                    color=TEXT_COLOR,
                    stroke_color=TEXT_COLOR,
                    font_size=DEFAULT_FONT_SIZE * 0.75,
                    line_spacing=1.15,
                ).move_to(DOWN * 0),
                run_time=1,
            )
        )

        self.wait(1)

        self.play(
            FadeIn(
                Text(
                    "Martin Staadecker",
                    font_size=DEFAULT_FONT_SIZE * 0.5,
                    color=TEXT_COLOR,
                    stroke_color=TEXT_COLOR,
                ).move_to(DOWN * 1.75)
            ),
        )

        self.wait(20)

class EndScene(Scene):
    def construct(self):
        self.play(
            Write(
                Text("February 5, 2034."),
                run_time=5
            )
        )
        self.wait(20)


if __name__ == "__main__":
    with tempconfig(CONFIG):
        # MyScene().render()
        EndScene().render()
