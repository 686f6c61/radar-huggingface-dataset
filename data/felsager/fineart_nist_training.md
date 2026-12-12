# felsager/fineart_nist_training

## Resumen

FineART-VLA es una política robótica de extremo a extremo publicada por el usuario felsager sobre la base de LeRobot, que extiende el modelo π₀.₅ (pi05_base) con una cabeza de lenguaje entrenada. El modelo predice su siguiente subtarea en lenguaje (lo que el autor denomina System 2) y la ejecuta mediante un experto de acciones basado en flow matching (System 1), aplicando una técnica de aislamiento de conocimiento para proteger el VLM preentrenado. Está entrenado sobre el dataset bimanual FineART, densamente anotado con subtareas.

El modelo se distribuye como un policy de robótica para el robot `ur5e_hand_e` con dos cámaras (`top` y `wrist`), y consume observaciones de estado de 10 dimensiones junto con imágenes de 480x640. Produce acciones de 10 dimensiones. El repositorio contiene 4.143.404.816 parámetros en formato safetensors, aunque el tamaño total del repo es de 285,7 GB, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento.

Es relevante porque combina razonamiento en lenguaje con control motor en una única política, un enfoque poco habitual en robótica de imitación, y porque se ofrece como punto de partida reentrenable mediante LeRobot sobre tareas de ensamblaje tipo NIST. No obstante, no se han publicado resultados de evaluación en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM π₀.₅ extendido con cabeza de lenguaje y experto de acciones con flow matching |
| Parámetros totales | 4.143.404.816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto general) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | ur5e_hand_e |
| Cámaras | top, wrist |
| Entrada observation.state | (10,) |
| Entrada observation.images.top | (3, 480, 640) |
| Entrada observation.images.wrist | (3, 480, 640) |
| Salida action | (10,) |
| Dataset de entrenamiento | felsager/isaac_nist_v1 (1500 episodios, 1.288.217 frames, 30 FPS) |
| Pasos de entrenamiento | 30000 |
| Batch size | 8 |
| Optimizador | adamw |
| Learning rate | 5e-05 |
| Semilla | 0 |
| Versión de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

FineART-VLA parte de π₀.₅, un VLM con un experto de acciones basado en flow matching. La innovación principal es la incorporación de una cabeza de lenguaje entrenada que predice la siguiente subtarea en lenguaje natural antes de ejecutar la acción, separando así el razonamiento de alto nivel (System 2) del control motor de bajo nivel (System 1). El autor menciona el uso de "knowledge insulation" para proteger el VLM preentrenado durante el ajuste fino, evitando el olvido catastrófico de las representaciones visuales y lingüísticas originales.

El entrenamiento se realizó mediante ajuste fino supervisado sobre el dataset `felsager/isaac_nist_v1`, compuesto por 1500 episodios y 1.288.217 frames a 30 FPS, con cinco tareas de ensamblaje: "assemble the largest square peg", "assemble the largest round peg", "assemble the medium gear", "assemble the large gear" y "assemble the small gear". La configuración reportada es de 30000 pasos, batch size 8, optimizador AdamW y learning rate 5e-05. No se especifica el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de subtareas en lenguaje natural como paso intermedio de razonamiento (System 2).
- Ejecución de acciones motoras de 10 dimensiones mediante flow matching (System 1).
- Control de robot bimanual `ur5e_hand_e` con retroalimentación visual de dos cámaras.
- Ejecución de tareas de ensamblaje de precisión tipo NIST (piezas cuadradas, redondas y engranajes de varios tamaños).
- Política de imitación de extremo a extremo, sin necesidad de planificador externo.
- Reentrenable mediante LeRobot sobre nuevos datasets de imitación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-step general: no aplicable; el modelo opera en el dominio robótico.
- Capacidades multilingües: no disponible.

## Casos de uso

- Ensamblaje de precisión en línea de manufactura: el modelo ejecuta tareas de inserción de piezas (cuadradas, redondas, engranajes) sobre un UR5e con mano, usando las cámaras `top` y `wrist` para corregir la trayectoria en tiempo real.
- Investigación en políticas VLA con razonamiento explícito: sirve como referencia para estudiar la separación System 1 / System 2 y el aislamiento de conocimiento en modelos de robótica.
- Benchmark de imitación bimanual: al estar entrenado sobre un dataset NIST estandarizado, permite comparar políticas de manipulación de precisión entre grupos de investigación.
- Punto de partida para ajuste fino en nuevas tareas: mediante `lerobot-train` con `--policy.path=lerobot/pi05_base`, un equipo puede reentrenar la política sobre su propio dataset manteniendo la arquitectura y la cabeza de lenguaje.
- Prototipado de células robotizadas en simulación o laboratorio: el modelo se despliega con `lerobot-rollout` sobre el robot físico, lo que facilita pruebas de concepto de ensamblaje sin desarrollar un pipeline de control desde cero.
- Formación y docencia en robótica de imitación: el repositorio incluye guías de instalación, hardware y grabación de datos que permiten reproducir el flujo completo de entrenamiento y despliegue.
- Validación de técnicas de flow matching en control motor: el experto de acciones basado en flow matching puede evaluarse frente a políticas de difusión o de regresión directa en tareas de inserción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.143 millones de parámetros, una estimación orientativa en fp16 sería de unos 8-9 GB solo para pesos, más el coste de las dos imágenes de 480x640 y del experto de acciones; en fp32 se duplicaría. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 16-24 GB de VRAM (RTX 4090, A5000, L4) podría alojar los pesos en fp16, aunque el despliegue en tiempo real a 30 FPS requiere validación empírica.
- ¿Cabe en GPU de consumo? Probablemente sí en fp16 en GPUs de 24 GB, pero no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para una política robótica de este tipo.
- Latencia y throughput: no disponibles. El dataset se grabó a 30 FPS, lo que sugiere que la política debe operar a esa frecuencia, pero no se reporta latencia medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineART-VLA (este) | 4.143 M | no disponible | VLA con cabeza de lenguaje | gemma | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA base π₀.₅ | no disponible | Hugging Face |
| Otras políticas LeRobot | no disponible | no disponible | Políticas de imitación | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a la relación de derivación (pi05_base como modelo base) y a la categoría funcional.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación en robot real; se desconoce la tasa de éxito por tarea.
- El modelo está entrenado específicamente para el robot `ur5e_hand_e` y las cámaras `top` y `wrist`; no es portable directamente a otras configuraciones sin reentrenamiento.
- El dominio de tareas es limitado: cinco tareas de ensamblaje NIST. No hay evidencia de generalización a objetos o escenarios fuera de ese conjunto.
- La licencia `gemma` impone restricciones de uso que deben revisarse antes de un despliegue comercial; no es una licencia permisiva tipo Apache 2.0 o MIT.
- Riesgo de alucinación en la predicción de subtareas en lenguaje: la cabeza de lenguaje podría generar subtareas incoherentes con el estado visual, aunque no se documenta este comportamiento.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no aplicables al uso robótico, pero no se documenta el soporte lingüístico de la cabeza de lenguaje.
- El tamaño del repositorio (285,7 GB) implica requisitos de almacenamiento considerables para su descarga y despliegue.
- No se especifican requisitos de calibración, iluminación ni posiciones de objeto; cualquier cambio en estas condiciones puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_training
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v1
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v1
