# MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_act-policy-v1

## Resumen

Este repositorio contiene una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para una tarea robótica concreta: recoger un perno ("pick the bolt") con un robot `rebot_b601_follower`. No es un modelo de lenguaje, sino un modelo de control visomotor que mapea observaciones (estado articular de 7 dimensiones y dos cámaras RGB de 480x640) a acciones de 7 dimensiones. El autor es MakinoKF y el modelo se publica bajo licencia Apache 2.0.

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo se entrenó sobre un dataset propio de 159 episodios y 41.540 frames a 30 FPS, con 30.000 pasos de entrenamiento y batch de 32.

Su relevancia es acotada: se trata de una política específica para un robot y una tarea, útil como referencia para reproducir el flujo de entrenamiento de LeRobot o como punto de partida para tareas de picking similares. No tiene capacidades de lenguaje, razonamiento general ni visión semántica más allá de la codificación visual necesaria para la manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice un chunk de acciones futuras a partir de observaciones actuales. La entrada combina el estado propioceptivo del robot (`observation.state`, 7 dimensiones) con dos flujos visuales (`observation.images.top` y `observation.images.right`, 3x480x640 cada uno), que se codifican mediante un backbone visual y se fusionan con el estado en el transformer. La salida es un vector de acción de 7 dimensiones por paso. La innovación principal de ACT es la predicción de chunks, que suaviza la ejecución y mitiga el compounding error típico de políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134`: 159 episodios, 41.540 frames a 30 FPS, tarea "pick the bolt". Configuración: 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta composición del dataset más allá de la tarea, ni uso de RLHF/DPO (no aplica a imitación supervisada).

## Capacidades

- Control visomotor para manipulación robótica: genera acciones de 7 dimensiones a partir de estado y dos cámaras.
- Aprendizaje por imitación: reproduce la tarea "pick the bolt" aprendida de teleoperación.
- Predicción de chunks de acciones, lo que aporta estabilidad en la ejecución.
- Integración nativa con LeRobot para rollout y entrenamiento.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión semántica general, audio ni otras capacidades especiales.

## Casos de uso

- Recogida de pernos en línea de montaje: la política ejecuta la tarea "pick the bolt" sobre el robot `rebot_b601_follower` con dos cámaras; adecuada para reproducir el flujo en un banco de pruebas.
- Referencia para entrenar políticas ACT propias: sirve como plantilla de configuración (30k pasos, batch 32, lr 1e-5) para tareas de picking similares.
- Validación de pipeline LeRobot: útil para comprobar la integración de `lerobot-rollout` y `lerobot-train` en un entorno real.
- Benchmark interno de manipulación: al ser una política concreta, permite medir latencia y estabilidad del bucle de control a 30 FPS.
- Base para fine-tuning en tareas de picking con objetos similares: el dataset y los pesos pueden reutilizarse para adaptar la política a variantes del perno.
- Docencia y divulgación: ejemplo reproducible de aprendizaje por imitación con ACT y LeRobot en robótica de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (51,7 M de parámetros) es previsible que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del modelo sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput: no disponibles; la política está pensada para ejecutarse a 30 FPS según el dataset, pero no se reportan métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ACT, MakinoKF) | 51,7 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face |
| ACT original (Zhao et al., 2023) | no disponible | no aplica | éxito alto en tareas de manipulación (paper) | no disponible | paper/repos |
| Diffusion Policy (Chi et al., 2023) | no disponible | no aplica | competitivo en manipulación (paper) | no disponible | repos públicos |
| Otras políticas LeRobot en Hub | variable | no aplica | variable, a menudo sin evaluación | variable | Hugging Face |

No se dispone de datos comparativos numéricos en la información proporcionada; la comparativa es cualitativa y basada en la categoría de métodos.

## Limitaciones y advertencias

- Política específica para un robot (`rebot_b601_follower`), dos cámaras concretas y la tarea "pick the bolt"; no generaliza a otros robots ni tareas sin reentrenamiento.
- Sin resultados de evaluación en robot real: no se puede afirmar su tasa de éxito.
- Riesgo de sobreajuste al dataset de 159 episodios y a las condiciones de iluminación, posiciones y distractores del entorno de captura.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento simbólico.
- Posibles sesgos derivados de la teleoperación y del entorno de recogida; no documentados.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el despliegue físico y la seguridad recae en el integrador.
- Requiere calibración de robot y cámaras; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_act-policy-v1
- Dataset: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabar datos y entrenar política: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizar dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134
