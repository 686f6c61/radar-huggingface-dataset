# felsager/fineart_nist_smoke_69420

## Resumen

FineART-VLA es una política robótica end-to-end (vision-language-action) desarrollada por Scale AI y Hugging Face que extiende el modelo base π₀.₅ (pi05) con una cabeza de lenguaje entrenada. El modelo predice su siguiente subtarea en lenguaje natural (Sistema 2) y la ejecuta mediante un experto de acciones con flow-matching (Sistema 1), empleando aislamiento de conocimiento para proteger el VLM preentrenado. Está entrenado sobre el dataset bimanual FineART, densamente anotado con subtareas.

La versión publicada en este repositorio (`felsager/fineart_nist_smoke_69420`) es un ajuste fino sobre `lerobot/pi05_base` orientado a tareas de ensamblaje NIST con un robot `ur5e_hand_e` y dos cámaras (`top` y `wrist`). El repositorio tiene 4.143.404.816 parámetros en pesos y 16,6 GB de tamaño, con 100 pasos de entrenamiento y batch size 8, lo que sugiere un ajuste de tipo "smoke test" más que un modelo de producción.

Su relevancia radica en que ejemplifica el patrón actual de políticas VLA que combinan razonamiento en lenguaje con control motor continuo, integradas en el ecosistema LeRobot para entrenamiento e inferencia reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅ con cabeza de lenguaje y experto de acciones flow-matching |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | ur5e_hand_e |
| Camaras | top, wrist |
| Entrada observacion.state | STATE (10,) |
| Entrada observation.images.top | VISUAL (3, 480, 640) |
| Entrada observation.images.wrist | VISUAL (3, 480, 640) |
| Salida action | ACTION (10,) |

## Arquitectura y entrenamiento

FineART-VLA sigue el esquema de dos sistemas: un Sistema 2 (cabeza de lenguaje) que genera la siguiente subtarea en lenguaje natural y un Sistema 1 (experto de acciones con flow-matching) que traduce esa subtarea en acciones continuas de 10 dimensiones. El modelo parte de π₀.₅ y añade una cabeza de lenguaje entrenada con aislamiento de conocimiento para no degradar el VLM preentrenado durante el ajuste. La política consume dos flujos de imagen (cámara superior y de muñeca, 480×640) junto con el estado proprioceptivo de 10 dimensiones.

El ajuste fino de este repositorio se realizó sobre el dataset `felsager/isaac_nist_v1`, con 1500 episodios, 1.288.217 frames a 30 FPS y cinco tareas de ensamblaje ("assemble the largest square peg", "assemble the largest round peg", "assemble the medium gear", "assemble the large gear", "assemble the small gear"). La configuración de entrenamiento fue de 100 pasos, batch size 8, optimizador AdamW, learning rate 5e-05, semilla 0 y LeRobot 0.6.2. No se documenta el número de tokens ni la composición completa del dataset de preentrenamiento de π₀.₅.

## Capacidades

- Política de control robótico end-to-end para tareas de ensamblaje con robot `ur5e_hand_e`.
- Predicción de subtareas en lenguaje natural (Sistema 2) y ejecución motora mediante flow-matching (Sistema 1).
- Procesamiento multimodal: dos cámaras RGB (top y wrist) a 480×640 más estado proprioceptivo de 10 dimensiones.
- Generación de acciones continuas de 10 dimensiones a 30 FPS.
- Ejecución de cinco tareas específicas de ensamblaje NIST (pegs cuadrados y redondos, engranajes de tres tamaños).
- Integración con el ecosistema LeRobot para rollout y reentrenamiento mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No se documenta soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento adicionales.

## Casos de uso

- Ensamblaje de precisión en línea de producción: el modelo ejecuta tareas de inserción de pegs y engranajes sobre un UR5e con mano, usando las dos cámaras para corregir la alineación en tiempo real a 30 FPS.
- Benchmark de políticas VLA en robótica: sirve como referencia reproducible para comparar enfoques de Sistema 1/Sistema 2 en tareas NIST estandarizadas con 1500 episodios de entrenamiento.
- Investigación en imitación con anotación de subtareas: el modelo permite estudiar cómo el aislamiento de conocimiento preserva el VLM base mientras se aprende una cabeza de lenguaje para planificación de subtareas.
- Prototipado rápido de políticas con LeRobot: el flujo `lerobot-train` sobre `lerobot/pi05_base` permite reentrenar el modelo con un dataset propio en pocos pasos para validar pipelines antes de escalar.
- Validación de infraestructura de robot (smoke test): el nombre del repositorio y los 100 pasos de entrenamiento indican que puede usarse para verificar cableado, calibración de cámaras y rollout antes de lanzar entrenamientos largos.
- Educación y demostración en robótica: el modelo y su dataset asociado permiten reproducir un caso completo de VLA bimanual con anotaciones de subtareas en lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.143.404.816 parámetros en safetensors (16,6 GB de repo), la inferencia en precisión completa requiere del orden de 16-17 GB de VRAM solo para pesos, más overhead de activaciones y búferes de imagen; en fp16/bf16 sería aproximadamente la mitad.
- GPU recomendadas: no disponibles en la documentación. Por tamaño de pesos, cabría en GPUs con 24 GB o más (RTX 4090, A5000, L40S, A100, H100) en fp16/bf16; en precisión completa requeriría 24-32 GB.
- Cabe en consumer GPU: previsiblemente sí en RTX 4090 (24 GB) en fp16/bf16; no se documenta cuantización para reducir más el consumo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de dispositivo CUDA (`--policy.device=cuda` en entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta política.
- Latencia y throughput: no disponibles. El modelo opera a 30 FPS según la tasa del dataset de entrenamiento, pero no se reportan mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felsager/fineart_nist_smoke_69420 | 4.143.404.816 | no disponible | VLA (π₀.₅ + cabeza de lenguaje) | gemma | Hugging Face (LeRobot) |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA base | no disponible en la informacion | Hugging Face (LeRobot) |
| FineART-VLA (modelo original de Scale AI y Hugging Face) | no disponible en la informacion | no disponible | VLA bimanual con Sistema 1/Sistema 2 | no disponible en la informacion | Referenciado en la model card |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a lo anterior.

## Limitaciones y advertencias

- El repositorio parece un "smoke test" (100 pasos de entrenamiento, batch size 8, 0 descargas, 0 likes), por lo que su rendimiento real en tareas de ensamblaje no está validado.
- No hay resultados de evaluación publicados; no se conoce la tasa de éxito en ninguna de las cinco tareas.
- La licencia es `gemma`, lo que impone las restricciones de uso de la Gemma License de Google; debe revisarse antes de cualquier uso comercial.
- El modelo está entrenado para un robot concreto (`ur5e_hand_e`) y una configuración de cámaras concreta (`top`, `wrist`, 480×640, 30 FPS); no se garantiza transferencia a otros robots ni a otras disposiciones de cámara.
- Las tareas están restringidas a cinco ensamblajes NIST concretos; el comportamiento fuera de esa distribución no está documentado.
- No se documentan sesgos, riesgos de alucinación en la cabeza de lenguaje ni limitaciones idiomáticas, al no haber información disponible.
- El tamaño de 4.143.404.816 parámetros en 16,6 GB de repo implica requisitos de VRAM considerables para inferencia en precisión completa.
- No se documentan mecanismos de seguridad física para el robot; el despliegue en entornos reales requiere supervisión y paradas de emergencia independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/felsager/fineart_nist_smoke_69420
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v1
- Guía LeRobot fineart_vla: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
