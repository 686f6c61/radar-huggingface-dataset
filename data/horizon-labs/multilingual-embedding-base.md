# Horizon-Labs/multilingual-embedding-base

## Resumen

Horizon-Labs/multilingual-embedding-base es un modelo de embeddings de frases y pasajes multilingüe desarrollado por Horizon Labs. Se trata de un modelo destilado a partir de BAAI/bge-m3 (568M parámetros) sobre la arquitectura mmBERT-base de la Universidad Johns Hopkins, con 306,9 millones de parámetros totales. Genera vectores densos de 1024 dimensiones en el mismo espacio vectorial que bge-m3, lo que permite tanto su uso autónomo como la reutilización de índices ya construidos con el modelo profesor.

El modelo resuelve el problema del coste computacional en la fase de codificación de consultas dentro de pipelines de recuperación aumentada (RAG) y búsqueda semántica. Al ser aproximadamente la mitad de grande que bge-m3, permite codificar consultas en CPU o incluso en el navegador mediante transformers.js, manteniendo una calidad de recuperación cercana a la del profesor (nDCG@10 medio de 0,821 frente a 0,837 en el conjunto de evaluación del autor).

Es relevante ahora porque combina tres factores poco habituales: licencia Apache-2.0 sin restricciones comerciales, compatibilidad directa con índices bge-m3 existentes y artefactos ONNX cuantizados a int8 (642 MB) con una fidelidad de coseno superior a 0,99997 respecto al modelo fp32. Soporta alrededor de 90 idiomas, incluyendo español, catalán y euskera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base, base de jhu-clsp/mmBERT-base) |
| Parametros totales | 306.939.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (ONNX cuantizado, 642 MB); fp32 en safetensors |
| Idiomas soportados | ~90 idiomas, entre ellos en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, bg, sv, da, no, fi, hu, el, tr, ar, he, fa, ur, hi, bn, ta, te, mr, zh, ja, ko, vi, th, id, ms, sw, af, am, hy, az, eu, ka, kk, km |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye model_quantized.onnx int8) |
| Dimension de embedding | 1024 (vectores L2-normalizados) |
| Tipo de pipeline | sentence-similarity / feature-extraction |
| Tamano del repositorio | 3,1 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder basada en mmBERT-base, un modelo multilingüe desarrollado por el grupo JHU-CLSP. La innovación principal del entrenamiento es la destilación desde BAAI/bge-m3: el estudiante (308M) aprende a proyectar frases y pasajes en el mismo espacio vectorial denso de 1024 dimensiones que el profesor (568M), de modo que los vectores generados son intercambiables con los de bge-m3 en tareas de similitud por coseno.

Los datos de entrenamiento provienen de los corpus HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb. La model card menciona que los datos se deduplicaron contra los conjuntos de evaluación solo por coincidencia exacta, y que una auditoría posterior (noviembre de 2026) detectó únicamente 2 elementos de 3.301 (0,1%) con solapamiento por Jaccard ≥ 0,5, sin casos casi literales. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a modelos de embeddings). Los vectores se L2-normalizan y no requieren prefijos de consulta o pasaje, a diferencia de multilingual-e5.

## Capacidades

- Generación de embeddings de frases y pasajes de 1024 dimensiones para similitud semántica y recuperación de información.
- Búsqueda cross-lingual: empareja consultas en un idioma con pasajes en otro (el widget de la model card muestra consultas en inglés contra pasajes en francés y alemán).
- Compatibilidad con índices bge-m3 existentes: las consultas codificadas con este modelo pueden compararse contra pasajes previamente embebidos con BAAI/bge-m3.
- Recuperación densa para RAG, clustering, deduplicación y clasificación por similitud.
- Ejecución en navegador mediante transformers.js con cuantización q8.
- Inferencia en CPU gracias al modelo ONNX int8 de 642 MB.
- Soporte multilingüe en aproximadamente 90 idiomas, incluidos español, catalán (eu aparece en la lista de idiomas) y euskera (eu).
- No soporta tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica multilingüe en producción: indexar un corpus en varios idiomas y atender consultas en cualquiera de ellos con un único modelo de 308M, reduciendo coste de almacenamiento vectorial frente a bge-m3 (1024 dimensiones en ambos, pero menor coste de codificación).
- RAG con reutilización de infraestructura existente: si ya se dispone de un índice de pasajes construido con bge-m3, este modelo permite codificar solo las consultas en CPU o en el cliente, evitando reindexar el corpus completo.
- Búsqueda en el navegador: con transformers.js y el ONNX q8, se puede ejecutar la codificación de consultas del lado del cliente sin enviar texto a un servidor, útil en aplicaciones con requisitos de privacidad.
- Deduplicación y clustering de documentos multilingües: agrupar noticias, tickets o registros de soporte en 90 idiomas por similitud de coseno.
- Filtrado y reranking de candidatos: la model card reporta nDCG@10 de 0,934 en Wikipedia (16 idiomas) sobre listas de candidatos, adecuado para una segunda fase de ranking tras una recuperación léxica.
- Moderación y clasificación de contenido por similitud: comparar textos entrantes contra embeddings de referencia de políticas o ejemplos etiquetados.
- Sistemas de recomendación basados en contenido: embeber descripciones de productos o artículos y recuperar ítems similares por coseno.

## Benchmarks y rendimiento

Datos de la model card (nDCG@10 sobre listas de candidatos; MIRACL con 60 consultas por idioma y 100 candidatos; Wikipedia con 60 consultas y 9 candidatos por idioma):

| Modelo | Parametros | MIRACL (18 idiomas) | Wikipedia (16 idiomas) | Otros (6 conjuntos) | Media |
|---|---|---|---|---|---|
| Este modelo (propio) | 308M | 0,753 | 0,934 | 0,777 | 0,821 |
| Este modelo → indice bge-m3 | 308M | 0,742 | 0,934 | 0,774 | 0,817 |
| Horizon-Labs/multilingual-embedding-small | 141M | 0,750 | 0,935 | 0,768 | 0,818 |
| BAAI/bge-m3 (profesor) | 568M | 0,797 | 0,927 | 0,788 | 0,837 |
| intfloat/multilingual-e5-small | 118M | 0,721 | 0,915 | 0,776 | 0,804 |
| intfloat/multilingual-e5-base | 278M | 0,736 | 0,918 | 0,775 | 0,810 |
| paraphrase-multilingual-MiniLM-L12-v2 | 118M | 0,387 | 0,837 | 0,687 | 0,637 |
| all-MiniLM-L6-v2 (solo ingles) | 23M | 0,172 | 0,720 | 0,621 | 0,504 |

Nota del autor: la prueba es de tipo reranking sobre listas de candidatos dadas, no un benchmark de recuperación sobre corpus completo. Las medias sobre dos semillas de entrenamiento son: small propio 0,817 / contra índice bge-m3 0,818; base propio 0,822 / contra índice bge-m3 0,816.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,2 GB para los pesos (306,9M parámetros × 4 bytes), más activaciones según longitud de secuencia y tamaño de lote.
- VRAM estimada en int8: aproximadamente 642 MB para el modelo ONNX cuantizado.
- Cabe en cualquier GPU de consumo: RTX 3060 (12 GB), RTX 4060, RTX 4090, así como en CPU y en navegador.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; en consumer, RTX 4090 permite lotes amplios con baja latencia.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), ONNX Runtime, transformers.js en navegador y endpoints compatibles de Hugging Face.
- Latencia y throughput: no se publican cifras concretas en la información disponible; el autor destaca codificación "barata en CPU o en el navegador" gracias al modelo int8.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Idiomas | Licencia | Contexto | Calidad (media del autor) |
|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-embedding-base | 308M | 1024 | ~90 | Apache-2.0 | No disponible | 0,821 |
| BAAI/bge-m3 | 568M | 1024 | Multilingue | MIT | No disponible | 0,837 |
| intfloat/multilingual-e5-base | 278M | 768 | Multilingue | MIT | No disponible | 0,810 |
| Horizon-Labs/multilingual-embedding-small | 141M | No disponible | ~90 | Apache-2.0 | No disponible | 0,818 |

La ventaja diferencial frente a bge-m3 es el menor tamaño (308M frente a 568M) con una pérdida de calidad de 0,016 puntos en la media del autor, además de la compatibilidad directa con índices bge-m3. Frente a multilingual-e5-base, ofrece mayor dimensión de embedding y mejor media en la misma prueba.

## Limitaciones y advertencias

- La evaluación es de tipo reranking sobre listas de candidatos, no recuperación sobre corpus completo; los resultados pueden no trasladarse directamente a un sistema de búsqueda real.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse sobre fineweb y fineweb-2, puede heredar sesgos de esos corpus web.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir falsos positivos en recuperación.
- Longitud de contexto: no especificada en la información proporcionada; conviene verificar la configuración de truncamiento de mmBERT-base antes de embeber pasajes largos.
- La compatibilidad con índices bge-m3 requiere que los pasajes se hayan embebido con la salida densa normalizada de bge-m3, no con sus salidas dispersas o multi-vector.
- Auditoría de contaminación: aunque el solapamiento reportado es del 0,1%, la deduplicación original fue solo por coincidencia exacta, lo que deja margen a solapamientos parciales no detectados en otros conjuntos.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- El modelo tiene 104 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario todavía limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-embedding-base
- Modelo pequeño: https://huggingface.co/Horizon-Labs/multilingual-embedding-small
- Modelo profesor: https://huggingface.co/BAAI/bge-m3
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Leaderboard de recuperación multilingüe: https://huggingface.co/spaces/Horizon-Labs/multilingual-retrieval-leaderboard
- Código de auditoría de contaminación: https://github.com/horizon-ai-labs/agent-io-guards
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Alternativa e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- Alternativa e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Alternativa paraphrase-multilingual-MiniLM-L12-v2: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Alternativa all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
