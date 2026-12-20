# felsager/fineart_nist_v5_bs16_lr01_progress_other0

## Resumen

FineART-VLA es una política robótica de extremo a extremo publicada por el usuario `felsager` en Hugging Face, construida sobre `lerobot/pi05_base` y entrenada con la librería LeRobot. Extiende el modelo π₀.₅ con una cabeza de lenguaje entrenada que predice la siguiente subtarea en lenguaje natural (Sistema 2) y la ejecuta mediante un experto de acciones basado en flow matching (Sistema 1), empleando aislamiento de conocimiento para proteger el VLM preentrenado. Según la model card, el método procede de Scale AI y Hugging Face y se ha ajustado con el conjunto de datos bimanual FineART, densamente anotado con subtareas.

Esta instancia concreta (`fineart_nist_v5_bs16_lr01_progress_other0`) está especializada en tareas de ensamblaje tipo NIST sobre un robot `ur5e_hand_e` con dos cámaras (`top` y `wrist`), entrenada durante 30 000 pasos con el dataset `felsager/isaac_nist_v5` (2300 episodios, 1 816 651 fotogramas a 30 FPS). Es relevante porque ejemplifica el patrón actual de políticas VLA (vision-language-action) de código abierto para manipulación robótica: un VLM preentrenado como planificador semántico más un experto de acciones que genera trayectorias continuas de 10 dimensiones.

El repositorio pesa 285,7 GB, lo que refleja el almacenamiento de checkpoints completos del modelo base y del ajuste, no un modelo de ese tamaño en parámetros. No hay información pública sobre resultados de evaluación en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π₀.₅: VLM preentrenado con cabeza de lenguaje (Sistema 2) + experto de acciones con flow matching (Sistema 1) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (librería `lerobot`) |

Especificaciones adicionales del pipeline:

| Parametro | Valor |
|---|---|
| Tipo de robot | `ur5e_hand_e` |
| Cámaras | `top`, `wrist` (3×480×640 cada una) |
| Entrada `observation.state` | STATE, forma `(10,)` |
| Salida `action` | ACTION, forma `(10,)` |
| Dataset de entrenamiento | `felsager/isaac_nist_v5` |
| Episodios / fotogramas | 2300 / 1 816 651 a 30 FPS |
| Pasos de entrenamiento | 30 000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 5e-05 |
| Semilla | 0 |
| Versión de LeRobot | 0.6.2 |
| Tamaño del repo | 285,7 GB |

## Arquitectura y entrenamiento

La política sigue el diseño de FineART-VLA descrito en la model card: un VLM preentrenado actúa como Sistema 2 y genera la siguiente subtarea en lenguaje, mientras que un experto de acciones con flow matching actúa como Sistema 1 y produce las acciones continuas. La técnica de aislamiento de conocimiento (knowledge insulation) evita que el ajuste degrade las capacidades del VLM original. El modelo base es `lerobot/pi05_base`, y este checkpoint es un ajuste fino sobre él.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `felsager/isaac_nist_v5`, con 2300 episodios y 1 816 651 fotogramas a 30 FPS, cubriendo cinco tareas de ensamblaje: "assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear" y "assemble the small gear". La configuración usó 30 000 pasos, batch size 16, AdamW y learning rate 5e-05. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones continuas de 10 dimensiones para control robótico (`ur5e_hand_e`).
- Planificación jerárquica: predicción de la siguiente subtarea en lenguaje (Sistema 2) y ejecución de la misma (Sistema 1).
- Percepción visual multimodal a partir de dos cámaras (`top` y `wrist`) con resolución 480×640.
- Ejecución de tareas de ensamblaje específicas: engranajes de varios tamaños y clavijas cuadradas y redondas.
- Aprendizaje por imitación a partir de demostraciones (dataset de 2300 episodios).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No se documenta modo de razonamiento explícito con etiquetas think ni capacidades de audio.

## Casos de uso

- Ensamblaje de engranajes en célula robotizada: la política recibe el estado articular de 10 dimensiones y las imágenes de las cámaras `top` y `wrist`, y emite acciones de 10 dimensiones para completar tareas como "assemble the medium gear" o "assemble the large gear" en un `ur5e_hand_e`.
- Benchmarking de ensamblaje tipo NIST: el dataset `isaac_nist_v5` y las cinco tareas cubiertas permiten evaluar políticas VLA en tareas de inserción de precisión con métricas reproducibles de éxito.
- Investigación en políticas jerárquicas VLA: la separación entre Sistema 2 (subtarea en lenguaje) y Sistema 1 (flow matching) sirve como referencia para estudiar planificación semántica acoplada a control continuo.
- Ajuste fino sobre `lerobot/pi05_base` para nuevas tareas de manipulación: el flujo documentado con `lerobot-train` permite reentrenar la política con un dataset propio y el mismo pipeline.
- Despliegue en laboratorio con `lerobot-rollout`: el comando documentado ejecuta la política en el robot con `--strategy.type=base` y `--duration=60`, útil para validaciones rápidas sin grabación de episodios.
- Generación de datos sintéticos o aumentados para entrenamiento: el pipeline de LeRobot y el formato de observaciones/acciones documentado facilitan integrar esta política en bucles de recogida de datos y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La información proporcionada no incluye el número de parámetros ni el tamaño de los pesos, y advierte de que no se debe inferir el tamaño de los pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=felsager/fineart_nist_v5_bs16_lr01_progress_other0`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta política.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio ocupa 285,7 GB, por lo que la descarga y el almacenamiento local requieren espacio considerable.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `felsager/fineart_nist_v5_bs16_lr01_progress_other0` | VLA π₀.₅ + cabeza de lenguaje | No disponible | No disponible | gemma | Ajuste sobre `lerobot/pi05_base`, tareas NIST, robot `ur5e_hand_e` |
| `lerobot/pi05_base` | VLA π₀.₅ | No disponible en la información | No disponible | No disponible en la información | Modelo base del que parte este checkpoint |
| FineART-VLA (método de Scale AI y Hugging Face) | VLA π₀.₅ + cabeza de lenguaje | No disponible | No disponible | No disponible en la información | Método descrito en la model card; este checkpoint es una instancia ajustada |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real publicados; el rendimiento real de la política es desconocido.
- La política está entrenada para un robot concreto (`ur5e_hand_e`) y dos cámaras con nombres y resolución específicos (`top`, `wrist`, 480×640); los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- El alcance de tareas es limitado a cinco tareas de ensamblaje del dataset `isaac_nist_v5`; no hay evidencia de generalización a objetos, posiciones o iluminación distintos.
- La licencia `gemma` impone restricciones de uso que deben revisarse antes de un despliegue comercial.
- El repositorio ocupa 285,7 GB, lo que supone un coste relevante de almacenamiento y descarga.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma para esta política.
- El recuento de parámetros no está verificado y no debe usarse para estimar tamaño de pesos ni VRAM.
- La model card no incluye información sobre cuantización ni sobre latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_v5_bs16_lr01_progress_other0
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v5
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v5
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
