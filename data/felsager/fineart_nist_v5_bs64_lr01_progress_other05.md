# felsager/fineart_nist_v5_bs64_lr01_progress_other05

## Resumen

FineART-VLA es una política robótica (*visuomotor policy*) de extremo a extremo construida sobre π₀.₅ y desarrollada originalmente por Scale AI y Hugging Face. El modelo amplía π₀.₅ con una cabeza de lenguaje entrenada que predice la siguiente subtarea en texto (Sistema 2) y la ejecuta mediante un experto de acciones basado en *flow matching* (Sistema 1), empleando *knowledge insulation* para proteger el VLM preentrenado.

El repositorio concreto (`fineart_nist_v5_bs64_lr01_progress_other05`) es un *fine-tuning* del modelo base `lerobot/pi05_base` realizado por el usuario felsager sobre el dataset `felsager/isaac_nist_v5`, orientado a tareas de ensamblaje de engranajes y piezas (NIST) con un robot `ur5e_hand_e` equipado con dos cámaras (`top` y `wrist`). El modelo tiene 4.143.408.913 parámetros y un tamaño de repositorio de 285,8 GB, lo que refleja múltiples checkpoints o artefactos de entrenamiento.

Su relevancia radica en que ejemplifica el flujo actual de *imitation learning* con LeRobot: políticas VLA (visión-lenguaje-acción) entrenadas sobre datasets densamente anotados con subtareas, desplegables con la CLI `lerobot-rollout` sobre hardware robótico real. No obstante, se trata de un modelo muy especializado, sin resultados de evaluación publicados y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π₀.₅ (VLM + cabeza de lenguaje + experto de acciones con flow matching); detalles internos no disponibles |
| Parametros totales | 4.143.408.913 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo base, FineART-VLA, extiende π₀.₅ con una cabeza de lenguaje entrenada que actúa como Sistema 2: predice en lenguaje natural la siguiente subtarea, que después ejecuta un experto de acciones de Sistema 1 mediante *flow matching*. Para evitar el olvido catastrófico del VLM preentrenado se emplea *knowledge insulation*. El modelo original se entrenó a medio camino (*mid-training*) sobre el dataset bimanual FineART, densamente anotado con subtareas.

Esta instancia concreta es un *fine-tuning* supervisado de `lerobot/pi05_base` sobre `felsager/isaac_nist_v5`: 2300 episodios, 1.816.651 fotogramas a 30 FPS, con cinco tareas de ensamblaje ("assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear", "assemble the small gear"). La configuración de entrenamiento registrada es de 30.000 pasos, batch size 16, optimizador AdamW, learning rate 5e-05, semilla 0 y LeRobot 0.6.2. No se documenta si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Control robótico visuomotor de extremo a extremo: recibe estado del robot (`observation.state`, vector de 10 dimensiones) y dos imágenes RGB de 3×480×640 (`top` y `wrist`), y produce una acción de 10 dimensiones.
- Predicción de subtareas en lenguaje (capacidad heredada de FineART-VLA, Sistema 2) y ejecución de las mismas con el experto de acciones (Sistema 1).
- Ejecución de tareas de ensamblaje específicas del dataset de entrenamiento (engranajes y piezas NIST).
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No hay información disponible sobre tool calling, soporte de agentes, capacidades multilingües generales, visión fuera del ámbito robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Ensamblaje automatizado de engranajes en laboratorio: el modelo ejecuta la tarea "assemble the medium gear" sobre un `ur5e_hand_e` con cámaras `top` y `wrist`, usando `lerobot-rollout --strategy.type=base` para desplegar la política sin grabar episodios.
- Investigación en *imitation learning*: sirve como punto de partida para estudiar cómo el *fine-tuning* de una VLA sobre un dataset industrial concreto (NIST) afecta al rendimiento en tareas de precisión.
- Benchmarking de políticas VLA en entornos simulados tipo Isaac: el dataset `isaac_nist_v5` procede de un entorno Isaac, por lo que el modelo es útil para evaluar transferencia sim-a-real en ensamblaje.
- Base para *fine-tuning* adicional: al derivar de `lerobot/pi05_base`, se puede reentrenar con `lerobot-train` sobre nuevos datasets de ensamblaje o de otras tareas con el mismo robot.
- Automatización de líneas de montaje de piezas pequeñas: las tareas de ensamblaje de piezas cuadradas y redondas son representativas de operaciones *peg-in-hole*, habituales en manufactura.
- Generación de datos y evaluación comparativa: al incluir una cabeza de lenguaje que predice subtareas, puede usarse para analizar la coherencia entre la subtarea planificada y la acción ejecutada en estudios de planificación jerárquica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.143 millones de parámetros, una estimación orientativa en FP16 sería de unos 8-9 GB solo de pesos, más el overhead del VLM y del experto de acciones; no obstante, no hay datos oficiales.
- GPU recomendadas: no disponible. El entrenamiento se realizó con `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; no hay información sobre si cabe en RTX 4090 u otras.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 30 FPS, pero no se documenta la latencia de inferencia de la política.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `felsager/fineart_nist_v5_bs64_lr01_progress_other05` | 4.143.408.913 | no disponible | sin evaluación publicada | gemma | Hugging Face (0 descargas) |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| FineART-VLA (original, Scale AI y Hugging Face) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento ni licencia de las alternativas más allá de lo indicado.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado únicamente para cinco tareas de ensamblaje NIST con un robot `ur5e_hand_e` y dos cámaras concretas; no generaliza a otras tareas, robots ni configuraciones de cámara sin reentrenamiento.
- Sin resultados de evaluación: no hay tasas de éxito publicadas, por lo que no se puede verificar su fiabilidad en producción.
- Riesgo de alucinación: al incluir una cabeza de lenguaje que predice subtareas, existe el riesgo de que la subtarea planificada no se corresponda con la acción ejecutada; no se documenta ningún mecanismo de verificación.
- Licencia `gemma`: impone restricciones de uso comercial y de redistribución que deben revisarse antes de cualquier despliegue productivo.
- Tamaño del repositorio (285,8 GB): el almacenamiento y la descarga son costosos, probablemente por múltiples checkpoints.
- Idiomas soportados: no disponible; la salida de lenguaje del Sistema 2 no está documentada en cuanto a cobertura lingüística.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- La model card no documenta sesgos conocidos ni limitaciones de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_v5_bs64_lr01_progress_other05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v5
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v5
- Guía de FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
