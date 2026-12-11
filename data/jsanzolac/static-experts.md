# jsanzolac/static-experts

## Resumen

Static Experts es una familia de codificadores de frases estaticos para ingles desarrollada por Juan S. Anzola (Universidad de La Sabana) y publicada en 2026. El modelo no es una red neuronal transformer en el sentido convencional: cada "experto" es una tabla de vectores de tokens de 82.741 filas por 300 dimensiones, y codificar un texto consiste unicamente en buscar la fila de cada token y promediarlas. No se ejecuta ninguna red en inferencia, lo que reduce el coste computacional a una operacion de lookup y media.

La innovacion consiste en destilar, mediante adaptadores LoRA, las representaciones que produce el encoder instruccional `infgrad/Jasper-Token-Compression-600M` bajo instrucciones especificas de cada grupo de tareas (clasificacion, clustering, similitud semantica, recuperacion, etc.). El adaptador se fusiona despues en una tabla plana, de modo que el resultado final es puramente estatico pero conserva parte de la especializacion del profesor. Se publican tres rangos de adaptador (64, 128 y 300), siendo el rango 128 el reportado en el paper.

El modelo es relevante por su eficiencia extrema: 100 MB por tabla, sin GPU necesaria para inferencia, lo que lo hace atractivo para pipelines de similitud semantica a gran escala, deduplicacion o reranking de bajo coste. La licencia MIT y el formato safetensors facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings estatica (lookup + mean pooling + normalizacion L2); destilada de un transformer via LoRA |
| Parametros totales | 82.741 x 300 = 24.822.300 valores float32 por tabla (no hay parametros de red) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado de tokens con fila en la tabla) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32 para `embeddings`, int64 para `token_ids`) |
| Tokenizador | `cl100k_base` (tiktoken) |
| Dimension del embedding | 300 |
| Tamano por tabla | ~100 MB |
| Tamano del repo | 2,2 GB |
| Rangos de adaptador | 64, 128 (reportado), 300 |

## Arquitectura y entrenamiento

Cada experto estatico se compone de una tabla compartida (`kd-avg`) mas un adaptador LoRA de rango bajo, entrenado por destilacion de conocimiento desde el encoder instruccional `infgrad/Jasper-Token-Compression-600M`. El profesor genera embeddings para textos de entrenamiento bajo la instruccion generica de cada grupo de tareas; el adaptador aprende a reproducir esas representaciones sobre la tabla compartida y posteriormente se fusiona en una tabla plana independiente. El resultado es una tabla de 82.741 filas (una por token de `cl100k_base`) y 300 dimensiones.

Los datos de entrenamiento provienen de tres corpus: `stanford-oval/ccnews`, `HuggingFaceTB/smollm-corpus` y `HuggingFaceFW/fineweb`. El `config.json` de cada tabla registra la instruccion dada al profesor y el numero de textos y pasos de entrenamiento, aunque esos valores concretos no se detallan en la informacion disponible. La codificacion en inferencia es exactamente: tokenizar con `cl100k_base`, descartar tokens sin fila, conservar los primeros 512, promediar las filas y normalizar L2. No hay lowercasing ni preprocesado adicional.

## Capacidades

- Generacion de embeddings de frases para similitud semantica (tabla `STS`).
- Clasificacion de textos (tabla `Classification`).
- Clustering de textos (tabla `Clustering`).
- Clasificacion de pares: duplicados, parafrasis, implicacion (tabla `PairClassification`).
- Recuperacion y reranking con espacio compartido entre `Retrieval.query` y `Retrieval.document`.
- Similitud entre resumenes (tabla `Summarization`).
- Extraccion de caracteristicas para pipelines downstream (feature-extraction).
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un encoder.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Deduplicacion de documentos a gran escala: la tabla `PairClassification` permite detectar duplicados y parafrasis comparando vectores por coseno sin coste de GPU, lo que hace viable procesar millones de pares en CPU.
- Reranking de resultados de busqueda: usar `Retrieval.query` para la consulta y `Retrieval.document` para los candidatos, reordenando por similitud coseno en una segunda fase sobre el top-k de un retriever inicial.
- Clustering de noticias o tickets de soporte: la tabla `Clustering` agrupa textos por tematica mediante k-means sobre embeddings de 300 dimensiones, con memoria y tiempo muy reducidos.
- Clasificacion de textos en produccion: la tabla `Classification` sirve como extractor de caracteristicas para un clasificador ligero (regresion logistica, SVM) en entornos con CPU y latencia estricta.
- Similitud semantica en busqueda de respuestas FAQ: la tabla `STS` compara preguntas de usuario con preguntas frecuentes preindexadas, con inferencia en milisegundos por consulta.
- Deteccion de parafrasis en moderacion o control de calidad de contenidos: `PairClassification` evalua si dos fragmentos dicen lo mismo, util para detectar contenido duplicado o reformulado.
- Indexacion de bajo coste en sistemas RAG con restricciones de hardware: al no requerir GPU, permite desplegar un indice vectorial de 300 dimensiones en servidores modestos o en el borde.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados MTEB(eng, v2) con 41 tareas en siete grupos, evaluada con `mteb` 2.12.19 en precision simple. Sin embargo, el contenido proporcionado se corta en la fila de KD-Avg y no incluye las cifras numericas completas ni la comparacion con otros modelos. Por tanto:

No se han publicado resultados de benchmarks completos en la informacion disponible (la tabla aparece truncada en la model card citada). Se sabe que la evaluacion cubre Classification (8 tareas), Clustering (8), PairClassification (3), Reranking (2), Retrieval (10), STS (9) y Summarization (1), con media sobre las 41 tareas y media sobre los 7 grupos, pero los valores concretos no estan disponibles en el material proporcionado.

## Requisitos de hardware

- VRAM para inferencia: 0 GB de GPU; la inferencia es lookup + media en CPU.
- Memoria RAM: ~100 MB por tabla cargada, mas el tokenizador `cl100k_base`.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. Una GPU solo aportaria ventaja si se procesan lotes masivos en paralelo.
- Cabe en cualquier consumer GPU y en practicamente cualquier dispositivo, incluidos entornos sin acelerador.
- Opciones de despliegue: carga directa con `safetensors` + `numpy` + `tiktoken` (el codigo de la model card es la implementacion completa); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no se publican cifras concretas; al ser una operacion de lookup y media sobre hasta 512 tokens de 300 dimensiones, el coste por texto es del orden de microsegundos a milisegundos en CPU, sin datos oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Static Experts (r128) | Tabla estatica destilada | 300 | 512 tokens | en | MIT | Hugging Face |
| `infgrad/Jasper-Token-Compression-600M` (profesor) | Transformer encoder | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Encoders tipo Sentence-Transformers (p. ej. MiniLM) | Transformer | 384 | 256-512 tokens | multi/en | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; la model card solo referencia al profesor Jasper como fuente de destilacion y no incluye una tabla comparativa con otros encoders.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue documentado.
- Contexto limitado a 512 tokens; los textos mas largos se truncan.
- Los vectores de tablas distintas no son comparables entre si (cada tabla tiene su propio espacio); la unica excepcion es el par `Retrieval.query` / `Retrieval.document`.
- Los tokens sin fila en la tabla se descartan; un texto sin ningun token conocido produce un vector cero.
- Al ser una media de embeddings de tokens, el modelo no captura orden ni estructura sintactica mas alla de la composicion bag-of-embeddings; el rendimiento en tareas que dependen del orden puede degradarse.
- Riesgo de alucinacion no aplica (no genera texto), pero la similitud coseno puede producir falsos positivos en textos cortos o con vocabulario fuera de distribucion.
- No se documentan sesgos especificos; al entrenarse sobre ccnews, smollm-corpus y fineweb, puede heredar sesgos de esos corpus.
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de los corpus de entrenamiento si se redistribuyen derivados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion externa; el paper es de 2026 y la evaluacion reportada esta truncada en la informacion disponible.
- No se documentan cuantizaciones ni formatos alternativos a float32 safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsanzolac/static-experts
- Repositorio r64: https://huggingface.co/jsanzolac/static-experts-r64
- Repositorio r128 (reportado): https://huggingface.co/jsanzolac/static-experts-r128
- Repositorio r300: https://huggingface.co/jsanzolac/static-experts-r300
- Profesor Jasper-Token-Compression-600M: https://huggingface.co/infgrad/Jasper-Token-Compression-600M
- Dataset ccnews: https://huggingface.co/datasets/stanford-oval/ccnews
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Paper: *Static Experts as Sentence Encoders: LoRA Adapters Distilled from an Instruction-Following Transformer* (Juan S. Anzola, Universidad de La Sabana, 2026); no se proporciona URL en la informacion disponible.
