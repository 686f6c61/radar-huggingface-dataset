# cine-labs/cine-embed-e5-enrich-v2

## Resumen

cine-embed-e5-enrich-v2 es un modelo de embeddings de frases (sentence-transformers) desarrollado por cine-labs, un fine-tune de intfloat/multilingual-e5-large-instruct especializado en similitud de catalogos de cine y television y en busqueda en texto libre en hebreo e ingles. Sucesor de cine-embed-e5-enrich-v1, amplia la dimensionalidad de los vectores de 768 a 1024 dimensiones, lo que implica que los embeddings de la version anterior no son compatibles y obliga a reindexar el catalogo completo al migrar.

El modelo resuelve un problema concreto de recuperacion: mapear consultas de espectadores en lenguaje natural (por ejemplo, "una pelicula de accion con drama intenso") y fichas de catalogo con campos `Title:` y `Overview:` a un mismo espacio vectorial, con especial enfasis en consultas en hebreo sobre catalogos descritos en ingles. Es relevante porque el modelo base multilingue no rinde bien en ese cruce de idiomas: segun la propia model card, v2 eleva el Recall@10 en descripciones en hebreo de 0,556 (base) a 0,889.

La arquitectura subyacente es un transformer de tipo XLM-RoBERTa con 559.890.432 parametros, 1024 dimensiones de embedding y una longitud maxima de secuencia de 384 tokens. Se publica bajo licencia MIT y en formato safetensors, con soporte para text-embeddings-inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa (encoder), fine-tune de intfloat/multilingual-e5-large-instruct |
| Parametros totales | 559.890.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no detalla cuantizaciones) |
| Idiomas soportados | he (hebreo), en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension de embedding | 1024 |
| Tamano del repositorio | 2,3 GB |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-large-instruct, un encoder XLM-RoBERTa de 559,9 millones de parametros, y se ajusta mediante aprendizaje contrastivo con temperatura 0,03, con los embeddings de palabras congelados. El entrenamiento consta de 400 pasos con batch de 128, tasa de aprendizaje 2e-5 y semilla 42, con una longitud maxima de secuencia de 384 tokens. Los pesos publicados corresponden al checkpoint `v9-w0.85`, obtenido por interpolacion de pesos con alpha 0,85.

El formato de entrada es asimetrico: la consulta usa `prompt_name="query"`, que antepone la instruccion "Instruct: Given a viewer's free-text request in Hebrew or English, retrieve the movies and TV shows that match it\nQuery: ", mientras que el lado del catalogo no lleva prefijo ni prompt. Este diseno sustituye a los prefijos `query: ` / `passage: ` de la version v1 y refuerza el comportamiento de recuperacion bilingue hebreo-ingles sobre fichas de peliculas y series.

## Capacidades

- Generacion de embeddings de frases de 1024 dimensiones para similitud semantica y recuperacion.
- Busqueda en texto libre bilingue hebreo-ingles sobre catalogos de cine y television.
- Recuperacion asimetrica consulta-catalogo mediante prompt de instruccion en el lado de la consulta.
- Procesamiento de fichas de catalogo con campos estructurados (`Title:`, `Overview:`).
- Similitud entre titulos y recomendacion a partir de peliculas valoradas (signal de usuario).
- No soporta tool calling, agentes, vision ni audio; es un encoder puro de extraccion de caracteristicas.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Motor de busqueda de catalogo de cine y TV: el modelo indexa fichas `Title:` / `Overview:` y responde a consultas en lenguaje natural con un Recall@10 de 0,923 en ingles y 0,889 en hebreo segun la model card, lo que lo hace adecuado para buscadores de plataformas de streaming.
- Recomendacion por similitud de titulos: dados dos filmes candidatos y un titulo de referencia, el modelo coloca el mas cercano primero en el 70,7 % de los casos (0,5 seria azar), util para secciones de "titulos similares".
- Recomendacion personalizada a partir de peliculas valoradas: con un historial de titulos con "me gusta", la recuperacion de un titulo retenido del mismo usuario alcanza un Recall@10 de 0,119, frente a 0,087 del modelo base, aplicable a filas de "porque viste X".
- Busqueda cross-lingue hebreo-ingles: un usuario que escribe en hebreo encuentra titulos descritos en ingles, con un Recall@10 de 0,720 en textos largos en hebreo frente a 0,522 del base, escenario habitual en catalogos internacionales.
- Clasificacion y etiquetado por genero: la metrica Genre-Jaccard@5 de 0,465 permite agrupar titulos por afinidad tematica para generar listas curadas o validar metadatos.
- Deduplicacion y agrupacion de fichas de catalogo: usar los embeddings para detectar entradas duplicadas o mal etiquetadas antes de publicar un catalogo.
- Filtrado de resultados de busqueda por relevancia semantica: reordenar los resultados de un buscador BM25 con la similitud coseno del modelo en un pipeline de recuperacion en dos fases.

## Benchmarks y rendimiento

Metricas de ranking en el conjunto de desarrollo publicadas en la model card:

| Metrica | Valor |
|---|---|
| NDCG@10 | 0,188 |
| Hit@1 | 0,101 |
| Recall@10 | 0,302 |
| Ask-recall@10 | 0,881 |
| Hardneg AUC | 0,740 |

Comparativa con v1 y el modelo base sobre un catalogo en ingles (intervalos bootstrap del 95 % entre corchetes; la model card advierte que no se comprobo el solapamiento con los datos de entrenamiento):

| Test | e5-enrich-v2 | e5-enrich-v1 | multilingual-e5-large-instruct | v2 − v1 |
|---|---|---|---|---|
| Descripciones en hebreo → pelicula, Recall@10 | 0,889 | 0,231 | 0,556 | +0,658 [+0,564, +0,744] |
| Descripciones en ingles → pelicula, Recall@10 | 0,923 | 0,538 | 0,778 | +0,385 [+0,299, +0,479] |
| Texto largo en hebreo → pelicula, Recall@10 | 0,720 | 0,219 | 0,522 | +0,501 [+0,480, +0,525] |
| Titulo similar | 0,707 | 0,673 | 0,658 | +0,034 [+0,029, +0,038] |
| Titulo similar con senal de usuario | 0,723 | 0,695 | 0,683 | +0,028 [+0,021, +0,035] |
| Peliculas valoradas → pelicula retenida, Recall@10 | 0,119 | 0,091 | 0,087 | +0,028 [+0,022, +0,035] |
| Genre-Jaccard@5 | 0,465 | 0,413 | 0,423 | +0,052 [+0,047, +0,057] |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,2 GB solo para pesos (559,9 millones de parametros), mas el overhead de activaciones; en float16/bfloat16 se reduce a unos 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16 (RTX 3060, RTX 4060, T4, L4); para lotes grandes o alto throughput, A10G, L40S, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con precision reducida; en CPU requiere unos 2,1 GB de RAM.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints compatibles del Hub; no consta soporte especifico para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: la model card reporta 122 ms por consulta en CPU (4 nucleos, float32), unas 5 veces mas lento que v1 (23 ms). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Rendimiento (Recall@10 hebreo → pelicula) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cine-embed-e5-enrich-v2 | 559,9 M | 384 tokens | 1024 | 0,889 | MIT | Hugging Face |
| cine-embed-e5-enrich-v1 | no disponible | no disponible | 768 | 0,231 | no disponible en la informacion | Hugging Face |
| intfloat/multilingual-e5-large-instruct | 559,9 M (base) | no disponible | 1024 | 0,556 | MIT | Hugging Face |

v2 mejora a v1 y al modelo base en todas las metricas publicadas, a costa de una dimensionalidad mayor (1024 frente a 768, con incompatibilidad de vectores con v1) y de un coste de inferencia en CPU unas 5 veces superior a v1.

## Limitaciones y advertencias

- Lanzamiento en estado preview: la tabla de desarrollo procede del entrenamiento y la comparativa de un test separado; cabe esperar cambios.
- La comparativa no excluye titulos que puedan haberse visto durante el entrenamiento, por lo que las metricas pueden estar infladas.
- Entrenado con longitud maxima de 384 tokens: las entradas mas largas quedan fuera de la distribucion de entrenamiento.
- No compatible con v1: hay que reindexar todo el catalogo y sustituir los prefijos `query: ` / `passage: ` por el formato con `prompt_name="query"` y sin prefijo en el catalogo.
- Coste en CPU: 122 ms por consulta en 4 nucleos y unos 2,1 GB de RAM, aproximadamente 5 veces mas lento que v1.
- Cobertura linguistica limitada a hebreo e ingles; el resto de idiomas del modelo base no esta evaluado ni garantizado.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion no aplicable en sentido estricto (es un encoder, no genera texto), pero la recuperacion puede devolver titulos irrelevantes en consultas ambiguas; Ask-recall@10 de 0,881 y NDCG@10 de 0,188 indican margen de mejora en el ranking de precision.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y revisar la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-e5-enrich-v2
- Version anterior: https://huggingface.co/cine-labs/cine-embed-e5-enrich-v1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Los resultados de la busqueda web (cineatalante.com, allocine.fr, ugc.fr) no guardan relacion con el modelo y no se incluyen como referencias tecnicas.
