# KuroHachimaki/hf_act_so101_cubetransport2

## Resumen

`hf_act_so101_cubetransport2` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT) y distribuida a través de la librería LeRobot de Hugging Face. La publica el usuario KuroHachimaki y está diseñada para controlar un brazo robótico `so_follower` (SO-101) equipado con dos cámaras (muñeca y vista superior), resolviendo la tarea concreta de transportar un cubo desde una posición inicial hasta una posición objetivo.

El modelo no es un modelo de lenguaje: es una política robótica que consume el estado articular (6 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones a 30 FPS. Con 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo pequeño orientado a inferencia en tiempo real sobre hardware de consumo.

Su relevancia radica en que ejemplifica el flujo completo de imitación robótica reproducible con LeRobot: dataset teleoperado de 200 episodios y 68.289 fotogramas, entrenamiento de 20.000 pasos con AdamW y despliegue directo con `lerobot-rollout`. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de un único paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política combina un codificador de imágenes (procesa las dos vistas, `wrist` y `top`, de 3x480x640) con un transformer que fusiona las observaciones visuales y el estado articular `observation.state` de dimensión 6, y un decodificador que emite el vector `action` de dimensión 6. El modelo se entrenó con 51,7 millones de parámetros totales.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `KuroHachimaki/so101_CubeTransport3_20261203_023756`, compuesto por 200 episodios y 68.289 fotogramas a 30 FPS, con la tarea "Move the object from the starting position to the target position". La configuración fue de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta uso de RLHF, DPO ni datos sintéticos; es aprendizaje supervisado puro a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo `so_follower` a partir de observaciones visuales y propioceptivas.
- Percepción visual dual: procesa simultáneamente una cámara de muñeca y una cámara cenital a 480x640 y 30 FPS.
- Predicción por chunks de acción: emite secuencias de acciones en lugar de pasos aislados, lo que mejora la suavidad y la robustez del movimiento.
- Ejecución en tiempo real: el bucle de inferencia está pensado para correr a la frecuencia de control del robot (30 FPS).
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento o fine-tuning.
- Tarea específica: transporte de un cubo de una posición inicial a una posición objetivo; no es un modelo generalista ni multitarea.
- Sin capacidades de lenguaje, tool calling, agentes, razonamiento simbólico ni procesamiento de audio.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta el ciclo completo de recoger un cubo y depositarlo en la posición objetivo, adecuado para validar pipelines de imitación antes de escalar a tareas más complejas.
- Prototipado de políticas robóticas con SO-101: sirve como punto de partida reproducible para equipos que quieran entrenar sus propias políticas ACT con LeRobot y comparar resultados.
- Benchmark interno de manipulación: al estar entrenado sobre un dataset público concreto (200 episodios, 68.289 fotogramas), permite medir la tasa de éxito de una política ACT de referencia en un montaje físico concreto.
- Educación e investigación en aprendizaje por imitación: el repositorio incluye comandos de despliegue y entrenamiento, lo que lo hace útil para cursos y tutoriales sobre robótica con LeRobot.
- Base para fine-tuning en tareas relacionadas: al ser Apache 2.0 y tener un tamaño manejable (51,7 M de parámetros), se puede reentrenar con nuevos datasets de transporte de objetos similares.
- Validación de hardware y calibración: ejecutar la política con `lerobot-rollout` permite comprobar que el brazo, las cámaras y la calibración funcionan correctamente antes de abordar tareas más exigentes.
- Integración en cadenas de montaje sencillas: para tareas repetitivas de transporte de piezas pequeñas en un entorno controlado, la política puede desplegarse en un puesto fijo con iluminación y posiciones consistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 51,7 M de parámetros en safetensors y entradas de dos imágenes de 480x640, el modelo es muy ligero y cabe holgadamente en GPUs de consumo (estimación orientativa por debajo de 2 GB en precisión completa, aunque no está confirmado por el autor).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; el comando de entrenamiento de la model card usa `--policy.device=cuda`. No se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX moderna; no hay requisitos publicados que lo contradigan.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=KuroHachimaki/hf_act_so101_cubetransport2`), y el flujo de entrenamiento con `lerobot-train`.
- Latencia y throughput estimados: no disponibles; el diseño apunta a inferencia a 30 FPS para coincidir con la frecuencia de captura del dataset, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KuroHachimaki/hf_act_so101_cubetransport2 | 51,7 M | Estado 6D + 2 imágenes 480x640 | Transporte de cubo con SO-101 | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | no disponible | Configurable según dataset | Manipulación variada | Apache 2.0 (LeRobot) | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | no disponible | Configurable según dataset | Manipulación variada | Apache 2.0 (LeRobot) | Hugging Face |
| Políticas VLA (p. ej. SmolVLA) | no disponible | Imagen + instrucción en lenguaje | Manipulación guiada por lenguaje | Según modelo | Hugging Face |

La comparación cuantitativa con alternativas concretas no está disponible porque la model card no publica tasas de éxito ni métricas comparables. La diferencia cualitativa principal frente a políticas VLA es que esta política ACT está especializada en una única tarea y no acepta instrucciones en lenguaje natural.

## Limitaciones y advertencias

- Tarea única: solo está entrenada para "Move the object from the starting position to the target position"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia del montaje: el rendimiento depende de la calibración del brazo SO-101, de la posición e iluminación de las cámaras `wrist` y `top` y de las condiciones del entorno de entrenamiento.
- Sensibilidad a cambios de dominio: posiciones nuevas de objetos, distractores, cambios de iluminación o un robot distinto del mismo tipo pueden degradar el comportamiento; la model card no documenta robustez frente a estas variaciones.
- Sin capacidades de lenguaje: no admite instrucciones en texto ni tool calling; la tarea está fijada en el entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras si el estado observado se sale de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene conservar avisos de licencia y citar el método ACT y LeRobot.
- Sesgos: no documentados; el dataset de 200 episodios de un único operador y montaje puede introducir sesgos de estilo de teleoperación.
- Caveat de producción: al ser un modelo de 0,2 GB con 0 descargas y 0 likes en el momento de la ficha, no hay evidencia comunitaria de uso ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KuroHachimaki/hf_act_so101_cubetransport2
- Dataset de entrenamiento: https://huggingface.co/datasets/KuroHachimaki/so101_CubeTransport3_20261203_023756
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=KuroHachimaki/so101_CubeTransport3_20261203_023756
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
