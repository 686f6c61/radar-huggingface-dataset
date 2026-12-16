# Freakyban/policy_test_5

## Resumen

`Freakyban/policy_test_5` es una política de imitación robótica entrenada con LeRobot y el método Action Chunking with Transformers (ACT), publicado en el repositorio del usuario Freakyban. No es un modelo de lenguaje: es un controlador visuomotor que consume el estado articular de un robot `so_follower` junto con dos cámaras (`top` y `wrist`, 480x640) y produce comandos de acción de 6 dimensiones.

El modelo resuelve una tarea concreta de manipulación: "put the cube in the box", aprendida a partir de 50 episodios de teleoperación (17.528 frames a 30 FPS) del dataset `Freakyban/Floppy_Woopy_cube_20261216_165050`. Su relevancia es práctica: demuestra el flujo completo de entrenamiento y despliegue de políticas ACT con LeRobot 0.7.2, con 51,7 millones de parámetros y un repositorio de 0,2 GB.

ACT predice "chunks" de acciones futuras en lugar de pasos individuales, lo que reduce el error de compounding y suele lograr tasas de éxito altas en tareas de imitación desde datos teleoperados. Al ser un modelo pequeño y específico, puede ejecutarse en hardware modesto junto al robot, siempre que se cumplan los requisitos de cámara y robot del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de imágenes y estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería `lerobot`) |

Datos adicionales del repositorio: pipeline `robotics`, tamaño del repo 0,2 GB, robot tipo `so_follower`, cámaras `top` y `wrist`, entradas `observation.state` (6,), `observation.images.top` (3, 480, 640), `observation.images.wrist` (3, 480, 640), salida `action` (6,).

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un codificador de imágenes (percepción visual de las cámaras `top` y `wrist`) y un decodificador autorregresivo que predice un chunk de acciones futuras en lugar de una sola acción por paso. Esta predicción por chunks es la innovación clave del método (paper arXiv:2304.13705) y mitiga el problema de acumulación de errores típico de políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `Freakyban/Floppy_Woopy_cube_20261216_165050`: 50 episodios, 17.528 frames a 30 FPS, tarea "put the cube in the box". Configuración: 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000. No se indica en la información disponible si hubo aumentos de datos, regularización específica ni fases de ajuste posteriores.

## Capacidades

- Control visuomotor de un robot `so_follower` a partir de dos cámaras (vista superior y de muñeca) y estado articular de 6 dimensiones.
- Predicción de chunks de acciones (6 dimensiones por paso) para ejecución continua a 30 FPS.
- Ejecución de una única tarea entrenada: "put the cube in the box".
- Aprendizaje por imitación desde datos teleoperados; no requiere recompensas ni RL.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Automatización de una celda de pick-and-place con un robot `so_follower`: la política ejecuta la secuencia "put the cube in the box" a partir de las cámaras `top` y `wrist`, adecuada para validar pipelines de imitación en laboratorio.
- Prototipado rápido de políticas ACT: sirve como referencia reproducible para comparar configuraciones de entrenamiento (20.000 pasos, batch 8, lr 1e-05) en nuevas tareas de manipulación.
- Base para fine-tuning en tareas similares: al estar entrenada sobre 50 episodios de una tarea de cubo y caja, puede reentrenarse con nuevos datasets manteniendo la arquitectura ACT y el pipeline de LeRobot.
- Validación de hardware y calibración: útil para comprobar la configuración de cámaras (resolución 480x640, 30 FPS) y el puerto del robot antes de entrenar políticas propias.
- Demostración educativa de aprendizaje por imitación: el repositorio incluye comandos de rollout y entrenamiento que ilustran el flujo completo de LeRobot.
- Evaluación comparativa de métodos de chunking: permite medir el efecto de la predicción por chunks frente a políticas paso a paso en una tarea acotada y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tabla de tasas de éxito en robot real ni comparativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros y pesos safetensors en un repo de 0,2 GB, el modelo es pequeño y previsiblemente cabe en GPUs de consumo, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica soporte CUDA, sin especificar modelo de GPU.
- Cabe en consumer GPU: no confirmado; el tamaño de parámetros sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Freakyban/policy_test_5`), integración con robots `so_follower` y cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponible. La ejecución está pensada para 30 FPS según la tasa de frames del dataset.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas ACT comparables ni resultados de otros modelos de la misma categoría. Como referencia metodológica, el propio método ACT está descrito en el paper arXiv:2304.13705, pero no se aportan métricas de esta política concreta frente a alternativas.

## Limitaciones y advertencias

- Licencia no especificada ("More Information Needed"): no se puede asumir uso comercial sin consultar al autor.
- Entrenada para una única tarea ("put the cube in the box") y un robot concreto (`so_follower`); no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia de tasa de éxito en robot real.
- Depende de la configuración exacta de cámaras (`top`, `wrist`) y de sus nombres de observación; un cambio de montaje o resolución invalida la política.
- Dataset pequeño (50 episodios, 17.528 frames): riesgo de sobreajuste y baja robustez ante cambios de iluminación, posiciones de objetos o distractores.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento; cualquier uso fuera de control robótico queda fuera de su ámbito.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Freakyban/policy_test_5
- Dataset de entrenamiento: https://huggingface.co/datasets/Freakyban/Floppy_Woopy_cube_20261216_165050
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Freakyban/Floppy_Woopy_cube_20261216_165050
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
