# jmariasanchez/boris-ettin-150m-smol-soup

## Resumen

Boris Ettin 150M Smol Soup es un modelo de decisión de tipo encoder bidireccional, desarrollado por jmariasanchez, que se obtiene mediante el promedio de pesos (model soup) de tres troncos generales WSD del *Smol Training Playbook* antes de la fase de ajuste fino tipado. Su propósito es puntuar opciones de respuesta en tareas de decisión estructurada: dado un estado (state) y una pregunta con entre 2 y 26 opciones, el modelo puntúa cada opción en una sola pasada hacia delante, en lugar de generar texto autoregresivamente.

El modelo se construye sobre `jhu-clsp/ettin-encoder-150m`, un encoder bidireccional de arquitectura ModernBERT de 150 millones de parámetros, con licencia MIT y orientado al inglés. Frente a alternativas causales como Boris-2 (144M), que requerían una pasada por opción y se estancaban alrededor del 75,7–77,25 % de acuerdo con el profesor, esta variante puntúa todas las opciones en una única pasada (~20 ms en A100, unas 10 veces más rápida que una pasada causal pretokenizada de referencia) y ocupa 575 MiB en CPU o GPUs pequeñas.

Es relevante ahora porque demuestra que un modelo por debajo de 500M parámetros, con licencia permisiva y sin destilar modelos propietarios, puede alcanzar un 79,80 % de acuerdo con el profesor en `LocalLLaMA/typed-decisions` (400 casos, 2.000 decisiones), a 1,20 puntos porcentuales del Qwen3.5-4B de referencia, que es 27 veces más grande. La ficha advierte explícitamente que es un modelo de investigación y aprendizaje, no apto para producción ni para decisiones automatizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional ModernBERT (base: `jhu-clsp/ettin-encoder-150m`) |
| Parametros totales | 150M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `MAX_LEN=2048` tokens (con `QUESTION_CAP=128` para la pregunta) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (con atribuciones CC-BY / Apache-2.0 / CC0 de 13 conjuntos de datos en `NOTICE`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Modelo base | `jhu-clsp/ettin-encoder-150m` (finetune) |
| Tipo de modelo | Decision scorer (no generativo, no chat) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional basado en ModernBERT de 150M parámetros. El formato de entrada es `[CLS] question [SEP] [MASK] option1 [MASK] option2 ... [SEP] state [SEP]`, con `QUESTION_CAP=128` y `MAX_LEN=2048`. Al ser bidireccional, el modelo puntúa todas las opciones de una pregunta en una sola pasada hacia delante, lo que elimina los flips por orden de pregunta (0,00 % por construcción) y reduce drásticamente la latencia frente a alternativas causales.

El entrenamiento parte de `jhu-clsp/ettin-encoder-150m` y sigue tres fases: primero se entrenan tres troncos generales WSD independientes de 4 épocas con *length bucketing* (`batch=32`, `lr=7e-5`, `β₂=0.95`, `wd=0.10` sin aplicar a embeddings ni capas de normalización, semillas 0, 1 y 2); después se promedian uniformemente los pesos de los tres troncos (model soup); finalmente se aplica un ajuste fino tipado de Stage-3 durante 10 épocas (`lr=2e-5`, decaimiento WSD del 20 %, *option shuffling* por época, semilla 13). La innovación destacable es precisamente promediar los troncos generales antes del ajuste fino de tarea, lo que según el autor supera a los soups entre troncos posteriores al ajuste fino.

Los datos de entrenamiento provienen de 13 conjuntos permisivos, entre ellos `LocalLLaMA/typed-decisions`, `tasksource/procedural-typed-decisions`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `legacy-datasets/banking77`, `google/civil_comments`, `clinc/clinc_oos`, `google-research-datasets/go_emotions`, `ucberkeley-dlab/measuring-hate-speech`, `nvidia/HelpSteer2`, `allenai/qasc`, `alisawuffles/WANLI`, `davidheineman/consumer-finance-complaints-large` y `tasksource/esci`. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Puntuación de opciones en tareas de decisión estructurada: dado un estado y una pregunta con 2 a 26 opciones distintas, devuelve una puntuación por opción en una sola pasada.
- Manejo de estado estructurado en formato JSON codificado como cadena.
- Estabilidad frente al orden de opciones: 3,55 % de flips con barajado (`seed=42`), y 0,00 % de flips por orden de pregunta.
- Generalización externa medida en varios conjuntos fuera de distribución: `typed-heldq` 87,60 %, `procedural` 52,45 %, `fast-decisions` 52,28 %, `contested` 46,12 %, `typed-nostate` 41,60 %, `safeagents` 21,18 %.
- Capacidad de clasificación y moderación de contenido, derivada de los conjuntos de seguridad, toxicidad y emociones incluidos en el entrenamiento.
- No es un modelo generativo ni de chat: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutado de tickets de atención al cliente: el modelo puntúa opciones de categoría o intención (por ejemplo, a partir de las clases de `banking77` y `clinc_oos`) en una sola pasada, lo que permite clasificar en milisegundos con un modelo de 575 MiB desplegado en CPU.
- Moderación de contenido y clasificación de toxicidad: entrenado con `google/civil_comments`, `ucberkeley-dlab/measuring-hate-speech` y `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, puede puntuar opciones de etiqueta de seguridad o gravedad en pipelines de revisión previa.
- Investigación sobre modelos de decisión sub-500M: sirve como referencia reproducible para estudiar técnicas de model soup, ajuste tipado y estabilidad frente al orden de opciones, con receta y semillas documentadas.
- Evaluación de preferencias y calidad de respuestas: a partir de `nvidia/HelpSteer2`, puede puntuar opciones de valoración en conjuntos de anotación, siempre con supervisión humana.
- Clasificación de emociones en texto corto: usando `google-research-datasets/go_emotions`, puntúa etiquetas emocionales sobre mensajes, adecuado para análisis exploratorio de corpus.
- Selección de respuesta en preguntas de opción múltiple: con `allenai/qasc` y `alisawuffles/WANLI`, permite puntuar alternativas en tareas de razonamiento o inferencia lingüística en entornos de investigación.
- Análisis de quejas financieras: con `davidheineman/consumer-finance-complaints-large`, puede puntuar categorías de reclamación en un entorno de prototipado, no en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `LocalLLaMA/typed-decisions` (400 casos, 2.000 decisiones) y comparación con las otras variantes de 150M y con la referencia de 4B:

| Modelo | Casos completos (5/5) | Acuerdo con profesor | KL calibrada (T global) | Flips de opción | Flips de pregunta |
|---|---:|---:|---:|---:|---:|
| `boris-ettin-150m-smol-soup` | 147/400 | 79,80 % | 0,08790 | 3,55 % | 0,00 % |
| `boris-ettin-150m-v12b-optshuf` | 148/400 | 79,35 % | 0,08750 | 3,15 % | 0,00 % |
| `boris-ettin-150m-v12b-soup` | 144/400 | 79,20 % | 0,08640 | 2,55 % | 0,00 % |
| `boris-ettin-150m-joint` | 138/400 | 78,50 % | 0,08906 | 12,95 % | 7,05 % |
| `boris-qwen35-4b-linear-optshuf` (referencia 4B) | 167/400 | 81,00 % | 0,06918 | 4,70 % | 6,75 % |

Otros datos del autor: suelo de mayoría de respuesta del 48,25 %; `typed-heldq` 87,60 %; `procedural` 52,45 %; `fast-decisions` 52,28 %; `contested` 46,12 %; `typed-nostate` 41,60 %; `safeagents` 21,18 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos en la información disponible.

## Requisitos de hardware

- Huella en disco: 0,6 GB de repositorio; 575 MiB autocontenido en CPU o GPUs pequeñas.
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (150M parámetros); no se documentan cuantizaciones, por lo que no hay cifras para fp16/int8/int4.
- Compatible con GPUs de consumo: el autor indica que el proyecto partió de una GTX 1650 de 4 GB; cabe en cualquier GPU consumer moderna.
- GPUs recomendadas para benchmarks: A100, con una pasada hacia delante de ~20 ms pretokenizada (frente a ~193 ms de la referencia Qwen3.5-4B y 192,6 ms de la alternativa causal Boris-2).
- Opciones de despliegue: el repositorio incluye `predict.py` (`python -B predict.py . example.json`) con `requirements.txt`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~20 ms por pasada en A100 pretokenizada; no se publican cifras de throughput en CPU ni en GPUs consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acuerdo (typed-decisions) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `boris-ettin-150m-smol-soup` | 150M | 2048 | 79,80 % | MIT | Hugging Face |
| `boris-ettin-150m-v12b-optshuf` | 150M | 2048 | 79,35 % | MIT | Hugging Face |
| `boris-ettin-150m-v12b-soup` | 150M | 2048 | 79,20 % | MIT | Hugging Face |
| `boris-qwen35-4b-linear-optshuf` | 4B | no disponible | 81,00 % | no disponible | Hugging Face |
| `opencerebral/Boris-2` | 144M | no disponible | 75,7–77,25 % (causal) | Apache-2.0 | no disponible |

Frente a las variantes de 150M, `smol-soup` logra el mayor acuerdo (79,80 %) y la mejor transferencia externa, a costa de un KL ligeramente superior (0,08790) y más flips de opción (3,55 %) que `v12b-soup`. Frente a la referencia de 4B, pierde 1,20 puntos porcentuales de acuerdo con 27 veces menos parámetros y unas 10 veces menos latencia por pasada.

## Limitaciones y advertencias

- El modelo falla al menos una de las cinco respuestas en 253 de 400 casos (63,25 %), frente a 233/400 del Qwen3.5-4B; los humanos deben seguir siendo responsables de las decisiones consecuentes.
- El suelo de mayoría de respuesta es del 48,25 % (aproximadamente 45,5 % con estado vacío), por lo que el margen real sobre una heurística trivial es limitado.
- La transferencia zero-shot a preguntas completamente nuevas es débil: `v11z` 34,5 % y `v11q` 45,8 %.
- La selección de llamadas a herramientas (`When2Call`) y la seguridad de agentes (`safeagents`, 21,18 %) no están resueltas por esta mezcla de 13 fuentes permisivas.
- Las métricas se midieron contra distribuciones suaves del profesor en plantillas familiares, y el split de test ya se había inspeccionado en experimentos previos, lo que puede inflar los resultados.
- La revisión original de `jhu-clsp/ettin-encoder-150m` no quedó registrada en las notas del proyecto.
- Licencia MIT para los pesos, pero el uso está declarado como de investigación y aprendizaje, no para producción ni decisiones automatizadas.
- Solo inglés; no hay soporte multilingüe documentado.
- No es un modelo generativo ni de chat, y no se promete widget de inferencia alojado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmariasanchez/boris-ettin-150m-smol-soup
- Variante `boris-ettin-150m-v12b-optshuf`: https://huggingface.co/jmariasanchez/boris-ettin-150m-v12b-optshuf
- Variante `boris-ettin-150m-v12b-soup`: https://huggingface.co/jmariasanchez/boris-ettin-150m-v12b-soup
- Variante `boris-ettin-150m-joint`: https://huggingface.co/jmariasanchez/boris-ettin-150m-joint
- Referencia 4B `boris-qwen35-4b-linear-optshuf`: https://huggingface.co/jmariasanchez/boris-qwen35-4b-linear-optshuf
- Modelo base `jhu-clsp/ettin-encoder-150m`: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Conjunto de evaluación `LocalLLaMA/typed-decisions`: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Conjunto `tasksource/procedural-typed-decisions`: https://huggingface.co/datasets/tasksource/procedural-typed-decisions
