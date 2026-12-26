# Aliados/gte-multilingual-reranker-base

## Resumen
El modelo gte-multilingual-reranker-base es un cross-encoder de reordenación (reranker) para recuperación de información multilingüe, publicado en el Hub bajo la cuenta Aliados. Los pesos y el tokenizador son los originales de la familia GTE de Alibaba-NLP, con el ID canónico Alibaba-NLP/gte-multilingual-reranker-base tal como se documenta en su model card. Es el primer reranker de la familia GTE y está entrenado con una arquitectura transformer encoder-only de 306 M de parámetros, lo que supone unos requisitos de hardware sensiblemente menores y aproximadamente 10 veces más velocidad de inferencia que los rerankers basados en LLM decoder-only como gte-qwen2-1.5b-instruct.

El modelo puntúa pares consulta-documento y devuelve un logit de relevancia por par, de modo que se emplea como segunda etapa en pipelines RAG o de búsqueda para reordenar los candidatos recuperados por un embedding model. Soporta hasta 8192 tokens de entrada y más de 70 idiomas, con licencia Apache 2.0, y desde transformers 5.18.0 funciona de forma nativa sin trust_remote_code.

Su relevancia práctica reside en la combinación de ventana larga, cobertura idiomática amplia y coste de inferencia bajo: cabe en GPU de consumo y en CPU con TEI, y se integra con sentence-transformers, Infinity y Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only para clasificación de pares (cross-encoder) |
| Parametros totales | 305.959.681 (≈306 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible como cartelera oficial; soporta dtype fp32, fp16 y bfloat16 en transformers, Infinity y TEI |
| Idiomas soportados | Más de 70 (af, ar, az, be, bg, bn, ca, ceb, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, no, pa, pl, pt, qu, ro, ru, si, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tamaño del repositorio 0,6 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer encoder-only que recibe conjuntamente la consulta y el pasaje y produce un logit escalar de relevancia. Al no emplear un LLM decoder-only, el coste por par candidato es mucho menor que en rerankers tipo gte-qwen2-1.5b-instruct: la model card cifra en torno a 10 veces la mejora de velocidad de inferencia y reduce los requisitos de GPU.

El entrenamiento forma parte del trabajo mGTE (arXiv:2407.19669), titulado "mGTE: Generalized Long-Context Text Representation and Reranking Models for Multilingual Text Retrieval", que cubre modelos de representación y de reranking de contexto largo para recuperación multilingüe. La model card no detalla el número de tokens vistos, la composición del dataset ni si se aplicaron etapas de refinamiento tipo RLHF o DPO; esos datos deben consultarse en el paper. Como innovaciones destacadas, el modelo soporta ventanas de hasta 8192 tokens (frente a los 512 habituales en rerankers comparables de tamaño similar) y dispone de soporte nativo en transformers desde la versión 5.18.0, con PyTorch SDPA y Flash Attention 2 operativos sin código custom; para versiones anteriores es necesario fijar revision="8215cf0" y usar trust_remote_code=True.

## Capacidades
- Reordenación de pasajes (text-ranking): devuelve un score de relevancia por par consulta-documento, apto para pipelines de recuperación en dos etapas.
- Recuperación multilingüe: más de 70 idiomas en un único checkpoint, incluidas lenguas de bajos recursos como ceb, qu, yo, lo, ky o ht.
- Contexto largo: pares de hasta 8192 tokens, útil para fragmentos extensos o pasajes con varias secciones.
- Clasificación por pares: el formato de entrada es una lista de pares [query, passage], procesable en lote con padding y truncation.
- Integración en ecosistema: compatible con sentence-transformers, transformers, Infinity y Text Embeddings Inference (TEI) vía ruta /rerank.
- Aceleración: SDPA y Flash Attention 2 sin código personalizado en transformers >=5.18.0.
- No incluye generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo de ranking, no un chat model.

## Casos de uso
- Reordenación en pipelines RAG: tras recuperar, por ejemplo, top-100 fragmentos con un embedding model multilingüe, el cross-encoder puntúa cada par consulta-fragmento y reduce a top-5; la ventana de 8192 tokens permite pasar fragmentos largos sin trocear en exceso.
- Búsqueda empresarial multilingüe: para un índice con documentos en castellano, inglés, alemán y chino, un único modelo reordena resultados sin necesidad de modelos por idioma, reduciendo el mantenimiento del stack.
- Atención al cliente sobre bases de conocimiento: búsqueda de respuestas en documentación con consultas coloquiales; el cross-encoder corrige los falsos positivos típicos de la recuperación por similitud vectorial.
- Búsqueda legal o normativa: pasajes largos de hasta 8192 tokens permiten puntuar artículos o cláusulas completas en lugar de fragmentos cortos, lo que mejora la precisión en consultas con dependencia contextual.
- Evaluación de calidad de datasets: puntuar pares pregunta-respuesta para filtrar datos de entrenamiento o validar conjuntos de evaluación; el logit por par sirve como métrica continua de relevancia.
- Despliegue en entornos con recursos limitados: al ser encoder-only de 306 M, puede servirse en CPU con TEI o en una única GPU de consumo, lo que lo hace apto para instalaciones on-premise sin clústeres.
- Reordenación en comercio electrónico: puntuar títulos y descripciones de producto frente a consultas en varios idiomas, con latencias bajas al procesar en lote.

## Benchmarks y rendimiento
La model card indica resultados SOTA en tareas de recuperación multilingüe y evaluaciones multitarea de representación frente a rerankers de tamaño similar, presentados en una figura (mgte-reranker.png) y detallados en el paper arXiv:2407.19669. No se han publicado en la información disponible cifras numéricas concretas de benchmarks (MMLU, HumanEval, GSM8K, nDCG@10, MRR, etc.) en forma de tabla.

## Requisitos de hardware
- VRAM estimada: en fp16/bfloat16, aproximadamente 0,6-0,7 GB para pesos; el consumo real lo determina el tamaño de lote y la longitud de las secuencias (los pares de hasta 8192 tokens incrementan el uso de activaciones).
- GPU recomendadas: una NVIDIA RTX 4090, A10G, L4, A100 o H100 son sobredimensionadas para el modelo; basta una GPU de gama media (por ejemplo, RTX 3090 o superior) o incluso una GPU integrada para lotes pequeños.
- GPU de consumo: sí cabe en cualquier GPU con 2 GB o más de VRAM en fp16, y con holgura en tarjetas de 8-16 GB.
- CPU: soportado mediante la imagen CPU de Text Embeddings Inference (ghcr.io/huggingface/text-embeddings-inference:cpu-1.7).
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), sentence-transformers, Infinity (servidor REST MIT), Text Embeddings Inference con ruta /rerank, y despliegue por Docker.
- Latencia y throughput: no se publican cifras específicas; la model card afirma una mejora de aproximadamente 10 veces en velocidad de inferencia frente a rerankers basados en LLM decoder-only de la familia GTE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| gte-multilingual-reranker-base | ≈306 M | 8192 | Encoder-only cross-encoder | Apache 2.0 | Más de 70 idiomas; reranker de la familia GTE |
| gte-qwen2-1.5b-instruct (como reranker) | ≈1,5 B | No disponible en la información | Decoder-only LLM | Apache 2.0 | Requiere más hardware; la model card cita ~10 veces más lento |
| Alternativas de reranking multilingüe de tamaño similar | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la información proporcionada |

No se dispone de resultados numéricos de benchmarks en la información suministrada para establecer comparaciones cuantitativas con modelos como bge-reranker-v2-m3 u otros cross-encoders multilingües.

## Limitaciones y advertencias
- Es un modelo de ranking, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse con datos multilingües heterogéneos puede reproducir sesgos culturales y de género presentes en las fuentes.
- Cobertura idiomática desigual: aunque declara más de 70 idiomas, el rendimiento en lenguas de bajos recursos (ceb, qu, yo, lo, ky, ht) probablemente sea inferior al de idiomas con más datos; no hay cifras desglosadas en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución y aviso de cambios; no supone restricción de uso comercial, a diferencia del uso de los modelos tras la API comercial de Alibaba Cloud, cuyos modelos no son idénticos a los open source.
- Compatibilidad de versiones: con transformers <5.18.0 hay que fijar revision="8215cf0" y trust_remote_code=True; sin ello la carga falla.
- Repositorio espejo: el ID Aliados/gte-multilingual-reranker-base tiene 0 descargas y 0 likes y duplica una versión de terceros; en producción conviene apuntar al ID original Alibaba-NLP/gte-multilingual-reranker-base para garantizar procedencia y actualizaciones.
- Truncación a considerar: aunque el contexto máximo es 8192 tokens, los ejemplos de la model card usan max_length=512 y truncation=True; revisar la longitud efectiva de los pares para no perder señal en pasajes largos.

## Enlaces
- Hugging Face (ID de esta ficha): https://huggingface.co/Aliados/gte-multilingual-reranker-base
- Modelo original: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Colección GTE de Alibaba-NLP: https://huggingface.co/collections/Alibaba-NLP/gte-models-6680f0b13f885cb431e6d469
- Paper mGTE (arXiv): https://arxiv.org/pdf/2407.19669
- Pull request de soporte nativo en transformers: https://github.com/huggingface/transformers/pull/48416
- Infinity (servidor de inferencia REST): https://github.com/michaelfeil/infinity
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Especificación OpenAPI de TEI: https://huggingface.github.io/text-embeddings-inference/
- Documentación de modelos de embedding en Alibaba Cloud: https://help.aliyun.com/zh/model-studio/developer-reference/general-text-embedding/
- Documentación del servicio gte-rerank en Alibaba Cloud: https://help.aliyun.com/zh/model-studio/developer-reference/general-text-sorting-model/
