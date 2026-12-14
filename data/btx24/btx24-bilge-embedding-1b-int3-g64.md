# BTX24/BTX24-Bilge-Embedding-1B-INT3-G64

## Resumen

BTX24-Bilge-Embedding-1B-INT3-G64 es una versión cuantizada a 3 bits (con grupos de 64 pesos) del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y convertido por el usuario BTX24 a partir de los pesos BF16 originales. El modelo produce vectores de texto de 2.048 dimensiones normalizados en L2 y está orientado a búsqueda semántica y recuperación de documentos en turco.

La relevancia de esta versión radica en su tamaño: el archivo de pesos ocupa 491,41 MiB, un 79,68 % menos que el BF16 original (2.418,6 MiB) y un 23,53 % menos que la versión INT4-G64 (642,6 MiB). Según la model card, en una prueba con cuatro consultas turcas el modelo INT3-G64 recuperó el documento esperado en primera posición en 4 de 4 casos, igual que BF16, aunque con una similitud coseno media de 0,854774 frente al vector BF16 (frente a 0,976686 en INT4). Se trata de una versión experimental, con solo 36 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo de embeddings, feature-extraction) |
| Parametros totales | 1B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Límite de entrada por defecto de 384 tokens, configurable con `max_length` |
| Tipos de cuantizacion | INT3 con grupos de 64 pesos (G64); escala FP16 compartida por grupo de 64 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors, con código personalizado (`custom_code`, módulo `bilge_int3_g64`) |
| Dimension de embedding | 2.048 (vectores normalizados L2) |
| Tamano del repositorio | 0,5 GB (archivo de pesos: 491,41 MiB) |
| Modelo base | BILGEM-AI/Bilge-embedding-1B (relación: quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Llama con 1.000 millones de parámetros, especializado en generación de embeddings para tareas de feature-extraction. La versión INT3-G64 no ha sido reentrenada: es una cuantización post-entrenamiento derivada directamente de los pesos BF16 originales del modelo Bilge-embedding-1B.

La cuantización INT3 almacena cada peso en un código de 3 bits, empaquetando ocho códigos en tres bytes. El esquema G64 agrupa 64 pesos consecutivos de una fila de matriz bajo una única escala FP16, de modo que cada grupo completo ocupa 24 bytes de códigos más 2 bytes de escala (26 bytes). Los ocho niveles de cuantización corresponden a los múltiplos −7, −5, −3, −1, +1, +3, +5 y +7 de la escala del grupo. La cuantización se aplica a las capas lineales y a la matriz de embeddings de tokens; en inferencia, las capas lineales se descomprimen a punto flotante cuando es necesario y, en la tabla de embeddings, solo se descomprimen las filas utilizadas en la entrada. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto de 2.048 dimensiones, normalizados en L2, para búsqueda semántica y recuperación de documentos.
- Codificación diferenciada por tarea mediante el parámetro `task`: `query`, `document`, `sts`, `classification` y `clustering`.
- Recuperación de documentos en turco: en la prueba publicada, 4 de 4 consultas devolvieron el documento esperado en primera posición.
- Evaluación a mayor escala en TQuAD: sobre 892 consultas y 275 documentos, con límite de 512 tokens en Tesla T4, el modelo obtiene métricas de recuperación (ver sección de benchmarks).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es exclusivamente un modelo de embeddings.
- Capacidad multilingüe limitada al turco según la etiqueta de idioma declarada.

## Casos de uso

- Búsqueda semántica en atención al cliente: el modelo codifica consultas de usuarios (`task="query"`) y artículos de ayuda (`task="document"`) para recuperar la respuesta más relevante en turco; en la prueba publicada, consultas como "Kargom hâlâ gelmedi, nerede?" recuperan el documento de seguimiento de envíos con una similitud de 0,4417.
- Recuperación aumentada (RAG) sobre documentación turca: al ocupar solo 491,41 MiB de pesos, puede desplegarse junto a un LLM generador en el mismo servidor para construir el índice vectorial de una base documental en turco.
- Clasificación de textos por similitud: usando `task="classification"`, se comparan embeddings de documentos contra prototipos de clase para etiquetar tickets, correos o formularios en turco sin entrenar un clasificador supervisado.
- Agrupamiento (clustering) de documentos: con `task="clustering"`, los vectores de 2.048 dimensiones sirven para agrupar quejas, reseñas o noticias en turco por temática.
- Deduplicación de contenidos: comparar embeddings de documentos para detectar duplicados o versiones casi idénticas en un archivo documental turco.
- Búsqueda en catálogos o bases de conocimiento internas con restricciones de memoria: el tamaño reducido permite alojar el índice vectorial y el modelo en entornos con poca VRAM o incluso en CPU, a costa de una menor fidelidad de similitud frente a BF16.
- Similitud semántica entre pares de frases (`task="sts"`) para sistemas de detección de paráfrasis o moderación de contenido en turco.

## Benchmarks y rendimiento

La model card publica resultados de la tarea de recuperación TQuAD: 892 consultas sobre 275 documentos, medición en Tesla T4 con límite de 512 tokens. La tabla está ordenada por nDCG@10 (escala 0-100):

| Modelo | Peso (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 fuente | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 | 529,20 | 86,3459 | -0,1323 | 98,2063 | 82,5308 | 74,3274 |
| INT4-G128 | 623,67 | 86,2725 | -0,2057 | 97,9821 | 82,4947 | 74,3274 |
| INT4-G256 | 614,22 | 86,1217 | -0,3565 | 97,9821 | no disponible | no disponible |
| INT3-G64 (este modelo) | 491,41 | 85,8473 (BF16 − 0,6309) | -0,6309 | 97,6457 | no disponible | no disponible |

Notas de la model card: para INT3-G64, Recall@10 coincide con G128 (97,6457); el número de consultas con el documento relevante en primera posición es 648 en G64 frente a 647 en G128. El nDCG@10 de INT3-G64 queda 0,6309 puntos por debajo del BF16 fuente.

En la prueba cualitativa con cuatro consultas y cinco documentos, INT3-G64 acertó 4/4 en primera posición; la similitud coseno media de las consultas frente a BF16 fue 0,854774 (INT4-G64: 0,976686) y la de los documentos 0,873022 (INT4-G64: 0,979425). En INT2-G64 el acierto bajó a 2/4, con similitud media de consulta de 0,307231.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB de pesos en disco; en memoria, las capas lineales se descomprimen a punto flotante durante el cálculo, por lo que el consumo real será superior al tamaño del archivo (la model card no publica cifras de memoria pico).
- GPU recomendadas: no se especifican; la evaluación publicada se realizó en Tesla T4 con límite de 512 tokens.
- Cabe en GPU de consumo: sí, por tamaño del archivo (491,41 MiB) es apto para cualquier GPU con al menos ~1-2 GB de VRAM libre; no se publican pruebas en modelos concretos de consumo.
- Opciones de despliegue: el modelo requiere código personalizado (`transformers==4.57.1`, `accelerate`, `safetensors`, `huggingface_hub`) y un módulo propio `bilge_int3_g64` con la clase `TextEncoder`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que la medición de latencia y memoria pico quedó fuera del alcance del experimento.

## Comparativa con modelos similares

Comparación con las demás versiones cuantizadas del mismo modelo base, según los datos de la model card:

| Modelo | Peso (MiB) | nDCG@10 (TQuAD) | Similitud coseno media vs BF16 (consultas) | Licencia |
|---|---:|---:|---:|---|
| BF16 fuente | 2418,64 | 86,4782 | Referencia | bilge-community-1.0 |
| INT8 | 1211,39 | 86,3481 | 0,999782 | bilge-community-1.0 |
| INT4-G64 | 642,6 | no disponible (mismo 4/4 en prueba pequeña) | 0,976686 | bilge-community-1.0 |
| INT4-G128 | 623,67 | 86,2725 | no disponible | bilge-community-1.0 |
| INT3-G32 | 529,20 | 86,3459 | no disponible | bilge-community-1.0 |
| INT3-G64 (este modelo) | 491,41 | ~85,8473 | 0,854774 | bilge-community-1.0 |
| INT2-G64 | 340,26 | no disponible (2/4 en prueba pequeña) | 0,307231 | bilge-community-1.0 |

El compromiso es claro: INT3-G64 es la versión de 3 bits más pequeña de la familia, con una pérdida de 0,6309 puntos de nDCG@10 frente a BF16, mientras que INT3-G32 (529,20 MiB) solo pierde 0,1323 puntos. No se dispone de comparación con modelos de embeddings de otros autores (por ejemplo, modelos multilingües o en turco de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como "experimental" y con pocas descargas (36) y 0 likes; no hay evidencia de uso en producción.
- Pérdida de fidelidad frente a BF16: la similitud coseno media de consultas baja a 0,854774 (frente a 0,976686 en INT4-G64), lo que puede afectar al ordenamiento de candidatos muy próximos en archivos grandes.
- Evaluación limitada: la prueba de 4/4 se hizo con solo cuatro consultas y cinco documentos; la model card advierte explícitamente que ese resultado está restringido a ese pequeño conjunto de pruebas.
- Sesgos: no se publica información sobre sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no aplica directamente (es un modelo de embeddings, no generativo), pero los rankings erróneos de recuperación pueden propagar información irrelevante a sistemas RAG.
- Idioma: soporte declarado únicamente para turco; el rendimiento en castellano u otros idiomas no está evaluado ni garantizado.
- Licencia: bilge-community-1.0, con archivos LICENSE, NOTICE y TRADEMARK.md en el repositorio; las condiciones de uso comercial deben consultarse en esos documentos, no están resumidas en la información disponible.
- Dependencia de código personalizado: la carga requiere el módulo `bilge_int3_g64` incluido en el repositorio y una versión concreta de transformers (4.57.1), lo que limita la portabilidad a otros runtimes de inferencia.
- Límite de entrada por defecto de 384 tokens (configurable con `max_length`); los benchmarks se midieron con 512 tokens, por lo que entradas más largas no están validadas.
- No se publican mediciones de latencia ni de memoria pico, datos necesarios para dimensionar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G64
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base usada para la conversión: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación (archivo del repositorio): ./retrieval_results.json
- Licencia del modelo (archivo del repositorio): ./LICENSE
- Avisos legales (archivo del repositorio): ./NOTICE
- Condiciones de marca (archivo del repositorio): ./TRADEMARK.md
