# cine-labs/cine-embed-e5-enrich-v1

## Resumen

cine-embed-e5-enrich-v1 es un modelo de embeddings de frases (feature-extraction y similitud entre frases) desarrollado por cine-labs, un fine-tune de intfloat/multilingual-e5-base (MIT) ajustado para similitud de catálogo de cine y television. Forma parte del proyecto cine-rec-engine, donde ocupa uno de los cinco espacios de embeddings intercambiables del motor de recomendacion. Su funcion es convertir fichas de titulos y consultas libres en vectores de 768 dimensiones para recuperacion semantica, con soporte de hebreo e ingles.

La propuesta de valor es que, con 278 millones de parametros, supera en la metrica interna de similitud de catalogo (genre-Jaccard@5 sobre 80 titulos reservados) a modelos generalistas de 560-568M como BAAI/bge-m3 y intfloat/multilingual-e5-large, con una mejora de +0,054 respecto a su propio modelo base dentro de un intervalo de confianza del 95 % de +0,026 a +0,083. Ademas, responde a consultas libres en hebreo, escenario en el que los codificadores solo en ingles obtienen 0/12 aciertos en el top-10.

Es relevante ahora porque los sistemas de recomendacion de contenido necesitan recuperacion multilingue barata y desplegable en CPU o GPU de consumo; este modelo se ofrece como pieza sustituible de un pipeline ya publicado, con evaluacion reproducible y protocolo de remuestreo bootstrap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa (encoder, base de intfloat/multilingual-e5-base) |
| Parametros totales | 278.043.648 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; desplegable con Text Embeddings Inference) |
| Idiomas soportados | hebreo (he) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Dimension del embedding: 768. Tamano del repositorio: 0,6 GB. Libreria: sentence-transformers. Pipeline: feature-extraction.

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de intfloat/multilingual-e5-base, que a su vez se basa en la familia XLM-RoBERTa. No es un modelo generativo ni MoE: produce una representacion vectorial de 768 dimensiones por entrada. El ajuste se ha realizado sobre el modelo base de intfloat (MIT) preservando la convencion E5 de prefijos de tarea, con el prefijo `passage: ` en el lado de catalogo y `query: ` en el lado de consulta. La informacion proporcionada no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; el material de la model card corta en la seccion de entrenamiento y linaje.

El entrenamiento se orienta a similitud de catalogo: en el lado de catalogo cada ficha se compone de titulo y ano, y, cuando hay enriquecimiento, lineas adicionales de etiquetas cinematograficas (arco emocional, ritmo, narrativa, subgeneros y experiencia), mas la sinopsis; el fallback es solo titulo y sinopsis. La evaluacion se realizo con 80 titulos de TMDB nunca usados como anclas de entrenamiento, con vecinos extraidos solo de esos 80, y bootstrap emparejado sobre titulos con 10.000 remuestreos para cada diferencia. Un sondeo en hebreo con 12 descripciones de una linea escritas a mano se ordeno frente a un catalogo demo de 828 titulos. No se indica que se emplease RLHF o DPO, algo esperable en un modelo de embeddings.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para similitud entre frases, recuperacion y busqueda semantica.
- Similitud de catalogo especializada en cine y television, con ejemplos y etiquetas de genero, ritmo y tono.
- Recuperacion en hebreo a partir de consultas libres de una linea, con 6/12 aciertos en el top-10 sobre titulos reservados.
- Recuperacion en ingles y representaciones comparables entre registros en hebreo e ingles dentro del mismo espacio.
- Integracion directa con sentence-transformers y con Text Embeddings Inference (endpoints_compatible).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio; es un encoder puro de embeddings.

## Casos de uso

- Motor de recomendacion "mas como esto": se codifica el catalogo completo con el prefijo `passage: ` y se consulta con el vector de un titulo para recuperar vecinos por similitud coseno, aprovechando el ajuste especifico en generos y tono.
- Busqueda semantica de catalogo en hebreo: usuarios que describen una pelicula o serie en una linea en hebreo recuperan titulos del catalogo, escenario en el que los codificadores solo en ingles fallan por completo (0/12).
- Catalogo multilingue mixto: fichas con titulos y sinopsis en ingles que conviven con consultas en hebreo, unificadas en un mismo espacio vectorial con prefijos E5 coherentes.
- Agrupacion y deduplicacion de fichas: clustering k-means o agrupamiento por similitud para detectar titulos duplicados o variantes editoriales dentro de un catalogo de miles de entradas.
- Sugerencia de subgeneros o etiquetas: los vectores sirven como features de entrada para modelos downstream de clasificacion de fichas en pipelines de enriquecimiento editorial.
- Despliegue en infraestructura modesta: al ser un modelo de 278M con vectores de 768 dimensiones, se puede servir con Text Embeddings Inference en una GPU de consumo o incluso en CPU con llama.cpp/sentence-transformers para volumenes moderados.
- Sustitucion de encoder en cine-rec-engine: el espacio `e5_enrich` es una columna intercambiable del motor, de modo que puede cambiarse frente a bge, mpnet o minilm sin reescribir el pipeline.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index y de la model card del autor; los resultados no estan verificados de forma independiente.

Similitud de catalogo (80 titulos reservados de TMDB, nunca usados como anclas de entrenamiento; metrica genre-Jaccard@5):

| Encoder | Dim | genre-Jaccard@5 | Delta vs. base propio (IC 95 %) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0,325 | +0,026 [-0,004, +0,055] |
| cine-embed-e5-enrich-v1 | 768 | 0,310 | +0,054 [+0,026, +0,083] |
| BAAI/bge-base-en-v1.5 | 768 | 0,299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0,290 | +0,026 [+0,002, +0,049] |
| cine-embed-mpnet-v1 | 768 | 0,281 | +0,016 [-0,009, +0,040] |
| BAAI/bge-m3 (568M) | 1024 | 0,274 | — |
| intfloat/multilingual-e5-large (560M) | 1024 | 0,272 | — |
| sentence-transformers/all-mpnet-base-v2 | 768 | 0,271 | — |
| paraphrase-multilingual-mpnet-base-v2 | 768 | 0,264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0,263 | -0,008 [-0,037, +0,021] |
| cine-embed-minilm-v1 | 384 | 0,259 | +0,027 [+0,007, +0,048] |
| intfloat/multilingual-e5-base | 768 | 0,257 | — |
| sentence-transformers/all-MiniLM-L6-v2 | 384 | 0,232 | — |

Diferencias emparejadas significativas con IC 95 %: cine-embed-e5-enrich-v1 sobre BAAI/bge-m3 +0,036 [+0,012, +0,061]; sobre multilingual-e5-large +0,039 [+0,014, +0,063]. cine-embed-bge-v1 sobre BAAI/bge-m3 +0,051 [+0,024, +0,079] y sobre beeFormer +0,062 [+0,031, +0,094].

Sondeo de consultas libres en hebreo (12 descripciones contra 828 titulos del catalogo demo, n=12):

| Encoder | Aciertos top-10 | Rango mediano |
|---|---|---|
| cine-embed-mpnet-v1 | 8/12 | 6 |
| cine-embed-mpnet-enrich-v1 | 7/12 | 8 |
| cine-embed-e5-enrich-v1 | 6/12 | 8 |
| paraphrase-multilingual-mpnet-base-v2 | 7/12 | 6 |
| intfloat/multilingual-e5-base | 7/12 | 7 |
| BAAI/bge-m3 | 9/12 | 1 |
| intfloat/multilingual-e5-large | 7/12 | 2 |
| beeformer/Llama-movielens-mpnet | 0/12 | 468 |

## Requisitos de hardware

- Huella de pesos: 278M parametros en safetensors, repositorio de 0,6 GB; en fp32 ocupa aproximadamente 1,1 GB y en fp16 aproximadamente 0,56 GB.
- VRAM para inferencia: alrededor de 1,5-2 GB en fp16/bf16 sumando activaciones y batch moderado; encaja sobradamente en cualquier RTX 4090, RTX 3090, RTX 4070 o incluso en GPUs de gama baja con 6-8 GB.
- Tambien es viable en CPU con sentence-transformers para volumenes de catalogo reducidos, dado el tamano del modelo y la dimension de salida (768).
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (el modelo esta marcado como endpoints_compatible en el Hub), vLLM no aplica (no es generativo), y llama.cpp/Ollama solo si existen conversiones GGUF disponibles, dato no publicado.
- Latencia y throughput: no disponibles; no se han publicado mediciones. La linea de base E5-base es de una sola pasada por secuencia corta (titulo y sinopsis), por lo que el coste por embedding es bajo.
- Integracion en cine-rec-engine: descarga el encoder bajo demanda con verificacion sha256 y embebe el catalogo con el comando `python models/fetch_encoders.py embed --dsn "$DSN" --space e5_enrich`.

## Comparativa con modelos similares

| Modelo | Parametros | Dim | Idiomas | genre-Jaccard@5 | Hebreo top-10 | Licencia |
|---|---|---|---|---|---|---|
| cine-embed-e5-enrich-v1 | 278M | 768 | he, en | 0,310 | 6/12 | MIT |
| intfloat/multilingual-e5-base (base) | ~278M | 768 | multilingue | 0,257 | 7/12 | MIT |
| BAAI/bge-m3 | ~568M | 1024 | multilingue | 0,274 | 9/12 | MIT |
| intfloat/multilingual-e5-large | ~560M | 1024 | multilingue | 0,272 | 7/12 | MIT |
| cine-embed-mpnet-v1 | ~110M (base mpnet) | 768 | he, en | 0,281 | 8/12 | MIT (segun proyecto) |

Lectura: e5-enrich es el mejor equilibrio dentro de la familia cine-embed si se necesita ingles y hebreo a la vez; bge-m3 y e5-large tienen mejor recuperacion en hebreo pero cuestan aproximadamente el doble de parametros (y cuatro veces la dimension en el caso de bge-m3). Para catalogos solo en ingles, cine-embed-bge-v1 es ligeramente superior en la metrica medida (0,325 frente a 0,310), pero con una delta no significativa.

## Limitaciones y advertencias

- Requiere las convenciones de prefijo E5 (`query: ` y `passage: `); si se codifica directamente sin ellas, la calidad degrada y el motor cine-rec-engine las anade por defecto.
- La recuperacion en hebreo queda por detras de cine-embed-mpnet-v1 dentro de la familia y de BAAI/bge-m3 (cuatro veces mas grande) a nivel global; es la opcion equilibrada, no la mejor especifica para hebreo.
- La evaluacion se ha realizado en un unico catalogo demo de 828 titulos de TMDB con un split reservado de 80; el autor recomienda tratar como paridad las diferencias inferiores a +/-0,03.
- Los numeros de benchmarks proceden del model-index y de la model card del autor, con `verified: false`; no hay verificacion independiente publicada.
- Riesgo de sesgo y de alucinacion: al ser un encoder, no genera texto, pero puede reproducir sesgos del catalogo de entrenamiento en similitudes y agrupaciones (por ejemplo, infravaloracion de titulos minoritarios o de generos poco representados).
- No se han publicado datos de composicion del dataset de entrenamiento ni de longitud de contexto; conviene validar la truncacion sobre sinopsis largas antes de usarlo en produccion.
- Licencia MIT: permite uso comercial y modificaciones, con la obligacion de conservar el aviso de copyright y la licencia; el modelo base intfloat/multilingual-e5-base es tambien MIT.
- El modelo tiene 72 descargas y 1 like en el Hub, lo que indica una adopcion muy baja; el proyecto subyacente (cine-rec-engine) conviene revisar su actividad y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cine-labs/cine-embed-e5-enrich-v1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Repositorio cine-rec-engine: https://github.com/cine-labs/cine-rec-engine
- Script de evaluacion de encoders: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- intfloat/multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
- No se han encontrado en la busqueda web otros enlaces relevantes al modelo; los resultados devueltos corresponden a webs de cartelera en frances y no son pertinentes.
