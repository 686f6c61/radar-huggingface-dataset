# naiss-se/sv-embed-saga-v2

## Resumen

`naiss-se/sv-embed-saga-v2` es un modelo de embeddings de texto orientado a sueco y lenguas nordicas, desarrollado por Birger Moëll para la National Academic Infrastructure for Supercomputing in Sweden (NAISS). Se construye sobre el modelo `SagaEmbed/saga-embed_v1` de Niclas Hertzberg y emplea una arquitectura ModernBERT con 394,8 millones de parametros y una dimension nativa de embedding de 1024, con soporte de truncamiento Matryoshka hasta 64 dimensiones.

El modelo resuelve tareas de similitud semantica, recuperacion de informacion (retrieval), clustering y clasificacion en sueco, con capacidad cross-lingual hacia danes, noruego e ingles. Su relevancia radica en que combina un rendimiento competitivo en benchmarks suecos con un tamano compacto (0,8 GB en safetensors), lo que lo hace desplegable en infraestructura modesta frente a alternativas multilingues de 7.000 millones de parametros.

El entrenamiento se realizo sobre 214.150 tripletas suecas de retrieval/cross-lingual/STS/clustering validadas con ISO 2859-1 y decontaminadas contra MTEB Swedish y EuroEval, mas 250.000 muestras del dataset `DDSC/nordic-embedding-training-data`. El modelo esta etiquetado como compatible con Text Embeddings Inference (TEI) y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 394.781.696 (~404,22M segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con bf16) |
| Idiomas soportados | sv, da, no, en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 nativa; truncable a 512, 256, 128, 64 (Matryoshka) |
| Tamano del repo | 0,8 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer que incorpora mejoras sobre BERT clasico como attention con rotatory positional embeddings y mayor eficiencia en secuencias largas. La cabeza de embedding produce vectores de 1024 dimensiones entrenados con Matryoshka Representation Learning (MRL), lo que permite truncar la salida a 512, 256, 128 o 64 dimensiones con perdida gradual de rendimiento (en `SwednRetrieval`: 84,26 a 512 dims, 80,4 a 256 dims, 76,07 a 128 dims frente a 85,83 a 1024 dims).

El entrenamiento parte del modelo `SagaEmbed/saga-embed_v1` y se afina sobre 214.150 tripletas suecas QC-passed (validadas con ISO 2859-1) que cubren retrieval, cross-lingual, STS y clustering, con decontaminacion estricta contra MTEB Swedish y EuroEval y exclusion de dominios `JO`/`COURTS`/PII. Se anaden 250.000 muestras del dataset nordico de DDSC. El objetivo declarado es combinar sueco institucional (estilo *klarspråk*) con datos de dominio general. El entrenamiento se realizo en una M5 MacBook Pro y la evaluacion en NVIDIA H200 (Berzelius Hopper) en bf16.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y busqueda semantica.
- Recuperacion de informacion (retrieval) en sueco: preguntas-respuestas, FAQ y documentos institucionales.
- Clustering de documentos y frases en sueco.
- Clasificacion de sentimiento y clasificacion tematica (Dalaj).
- Cross-lingual bitext mining entre sueco, danes y noruego.
- Representaciones Matryoshka: truncamiento de dimensiones para reducir coste de almacenamiento y latencia.
- Soporte multilingue limitado a sv, da, no, en.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- No se documentan capacidades de tool calling, agentes, vision ni audio (es un modelo de embeddings puro).

## Casos de uso

- Busqueda semantica en corpus institucionales suecos: indexar documentacion publica y recuperar pasajes relevantes mediante similitud coseno; el rendimiento en `SwednRetrieval` (85,83) lo hace adecuado para RAG sobre textos administrativos.
- Sistemas de preguntas frecuentes (FAQ): el score de 83,85 en `SweFaqRetrieval` respalda su uso en motores de respuesta automatica sobre bases de conocimiento suecas.
- Clasificacion de sentimiento en resenas y redes sociales en sueco: el 96,34 en `SwedishSentimentClassification` permite usarlo como extractor de features en pipelines de analisis de opinion.
- Deduplicacion y clustering de documentos: agrupar articulos o registros similares en corpus nordicos, con la opcion de truncar a 256 dimensiones para reducir memoria en indices a gran escala.
- Alineacion de corpus bilingues sueco-danes y sueco-noruego: el 94,23 en `NorwegianCourtsBitextMining` y 39,3 en `BornholmBitextMining` lo habilitan para mineria de textos paralelos y traduccion asistida.
- RAG multilingue en entornos nordicos: recuperar fragmentos en sueco, danes o noruego para alimentar un LLM generador, con embeddings normalizados y compatibles con TEI.
- Filtrado y enrutamiento de tickets de soporte: clasificar consultas entrantes por tema o urgencia usando embeddings truncados a 128 dimensiones para minimizar latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en NVIDIA H200 (bf16) con `mteb>=1.36`:

| Modelo | Parametros | SwednRetrieval | SweFaqRetrieval | SwedishSentiment | SwednClustering | SwednClustP2P | STSBenchmark (EN) | BornholmBitext (DA) | NorCourts (NO) |
|---|---|---|---|---|---|---|---|---|---|
| sv-embed-saga-v2 | 404,22M | 85,83 | 83,85 | 96,34 | 18,77 | 35,79 | 83,8 | 39,3 | 94,23 |
| SagaEmbed/saga-embed_v1 | 404M | 84,30 | — | 95,60 | 18,34 | 44,27 | 82,62 | 34,98 | 94,23 |
| Qwen3-Embedding-8B | 7.567M | 81,75 | — | 91,25 | 16,10 | 31,34 | 88,46 | 58,84 | 94,01 |
| harrier-oss-v1-0.6b | 596M | 61,36 | — | 90,80 | 18,67 | 45,07 | 82,53 | 39,69 | 92,47 |
| KBLab/sentence-bert-swedish-cased | 125M | 70,68 | — | 87,39 | 18,45 | 36,57 | 82,68 | 14,32 | 72,47 |
| Qwen3-Embedding-0.6B | 596M | 68,79 | — | 84,14 | 14,85 | 31,62 | 84,63 | 53,65 | 92,03 |

Desglose completo del modelo (media en tareas suecas core: 61,76):

| Tarea | Score |
|---|---|
| SweFaqRetrieval | 83,85 |
| SwednRetrieval | 85,83 |
| SwednClustering | 18,77 |
| SwednClusteringP2P | 35,79 |
| SwedishSentimentClassification | 96,34 |
| DalajClassification | 49,99 |
| STSBenchmark | 83,8 |
| SCIDOCS | 16,15 |
| BornholmBitextMining | 39,3 |
| NorwegianCourtsBitextMining | 94,23 |

Truncamiento Matryoshka en `SwednRetrieval`: 512 dims = 84,26; 256 dims = 80,4; 128 dims = 76,07.

## Requisitos de hardware

- VRAM estimada: ~0,8 GB en bf16/fp16 para los pesos; ~1,6 GB en fp32. Inferencia real con batch pequeno requiere aproximadamente 2-4 GB de VRAM.
- GPU recomendadas: NVIDIA H200, H100, A100 para evaluacion y alto throughput; L4, T4 o RTX 4090 para produccion en batch moderado.
- Cabe en GPUs de consumo: si, en RTX 3060 (12 GB), RTX 4060, RTX 4090 y similares; tambien en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (referencia), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference`), endpoints de Hugging Face; llama.cpp/Ollama no aplican a embeddings de este tipo de forma estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | SwednRetrieval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sv-embed-saga-v2 | 404M | 1024 (MRL a 64) | no disponible | 85,83 | no disponible | Hugging Face |
| SagaEmbed/saga-embed_v1 | 404M | no disponible | no disponible | 84,30 | no disponible | Hugging Face |
| Qwen3-Embedding-8B | 7.567M | no disponible | no disponible | 81,75 | no disponible | Hugging Face |
| harrier-oss-v1-0.6b | 596M | no disponible | no disponible | 61,36 | no disponible | Hugging Face |
| KBLab/sentence-bert-swedish-cased | 125M | no disponible | no disponible | 70,68 | no disponible | Hugging Face |
| Qwen3-Embedding-0.6B | 596M | no disponible | no disponible | 68,79 | no disponible | Hugging Face |

Frente a Qwen3-Embedding-8B, el modelo de NAISS obtiene mejor SwednRetrieval (85,83 vs 81,75) y SwedishSentiment (96,34 vs 91,25) con 19 veces menos parametros, aunque Qwen3-8B lidera en STSBenchmark (88,46 vs 83,8) y BornholmBitext (58,84 vs 39,3). Frente a KBLab (125M), el modelo es mas grande pero mejora sustancialmente el retrieval sueco (85,83 vs 70,68).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El rendimiento en clustering sueco es bajo en terminos absolutos (18,77 en SwednClustering, 35,79 en SwednClustP2P), por lo que no es la mejor opcion para esa tarea.
- El rendimiento en SCIDOCS (16,15) y BornholmBitext (39,3) es limitado; no es un modelo generalista multilingue.
- Idiomas limitados a sv, da, no, en; no se documenta soporte para otras lenguas.
- Longitud de contexto no especificada; no se recomienda asumir ventanas largas sin verificacion empirica.
- Riesgo de sesgo derivado de los datos de entrenamiento (corpus institucional sueco y dataset nordico de DDSC), no cuantificado en la model card.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings), pero los vectores pueden producir similitudes espurias en dominios fuera de distribucion.
- Requiere `trust_remote_code=True` en sentence-transformers, lo que implica ejecutar codigo del repositorio; conviene auditar antes de usar en produccion.
- Modelo reciente (creado en diciembre de 2026) con 0 descargas y 0 likes: sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo base: https://huggingface.co/SagaEmbed/saga-embed_v1
- Dataset nordico: https://huggingface.co/datasets/DDSC/nordic-embedding-training-data
- Perfil del autor del modelo base: https://huggingface.co/nicher92
- NAISS: https://www.naiss.se/
