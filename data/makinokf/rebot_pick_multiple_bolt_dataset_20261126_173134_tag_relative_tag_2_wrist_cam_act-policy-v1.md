# MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2_wrist_cam_act-policy-v1

## Resumen

`act-policy-v1` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en Hugging Face mediante la librería LeRobot. La desarrolla el usuario MakinoKF y está asociada a un dataset propio de teleoperación para la tarea "pick the bolt" sobre un robot `rebot_b601_follower`. El modelo consume el estado articular de 7 dimensiones y una imagen de cámara de 480x640 píxeles, y produce una acción de 7 dimensiones.

ACT predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de compounding y suele mejorar las tasas de éxito en tareas de manipulación aprendidas por imitación. La política se entrenó durante 30.000 pasos con batch de 32, optimizador AdamW y tasa de aprendizaje 1e-5 sobre 159 episodios y 41.540 frames a 30 FPS. El repositorio ocupa 0,2 GB y declara 51.670.663 parámetros en los metadatos del Hub.

Su relevancia es acotada: no es un modelo de propósito general, sino un checkpoint específico para una tarea y un robot concretos, útil como referencia reproducible de un pipeline LeRobot de extremo a extremo (grabación, entrenamiento y despliegue) y como base para reentrenar con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación basada en transformer |
| Parametros totales | 51.670.663 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Tipo de robot | rebot_b601_follower |
| Cámaras | top, right |
| Entrada `observation.state` | STATE, shape (7,) |
| Entrada `observation.images.right` | VISUAL, shape (3, 480, 640) |
| Salida `action` | ACTION, shape (7,) |
| Tamaño del repositorio | 0,2 GB |
| Versión de LeRobot | 0.6.0 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que emplea un transformer encoder-decoder para predecir un chunk de acciones futuras a partir de la observación actual. El encoder procesa la imagen de la cámara `right` (3x480x640) junto con el vector de estado articular de 7 dimensiones; el decoder genera la secuencia de acciones de 7 dimensiones que se ejecutan en el robot. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2`, que contiene 159 episodios, 41.540 frames a 30 FPS y la tarea "pick the bolt". La configuración fue de 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos adicionales.

## Capacidades

- Generación de acciones de control robótico de 7 dimensiones a partir de observaciones visuales y de estado articular.
- Predicción por chunks de acciones, lo que reduce la frecuencia de replanificación y el error acumulado.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Consumo de una imagen RGB de 480x640 píxeles (cámara `right`) y un vector de estado de 7 componentes.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con la estrategia `base`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de soporte de audio.

## Casos de uso

- Recogida automatizada de tornillos en línea de montaje: la política ejecuta la tarea "pick the bolt" sobre el robot `rebot_b601_follower` con la cámara `right`, reproduciendo la conducta teleoperada de los 159 episodios de entrenamiento.
- Referencia reproducible de un pipeline LeRobot: sirve para validar la instalación de LeRobot 0.6.0, la calibración del robot y las cámaras, y el comando `lerobot-rollout` antes de entrenar políticas propias.
- Punto de partida para fine-tuning con datos propios: el checkpoint puede reentrenarse con `lerobot-train --policy.type=act` sobre un dataset nuevo del mismo robot y tarea, cambiando la posición de los tornillos o la iluminación.
- Evaluación de infraestructura de inferencia robótica: permite medir latencia de inferencia y throughput en la GPU objetivo con un modelo de 51,7 M de parámetros y repositorio de 0,2 GB.
- Docencia y formación en aprendizaje por imitación: ejemplo completo y de tamaño manejable para explicar ACT, el formato de observaciones y acciones de LeRobot y el flujo de teleoperación a despliegue.
- Integración en celdas de pick-and-place con objeto único: al estar entrenada para una sola tarea y un solo tipo de robot, encaja en escenarios de manipulación repetitiva donde no se requiere generalización a otros objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- GPU recomendadas: no se especifican en la model card; el entrenamiento se realizó con `--policy.device=cuda`. Por tamaño, cabría en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, por el tamaño del modelo; el cuello de botella real será la latencia de captura de cámara y el bucle de control del robot, no la memoria.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path` apuntando al repositorio; el entrenamiento se hace con `lerobot-train --policy.type=act`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este checkpoint) | 51,7 M | No aplica | Pick the bolt en `rebot_b601_follower` | Apache 2.0 | Hugging Face, vía LeRobot |
| Otros checkpoints ACT de LeRobot | No disponible | No aplica | Tareas de manipulación diversas | Apache 2.0 (según repositorio) | Hugging Face, vía LeRobot |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | No disponible | No aplica | Manipulación robótica | No disponible | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La política está entrenada para una única tarea ("pick the bolt") y un único tipo de robot (`rebot_b601_follower`); no generaliza a otros objetos, robots o entornos sin reentrenamiento.
- No se han publicado resultados de evaluación en robot real; la tasa de éxito es desconocida.
- Requiere que las cámaras configuradas en `lerobot-rollout` coincidan con los nombres de observación usados en el entrenamiento (`right`, `top`); un desajuste invalida la inferencia.
- Depende de la calibración del robot y de las cámaras; cambios de iluminación, posiciones de objetos o distractores pueden degradar el rendimiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso ni de robustez en despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2_wrist_cam_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
