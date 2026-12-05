# Kausp11/querylm-dclm-400m-sft-search

## Resumen

QueryLM 400M (DCLM-Edu) search fine-tuned es un modelo de lenguaje causal de pequeno tamano desarrollado por el usuario Kausp11, derivado del modelo base `Kausp11/querylm-dclm-400m` mediante un ajuste fino supervisado (SFT) de una epoca sobre conversaciones usuario-asistente. Su particularidad es que esta disenado para emitir bloques de busqueda en linea (`<WEB_QUERY>` y `<WEB_RESPONSE>`) como parte de la generacion de texto normal, de modo que el propio modelo escribe la consulta, el llamante ejecuta la recuperacion y el modelo continua la respuesta leyendo el pasaje insertado.

La arquitectura es un decoder estilo nanochat con 14 capas, anchura 1.280, 10 cabezas de atencion, feed-forward de 5.120 y una ventana de contexto de 4.095 tokens. El autor reporta 401,2 M de parametros, aunque el repositorio almacena 842,2 M en safetensors (incluyendo value embeddings). El modelo parte de un preentrenamiento sobre DCLM-Edu anotado con bloques de busqueda generados por un anotador (Gemma 4 E4B-it con adaptador LoRA) y pasajes recuperados con BM25 sobre el corpus Sphere.

Es relevante ahora porque ejemplifica una via de bajo coste para dotar de recuperacion aumentada (RAG) a modelos pequenos sin depender de infraestructura externa de orquestacion: el flujo de busqueda queda codificado en los propios tokens del modelo. Con licencia Apache 2.0 y solo 1,7 GB de repositorio, es un candidato para experimentacion en entornos con recursos limitados y para estudiar el comportamiento de modelos que "deciden" cuando buscar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo nanochat (14 capas, anchura 1.280, 10 cabezas, feed-forward 5.120, head dim 128) |
| Parametros totales | 401,2 M reportados por el autor; 842,2 M almacenados en safetensors (incluye value embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.095 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo personalizado (`modeling_nanochat.py`) y `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo GPT con atencion causal, siguiendo el diseno nanochat: 14 capas, dimension de modelo 1.280, 10 cabezas de atencion con dimension de cabeza 128 y capa feed-forward de 5.120. La tokenizacion parte del tokenizer de SmolLM2, ampliado con cuatro tokens especiales de busqueda: `<WEB_QUERY>` (id 49152), `</WEB_QUERY>` (49153), `<WEB_RESPONSE>` (49154) y `</WEB_RESPONSE>` (49155), alcanzando un vocabulario de 49.156 tokens. El preentrenamiento uso Muon para pesos matriciales (LR pico 0,02828) y AdamW para embeddings y cabeza de salida, con lotes de 256 secuencias de 4.095 tokens (1.048.320 tokens por actualizacion), 40 pasos de calentamiento y decaimiento lineal hasta el 5% del pico. El presupuesto fue de 10.100 actualizaciones, procesando 10,6 B tokens.

Los datos de preentrenamiento son DCLM-Edu anotados con bloques de busqueda por un modelo anotador (Gemma 4 E4B-it con LoRA): se marcan posiciones donde una busqueda ayudaria (probabilidad de insercion de al menos 0,05, separadas al menos 40 caracteres) y se escribe una consulta de como maximo 24 tokens. Los pasajes provienen de recuperacion BM25 sobre el corpus web publico Sphere y se acortan con limpieza extractiva; una insercion solo se conserva si el pasaje solapa con el texto posterior del documento (ROUGE-1 F1 de al menos 0,1 frente a los siguientes 260 caracteres). El ajuste fino supervisado uso unas 53.000 conversaciones: aproximadamente el 64% ensenan habilidades de chat general (subconjuntos de SmolTalk), el 15% tool calling (subconjuntos de SmolTalk2) sin busqueda, y el 21% son conversaciones de SmolTalk cuyos turnos del asistente fueron anotados con bloques de busqueda por el mismo pipeline (38.436 bloques en 9.713 conversaciones). En total, 35,2 M de tokens empaquetados en secuencias de 4.096 tokens, con perdida sobre el texto del asistente, las consultas y el fin de turno. La perdida no cubre los tags de respuesta ni el pasaje, de modo que el modelo no genera pasajes: los aporta el llamante.

## Capacidades

- Generacion de texto causal en ingles, con formato de chat en texto plano mediante prefijos `System:`, `User:` y `Assistant:` (sin plantilla de chat; `apply_chat_template` no aplica).
- Emision de bloques de busqueda: el modelo abre `<WEB_QUERY>`, escribe una consulta (hasta 24 tokens) y cierra con `</WEB_QUERY>`; tras insertar el pasaje recuperado entre `<WEB_RESPONSE>` y `</WEB_RESPONSE>`, continua la respuesta leyendo el pasaje.
- Uso sin busqueda como modelo causal estandar, o con busqueda deshabilitada mediante `bad_words_ids` sobre el token de apertura de consulta.
- Tool calling y function calling, aprendido de subconjuntos de SmolTalk2 durante el ajuste fino.
- Conversacion multi-turno con contexto de 4.095 tokens.
- Capacidad de razonamiento multi-paso limitada, apoyada en la insercion de busquedas en el flujo de generacion.
- No dispone de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistente de preguntas y respuestas con RAG ligero: el modelo escribe la consulta, un recuperador externo (BM25, API de busqueda web) devuelve un pasaje y el modelo responde leyendo el pasaje; adecuado por su bajo coste y porque el flujo de busqueda esta integrado en la generacion.
- Prototipado de agentes de busqueda en entornos con pocos recursos: con 401,2 M de parametros reportados y pesos en bfloat16, puede ejecutarse en CPU o en GPU de gama baja para iterar sobre disenos de agentes.
- Educacion e investigacion sobre comportamiento de busqueda: permite estudiar cuando un modelo pequeno decide insertar una consulta y como usa el pasaje recuperado, gracias a la anotacion explicita de posiciones de insercion.
- Chatbot de dominio acotado con corpus propio: sustituyendo el recuperador por un indice interno (documentacion tecnica, base de conocimiento), el modelo responde con pasajes recuperados y mantiene conversaciones multi-turno dentro de 4.095 tokens.
- Generacion de consultas de busqueda como subtarea: el modelo puede usarse solo para producir la consulta (`<WEB_QUERY>...`) que alimenta un motor de busqueda externo, integrandose en pipelines de recuperacion.
- Evaluacion de tecnicas de recuperacion aumentada: al separar la generacion de consulta y la lectura del pasaje, sirve como banco de pruebas para comparar recuperadores (BM25, densos) manteniendo fijo el modelo generador.
- Tool calling en asistentes simples: los subconjuntos de SmolTalk2 permiten integrarlo en flujos donde el modelo invoca funciones externas, aunque con las limitaciones de un modelo de 400 M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un ejemplo de ejecucion en CPU con bfloat16 que muestra la mecanica del flujo de busqueda, pero el propio autor advierte que el pasaje es una cadena fija y que la salida ilustra el funcionamiento, no la precision del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 y 842,2 M parametros almacenados, aproximadamente 1,7 GB; en float32, unos 3,4 GB. La cuantizacion a 8 o 4 bits no esta documentada por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU, como demuestra el ejemplo de la model card ejecutado en CPU con bfloat16 y torch 2.8.0.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repositorio incluye `modeling_nanochat.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el codigo personalizado puede requerir adaptaciones para esos motores.
- Latencia y throughput estimados: no disponibles; el ejemplo del autor se ejecuto en CPU con generacion determinista (`do_sample=False`), sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de busqueda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QueryLM 400M SFT search (este) | 401,2 M reportados (842,2 M almacenados) | 4.095 tokens | Bloques de busqueda integrados en la generacion | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| SmolLM2 (familia) | 135 M a 1.700 M | hasta 8.192 tokens en variantes mayores | No integrado; RAG externo | Apache 2.0 | Hugging Face, transformers nativo |
| Modelos nanochat de referencia | no disponible | no disponible | No integrado | no disponible | no disponible |

La comparativa se limita a la familia SmolLM2, cuyo tokenizer sirve de base a este modelo y que constituye la alternativa natural de tamano similar para generacion de texto en ingles. No se dispone de datos de benchmarks para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: el ejemplo de la model card muestra una respuesta incorrecta (afirma que Canberra es la ciudad mas grande y la capital de Queensland), lo que ilustra la fragilidad del modelo con 401,2 M de parametros.
- El modelo no genera pasajes: la calidad de la respuesta depende del recuperador externo y del pasaje insertado; el autor no garantiza precision.
- Contexto limitado a 4.095 tokens, lo que restringe conversaciones multi-turno y documentos largos.
- Requiere `trust_remote_code=True` para cargar `modeling_nanochat.py`; el autor recomienda fijar `revision=` a un commit revisado, lo que anade riesgo de seguridad en produccion.
- No hay plantilla de chat: el formato es texto plano con prefijos, lo que puede complicar la integracion con frameworks que esperan `apply_chat_template`.
- La cuantizacion no esta documentada, por lo que el despliegue en motores como llama.cpp u Ollama requeriria conversion y validacion propias.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre DCLM-Edu y SmolTalk, hereda los sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantias de calidad desaconseja su uso en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/querylm-dclm-400m-sft-search
- Modelo base: https://huggingface.co/Kausp11/querylm-dclm-400m
- Dataset de preentrenamiento DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Corpus web Sphere: https://github.com/facebookresearch/Sphere
- Referencia arXiv citada en los tags: arxiv:2611.26809 (no verificada en la informacion disponible)
