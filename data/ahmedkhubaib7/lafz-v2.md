# ahmedkhubaib7/lafz-v2

## Resumen

Lafz v2 es un modelo de lenguaje pequeno (0,85 mil millones de parametros) especializado en urdu e ingles, desarrollado por ahmedkhubaib7 como proyecto del curso CS-417 (Large Language Models) de la Universidad NUST. Parte del modelo base Qwen3.5-0.8B-Base y se somete a un proceso de preentrenamiento continuado con 40,2 millones de tokens de texto en urdu e ingles, seguido de ajuste por instrucciones con 61.001 ejemplos.

El modelo aborda la escasez de modelos compactos con buen rendimiento en urdu, incluyendo roman urdu, un registro muy extendido en redes sociales y mensajeria pero poco cubierto por los modelos generalistas. Mantiene la arquitectura Qwen3.5 completa, incluida la torre de vision congelada, por lo que se carga con `AutoModelForImageTextToText`, aunque el pipeline declarado es `text-generation`.

Su relevancia actual radica en que todo el proceso (datos, scripts y evaluacion) es abierto y reproducible, y demuestra que un ajuste de aproximadamente 8 horas en una unica GPU consumer de 16 GB puede elevar el rendimiento en urdu de forma sustancial: UrduMMLU pasa del 24,5 % al 35,6 % y Belebele en escritura urdu del 25,1 % al 49,9 %. El repositorio ocupa 1,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (torre de vision congelada, sin cambios) |
| Parametros totales | 852.985.920 (~0,85 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los entrenamientos usaron secuencias de 2.048 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; el autor recomienda bf16 en GPU y float32 en CPU) |
| Idiomas soportados | urdu (ur), ingles (en); incluye roman urdu en el ajuste |
| Licencia | Apache 2.0 (pesos); los datos de entrenamiento conservan sus licencias propias |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

Lafz v2 conserva integramente la arquitectura del modelo base Qwen3.5-0.8B-Base, incluida la torre de vision, que se mantuvo congelada y sin cambios. El autor recomienda instalar `flash-linear-attention` en GPU para acelerar la inferencia "varias veces". El formato de prompt es ChatML sin turno de sistema, que es el formato con el que se entreno el ajuste por instrucciones.

El entrenamiento consta de dos fases. La primera, de lectura en urdu, consume 40,2 millones de tokens en 613 pasos de 32 x 2.048 tokens, con tasa de aprendizaje 3e-5 con decaimiento coseno y ajuste completo de pesos. La composicion es de 30 millones de tokens de urdu (Wikipedia en urdu, FineWeb-2 en urdu sin las copias de Wikipedia y literatura de Wikisource en urdu) y 10 millones de tokens de Wikipedia en ingles para preservar el ingles. La perdida de entrenamiento bajo de 2,65 a aproximadamente 2,2. La segunda fase de instrucciones usa 61.001 ejemplos en dos pasadas, tasa 2e-5 y perdida solo sobre los turnos del asistente; las fuentes incluyen Traversaal Urdu Instruct, UQA (con preguntas sin respuesta), hechos de Wikidata verificados contra pasajes de Wikipedia (preguntas a libro cerrado, preguntas sobre pasaje, negativos "no esta en el texto" y seguimientos de dos turnos), resumenes XL-Sum en urdu, versos atribuidos de Wikisource en urdu, filas humanas en urdu del dataset Aya, SmolTalk en ingles y respuestas breves de identidad. La perdida de validacion paso de 1,32 a 1,04. Todo el entrenamiento se ejecuto en una unica RTX 5060 Ti de 16 GB durante unas 8 horas, con autocast bf16, pesos maestros en fp32, AdamW de 8 bits, gradient checkpointing y perdida de entropia cruzada por trozos.

## Capacidades

- Generacion de texto conversacional en urdu (escritura arabe-urdu) e ingles con formato ChatML.
- Comprension lectora en urdu, incluida la deteccion de preguntas cuya respuesta no aparece en el texto (negativos de UQA).
- Resumen de textos en urdu (entrenado con XL-Sum en urdu).
- Responder preguntas factuales sobre entidades (entrenado con hechos de Wikidata verificados contra Wikipedia, sin recuperacion).
- Seguimiento conversacional de dos turnos y respuestas breves de identidad.
- Comprension limitada de roman urdu (por encima del azar, pero ligeramente: 30,0 % en Belebele roman urdu frente a 25 % de azar).
- Capacidad de vision heredada de Qwen3.5, con la torre congelada; el pipeline declarado es generacion de texto.
- Soporte de tool calling y function calling: no disponible.
- Soporte explicito de agentes o razonamiento multi-paso: no disponible (no se documenta en la model card).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente en urdu para atencion al cliente local: el modelo mantiene conversaciones multi-turno con el formato ChatML con el que fue entrenado y responde en escritura urdu, adecuado para mensajeria o chats de bajo coste en despliegues con una sola GPU consumer.
- Comprension lectora y respuesta sobre documentos en urdu: fue entrenado con UQA y negativos "no esta en el texto", por lo que puede usarse para responder preguntas sobre articulos o pasajes indicando cuando la informacion no aparece.
- Resumen automatico de noticias o articulos en urdu: el ajuste con XL-Sum en urdu cubre la tarea de sintetizar textos largos en lengua urdu para boletines o agregadores.
- Generacion de preguntas y respuestas de estudio en urdu: los hechos de Wikidata verificados contra Wikipedia permiten construir bancos de preguntas escolares o material didactico en urdu.
- Filtrado y moderacion de texto en roman urdu: aunque su rendimiento en roman urdu es modesto (30,0 % en Belebele frente a 25 % de azar), puede usarse como primera capa de clasificacion en plataformas con usuarios que escriben urdu en alfabeto latino.
- Prototipos de investigacion y docencia: el repositorio incluye scripts de datos y evaluacion completamente abiertos, lo que permite reproducir el pipeline de preentrenamiento continuado y ajuste por instrucciones en una GPU de 16 GB.
- Base para ajuste especifico en dominios urdu: al estar bajo Apache 2.0 y con 0,85 B de parametros, es un punto de partida manejable para fine-tuning adicional en tareas como clasificacion de tickets, extraccion de entidades o resumen de informes locales.

## Benchmarks y rendimiento

Resultados publicados por el autor en `v2/evaluate.py`, comparando Lafz v1 (Qwen2.5-0.5B con 7,5 M de tokens de urdu), el modelo base Qwen3.5-0.8B-Base, el estado intermedio tras la lectura en urdu y Lafz v2. "Bits por caracter" se usa en lugar de perplejidad porque los tokenizadores difieren; menor es mejor. Las preguntas de opcion multiple se puntuan por la letra que el modelo considera mas probable tras un prompt con formato de chat.

| Prueba | Lafz v1 | Qwen3.5-0.8B-Base | Tras lectura en urdu | Lafz v2 |
|---|---:|---:|---:|---:|
| Bits por caracter en urdu (600 documentos reservados) | 2,027 | 1,617 | 1,270 | 1,364 |
| Bits por caracter en ingles | 0,945 | 0,849 | 0,836 | 0,906 |
| UrduMMLU (2.000 preguntas, azar 25 %) | 23,7 % | 24,5 % | 23,7 % | 35,6 % |
| Belebele en escritura urdu (900 preguntas, azar 25 %) | 22,2 % | 25,1 % | 23,6 % | 49,9 % |
| Belebele en roman urdu (900 preguntas) | 28,4 % | 24,6 % | 22,9 % | 30,0 % |
| Hechos de Wikidata sobre sujetos no vistos en entrenamiento (847 preguntas, sin recuperacion) | 12,4 % | 10,9 % | 19,8 % | 25,4 % |

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 1,7 GB de pesos mas la cache KV, activaciones y overhead del framework; el autor indica que en CPU debe usarse float32 (unos 3,4 GB de pesos mas overhead).
- GPU recomendadas: RTX 5060 Ti de 16 GB (la usada por el autor para entrenar en unas 8 horas con optimizaciones de memoria); cabe en cualquier GPU consumer con 4 GB o mas de VRAM para inferencia en bf16.
- Opciones de despliegue: la model card documenta transformers con `AutoModelForImageTextToText` y `AutoTokenizer`; el modelo incluye la etiqueta `endpoints_compatible` del Hub. La disponibilidad de vLLM, llama.cpp, Ollama o TGI no esta documentada en la informacion proporcionada.
- Aceleracion: instalar `flash-linear-attention` en GPU acelera la inferencia "varias veces", segun el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UrduMMLU | Belebele urdu | Licencia | Disponible |
|---|---:|---|---:|---:|---|---|
| Lafz v2 | 0,85 B | no disponible (entrenado con 2.048 tokens) | 35,6 % | 49,9 % | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-Base | 0,8 B | no disponible | 24,5 % | 25,1 % | Apache 2.0 (modelo base) | Hugging Face |
| Lafz v1 | 0,5 B (Qwen2.5-0.5B base) | no disponible | 23,7 % | 22,2 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos y alucinacion factual: el propio autor avisa de que con 0,8 B parametros el modelo se equivoca con hechos. Preguntado de memoria, situa el nacimiento de Jinnah en 1930 (fue en 1876) y atribuye el himno nacional a Iqbal (fue Hafeez Jalandhari). La demo recurre a Wikipedia para mostrarlo, pero cualquier dato critico debe verificarse.
- Roman urdu debil: la puntuacion en Belebele en roman urdu (30,0 %) esta solo ligeramente por encima del azar (25 %).
- Poesia original en urdu: rendimiento debil segun la model card.
- Seguridad: no hay ajuste de seguridad mas alla de lo que contiene el propio dataset de instrucciones.
- Licencias de datos: los pesos son Apache 2.0, pero Wikipedia y Wikisource son CC BY-SA y XL-Sum es CC BY-NC-SA; quien construya productos comerciales sobre este modelo debe revisar esas condiciones (lista completa en `v2/SOURCES.md`).
- Formato de prompt: fue entrenado con ChatML sin turno de sistema; usar el turno de sistema puede degradar la calidad.
- Vision: la torre existe y se carga, pero es heredada y no se entreno; no hay evaluacion publicada de capacidades visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedkhubaib7/lafz-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Codigo, scripts de datos y demo: https://github.com/HaseebUllahButt/lafz (rama `grounding-and-v2`)
- Datasets citados: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/qmmughal/urdu-open-literature, https://huggingface.co/datasets/large-traversaal/urdu-instruct, https://huggingface.co/datasets/uqa/UQA, https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/csebuetnlp/xlsum, https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
