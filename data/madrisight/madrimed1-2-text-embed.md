# madrisight/madrimed1.2-text-embed

## Resumen

MadriMed-Text-Embed es un modelo de embeddings de texto clínico derivado del backbone decoder `madrimed1.2`, desarrollado por madrisight. Su función principal es convertir texto biomédico en representaciones vectoriales densas de 2048 dimensiones para tareas de recuperación de información (retrieval) en el ámbito sanitario. Está diseñado como contraparte textual nativa del modelo `madrimed1.2-vision-embed`, lo que permite construir sistemas de GraphRAG médico multimodal que enlazan notas clínicas, informes de patología y consultas con imágenes médicas (TC, RM, rayos X).

El modelo opera también de forma independiente como embedder de texto biomédico de largo contexto, con una ventana de 8192 tokens, orientado a búsqueda en historiales clínicos electrónicos (EHR), question answering clínico y recuperación de literatura científica. Su arquitectura se etiqueta como `qwen3_vl_text` en los metadatos de Hugging Face, lo que sugiere un componente textual derivado de un modelo de visión-lenguaje, con 1.267.550.976 parámetros totales según los pesos en safetensors.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y se distribuye en formato safetensors con un repositorio de 12 GB. Es relevante por su enfoque híbrido (dense + BM25) y por su integración con una librería propia (`metalliger`) que expone una configuración detallada de pooling, normalización y fusión léxica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (etiqueta `qwen3_vl_text`), adaptado a feature-extraction con pooling multicapa |
| Parámetros totales | 1.267.550.976 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se describe como un encoder de texto clínico extraído y condicionado a partir del backbone decoder `madrimed1.2`. La arquitectura subyacente se etiqueta como `qwen3_vl_text`, lo que indica que el componente textual proviene de un modelo de visión-lenguaje de la familia Qwen3-VL, reutilizado aquí como extractor de características. La generación de embeddings no se realiza sobre la última capa únicamente, sino mediante pooling ponderado de estados ocultos de varias capas (por defecto las capas 8, 18 y 8, con doble peso en la capa 8).

El pipeline de embedding combina pooling de media y de máximo (con pesos configurables), estandarización z-score por dimensión, normalización L2 por token y fusión híbrida con BM25 (peso por defecto del 10 %). La configuración expone también opciones de eliminación de componentes principales ("all-but-the-top"), soft-whitening ZCA, pseudo-relevance feedback de Rocchio, penalización de hubness (CSLS) y temperatura Sinkhorn, todas desactivadas por defecto. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de embeddings de texto biomédico y clínico de 2048 dimensiones para recuperación densa.
- Recuperación híbrida dense + léxica (BM25 con soporte de bigramas léxicos).
- Procesamiento de contexto largo de hasta 8192 tokens por documento.
- Búsqueda cross-modal como contraparte textual del modelo `madrimed1.2-vision-embed` para GraphRAG médico.
- Recuperación de literatura científica, informes de patología y notas clínicas.
- Question answering clínico basado en recuperación (retrieval-augmented).
- Estandarización separada de queries y documentos para compensar diferencias de longitud.
- Soporte de `endpoints_compatible` según los tags del repositorio.
- Capacidad multilingüe: no disponible (solo se declara inglés).

## Casos de uso

- Búsqueda en historiales clínicos electrónicos: indexar notas clínicas de hasta 8192 tokens y recuperar los pasajes más relevantes ante consultas médicas, aprovechando la fusión híbrida dense + BM25 para términos clínicos exactos.
- GraphRAG médico multimodal: enlazar informes de patología y notas clínicas con imágenes médicas (TC, RM, rayos X) usando conjuntamente este embedder de texto y el modelo `madrimed1.2-vision-embed` como par nativo.
- Question answering clínico: construir un pipeline RAG que recupere pasajes de guías clínicas o literatura antes de la generación de respuestas, con métricas publicadas en MedicalQARetrieval (nDCG@10 de 49,66 %).
- Recuperación de literatura científica: indexar corpus biomédicos como TREC-COVID y recuperar artículos relevantes ante consultas de investigación, con nDCG@10 de 52,28 % en dicho benchmark.
- Sistemas de soporte a la decisión clínica: recuperar protocolos y contraindicaciones farmacológicas (por ejemplo, metformina en insuficiencia renal) a partir de consultas en lenguaje natural.
- Búsqueda de salud pública: responder consultas sobre salud pública y epidemiología apoyándose en el rendimiento reportado en PublicHealthQA (nDCG@10 de 77,51 %).
- Deduplicación y clustering de documentos clínicos: usar los embeddings estandarizados y normalizados para agrupar informes similares en repositorios hospitalarios.

## Benchmarks y rendimiento

Resultados publicados en la model card como embedder independiente:

| Benchmark | Dominio | nDCG@10 (%) | MRR@5 (%) |
|---|---|---|---|
| PublicHealthQA | Salud pública y QA clínico | 77,51 | 71,04 |
| TREC-COVID | Literatura biomédica / COVID-19 | 52,28 | 79,90 |
| MedicalQARetrieval | QA clínico paciente-médico | 49,66 | 40,75 |
| ArguAna | Recuperación de contraargumentos biomédicos | 44,42 | 33,57 |
| NFCorpus | Nutrición | no disponible (truncado en la información) |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 5 GB solo para pesos (1.267 millones de parámetros × 4 bytes), más overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 2,5 GB para pesos, más activaciones; viable en GPUs consumer con 8 GB o más.
- GPU recomendadas: RTX 4090, A100, H100 para cargas de indexación a gran escala; RTX 3060/4060 Ti (8-16 GB) suficientes para inferencia en bf16.
- Cabe en GPU consumer: sí, en modelos con al menos 8 GB de VRAM en bf16.
- Opciones de despliegue: la model card indica instalación vía `pip install git+https://github.com/krrish-v/metalliger.git` y uso con `TextEmbedder`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| MadriMed-Text-Embed | 1.267 M | 8192 | Apache 2.0 | Embedding clínico híbrido dense + BM25, par multimodal |
| Modelos de embedding biomédico tipo BioBERT/SapBERT | ~110-340 M | 512 | variable | Embedding biomédico denso, sin fusión léxica |
| Embedders generalistas de largo contexto (familia Qwen3-Embedding) | variable | 8192+ | variable | Embedding general, no especializado en dominio médico |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada; los resultados de la tabla de benchmarks son solo del propio modelo.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Es un modelo de embeddings, no un generador: no produce texto ni respuestas, solo representaciones vectoriales.
- El uso requiere la librería propietaria `metalliger` instalada desde GitHub, lo que añade una dependencia externa no versionada en PyPI.
- La configuración por defecto incluye parámetros avanzados desactivados (PRF, CSLS, Sinkhorn); su activación sin ajuste puede degradar el rendimiento.
- Riesgo de alucinación no aplica directamente al ser un embedder, pero los pipelines RAG que lo usen pueden propagar errores de recuperación.
- Sesgos clínicos: al entrenarse presumiblemente con literatura y datos clínicos, puede reflejar sesgos de representación poblacional en los corpus biomédicos; no se documenta análisis de sesgo.
- El repositorio tiene muy pocas descargas (31) y likes (1), por lo que la validación comunitaria es escasa.
- La model card está parcialmente truncada (NFCorpus sin datos completos) y no detalla el proceso de entrenamiento ni la composición del dataset.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos clínicos subyacentes si se redistribuyen embeddings derivados.

## Enlaces

- Hugging Face: https://huggingface.co/madrisight/madrimed1.2-text-embed
- Modelo de visión emparejado: https://huggingface.co/madrisight/madrimed1.2-vision-embed
- Repositorio de la librería: https://github.com/krrish-v/metalliger
- Imagen de arquitectura: https://raw.githubusercontent.com/krrish-v/metalliger/main/readme_img/text_achitec_diag.png
- Logo: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/icon/madrisight_logo.png
