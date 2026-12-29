# learner1119/gr00t-n1.7-square-mixed-200-end-s102

## Resumen

`gr00t-n1.7-square-mixed-200-end-s102` es un fine-tuning del modelo fundacional de robotica NVIDIA GR00T N1.7 (checkpoint base `nvidia/GR00T-N1.7-3B`) realizado por el usuario `learner1119`. El modelo se ha especializado en la tarea robomimic "Square" (insercion de una pieza cuadrada en un agujero) en simulacion con un unico brazo, partiendo de 200 demostraciones: 100 generadas con codigo de recoleccion corregido y ruido en las acciones, y 100 con el codigo de recoleccion original.

El problema que aborda es el control visuomotor de un manipulador a partir de observaciones visuales y de estado (pose de la mano y apertura de los dedos), emitiendo secuencias de 16 acciones a 20 Hz etiquetadas con el embodiment `LIBERO_PANDA`. Su relevancia radica en que muestra el proceso de adaptacion de un modelo fundacional de robotica de 3.000 millones de parametros a una tarea concreta mediante un dataset pequeno (200 episodios) y un protocolo de padding especifico (repeticion de la ultima accion mas alla del final de cada demostracion).

El repositorio ocupa 12,6 GB y usa pesos en formato safetensors. No se dispone de informacion sobre licencia, idiomas ni pipeline declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robotica (vision-lenguaje-accion) de la familia GR00T N1.7, heredada del checkpoint base `nvidia/GR00T-N1.7-3B`; arquitectura interna no detallada en la model card |
| Parametros totales | 3B (segun el identificador del checkpoint base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card; hereda la del modelo base NVIDIA GR00T N1.7 (consultar su licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robotica de 3.000 millones de parametros de NVIDIA. La model card del autor no detalla la arquitectura interna del modelo base (encoders de vision, fusion multimodal, cabeza de acciones), por lo que el unico dato arquitectonico reproducible es que actua como politica visuomotora que consume dos camaras ("outside" y "wrist"), pose de la mano y apertura de los dedos como estado, con la etiqueta de embodiment `LIBERO_PANDA`, y predice 16 acciones a una frecuencia de 20 Hz.

El entrenamiento se realizo sobre la tarea robomimic Square en simulacion con un solo brazo, usando 200 demostraciones: 100 del codigo de recoleccion corregido con ruido anadido en las acciones y 100 del primer codigo de recoleccion. Cada paso de cada demostracion se emplea como ejemplo de entrada, y las acciones mas alla del final de la demostracion repiten la ultima accion (el loader publico omite los ultimos 15 pasos). Se uso batch de 64 y tasa de aprendizaje 1e-4. No se reportan datos sobre numero total de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Control visuomotor de manipulacion robotica en simulacion para la tarea Square de robomimic.
- Generacion de secuencias de accion: 16 acciones por paso a 20 Hz.
- Politica condicionada por dos camaras (vision externa y de muneca), pose de la mano y apertura de los dedos.
- Soporte de etiqueta de embodiment `LIBERO_PANDA`.
- No hay informacion sobre soporte de tool calling, agentes, capacidades multilingues, vision general, audio ni modo de razonamiento.

## Casos de uso

- Investigacion en imitacion robomimic Square: el modelo sirve como politica base para reproducir o comparar resultados en la tarea de insercion cuadrada con un brazo en simulacion, aprovechando las 200 demostraciones y el protocolo de padding documentado.
- Estudio de recetas de fine-tuning con datos mixtos: permite evaluar el efecto de mezclar demostraciones del codigo de recoleccion original (con posibles imperfecciones) y del corregido con ruido en las acciones, usando exactamente este dataset de 200 episodios.
- Ablaciones sobre longitud de trayectoria y manejo del borde final: el modelo concreto repite la ultima accion mas alla del final y el loader omite los ultimos 15 pasos; es utl como referencia para estudiar el impacto de estas decisiones en el exito de la tarea.
- Prototipado de pipelines de evaluacion visuomotora: integrar el checkpoint en harneys de simulacion para medir tasa de exito de insercion con observaciones de dos camaras a 20 Hz.
- Exploracion de generalizacion con ruido en acciones: al haberse entrenado con ruido en las acciones del codigo corregido, puede utilizarse como punto de partida para politicas robustas a perturbaciones en escenarios de simulacion similares.
- Baseline para comparativas de modelos fundacionales de robotica: al derivar de `nvidia/GR00T-N1.7-3B`, sirve como linea base fine-tuned frente al modelo base sin adaptar en la tarea Square.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base es de 3B parametros; en FP16/BF16 se situa en torno a 6-7 GB de pesos, y en cuantizaciones de 8 bits o 4 bits aproximadamente 3-4 GB y 2-3 GB respectivamente (estimacion a partir del tamano del modelo, no confirmada en la model card).
- GPUs recomendadas: una GPU de datacenter como A100 (40/80 GB) o H100 es la opcion natural para servir el modelo base; en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar los pesos en BF16 sin margen amplio para activaciones de vision.
- Cabe en GPU consumer: si, en GPUs con al menos 12-16 GB (por ejemplo RTX 4080, RTX 4090, RTX 3090) usando FP16/BF16 o cuantizacion; en GPUs de 8 GB solo seria viable con cuantizacion de 4-8 bits.
- Opciones de despliegue: no se especifican en la model card; el ecosistema de NVIDIA GR00T suele emplear stacks propios de robotica/Isaac; no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Square | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-square-mixed-200-end-s102` | 3B (base) | no disponible | no disponible | no disponible | Hugging Face, repo de 12,6 GB |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible | licencia NVIDIA GR00T (no detallada aqui) | Hugging Face / NVIDIA |
| Checkpoints de robomimic Square (BC, BC-RNN) | mucho menores (M de parametros) | no disponible | no disponible | MIT/Apache segun repo robomimic | repo robomimic |

La comparativa cuantitativa no es posible con la informacion disponible: no hay benchmarks ni metricas de exito publicadas para estas variantes en la model card.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes, creado y actualizado el 29 de diciembre de 2026 por un usuario individual; no hay validacion comunitaria ni resultados de exito publicados.
- Solo entrenado en simulacion (robomimic Square, un brazo), con 200 demostraciones; la transferencia a robot real o a otras tareas no esta demostrada.
- El dataset mezcla datos del codigo de recoleccion original y del corregido con ruido; no se documenta la calidad de las trayectorias ni el porcentaje de exito de las demostraciones.
- Protocolo de borde peculiar (repeticion de la ultima accion tras el final y omision de los ultimos 15 pasos por el loader publico), lo que complica la reproducibilidad exacta si se usa un loader distinto.
- Licencia no disponible en la model card del fine-tuning; el uso comercial depende de la licencia del modelo base NVIDIA GR00T N1.7, que debe verificarse en su repositorio.
- No hay informacion sobre sesgos, alucinacion, idiomas ni limites de contexto; al ser una politica de accion, el riesgo relevante es de seguridad fisica si se despliega fuera de simulacion.
- El formato safetensors con 12,6 GB puede incluir pesos duplicados o en precision alta; verificar antes de servir en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-mixed-200-end-s102
- Modelo base: `nvidia/GR00T-N1.7-3B` (referenciado en la model card; no se proporciona URL en la informacion disponible)
- Tarea robomimic Square: referencia en la especificacion de robomimic (no se proporciona URL en la informacion disponible)
