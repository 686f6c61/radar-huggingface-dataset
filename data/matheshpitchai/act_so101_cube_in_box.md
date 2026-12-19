# matheshpitchai/act_so101_cube_in_box

## Resumen

`act_so101_cube_in_box` es una política de imitación basada en Action Chunking with Transformers (ACT) entrenada con LeRobot para el robot `so_follower` (SO-101). El modelo aprende a ejecutar la tarea "Put the white cube in the black box" a partir de datos de teleoperación, prediciendo bloques cortos de acciones en lugar de pasos individuales, lo que reduce el error acumulado en tareas de manipulación.

Lo desarrolla el usuario matheshpitchai y se distribuye en Hugging Face Hub con licencia Apache 2.0. No es un modelo de lenguaje: es un policy de robótica que consume estado articular (6 dimensiones) y dos cámaras (externa y de muñeca, 480x640) para producir una acción de 6 dimensiones. Su relevancia es práctica: permite reproducir o adaptar una política de manipulación concreta usando el ecosistema LeRobot.

El checkpoint tiene 51.668.614 parámetros, ocupa 0,4 GB en el repositorio y se entrenó durante 100.000 pasos sobre 50 episodios (18.122 fotogramas a 30 FPS) del dataset `matheshpitchai/so101_cube_in_box`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Libreria | lerobot |
| Tipo de robot | so_follower |
| Camaras | external, wrist |
| Entradas | observation.state (6,), observation.images.external (3, 480, 640), observation.images.wrist (3, 480, 640) |
| Salidas | action (6,) |
| Tamano del repositorio | 0,4 GB |
| Descargas | 31 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de una acción por paso. La arquitectura combina un codificador visual para las dos cámaras (externa y de muñeca) con un transformer que fusiona las observaciones visuales y el estado articular para generar el chunk de acciones. Esta formulación mitiga el problema de compounding error típico de los policies paso a paso en manipulación robótica.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `matheshpitchai/so101_cube_in_box`: 50 episodios, 18.122 fotogramas a 30 FPS, tarea "Put the white cube in the black box". Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta el número total de tokens ni si hubo fases de RLHF/DPO, algo que no aplica a este tipo de policy de imitación.

## Capacidades

- Generación de acciones de manipulación de 6 dimensiones a partir de observaciones visuales y de estado articular.
- Control robótico de un robot `so_follower` con dos cámaras (externa y de muñeca).
- Ejecución de la tarea específica "Put the white cube in the black box" para la que fue entrenado.
- Predicción por chunks de acciones (ACT), lo que aporta estabilidad frente a policies de un solo paso.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión generalista ni audio; la visión se limita a las dos cámaras configuradas.

## Casos de uso

- Reproducción de la tarea de pick-and-place: ejecutar la política sobre un SO-101 con las cámaras `external` y `wrist` para colocar el cubo blanco en la caja negra, usando `lerobot-rollout` con `--policy.path=matheshpitchai/act_so101_cube_in_box`.
- Base para fine-tuning en tareas similares: reentrenar con `lerobot-train` sobre un dataset propio de manipulación con el mismo robot y configuración de cámaras.
- Benchmark interno de manipulación: usar esta política como referencia de éxito en una tarea sencilla antes de probar policies más complejas.
- Validación de pipeline de hardware: comprobar la calibración de robot y cámaras con una tarea conocida antes de abordar tareas más difíciles.
- Docencia y formación en imitación robótica: ejemplo reproducible de ACT con dataset y configuración de entrenamiento públicos.
- Prototipado de automatización de laboratorio: integrar la política en una celda donde se manipulen cubos u objetos ligeros con el SO-101.
- Evaluación de infraestructura de inferencia robótica: medir latencia y throughput de LeRobot en el hardware disponible con un policy de 51,7 M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y 0,4 GB de repositorio, la huella en memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó con `--policy.device=cuda`, por lo que se asume GPU NVIDIA. Una RTX 4090 o superior es suficiente para entrenamiento e inferencia; GPUs de gama media también deberían poder ejecutar la inferencia.
- Cabe en GPU consumer: sí, por el tamaño del modelo (51,7 M de parámetros).
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Latencia y throughput estimados: no disponibles. La model card no reporta métricas de latencia ni de tasa de éxito.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia metodológica, ACT es el método descrito en el paper arXiv:2304.13705, y LeRobot incluye otras políticas (como diffusion policy) que podrían servir de comparación, pero no se aportan datos de rendimiento de alternativas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_cube_in_box | 51,7 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face Hub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al entrenarse sobre 50 episodios de una única tarea, la política está especializada en "Put the white cube in the black box" y probablemente no generalice a otras tareas, objetos o posiciones.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es ejecutar acciones incorrectas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje. La ventana de observación depende de la configuración de ACT y no se detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; se recomienda citar el método ACT y LeRobot según la model card.
- Caveats para producción: no hay resultados de evaluación en robot real publicados; el éxito en producción no está verificado. La política requiere que los nombres de cámara coincidan con las claves de observación (`observation.images.external`, `observation.images.wrist`) y que el robot sea un `so_follower` calibrado. El número de descargas (31) y likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matheshpitchai/act_so101_cube_in_box
- Dataset de entrenamiento: https://huggingface.co/datasets/matheshpitchai/so101_cube_in_box
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=matheshpitchai/so101_cube_in_box
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
