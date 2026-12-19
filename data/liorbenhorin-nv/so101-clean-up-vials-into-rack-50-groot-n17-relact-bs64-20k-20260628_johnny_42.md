# liorbenhorin-nv/so101-clean-up-vials-into-rack-50-groot-n17-relact-bs64-20k-20260628_johnny_42

## Resumen

`so101-clean-up-vials-into-rack-50-groot-n17-relact-bs64-20k-20260628_johnny_42` es una política de robótica entrenada con LeRobot sobre la base del modelo fundacional GR00T N1.5 de NVIDIA, un modelo abierto y "cross-embodiment" para razonamiento y habilidades robóticas generalizadas. El modelo recibe imágenes de dos cámaras (`wrist` y `front`) y el estado proprioceptivo del robot, y predice acciones de 6 dimensiones mediante un transformer de acciones con flow matching condicionado por visión, lenguaje y propriocepción.

La política está especializada en una única tarea de manipulación: recoger viales y colocarlos en una gradilla amarilla ("Pick up the vials and put them in the yellow rack"), sobre un robot `so_follower` (SO-101). Se entrenó durante 20 000 pasos con batch size 64, optimizador AdamW y learning rate 1e-4, a partir de un dataset de 50 episodios y 52 304 frames a 30 FPS. El checkpoint se publica en formato safetensors bajo licencia Apache 2.0, con un tamaño de repo de 12,6 GB y 3 144 016 000 parámetros según los metadatos del Hub.

Su relevancia es práctica: sirve como ejemplo reproducible de fine-tuning de un modelo fundacional robótico con LeRobot para una tarea concreta de pick-and-place, y puede desplegarse directamente con `lerobot-rollout` sobre hardware SO-101. No obstante, no incluye resultados de evaluación en robot real ni métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.5: transformer de acciones con flow matching, condicionado por visión, lenguaje y propriocepción (política de imitación) |
| Parametros totales | 3 144 016 000 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como modelo de lenguaje; entrada multimodal de observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea se especifica en inglés mediante prompt de tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

La política se basa en GR00T N1.5, el modelo fundacional robótico de NVIDIA descrito como abierto y cross-embodiment, que toma lenguaje e imágenes como entrada y emplea un transformer de acciones con flow matching para predecir acciones condicionadas por visión, lenguaje y propriocepción. En esta ficha concreta, las entradas son `observation.state` de forma `(6,)`, dos imágenes RGB de `(3, 480, 640)` procedentes de las cámaras `wrist` y `front`, y la salida es un vector `action` de forma `(6,)`. El robot objetivo es `so_follower`.

El entrenamiento se realizó con LeRobot 0.5.2 sobre el dataset `sreetz-nv/so101-clean-up-vials-into-rack-50_20260628_131121`, compuesto por 50 episodios y 52 304 frames a 30 FPS de la tarea "Pick up the vials and put them in the yellow rack". La configuración registrada es de 20 000 pasos, batch size 64, optimizador AdamW, learning rate 0,0001 y semilla 42. No se documentan detalles sobre aumentos de datos, composición del dataset más allá del número de episodios y frames, ni sobre etapas de RLHF o DPO, que no resultan aplicables a una política de imitación de este tipo.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` (SO-101) a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: consume simultáneamente las vistas `wrist` y `front` a resolución 480x640.
- Condicionamiento por tarea en lenguaje: acepta un prompt de tarea (`--task="Pick up the vials and put them in the yellow rack"`) que guía la política.
- Ejecución de políticas de imitación entrenadas con LeRobot mediante `lerobot-rollout` y `--strategy.type=base`.
- Especialización en pick-and-place de viales en gradilla, dentro del dominio de la tarea entrenada.
- No dispone de capacidades de generación de texto, código, matemáticas, tool calling, agentes multi-paso, visión generalista ni audio: es una política robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de laboratorio con SO-101: la política ejecuta la tarea de recoger viales y depositarlos en una gradilla amarilla sobre un robot `so_follower`, usando las cámaras `wrist` y `front` para localizar los objetos y el estado proprioceptivo para cerrar el lazo de control.
- Punto de partida para fine-tuning con LeRobot: el checkpoint sirve como referencia reproducible para entrenar políticas GR00T sobre nuevos datasets con `lerobot-train --policy.type=groot`, reutilizando la configuración de 20 000 pasos, batch 64 y lr 1e-4.
- Validación de pipelines de imitación en robótica: permite comprobar de extremo a extremo el flujo de datos (50 episodios, 52 304 frames a 30 FPS), entrenamiento y despliegue con `lerobot-rollout` antes de escalar a tareas más complejas.
- Investigación en modelos fundacionales robóticos: útil para estudiar cómo se adapta GR00T N1.5 a una tarea concreta con pocos episodios y qué factores (posiciones de objetos, iluminación, distracciones) afectan al éxito, tal como sugiere la propia plantilla de evaluación de la model card.
- Benchmark interno de manipulación pick-and-place: puede emplearse como línea base para comparar políticas entrenadas con distintos hiperparámetros o datasets sobre la misma tarea de viales y gradilla.
- Demostración educativa de robótica con hardware accesible: el robot SO-101 y las cámaras OpenCV a 640x480 y 30 FPS permiten montar una demo completa de aprendizaje por imitación con hardware de bajo coste.
- Integración en celdas de clasificación de muestras: en entornos controlados donde la tarea coincida con la entrenada, la política puede ejecutar ciclos repetidos de recogida y colocación de viales durante el tiempo configurado en `--duration`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3 144 016 000 parámetros y pesos en safetensors (repo de 12,6 GB), una carga en precisión de 16 bits requeriría del orden de 6-7 GB solo para pesos, más memoria para las dos imágenes de entrada y el búfer de acciones; no se documenta la precisión exacta de los pesos.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se realizó con `--policy.device=cuda`, lo que implica GPU NVIDIA, pero no se especifica modelo.
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño de pesos, sería plausible en GPUs de consumo con 8-12 GB o más, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para reentrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica de este tipo.
- Latencia y throughput: no disponibles. La política se ejecuta a 30 FPS según la tasa del dataset, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T N1.5 fine-tuned, SO-101 viales) | Política robótica de imitación | 3 144 016 000 | Estado (6,) + 2 imágenes 480x640 | Apache 2.0 | Hugging Face, vía LeRobot |
| GR00T N1.5 base (NVIDIA) | Modelo fundacional robótico cross-embodiment | no disponible en esta ficha | Lenguaje + imágenes + propriocepción | no disponible en esta ficha | GitHub NVIDIA/Isaac-GR00T |
| Políticas LeRobot genéricas (p. ej. ACT, Diffusion Policy) | Políticas de imitación específicas por tarea | no disponible | Observaciones visuales y de estado | no disponible | Hugging Face, vía LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay evaluación publicada en robot real: se desconoce la tasa de éxito de la tarea de viales y gradilla.
- Especialización estrecha: la política está entrenada para una única tarea ("Pick up the vials and put them in the yellow rack") y un único tipo de robot (`so_follower`); no se espera generalización a otras tareas, objetos o morfologías sin reentrenamiento.
- Dependencia de las cámaras y del prompt de tarea: los nombres de cámara deben coincidir con las claves de observación entrenadas (`wrist`, `front`) y el texto de tarea debe coincidir con el usado en el dataset.
- Sensibilidad a condiciones de entorno no documentadas: cambios en posiciones de objetos, iluminación, distractores o un robot distinto del mismo tipo pueden degradar el rendimiento, según advierte la propia plantilla de evaluación.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo para esta política.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones incorrectas o inseguras en manipulación física; se recomienda supervisión y límites de seguridad en el robot.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales específicas del modelo base GR00T N1.5 en esta ficha.
- Metadatos incompletos: no se especifican precisión de pesos, requisitos de VRAM, idiomas ni detalles de cuantización; el tamaño de repo (12,6 GB) y el número de parámetros (3 144 016 000) provienen de los metadatos del Hub y no de una verificación independiente.
- La model card no incluye demo en vídeo ni resultados de evaluación; el comando de ejemplo contiene placeholders (`<your_robot_port>`, índices de cámara) que deben sustituirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liorbenhorin-nv/so101-clean-up-vials-into-rack-50-groot-n17-relact-bs64-20k-20260628_johnny_42
- Dataset de entrenamiento: https://huggingface.co/datasets/sreetz-nv/so101-clean-up-vials-into-rack-50_20260628_131121
- Visualizador del dataset (LeRobot Spaces): https://huggingface.co/spaces/lerobot/visualize_dataset?path=sreetz-nv/so101-clean-up-vials-into-rack-50_20260628_131121
- Repositorio GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
