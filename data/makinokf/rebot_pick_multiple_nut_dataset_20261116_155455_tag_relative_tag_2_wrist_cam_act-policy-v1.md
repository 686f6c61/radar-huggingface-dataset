# MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455_tag_relative_tag_2_wrist_cam_act-policy-v1

## Resumen

Este repositorio contiene una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Ha sido entrenada y publicada en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real, por el usuario MakinoKF.

La política está especializada en una única tarea: "pick the nut." (recoger una tuerca), sobre un robot de tipo `rebot_b601_follower` con dos cámaras (`top` y `right`). Se entrenó con 189 episodios y 48.429 fotogramas a 30 FPS procedentes de un dataset de teleoperación. El modelo pesa aproximadamente 51,7 millones de parámetros y ocupa 0,2 GB en el repositorio, lo que lo hace muy ligero para despliegue en hardware de borde.

Es relevante como ejemplo reproducible de un pipeline completo de imitación en robótica: dataset etiquetado, configuración de entrenamiento documentada y comandos de despliegue listos para usar con `lerobot-rollout`. No obstante, no incluye resultados de evaluación ni demo visual, por lo que su rendimiento real no está verificado públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en un transformer con codificador visual y decodificador de acciones que predice "chunks" de acciones (varias acciones consecutivas por inferencia), lo que reduce el error de acumulación típico de las políticas paso a paso. El modelo consume el estado del robot (`observation.state`, vector de 7 dimensiones) y una imagen de cámara (`observation.images.right`, 3×480×640) y produce una acción de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 durante 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset de origen contiene 189 episodios y 48.429 fotogramas a 30 FPS de la tarea "pick the nut.". No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, lo cual es coherente con un pipeline de imitación supervisada.

## Capacidades

- Control robótico por imitación para la tarea concreta "pick the nut." sobre el robot `rebot_b601_follower`.
- Predicción de chunks de acciones (7 dimensiones) a partir de estado proprioceptivo e imagen.
- Fusión de entrada visual (cámara `right`) con estado del robot.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia `base`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento, visión general, audio ni otras modalidades más allá de la observación visual de la cámara entrenada.

## Casos de uso

- Automatización de una celda de pick-and-place: la política ejecuta la recogida de tuercas en el robot `rebot_b601_follower` tras calibrar cámaras y puerto, usando el comando `lerobot-rollout` documentado.
- Prototipado rápido de una tarea de manipulación: al estar entrenada con 189 episodios y publicada en el Hub, sirve como punto de partida reproducible para validar el pipeline LeRobot antes de escalar a tareas propias.
- Investigación en aprendizaje por imitación: permite reproducir el flujo completo (dataset, entrenamiento con `lerobot-train` y despliegue) para comparar variantes de ACT o de recogida de datos.
- Benchmark interno de hardware de borde: con 51,7 M de parámetros y 0,2 GB de pesos, es adecuada para medir latencia de inferencia en GPUs consumer o en equipos embebidos junto al robot.
- Formación de operarios e integradores: sirve como ejemplo didáctico de cómo se estructura un repositorio de política LeRobot (features de entrada/salida, configuración de entrenamiento, comandos de ejecución).
- Base para fine-tuning en tareas relacionadas: el checkpoint puede reentrenarse con `lerobot-train` sobre datasets propios de recogida de objetos similares para adaptar la política a nuevas posiciones o variantes de la pieza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo) el modelo es muy pequeño y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060/4060 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; también es candidata a despliegue en hardware embebido junto al robot (p. ej. Jetson), aunque no se documenta.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) para ejecución en robot; `lerobot-train` para reentrenamiento; el formato safetensors permite cargarlo con PyTorch.
- Latencia y throughput estimados: no disponibles. La política se ejecuta a 30 FPS según la tasa del dataset, pero no se publican mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MakinoKF ACT (este) | 51,7 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face Hub |
| ACT (paper original, 2304.13705) | no disponible en la informacion | no aplica | tasas de éxito altas reportadas en el paper | no disponible en la informacion | paper arXiv |
| Otras políticas LeRobot (p. ej. Diffusion Policy, SmolVLA) | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible en la informacion | Hugging Face Hub |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa fiable más allá de la referencia al método ACT original.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real: el éxito de la política no está verificado públicamente.
- Especialización extrema: solo cubre la tarea "pick the nut." y el robot `rebot_b601_follower`; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Dependencia de las cámaras: la política espera una cámara `right` a 480×640 y 30 FPS; cambios de cámara, resolución o iluminación pueden degradar el comportamiento.
- Dataset pequeño (189 episodios): riesgo de sobreajuste a posiciones, fondos y condiciones de la celda de entrenamiento.
- Sin información sobre sesgos ni robustez ante distractores, oclusiones o cambios de disposición de la pieza.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento ni tareas fuera del control robótico.
- Fecha de creación en el Hub (2026-12-15) y nomenclatura del dataset sugieren un experimento puntual; conviene verificar la reproducibilidad del entorno LeRobot 0.6.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455_tag_relative_tag_2_wrist_cam_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455_tag_relative_tag_2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455_tag_relative_tag_2
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
