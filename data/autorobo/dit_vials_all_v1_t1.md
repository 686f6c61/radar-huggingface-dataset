# autorobo/dit_vials_all_v1_t1

## Resumen

`autorobo/dit_vials_all_v1_t1` es una política de aprendizaje por imitación para robótica real publicada en Hugging Face por el usuario `autorobo` dentro del ecosistema LeRobot. Implementa la arquitectura Multi-Task Diffusion Transformer (DiT), una extensión de Diffusion Policy que sustituye el backbone convolucional clásico por un transformer de difusión de gran tamaño con condicionamiento conjunto de texto e imagen, lo que permite abordar múltiples tareas con una sola política. El modelo resuelve una tarea concreta de manipulación: coger un vial y colocarlo en una gradilla, sobre un robot `so101_follower` con dos cámaras (una ego y una RealSense D455 externa).

El checkpoint contiene 248.855.302 parámetros en formato safetensors (el repositorio ocupa 12,4 GB, incluyendo estados de optimizador y otros artefactos), y se entrenó durante 30.000 pasos con batch de 64 y learning rate 2e-5 sobre el dataset `autorobo/vials_all_v1`, compuesto por 621 episodios y 387.069 frames a 30 FPS. La entrada son dos imágenes RGB de 480x640 más un vector de estado de 6 dimensiones; la salida es un vector de acción de 6 dimensiones.

Su relevancia es acotada pero clara: es un ejemplo reproducible y de licencia permisiva (Apache 2.0) de cómo entrenar y desplegar una política DiT multi-tarea en LeRobot, útil para quienes investigan imitación robótica con condicionamiento multimodal o quieren partir de un baseline funcional para una tarea de pick-and-place. No es un modelo de lenguaje ni un modelo fundacional general: es una política específica de robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (DiT) con condicionamiento texto + visión; soporta objetivos de difusión y flow-matching |
| Parametros totales | 248.855.302 (según safetensors); la model card menciona ~450M para la variante de referencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación definida por el dataset, no por contexto textual) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (condicionamiento textual en inglés en la tarea: "Pick up the vial and place it in the rack") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

La política sigue el paradigma Diffusion Policy con un backbone Diffusion Transformer: en lugar de predecir acciones de forma directa, aprende a denoizar una secuencia de acciones condicionada por observaciones (dos imágenes de 3x480x640 y un estado de 6 dimensiones). El condicionamiento es multimodal: texto (la descripción de la tarea) e imagen (las dos cámaras), lo que habilita el entrenamiento multi-tarea con una única red. La model card indica que la arquitectura soporta tanto objetivos de difusión como de flow-matching, una elección que afecta a la estabilidad y velocidad de muestreo durante la inferencia.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `autorobo/vials_all_v1` (621 episodios, 387.069 frames, 30 FPS, una única tarea de manipulación de viales). Se usaron 30.000 pasos, batch de 64, optimizador Adam, learning rate 2e-5 y semilla 1000. No se documentan detalles sobre aumentos de datos, composición exacta del dataset más allá de la tarea, ni si se aplicó RLHF/DPO (no aplica en este dominio: es aprendizaje por imitación supervisado). Tampoco se especifica si el checkpoint final usa difusión o flow-matching, ni el número de pasos de denoising en inferencia.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so101_follower` a partir de observaciones visuales y de estado.
- Condicionamiento por lenguaje: la tarea se especifica con una cadena de texto ("Pick up the vial and place it in the rack"), lo que permite en principio reutilizar la política para variantes de la misma tarea.
- Percepción multimodal: consume dos flujos de imagen (cámara ego y RealSense D455 externa) además del estado proprioceptivo.
- Aprendizaje por imitación multi-tarea: la arquitectura DiT está diseñada para compartir parámetros entre tareas, aunque este checkpoint se entrenó sobre una única tarea del dataset.
- Soporte de objetivos de difusión y flow-matching (según la model card de la arquitectura).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni generación de texto libre: no es un modelo de lenguaje.

## Casos de uso

- Pick-and-place de viales en laboratorio: el caso directo para el que fue entrenado; se desplegaría con `lerobot-rollout` sobre un `so101_follower` calibrado, con las dos cámaras en las posiciones usadas en el dataset.
- Baseline para investigación en imitación robótica: sirve como punto de partida reproducible (Apache 2.0) para comparar variantes de DiT, objetivos de difusión frente a flow-matching, o estrategias de condicionamiento multimodal.
- Reentrenamiento para tareas análogas: con `lerobot-train` y un dataset propio de manipulación de objetos pequeños, se puede afinar la política para tareas de recogida y colocación en entornos controlados.
- Prototipado de pipelines de evaluación en robot real: útil para medir tasas de éxito, latencia de inferencia y robustez frente a cambios de iluminación o posición de objetos antes de invertir en datasets mayores.
- Docencia y demostraciones de LeRobot: el repositorio incluye comandos de rollout y entrenamiento, lo que facilita talleres prácticos de aprendizaje por imitación.
- Integración en celdas de laboratorio automatizadas: como componente de control de bajo nivel dentro de un sistema mayor que orqueste la selección de tareas y la supervisión de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tasas de éxito, número de ensayos, condiciones de dificultad).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 248,9M parámetros en fp32, los pesos ocupan en torno a 1 GB; sumando activaciones de dos imágenes 480x640 y el proceso de denoising, es razonable esperar un consumo de pocos GB, pero no hay cifra publicada.
- GPU recomendadas: no especificadas. Por tamaño, una GPU consumer moderna (RTX 3060 12 GB o superior) debería bastar para inferencia; para entrenamiento con batch 64 y dos cámaras se recomienda al menos 16-24 GB (RTX 4090, A5000, A100).
- Cabe en GPU consumer: previsiblemente sí para inferencia; no confirmado para entrenamiento.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integración con el stack LeRobot; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles. La política opera a 30 FPS en el dataset, pero no se publica la latencia real de inferencia ni el número de pasos de denoising.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `autorobo/dit_vials_all_v1_t1` | 248,9M | 2 imágenes 480x640 + estado (6,) | Pick-and-place de viales en `so101_follower` | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (original, Chi et al.) | ~decenas de M (CNN) | Imágenes + estado | Manipulación por imitación | MIT (referencia) | Repositorio oficial |
| Otras políticas LeRobot (ACT, SmolVLA) | Variable (SmolVLA ~450M) | Imágenes + estado (+ texto en SmolVLA) | Manipulación multi-tarea | Apache 2.0 | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Política específica de una única tarea y un único robot (`so101_follower`): no es un modelo general; su uso fuera de esa configuración requiere reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez frente a cambios de iluminación, posición de objetos o distracciones.
- Riesgo de sobreajuste al dataset de 621 episodios y a las posiciones de cámara exactas (`ego` y `external_D455`); la model card advierte de que las cámaras deben coincidir con las claves de observación usadas en entrenamiento.
- Dependencia del entorno LeRobot 0.6.1 y de la calibración del robot; cambios de versión o de hardware pueden romper la reproducibilidad.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente y no soporta tool calling ni agentes.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de seguridad en el despliegue físico recae en el integrador; no se documentan salvaguardas de seguridad.
- El condicionamiento textual solo se ha validado con la frase de la tarea en inglés; no hay evidencia de generalización a otras instrucciones.
- El tamaño del repositorio (12,4 GB) incluye artefactos de entrenamiento además de los pesos, lo que puede complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_all_v1_t1
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper de la arquitectura (Multi-Task DiT): https://huggingface.co/papers/2507.05331
- Guía LeRobot multi_task_dit: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
