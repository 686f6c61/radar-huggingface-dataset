# felsager/fineart_nist_v3_bs16_lr05_progress

## Resumen
`felsager/fineart_nist_v3_bs16_lr05_progress` es una política robótica de imitación derivada de FineART-VLA, un modelo de visión-lenguaje-acción (VLA) que extiende π₀.₅ con una cabeza de lenguaje entrenada. El modelo predice en lenguaje su siguiente subtarea (System 2) y la ejecuta mediante un experto de acciones con flow matching (System 1), aplicando aislamiento de conocimiento para proteger el VLM preentrenado. Lo publica el usuario `felsager` como fine-tuning de `lerobot/pi05_base` sobre el dataset propio `felsager/isaac_nist_v3`.

El checkpoint está entrenado para tareas de ensamblaje NIST (engranajes y clavijas) con un robot `ur5e_hand_e` y dos cámaras (`top` y `wrist`). Consume un vector de estado de 10 dimensiones y dos imágenes de 480x640, y produce una acción continua de 10 dimensiones a 30 FPS. Se trata de un fine-tuning concreto, no de un modelo de propósito general, y su utilidad está acotada al entorno robótico y a las cinco tareas del dataset de entrenamiento.

No hay idiomas, benchmarks ni resultados de evaluación publicados. El repositorio ocupa 285,7 GB y la licencia declarada es `gemma`, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción): π₀.₅ extendido con cabeza de lenguaje y experto de acciones con flow matching |
| Parámetros totales | no disponible (el recuento del Hub no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento
La arquitectura corresponde a FineART-VLA (Scale AI y Hugging Face), que parte de π₀.₅ y añade una cabeza de lenguaje para predecir el siguiente subtarea en texto. El sistema se divide en dos componentes: un componente de razonamiento (System 2) que genera la subtarea en lenguaje y un experto de acciones (System 1) basado en flow matching que produce las acciones continuas. El mecanismo de "knowledge insulation" busca preservar las capacidades del VLM preentrenado durante el ajuste.

El checkpoint se ha entrenado con LeRobot 0.6.2 durante 30.000 pasos, batch size 16, optimizador AdamW, learning rate 5e-05 y semilla 0. El dataset `felsager/isaac_nist_v3` contiene 2.100 episodios y 1.803.917 frames a 30 FPS, con cinco tareas: "assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear" y "assemble the small gear". No se informa del número de tokens, de la composición del dataset ni de si hubo RLHF o DPO.

## Capacidades
- Generación de acciones robóticas continuas de 10 dimensiones a partir de estado y dos cámaras.
- Predicción de subtareas en lenguaje como paso intermedio de planificación (System 2).
- Ejecución de tareas de ensamblaje bimanual NIST: engranajes y clavijas de distintos tamaños.
- Política de imitación end-to-end entrenada con el pipeline de LeRobot.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (más allá de la predicción de subtarea).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: ninguna adicional documentada.

## Casos de uso
- Ensamblaje de engranajes en laboratorio: el modelo ejecuta la tarea "assemble the medium gear" con el robot `ur5e_hand_e` y las cámaras `top` y `wrist`, usando el comando `lerobot-rollout` documentado en la model card.
- Ensamblaje de clavijas cuadradas y redondas: aprovecha las cinco tareas del dataset para cubrir variantes de la misma operación NIST.
- Investigación en VLA con planificación en lenguaje: sirve como referencia para estudiar la división System 1 / System 2 y el aislamiento de conocimiento.
- Reproducción de experimentos de imitación: el checkpoint y el dataset asociado permiten reproducir el entrenamiento con los hiperparámetros publicados (30.000 pasos, lr 5e-05, batch 16).
- Base para fine-tuning adicional: al derivar de `lerobot/pi05_base`, puede reentrenarse con `lerobot-train` sobre otros datasets propios.
- Evaluación de políticas en simulación o banco de pruebas NIST: útil para comparar el rendimiento de políticas VLA en tareas de ensamblaje estandarizadas.
- Integración en cadenas de montaje automatizadas: como política de control de bajo nivel en entornos con robot UR5e y configuración de cámaras equivalente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el tamaño del repo es 285,7 GB, pero no se especifica el tamaño de los pesos ni la cuantización).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), según la model card.
- Latencia y throughput estimados: no disponible; el control se ejecuta a 30 FPS según el dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `felsager/fineart_nist_v3_bs16_lr05_progress` | no disponible | no disponible | sin evaluación publicada | gemma | Hugging Face (repo 285,7 GB) |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| FineART-VLA (Scale AI / Hugging Face) | no disponible | no disponible | no disponible | no disponible | documentación LeRobot |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento para estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado; al ser una política robótica, el riesgo se traduce en acciones incorrectas sobre el robot.
- Limitaciones de contexto o idioma: no disponibles; el modelo está especializado en cinco tareas concretas de ensamblaje.
- Restricciones de licencia: licencia `gemma`, con las condiciones de uso asociadas a esa licencia; revisar antes de uso comercial.
- El modelo está entrenado para un robot concreto (`ur5e_hand_e`) y dos cámaras (`top`, `wrist`) a 480x640; no se garantiza transferencia a otras configuraciones.
- No hay resultados de evaluación en robot real publicados.
- El tamaño del repositorio (285,7 GB) implica requisitos de almacenamiento y descarga considerables.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_v3_bs16_lr05_progress
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/felsager/isaac_nist_v3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v3
- Guía FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
