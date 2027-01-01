# jinzijie-bupt/TRIAD-TimeLens-8B

## Resumen

TRIAD-TimeLens-8B es un modelo de vision-lenguaje para video desarrollado por jinzijie-bupt (Jin Zijie y colaboradores) que, a partir de un video y una frase en lenguaje natural, devuelve el intervalo temporal que mejor coincide con el evento descrito, una lista ordenada de intervalos candidatos y una puntuacion de "highlight" para cada clip de 2 segundos. Se construye como un ajuste fino de TencentARC/TimeLens-8B, un modelo de 8.767.123.696 parametros (~8,8B), y esta disponible en Hugging Face bajo el pipeline `video-text-to-text`.

La idea tecnica central es tratar la salida temporal como una distribucion de probabilidad sobre intervalos: como el modelo escribe los tiempos digito a digito, cada intervalo posible tiene una probabilidad, y TRIAD entrena esa distribucion hacia un objetivo distinto para cada una de las tres tareas (localizacion de momento, recuperacion de momento y deteccion de highlights). Esto permite leer las tres respuestas de una sola pasada y con una sola llamada al modelo, en lugar de usar cabeceras especificas por tarea.

Es relevante ahora porque la localizacion temporal granular en video (moment retrieval y highlight detection) es una pieza clave para sistemas de busqueda sobre video, resumenes automaticos y agentes que necesitan señalar el fragmento exacto de un video. El modelo mantiene la licencia del modelo base (timelens-license), restringida a uso academico y prohibida en la Union Europea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (`model_type: qwen3_vl`), transformers `AutoModelForImageTextToText` |
| Parametros totales | 8.767.123.696 (~8,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo usa `torch.bfloat16`; no se listan cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | other / timelens-license (derivada de TimeLens-8B); solo uso academico, no permitido en la UE |
| Formato de pesos | safetensors (repo de 17,5 GB; tambien `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de TencentARC/TimeLens-8B, un VLM con backbone Qwen3-VL y pipeline de video-texto. Sobre ese checkpoint se aplica el esquema TRIAD: primero se ejecutan 100 pasos de RL con recompensa de IoU, lo que da lugar al checkpoint `TRIAD-TimeLens-8B-RL-start`; despues se continuan 353 actualizaciones sobre "soft targets" (un tipo de objetivo por instruccion), y el resultado final se promedia con peso igual con `TRIAD-TimeLens-8B-RL-start`. En esencia, se entrena y luego se lee la distribucion de probabilidad de las respuestas de intervalo (tiempos escritos digito a digito) para tres tareas: moment retrieval (mejor intervalo), highlight detection (puntuacion por clip de 2 s) y ranking de intervalos.

La inferencia de un intervalo puede hacerse con `transformers` estandar, generando una respuesta con formato `<answer> 12 to 18 </answer>`; las tres respuestas completas (intervalo, ranking y scores) las extrae el repositorio de codigo del proyecto, no el modelo por si solo. El entrenamiento usa el dataset `jinzijie-bupt/TRIAD-data`. El texto de la model card menciona que el modelo base fue entrenado con RL usando una recompensa de IoU. El paper asociado es "TRIAD: Training and Reading Interval Answer Distributions for Moment Retrieval and Highlight Detection" (arXiv, 2027).

## Capacidades

- Localizacion temporal de un evento descrito en texto dentro de un video (moment retrieval), devolviendo un intervalo `inicio to fin` en segundos.
- Ranking de intervalos candidatos para una misma consulta.
- Highlight detection: puntuacion de relevancia por cada clip de 2 segundos.
- Entrada multimodal video + texto, con procesado a una tasa de fotogramas configurable (el ejemplo usa `fps=2`).
- Generacion de texto asociada a la salida en formato `<answer> ... </answer>`, compatible con `AutoModelForImageTextToText` y `AutoProcessor`.
- Soporte de plantilla de chat (`apply_chat_template`) con mensajes que incluyen contenido de tipo `video` y `text`.
- Uso via `transformers` para una sola respuesta; uso completo (tres respuestas) via el repositorio TRIAD.
- Capacidades de tool calling, agentes, vision general, audio o thinking mode: no disponibles / no documentadas en la informacion proporcionada.
- Multilingue: solo ingles documentado.

## Casos de uso

- Busqueda semantica sobre archivos de video: dada una consulta en ingles ("a whale leaps out of the water"), el modelo devuelve el intervalo exacto en segundos donde ocurre, lo que permite indexar y recuperar fragmentos concretos de un catalogo.
- Resumenes y highlights automaticos de video: usando la puntuacion por clip de 2 segundos se pueden seleccionar los tramos mas relevantes de un video largo para generar un resumen o un trailer.
- Edicion y postproduccion asistida: localizar rapidamente el momento de un evento (gol, caida, aparicion de un objeto) para marcar cortes o anotar lineas de tiempo.
- Anotacion automatica de datasets de video: generar intervalos y rankings de forma masiva para acelerar el etiquetado en tareas de moment retrieval y highlight detection.
- Sistemas de vigilancia o analisis de grabaciones: dadas descripciones de eventos, senalar el intervalo temporal en el que ocurrieron dentro de horas de grabacion.
- Agentes de video multi-paso: como componente de un pipeline que primero recupera un intervalo y despues hace preguntas concretas sobre ese fragmento (frames o clips), aprovechando la salida estructurada en segundos.
- Evaluacion comparativa de modelos temporales: el modelo expone una distribucion de intervalos que permite analizar la incertidumbre y el ranking de candidatos, util para investigacion en localizacion temporal.

## Benchmarks y rendimiento

Resultados en QVHighlights (en %), segun la informacion de la model card; mAP evalua la lista ordenada, HD y HIT@1 evaluan highlights en el umbral "very good":

| Split | Modelo | R@0.5 | R@0.7 | mAP | HD | HIT@1 |
|---|---|---:|---:|---:|---:|---:|
| val | TRIAD-TimeLens-8B-RL-start | 75,94 | 60,52 | 54,55 | 44,08 | 71,03 |
| val | TRIAD-TimeLens-8B | 76,71 | 62,90 | 60,37 | 46,96 | 78,26 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 8,8B de parametros en `bfloat16` el peso ocupa aproximadamente 17,5 GB, por lo que se requiere una GPU con al menos ~20 GB de VRAM para cargarlo en precision completa (estimacion basada en el tamano del repo, no en datos oficiales).
- GPUs recomendadas: A100 40GB/80GB, H100 o A6000 para precision bf16; el modelo se puede cargar con `device_map="cuda"`.
- GPU de consumo: no cabe en GPUs de 16 GB o menos en bf16; en tarjetas de 24 GB (RTX 3090/4090) podria caber si el peso ronda los 17,5 GB, aunque no hay datos oficiales de cuantizacion para confirmarlo.
- Opciones de despliegue: `transformers` (via `AutoModelForImageTextToText`), y el repositorio TRIAD (`demo.py`) para obtener las tres respuestas; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- El ejemplo oficial usa `fps=2`, `max_new_tokens=32` y `do_sample=False`, lo que reduce el coste de generacion y hace previsible el tiempo de respuesta de la parte textual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (QVHighlights val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIAD-TimeLens-8B | 8,77B | no disponible | R@0.5 76,71; R@0.7 62,90; mAP 60,37; HD 46,96; HIT@1 78,26 | timelens-license (solo academico, no UE) | Hugging Face (jinzijie-bupt) |
| TRIAD-TimeLens-8B-RL-start | no disponible (deriva de TimeLens-8B) | no disponible | R@0.5 75,94; R@0.7 60,52; mAP 54,55; HD 44,08; HIT@1 71,03 | timelens-license | Hugging Face (jinzijie-bupt) |
| TimeLens-8B (base) | ~8,8B (base de TRIAD) | no disponible | no disponible | timelens-license | Hugging Face (TencentARC) |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia timelens-license (heredada de TimeLens-8B) permite solo uso academico y prohibe explicitamente el uso dentro de la Union Europea. Esto invalida el despliegue comercial en Espana y en cualquier pais de la UE sin autorizacion adicional.
- Solo ingles: el modelo esta entrenado y documentado para consultas en ingles.
- Riesgo de alucinacion: al generar tiempos digito a digito, el modelo puede producir intervalos imprecisos o inventados cuando el evento no aparece en el video o cuando el video es largo y ambiguo.
- El intervalo simple se obtiene con `transformers`, pero el ranking y la puntuacion de highlights requieren el repositorio TRIAD; una integracion que ignore ese codigo no obtendra las tres respuestas.
- El modelo es un ajuste fino de un checkpoint de 8,8B: alta huella de memoria y necesidad de GPU de gama alta; el contexto maximo de video no esta documentado.
- No hay informacion sobre sesgos del modelo ni sobre su comportamiento fuera del dominio de QVHighlights y del dataset TRIAD.
- Para produccion: conviene validar el formato `<answer> ... </answer>` en el parser y fijar `do_sample=False` para respuestas deterministas, tal como hace el ejemplo oficial.
- El ticket en Hugging Face esta recien creado (0 descargas, 0 likes), por lo que no hay evidencia de uso en produccion ni de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/TRIAD-TimeLens-8B
- Modelo base: https://huggingface.co/TencentARC/TimeLens-8B
- Checkpoint RL-start: https://huggingface.co/jinzijie-bupt/TRIAD-TimeLens-8B-RL-start
- Pagina del proyecto: https://jinzijie-bupt.github.io/TRIAD/
- Codigo: https://github.com/jinzijie-bupt/TRIAD
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/TRIAD-data
- Licencia: https://huggingface.co/jinzijie-bupt/TRIAD-TimeLens-8B/blob/main/LICENSE
- Paper: "TRIAD: Training and Reading Interval Answer Distributions for Moment Retrieval and Highlight Detection", arXiv preprint, 2027 (referencia bibtex en la model card, sin URL directa en la informacion disponible).
