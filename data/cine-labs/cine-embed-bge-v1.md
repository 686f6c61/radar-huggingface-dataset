# cine-labs/cine-embed-bge-v1

## Resumen

cine-embed-bge-v1 es un modelo de embeddings de frases (feature-extraction y sentence-similarity) desarrollado por cine-labs, ajustado a partir de BAAI/bge-base-en-v1.5. Su propósito es calcular similitud entre fichas de catálogo de cine y televisión (títulos y sinopsis de TMDB), y forma parte de las cinco "spaces" de embeddings intercambiables del motor cine-rec-engine. El problema que resuelve es el de la similitud de catálogo en inglés con la mejor métrica medida del conjunto: 0,325 genre-Jaccard@5 en un conjunto de evaluación held-out de 80 títulos.

Se trata de un encoder tipo BERT con 109.482.240 parámetros y vectores de 768 dimensiones, entrenado exclusivamente en inglés. Su relevancia actual radica en que supera en la métrica declarada a bases generalistas más grandes como BAAI/bge-m3 (+0,051) o intfloat/multilingual-e5-large (+0,039 en su variante hermana) en la tarea específica de similitud de catálogo, aunque la mejora sobre su propio modelo base es pequeña (+0,026) y queda dentro del margen de ruido estadístico con n=80.

El modelo se distribuye con licencia MIT (heredada del base), en formato safetensors, y es compatible con text-embeddings-inference y endpoints del Hub. El repositorio ocupa 0,4 GB y el modelo tiene 52 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), fine-tune de BAAI/bge-base-en-v1.5 |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, obtenido por fine-tune de BAAI/bge-base-en-v1.5, que a su vez deriva de una arquitectura BERT-base con 109 millones de parámetros y dimensión de embedding de 768. Produce representaciones densas de 768 dimensiones para similitud semántica y extracción de características. No utiliza prefijos de query/passage: el autor indica explícitamente "No query/passage prefixes". El texto de entrada del lado del catálogo sigue el formato `Title: {title} ({year})`, con líneas opcionales de enriquecimiento cinematográfico (`Emotional arc`, `Pacing`, `Narrative`, `Sub-genres`, `Experience`) y, como alternativa, `Overview: {overview}`.

Los datos de entrenamiento no están publicados; la model card indica que el fine-tune se realizó sobre "user-contributed data and openly available sources". No se detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables de forma estándar a un encoder de similitud). La innovación principal no es arquitectónica, sino de dominio: adapta un encoder genérico a similitud de catálogo cinematográfico mediante anchors de títulos y datos de TMDB.

## Capacidades

- Extracción de embeddings de texto de 768 dimensiones para similitud y recuperación.
- Cálculo de similitud entre fichas de catálogo de cine y televisión (títulos, años, sinopsis y etiquetas cinematográficas opcionales).
- Soporte de `sentence-transformers` mediante `SentenceTransformer.encode`.
- Integración con el motor cine-rec-engine como la "space" `bge`, descargada bajo demanda y verificada por sha256.
- Compatibilidad con text-embeddings-inference y endpoints del Hub (tag `endpoints_compatible`).
- Acepta entradas estructuradas con etiquetas cinematográficas (arco emocional, ritmo, narrativa, subgéneros, experiencia) cuando hay enriquecimiento.
- No es un modelo generativo: no produce texto ni soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües limitadas a inglés; el autor recomienda otras space (`e5_enrich`, `mpnet`) para catálogos hebreos o mixtos.

## Casos de uso

- Recomendación de títulos similares en un catálogo de streaming: el modelo codifica cada ficha (`Title` + `Overview` + etiquetas cinematográficas) y permite recuperar los vecinos más cercanos por similitud coseno, aprovechando que está ajustado específicamente a similitud de catálogo frente a encoders generalistas.
- Búsqueda semántica de catálogo: convertir una consulta textual de un usuario en un embedding de 768 dimensiones y buscar las fichas más afines en una base vectorial (por ejemplo, FAISS o Qdrant), sin necesidad de prefijos de consulta.
- Integración en el motor cine-rec-engine: usar el comando `python models/fetch_encoders.py embed --dsn "$DSN" --space bge` para descargar el encoder con verificación sha256 y generar embeddings de un catálogo propio, sustituyendo a encoders generales con una mejora medida de +0,051 sobre BAAI/bge-m3.
- Filtrado y deduplicación de catálogos: detectar fichas duplicadas o casi duplicadas (remakes, ediciones, metadatos repetidos) mediante umbrales de similitud coseno calculados sobre los embeddings.
- Etiquetado automático por subgénero o tono: agrupar títulos con embeddings próximos a fichas con etiquetas cinematográficas conocidas (`Sub-genres`, `Emotional arc`) para propagar etiquetas a títulos sin enriquecer.
- Evaluación y benchmarking interno: emplear el encoder como espacio de referencia en experimentos de similitud de catálogo en inglés, comparando vecinos frente a bases como bge-base-en-v1.5 o all-mpnet-base-v2 con el script `eval/compare_encoders.py` del repositorio.
- Despliegue ligero en CPU/GPU con text-embeddings-inference para servicios de similitud de catálogo con requisitos de latencia moderados, dado que el modelo ocupa 0,4 GB en disco y no requiere cuantización agresiva.

## Benchmarks y rendimiento

Los datos proceden del `model-index` de la model card y de las tablas publicadas por el autor. Todos los valores son genre-Jaccard@5 sobre un conjunto held-out de 80 títulos de TMDB no usados como anchors durante el entrenamiento. La métrica del modelo se marca como `verified: false` en el model-index.

| Encoder | Dim | genre-Jaccard@5 (held-out, n=80) | Δ vs base propio (IC 95 %) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0,325 | +0,026 [−0,004; +0,055] |
| cine-embed-e5-enrich-v1 | 768 | 0,310 | +0,054 [+0,026; +0,083] |
| BAAI/bge-base-en-v1.5 (base) | 768 | 0,299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0,290 | +0,026 [+0,002; +0,049] |
| cine-embed-mpnet-v1 | 768 | 0,281 | +0,016 [−0,009; +0,040] |
| BAAI/bge-m3 | 1024 | 0,274 | — |
| intfloat/multilingual-e5-large | 1024 | 0,272 | — |
| sentence-transformers/all-mpnet-base-v2 | 768 | 0,271 | — |
| paraphrase-multilingual-mpnet-base-v2 | 768 | 0,264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0,263 | −0,008 [−0,037; +0,021] |
| cine-embed-minilm-v1 | 384 | 0,259 | +0,027 [+0,007; +0,048] |
| intfloat/multilingual-e5-base | 768 | 0,257 | — |
| sentence-transformers/all-MiniLM-L6-v2 | 384 | 0,232 | — |

Diferencias pareadas entre familias (IC 95 %, asterisco = significativa): cine-embed-bge-v1 sobre BAAI/bge-m3 +0,051 [+0,024; +0,079]*; sobre beeFormer +0,062 [+0,031; +0,094]*; sobre su propio base +0,026 [−0,004; +0,055] (no significativa). El protocolo usa bootstrap pareado por títulos (10 000 remuestras). El autor advierte que en n=80 cualquier margen por debajo de ±0,03 debe considerarse paridad.

## Requisitos de hardware

- Con 109 millones de parámetros y 768 dimensiones, el modelo ocupa 0,4 GB en safetensors; la inferencia en fp32 requiere aproximadamente 0,45 GB de VRAM más activaciones y batches.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090), así como en CPU para cargas moderadas.
- El autor no publica estimaciones de latencia ni throughput para este modelo concreto; no disponible.
- En despliegue productivo puede servirse con text-embeddings-inference (tag `endpoints_compatible`) o con `sentence-transformers` directamente en Python.
- También es viable con llama.cpp u Ollama si se dispone de conversión a GGUF, aunque no consta soporte oficial; vLLM no está orientado a este tipo de encoder de forma predeterminada.
- El modelo hermano cine-embed-minilm-v1 (384 dimensiones) está pensado específicamente para presupuestos ajustados de CPU, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión | Contexto | genre-Jaccard@5 (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cine-embed-bge-v1 | 109 M | 768 | no disponible | 0,325 | MIT | Hub |
| BAAI/bge-base-en-v1.5 | 109 M | 768 | 512 tokens aprox. (según base) | 0,299 | MIT | Hub |
| BAAI/bge-m3 | 568 M | 1024 | largo (multilingüe, según base) | 0,274 | MIT | Hub |
| intfloat/multilingual-e5-large | 560 M | 1024 | 512 tokens aprox. (según base) | 0,272 | MIT | Hub |
| sentence-transformers/all-mpnet-base-v2 | 109 M | 768 | 384 tokens aprox. (según base) | 0,271 | Apache 2.0 | Hub |

Las cifras de contexto de los modelos comparables no están declaradas en la información proporcionada para la evaluación; se indican solo como referencia general del modelo base y deben verificarse en sus respectivas model cards. El modelo destaca sobre las alternativas generalistas en la métrica de similitud de catálogo en inglés, con mejoras estadísticamente significativas sobre bge-m3 (+0,051) y multilingual-e5-large (+0,039 en la variante e5_enrich), pero su ventaja sobre bge-base-en-v1.5 (+0,026) queda dentro del intervalo de confianza.

## Limitaciones y advertencias

- Solo inglés: no se recomienda para catálogos en hebreo o mixtos; para esos casos el autor sugiere las space `e5_enrich` o `mpnet`.
- La mejora sobre su propio base (BAAI/bge-base-en-v1.5) es de +0,026 con IC 95 % [−0,004; +0,055], lo que el propio autor describe como "borderline at n=80"; la justificación del modelo frente al base es más la integración en cine-rec-engine que una ventaja probada.
- La evaluación se realizó sobre un único catálogo de demostración de 828 títulos de TMDB con una partición held-out de 80; los márgenes por debajo de ±0,03 deben tratarse como paridad.
- Los resultados del `model-index` no están verificados (`verified: false`).
- El conjunto de datos de entrenamiento no es público, lo que impide auditar sesgos, composición o posibles filtraciones hacia los conjuntos de evaluación.
- Al ser un modelo de embeddings, hereda riesgos de sesgo de BAAI/bge-base-en-v1.5 en la representación de textos en inglés; no hay análisis de sesgo publicado para esta variante (no disponible).
- No soporta tareas generativas, agentes, tool calling ni multimodalidad; su uso es exclusivamente para similitud y recuperación de tipo embedding.
- Licencia MIT (heredada del base); los avisos de copyright de ambos modelos figuran en el archivo LICENSE del repositorio.
- No hay información publicada sobre longitud máxima de contexto, cuantizaciones soportadas ni rendimiento en producción (no disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-bge-v1
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Repositorio del motor cine-rec-engine: https://github.com/cine-labs/cine-rec-engine
- Script de evaluación de encoders: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- Manifiesto con hashes sha256: https://github.com/cine-labs/cine-rec-engine/blob/main/models/MANIFEST.json
- Alternativas citadas en la model card: https://huggingface.co/BAAI/bge-m3 y https://huggingface.co/beeformer/Llama-movielens-mpnet
- Resultados de búsqueda web: no se encontraron enlaces relevantes al modelo; solo resultados de sitios de cartelera (allocine.fr, paris-cine.info), no relacionados.
