# nebhailema/afrixir-afro-xlmr-mini-m3

## Resumen

AfriXIR M3 retriever es un modelo de recuperacion de informacion (retrieval) multilingue especializado en ocho lenguas africanas: amharico, hausa, oromo, shona, somali, swahili, tigrinya y yoruba. Lo desarrolla el usuario nebhailema y parte de `Davlan/afro-xlmr-mini`, un encoder XLM-RoBERTa de 117,6 millones de parametros con tamano oculto de 384 y 12 capas. Sobre esa base se aplica el esquema de embedding BGE-M3, que permite obtener en una sola pasada tres representaciones complementarias de cada texto: un vector denso (CLS, 384 dimensiones, normalizado L2), pesos lexicos dispersos sobre un vocabulario de 250.002 tokens y vectores ColBERT por token (384 dimensiones) para interaccion tardia con MaxSim.

El modelo resuelve el problema de la busqueda semantica y la recuperacion de pasajes en lenguas africanas de bajos recursos, donde los retrievers multilingues genericos suelen rendir muy por debajo de lo que logran en ingles u otras lenguas mayoritarias. Al combinar senal densa, lexica y de interaccion por token, permite hibridar estrategias de recuperacion sin necesidad de desplegar varios modelos.

Es relevante ahora porque la mayoria de los sistemas RAG y de busqueda semantica estan optimizados para un punado de idiomas, y este modelo cubre un hueco concreto con una licencia permisiva (Apache 2.0) y un tamano que cabe en cualquier GPU de consumo. Conviene senalar que, segun la evaluacion publicada en su propia model card, el rendimiento denso del modelo queda por debajo de los retrievers E5 afinados sobre el mismo corpus, por lo que su interes principal reside en las capacidades hibridas y ColBERT mas que en la recuperacion densa pura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) con cabeceras BGE-M3: densa CLS, dispersa lineal y ColBERT |
| Parametros totales | 117.640.704 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | am, ha, om, sn, so, sw, ti, yo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `XLMRobertaModel` con tamano oculto de 384 y 12 capas, es decir, la variante mini de Afro-XLM-R. Sobre el encoder se anaden tres cabeceras segun el esquema BGE-M3: una densa que toma el token CLS y lo normaliza L2 para similitud coseno; una dispersa consistente en una capa `Linear(384, 1)` que asigna un peso lexico a cada token del vocabulario de 250.002 palabras, comparada por producto escalar; y una ColBERT con `Linear(384, 384)` que produce vectores por token y se puntua con MaxSim. La dimensionalidad de salida de las cabeceras densa y ColBERT es de 384.

El ajuste fino se realizo sobre el dataset AfriXIR, un corpus de recuperacion de pasajes en las ocho lenguas indicadas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO; esos datos figuran como no disponibles. La innovacion tecnica principal es la herencia del diseno multi-representacion de BGE-M3, que permite obtener embeddings densos, lexicos y de interaccion tardia con un unico encoder, reduciendo el coste de desplegar un sistema hibrido de recuperacion.

## Capacidades

- Generacion de embeddings densos de 384 dimensiones para busqueda semantica por similitud coseno.
- Generacion de pesos lexicos dispersos sobre un vocabulario de 250.002 tokens, utiles para recuperacion lexica y para hibridar con busqueda densa.
- Generacion de vectores ColBERT por token (384 dimensiones) para reranking por interaccion tardia con MaxSim.
- Recuperacion de pasajes (passage retrieval) en ocho lenguas africanas.
- Similitud semantica entre frases y extraccion de caracteristicas.
- Codificacion separada de consultas y corpus (`encode_queries` y `encode_corpus`).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada a los ocho idiomas declarados; no cubre vision ni audio.

## Casos de uso

- Busqueda semantica en swahili, hausa o yoruba: el modelo codifica consultas y corpus en el mismo espacio de 384 dimensiones y permite recuperar pasajes relevantes por similitud coseno, cubriendo idiomas que los retrievers genericos tratan deficientemente.
- RAG sobre documentacion localizada en lenguas africanas: se indexa un corpus con `encode_corpus` y se recuperan los pasajes mas relevantes para alimentar a un LLM generativo, con la ventaja de disponer de senal densa y lexica en un solo modelo.
- Recuperacion hibrida: combinando los pesos dispersos (producto escalar) con los densos (coseno) se compensan los fallos de cada estrategia, algo especialmente util en lenguas con morfologia rica o variacion ortografica.
- Reranking de precisión: los vectores ColBERT permiten reordenar los primeros 50 candidatos de un retriever denso con MaxSim, mejorando la precision en la parte alta del ranking.
- Deduplicacion y clustering de documentos multilingues: los embeddings densos normalizados sirven para agrupar noticias o registros en amharico, somali o tigrinya por similitud.
- Moderacion y clasificacion de contenido por similitud: comparar textos entrantes contra un conjunto de referencia etiquetado mediante embeddings densos.
- Busqueda en catalogos y bases de conocimiento de bajos recursos: con un modelo de 117 millones de parametros el coste de indexacion es bajo y puede ejecutarse en CPU para volumenes moderados.

## Benchmarks y rendimiento

La model card publica resultados de recuperacion de pasajes sobre el corpus completo de AfriXIR. Se reproduce la tabla de recall@5 y nDCG@10 para los retrievers densos, incluyendo el promedio ponderado por consultas (`avg`).

Recall@5:

| Modelo | am | ha | om | sn | so | sw | ti | yo | avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dense mini | 0.7805 | 0.6940 | 0.5643 | 0.6270 | 0.6637 | 0.7081 | 0.7755 | 0.6024 | 0.7233 |
| e5-small | 0.8741 | 0.8014 | 0.7418 | 0.8162 | 0.8088 | 0.8451 | **0.8571** | 0.7359 | 0.8379 |
| e5-base | 0.8886 | 0.8691 | 0.7810 | 0.8000 | 0.8526 | 0.8738 | **0.8571** | **0.7590** | 0.8629 |
| e5-large | **0.8948** | **0.8809** | **0.7974** | **0.8324** | **0.8841** | **0.8993** | 0.7755 | 0.7550 | **0.8738** |
| M3 dense (este modelo) | 0.7067 | 0.6264 | 0.4630 | 0.5892 | 0.5894 | 0.6488 | 0.7551 | 0.5231 | 0.6501 |

nDCG@10:

| Modelo | am | ha | om | sn | so | sw | ti | yo | avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dense mini | 0.7129 | 0.5933 | 0.4881 | 0.5533 | 0.5709 | 0.6234 | 0.6532 | 0.5160 | 0.6464 |
| e5-small | 0.8086 | 0.7077 | 0.6464 | 0.7233 | 0.7270 | 0.7653 | **0.7810** | 0.6609 | 0.7635 |
| e5-base | 0.8264 | 0.7661 | 0.6851 | 0.7362 | 0.7691 | 0.7929 | 0.7583 | **0.6855** | 0.7897 |
| e5-large | **0.8294** | **0.7962** | **0.7089** | **0.7499** | **0.8061** | **0.8147** | 0.7093 | 0.6677 | **0.7997** |
| M3 dense (este modelo) | 0.6340 | 0.5278 | 0.4034 | 0.5053 | 0.5045 | 0.5699 | 0.6650 | 0.4406 | 0.5734 |

En recall@10 los promedios son 0.7820 (dense mini), 0.8844 (e5-small), 0.9042 (e5-base), 0.9131 (e5-large) y 0.7112 (M3 dense). En MRR@10 la model card solo muestra la fila de dense mini (avg 0.6464 aproximado segun los valores parciales disponibles); el resto de filas no aparece completa en la informacion proporcionada. No se han publicado resultados de las cabeceras dispersa y ColBERT de este modelo en la informacion disponible. Los resultados indican que la cabeza densa de este modelo rinde por debajo de los E5 afinados sobre el mismo corpus, incluido el propio `dense mini` en la mayoria de idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 el modelo ocupa aproximadamente 0,47 GB de pesos; en fp16 unos 0,24 GB. Con activaciones y buffers para lotes moderados, menos de 1 GB en fp16 y alrededor de 1,5 GB en fp32.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4060 o superior es mas que suficiente. A100 y H100 solo tienen sentido para indexacion masiva en paralelo.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 o RTX 3050 con 4 GB, y puede ejecutarse en CPU para volumenes pequenos o moderados.
- Opciones de despliegue: FlagEmbedding (el metodo documentado por el autor, con `M3Embedder`), ademas de `sentence-transformers`, Hugging Face Transformers y, para la parte densa, `txtai` o `faiss` como indice vectorial. Para la senal dispersa y ColBERT conviene usar FlagEmbedding, que implementa las tres cabeceras.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo (117 M de parametros, contexto de 512), se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall@5 (avg) | nDCG@10 (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AfriXIR M3 (este modelo) | 117,6 M | 512 | 0.6501 | 0.5734 | Apache 2.0 | Hugging Face |
| afrixir-afro-xlmr-mini (dense mini) | no disponible | 512 | 0.7233 | 0.6464 | no disponible | Hugging Face |
| afrixir-e5-small | no disponible | no disponible | 0.8379 | 0.7635 | no disponible | Hugging Face |
| afrixir-e5-base | no disponible | no disponible | 0.8629 | 0.7897 | no disponible | Hugging Face |
| afrixir-e5-large | no disponible | no disponible | 0.8738 | 0.7997 | no disponible | Hugging Face |

Los cuatro modelos comparables pertenecen al mismo autor y estan afinados sobre el mismo dataset AfriXIR, por lo que la comparacion es directa en la tarea. En recuperacion densa pura, los E5 superan a este M3; la ventaja de este ultimo es la disponibilidad de senales dispersa y ColBERT en un unico encoder, cuyo rendimiento no se publica en la informacion disponible.

## Limitaciones y advertencias

- El rendimiento denso es inferior al de los retrievers E5 afinados sobre el mismo corpus en todos los idiomas y metricas publicadas; no debe elegirse solo por su cabeza densa.
- La model card no publica resultados de las cabeceras dispersa y ColBERT, por lo que su calidad real en produccion no esta validada con datos.
- Ventana de contexto limitada a 512 tokens: los pasajes mas largos deben truncarse o dividirse, con el riesgo de perder informacion.
- Solo cubre ocho lenguas africanas; fuera de ellas el comportamiento no esta evaluado.
- Riesgo de sesgo derivado del corpus AfriXIR, cuya composicion no se detalla; puede infrarrepresentar variedades dialectales o registros informales.
- Al ser un modelo de retrieval, puede recuperar pasajes lexicamente similares pero semanticamente irrelevantes; conviene validar con un conjunto propio antes de desplegar.
- No es un modelo generativo: no debe usarse para responder preguntas directamente, solo para recuperar.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar la atribucion y revisar las condiciones del modelo base `Davlan/afro-xlmr-mini`.
- El modelo se creo en noviembre de 2026 y cuenta con 74 descargas y 0 likes; la comunidad de validacion es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nebhailema/afrixir-afro-xlmr-mini-m3
- Dataset AfriXIR: https://huggingface.co/datasets/nebhailema/AfriXIR
- Modelo base: https://huggingface.co/Davlan/afro-xlmr-mini
- Paper de BGE M3-Embedding: https://arxiv.org/abs/2402.03216
- Documentacion de FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- Retriever denso mini del mismo autor: https://huggingface.co/nebhailema/afrixir-afro-xlmr-mini
- Retriever e5-small del mismo autor: https://huggingface.co/nebhailema/afrixir-e5-small
- Retriever e5-base del mismo autor: https://huggingface.co/nebhailema/afrixir-e5-base
- Retriever e5-large del mismo autor: https://huggingface.co/nebhailema/afrixir-e5-large
