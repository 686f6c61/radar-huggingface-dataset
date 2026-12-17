# felsager/fineart_nist_v3_bs16_lr01_progress

## Resumen

FineART-VLA es una política robótica de extremo a extremo desarrollada por Scale AI y Hugging Face que extiende el modelo π₀.₅ (pi05) con una cabeza de lenguaje entrenada. El modelo predice su siguiente subtarea en lenguaje (Sistema 2) y la ejecuta mediante un experto de acción con flow matching (Sistema 1), empleando aislamiento de conocimiento para proteger el VLM preentrenado. Está entrenado sobre el dataset bimanual FineART con anotaciones densas de subtareas.

La versión publicada en este repositorio, `felsager/fineart_nist_v3_bs16_lr01_progress`, es un fine-tuning de `lerobot/pi05_base` realizado con LeRobot 0.6.2 sobre el dataset `felsager/isaac_nist_v3`, que contiene 2100 episodios y 1.803.917 frames a 30 FPS para tareas de ensamblaje de engranajes y piezas (NIST assembly tasks) con un robot `ur5e_hand_e` y dos cámaras (`top` y `wrist`).

El modelo es relevante en el contexto de la robótica basada en aprendizaje por imitación y políticas VLA (Vision-Language-Action), donde la combinación de razonamiento en lenguaje y ejecución de acciones continuas permite abordar tareas de manipulación de largo horizonte con subtareas explícitas. El repositorio ocupa 285,7 GB y no tiene descargas ni likes registrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en π₀.₅ (pi05) con cabeza de lenguaje y experto de acción con flow matching |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Librería | lerobot |
| Pipeline | robotics |
| Tipo de robot | ur5e_hand_e |
| Cámaras | top, wrist |
| Entrada `observation.state` | STATE, shape (10,) |
| Entrada `observation.images.top` | VISUAL, shape (3, 480, 640) |
| Entrada `observation.images.wrist` | VISUAL, shape (3, 480, 640) |
| Salida `action` | ACTION, shape (10,) |
| Tamaño del repositorio | 285,7 GB |

## Arquitectura y entrenamiento

FineART-VLA se construye sobre π₀.₅ y añade una cabeza de lenguaje entrenada que actúa como Sistema 2: el modelo predice en lenguaje la siguiente subtarea y un experto de acción con flow matching la ejecuta como Sistema 1. La técnica de aislamiento de conocimiento (knowledge insulation) protege al VLM preentrenado durante el entrenamiento de la cabeza de lenguaje, evitando que el aprendizaje de subtareas degrade las representaciones visuales y lingüísticas originales. El modelo se entrenó inicialmente (mid-training) sobre el dataset bimanual FineART, con anotaciones densas de subtareas.

El fine-tuning concreto de este repositorio se realizó con LeRobot 0.6.2 sobre el dataset `felsager/isaac_nist_v3`: 2100 episodios, 1.803.917 frames a 30 FPS, con cinco tareas de ensamblaje ("assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear", "assemble the small gear"). La configuración de entrenamiento fue: 30.000 pasos, batch size 16, optimizador AdamW, learning rate 5e-05, semilla 0. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Política de manipulación robótica de extremo a extremo para un robot `ur5e_hand_e` con dos cámaras (`top` y `wrist`).
- Predicción de subtareas en lenguaje (Sistema 2) y ejecución de acciones continuas mediante flow matching (Sistema 1).
- Entrada multimodal: estado del robot (vector de 10 dimensiones) e imágenes de dos cámaras a resolución 480x640.
- Salida de acciones de 10 dimensiones para control del robot.
- Soporte de tareas de ensamblaje de precisión: engranajes de varios tamaños y piezas cuadradas y redondas.
- Ejecución mediante `lerobot-rollout` con estrategia `base` y duración configurable.
- No se dispone de información sobre soporte de tool calling, agentes multi-paso, capacidades multilingües o modos especiales de razonamiento más allá de la predicción de subtareas.

## Casos de uso

- Ensamblaje automatizado de engranajes en línea de producción: el modelo ejecuta la tarea "assemble the medium gear" o "assemble the large gear" a partir de las observaciones de las cámaras `top` y `wrist`, adecuado porque fue entrenado específicamente sobre 2100 episodios de estas tareas con el robot `ur5e_hand_e`.
- Benchmarking de políticas VLA en tareas NIST: el modelo sirve como referencia para comparar políticas de imitación en tareas estandarizadas de ensamblaje, dado que el dataset `isaac_nist_v3` sigue el conjunto de tareas NIST de ensamblaje.
- Investigación en aprendizaje por imitación con subtareas en lenguaje: la arquitectura de doble sistema (lenguaje + flow matching) permite estudiar cómo el razonamiento explícito en subtareas mejora la ejecución de tareas de largo horizonte.
- Desarrollo de políticas bimanuales: al derivar de FineART-VLA, el modelo es un punto de partida para experimentos con manipulación bimanual y anotaciones densas de subtareas.
- Integración en pipelines de robótica con LeRobot: el modelo se despliega con `lerobot-rollout` y se puede integrar en flujos de recogida de datos y evaluación con las herramientas estándar de LeRobot.
- Fine-tuning para nuevas tareas de ensamblaje: al estar construido sobre `lerobot/pi05_base`, se puede reentrenar con `lerobot-train` sobre datasets propios de tareas de manipulación similares.
- Evaluación de robustez en condiciones de laboratorio: las tareas de ensamblaje de precisión (tolerancias ajustadas en engranajes y piezas) permiten medir la precisión de la política en escenarios de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de pesos no se ha verificado y no debe inferirse del recuento de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de dispositivo CUDA en entrenamiento (`--policy.device=cuda`).
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 285,7 GB, lo que incluye checkpoints de entrenamiento; el tamaño de los pesos de inferencia no está especificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felsager/fineart_nist_v3_bs16_lr01_progress | no disponible | no disponible | sin evaluación publicada | gemma | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| FineART-VLA (modelo original de Scale AI y Hugging Face) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación: no hay evidencia de tasa de éxito en las tareas entrenadas.
- El modelo está especializado en un robot concreto (`ur5e_hand_e`) y dos cámaras con nombres y resoluciones específicos (`top`, `wrist`, 480x640); no es transferible sin reentrenamiento a otra configuración.
- El modelo solo cubre cinco tareas de ensamblaje del dataset `isaac_nist_v3`; su generalización a otras tareas u objetos no está documentada.
- La licencia es `gemma`, con las restricciones que impone la Gemma Terms of Use; debe revisarse antes de uso comercial.
- Riesgo de alucinación en la predicción de subtareas en lenguaje: no hay datos sobre la fiabilidad de las subtareas generadas.
- El repositorio ocupa 285,7 GB, lo que puede incluir checkpoints intermedios y no solo pesos de inferencia.
- No se dispone de información sobre sesgos, idiomas soportados ni limitaciones de contexto.
- El modelo se entrenó con 30.000 pasos y batch size 16; no hay información sobre convergencia ni sobre el checkpoint seleccionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_v3_bs16_lr01_progress
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v3
- Guía de FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
