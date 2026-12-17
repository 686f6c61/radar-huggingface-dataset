# naiss-se/nordic-saga-large

## Resumen

`naiss-se/nordic-saga-large` es un modelo de embeddings de texto de 4.021.774.336 parámetros (4,0B) especializado en las tres lenguas escandinavas continentales (sueco, danés y noruego), desarrollado por NAISS y entrenado en el superordenador Berzelius (NVIDIA H200) de la Universidad de Linköping. Se construye mediante ajuste fino contrastivo Matryoshka a parámetro completo en `bf16` sobre el modelo base `Qwen/Qwen3-Embedding-4B`, seguido de una fusión lineal en el espacio de pesos con $\alpha = 0.35$.

El problema que resuelve es la brecha de rendimiento de los modelos de embeddings multilingües genéricos en idiomas nórdicos de menor recursos: el modelo mejora a su base en las tres lenguas (sueco, danés y noruego) y se posiciona como el primero entre los modelos abiertos de 4B o menos en el benchmark sueco interno de 10 tareas `NAISS-SweEmbed v1`. Es relevante porque combina licencia Apache 2.0, datos de entrenamiento abiertamente licenciados y compatibilidad con `sentence-transformers` y Text Embeddings Inference, lo que facilita su despliegue en pipelines de búsqueda y RAG en entornos públicos y comerciales del norte de Europa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (backbone de embeddings `Qwen/Qwen3-Embedding-4B`), ajuste fino contrastivo Matryoshka |
| Parametros totales | 4.021.774.336 (4,0B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en `bf16`/safetensors; el repositorio ocupa 8,1 GB) |
| Idiomas soportados | Sueco (sv), danes (da), noruego (no), ingles (en) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | No disponible (soporta truncado Matryoshka) |
| Libreria / pipeline | sentence-transformers / sentence-similarity |
| Modelo base | Qwen/Qwen3-Embedding-4B |

## Arquitectura y entrenamiento

El modelo parte del backbone de embeddings `Qwen/Qwen3-Embedding-4B` (arquitectura transformer Qwen3, 4,0B parámetros) y se somete a un ajuste fino contrastivo Matryoshka a parámetro completo en precisión `bf16`, lo que permite obtener representaciones de dimensión reducible sin reentrenar. Tras el ajuste fino se aplica una fusión lineal en el espacio de pesos con coeficiente $\alpha = 0.35$, técnica que combina los pesos ajustados con los del modelo base para mitigar el olvido catastrófico en inglés y en capacidades generales.

Los datos de entrenamiento son íntegramente de licencia abierta, de dominio público nórdico (CC0) o sintéticos generados por modelos de pesos abiertos. El conjunto incluye 214.000 tripletas sintéticas de control de calidad para sueco (auditadas con un esquema de 7 puertas basado en ISO 2859-1), 117.000 tripletas sintéticas para danés y noruego, y los datasets `NorskHelsenett/nordic-embedding-training-data-v3` y `thivy/nordic-embedding-training-data-v4`. Se excluyeron libros y archivos de noticias con derechos de autor, sentencias judiciales suecas (`COURTS`), decisiones de la JO (`jo_tillsyn`), datos personales y todos los conjuntos de evaluación de MTEB y EuroEval (decontaminación por hash exacto y 13-gramas). Se añadió replay de `MIRACL` y `AllNLI` para preservar el rendimiento general y en inglés.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Recuperación de pasajes (retrieval) en sueco, danés y noruego, con prompts de instrucción oficiales de Qwen3-Embedding.
- Clustering, clasificación y pair classification sobre textos nórdicos.
- Representaciones Matryoshka: permite truncar la dimensión del embedding para reducir coste de almacenamiento e índice vectorial.
- Soporte multilingüe con preservación de inglés y capacidades generales mediante replay de `MIRACL` y `AllNLI`.
- Compatibilidad con `sentence-transformers` (`trust_remote_code=True`) y con Text Embeddings Inference (endpoints compatibles).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Búsqueda semántica en portales públicos suecos: indexar documentación administrativa y responder consultas con recuperación densa; el modelo destaca en `SweRiksdagQARetrieval` (86,92) y `SweFaqRetrieval` (75,13), tareas típicas de FAQ y normativa.
- RAG sobre corpus daneses y noruegos: usar los embeddings como recuperador en pipelines de preguntas y respuestas sobre textos públicos; el modelo obtiene 96,51 en `SNLRetrieval` (NO) y 92,89 en `TV2Nordretrieval` (DA).
- Deduplicación y clustering de documentos: agrupar noticias o expedientes por similitud semántica aprovechando la categoría de clustering (64,41 en el suite sueco) y el truncado Matryoshka para reducir el tamaño del índice.
- Clasificación de textos y moderación de contenido: emplear los embeddings como características de entrada para clasificadores lineales; la categoría de clasificación alcanza 90,27 en el suite sueco.
- Bitext mining y alineación entre lenguas nórdicas: emparejar oraciones equivalentes entre noruego y otras lenguas; `NorwegianCourtsBitextMining` obtiene 93,71.
- Sistemas de recomendación y búsqueda de similitud en catálogos: calcular similitud coseno entre consultas y elementos con embeddings normalizados (`normalize_embeddings=True`).
- Evaluación comparativa de recuperación multilingüe: servir como referencia open-weight de 4B para experimentos de MTEB escandinavo.

## Benchmarks y rendimiento

Evaluación interna en `bf16` sobre NVIDIA H200 con `mteb 2.28.6` y los prompts oficiales de `Qwen3-Embedding-4B`. El suite sueco `NAISS-SweEmbed v1` (10 tareas, propuesto como `MTEB(swe, v1)`, pendiente de fusión en `mteb#6144`) se complementa con las 8 tareas danesas y las 13 noruegas de `MTEB(Scandinavian, v1)`.

| Modelo | Base | Parametros | Pan-Nordic Macro | Sueco (10) | Danes (8) | Noruego (13) |
|---|---|---|---|---|---|---|
| `naiss-se/nordic-saga-large` | Qwen3-Embedding-4B | 4,0B | 76,11 (+0,13) | 83,92 (+0,13) | 76,97 (+0,22) | 67,45 (+0,05) |
| `Qwen/Qwen3-Embedding-4B` | Base | 4,0B | 75,98 | 83,79 | 76,75 | 67,40 |

Desglose por categoría en sueco (`NAISS-SweEmbed v1`): Retrieval 86,00 (con +2,34 en `SweFaqRetrieval` hasta 75,13 y +0,91 en `SweRiksdagQARetrieval` hasta 86,92, por encima de `Qwen3-Embedding-8B` en 86,78), Clustering 64,41 (+0,47), Classification 90,27 (+0,23) y Pair Classification 95,55 (+0,07). Destacados nórdicos: `SNLRetrieval` (NO) 96,51, `NorwegianCourtsBitextMining` 93,71 y `TV2Nordretrieval` (DA) 92,89.

## Requisitos de hardware

- VRAM estimada para inferencia en `bf16`: aproximadamente 8-10 GB solo para pesos, más overhead de activaciones y batch; el repositorio ocupa 8,1 GB.
- GPU recomendadas: NVIDIA H200 (entorno de evaluación y entrenamiento), A100 40/80 GB y H100 para producción de alto throughput.
- Cabe en GPU de consumo con cuantización: el modelo no publica pesos cuantizados oficiales, pero al ser un transformer estándar de 4B puede cargarse en GPUs de 24 GB (RTX 3090, RTX 4090) en `bf16` con batch moderado, o en GPUs de 16 GB con cuantización de 8 bits mediante herramientas de la comunidad.
- Opciones de despliegue: `sentence-transformers` (librería oficial), Text Embeddings Inference (endpoints compatibles según los tags del Hub) y servidores de embeddings compatibles con el formato safetensors de Qwen3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento nórdico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/nordic-saga-large` | 4,0B | No disponible | Pan-Nordic Macro 76,11; Sueco 83,92 | Apache 2.0 | Hugging Face, sentence-transformers, TEI |
| `Qwen/Qwen3-Embedding-4B` | 4,0B | No disponible | Pan-Nordic Macro 75,98; Sueco 83,79 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-Embedding-8B` | 8,0B | No disponible | 86,78 en `SweRiksdagQARetrieval` (por debajo del modelo en esa tarea) | Apache 2.0 | Hugging Face |
| `naiss-se/nordic-embed-saga-v2` | 404M | No disponible | No disponible | Apache 2.0 | Hugging Face |
| `naiss-se/global-saga` | 27B | No disponible | No disponible | MIT (base `microsoft/harrier-oss-v1-27b`) | Hugging Face |

## Limitaciones y advertencias

- El benchmark principal (`NAISS-SweEmbed v1`) es interno y está pendiente de fusión upstream en `mteb#6144`; las cifras no son directamente comparables con resultados públicos de MTEB sin esa validación.
- Las mejoras sobre el modelo base son pequeñas (entre +0,05 y +0,22 puntos en el macro nórdico); el modelo no supone un salto cualitativo frente a `Qwen3-Embedding-4B`, sino un ajuste específico.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes; su uso se limita a representaciones vectoriales.
- La longitud de contexto y la dimensión de embedding no están documentadas en la información disponible; conviene verificarlas antes de dimensionar índices.
- Riesgo de sesgo y de alucinación en tareas de recuperación: como todo recuperador denso, puede devolver pasajes semánticamente próximos pero factualmente irrelevantes; se recomienda combinar con reranking.
- Cobertura limitada a sueco, danés, noruego, inglés y multilingüe general; no hay evaluación específica para finés, islandés ni lenguas sami.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y algunos datasets de entrenamiento imponen obligaciones de atribución; revisar las licencias de `NorskHelsenett/nordic-embedding-training-data-v3` y `thivy/nordic-embedding-training-data-v4` antes de producción.
- El autor declara exclusión de datos con derechos de autor y PII, pero no se ofrece auditoría externa de esa exclusión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/nordic-saga-large
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Hermano compacto (404M): https://huggingface.co/naiss-se/nordic-embed-saga-v2
- Hermano compacto sueco (404M): https://huggingface.co/naiss-se/sv-embed-saga-v2
- Hermano frontier (27B): https://huggingface.co/naiss-se/global-saga
- Dataset de entrenamiento: https://huggingface.co/datasets/NorskHelsenett/nordic-embedding-training-data-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/thivy/nordic-embedding-training-data-v4
- Issue de MTEB para `MTEB(swe, v1)`: https://github.com/embeddings-benchmark/mteb/pull/6144
