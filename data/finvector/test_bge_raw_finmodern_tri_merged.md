# finvector/Test_bge_raw_finmodern_tri_merged

## Resumen

Test_bge_raw_finmodern_tri_merged es un modelo de embeddings de frases (sentence-transformers) desarrollado por finvector, obtenido mediante fine-tuning del modelo BAAI/bge-m3. Su propósito es generar representaciones vectoriales densas para tareas de similitud semántica, búsqueda y recuperación de información, con especial énfasis en texto financiero y documentación corporativa (informes 10-K, notas contables, memorias anuales).

El modelo parte de la arquitectura XLM-RoBERTa de BGE-M3, con 567.754.752 parámetros totales, y se ha ajustado con la pérdida CachedMultipleNegativesRankingLoss sobre un conjunto de datos de tan solo 70 ejemplos, lo que sugiere un ajuste fino ligero orientado a un dominio concreto más que un reentrenamiento profundo. La licencia Apache 2.0 y el formato safetensors facilitan su integración en pipelines de producción.

Es relevante ahora por dos motivos: la demanda creciente de embeddings especializados en dominios financieros, donde los modelos generalistas rinden peor por la densidad terminológica, y su compatibilidad con text-embeddings-inference y endpoints, lo que simplifica el despliegue como servicio. No obstante, su naturaleza experimental (nombre con prefijo "Test", 50 descargas, cero likes) aconseja tratarlo con cautela en entornos críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder), base BAAI/bge-m3 |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BGE-M3 soporta hasta 8192 tokens, dato no confirmado para este modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de BAAI/bge-m3, basada en un encoder transformer XLM-RoBERTa, diseñado para producir embeddings de frases y pasajes. BGE-M3, del que parte, es conocido por su capacidad multi-funcional (dense, sparse y multi-vector) y por soportar contextos largos, aunque esta ficha no confirma que el fine-tuning preserve todas esas capacidades; el pipeline declarado es sentence-similarity y la tarea feature-extraction.

El ajuste fino se realizó con la función de pérdida CachedMultipleNegativesRankingLoss, típica en entrenamiento de embeddings con pares positivos y negativos en memoria, sobre un dataset de 70 ejemplos (dataset_size:70). Este volumen tan reducido indica un entrenamiento de especialización de dominio, probablemente sobre texto financiero, y no un reentrenamiento a gran escala. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO; en modelos de embeddings estos procedimientos no suelen aplicarse.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica.
- Recuperación de información (retrieval) y búsqueda semántica sobre documentos.
- Clasificación y agrupamiento (clustering) de textos mediante vectores densos.
- Extracción de características (feature-extraction) para pipelines downstream.
- Especialización aparente en dominio financiero y documentación corporativa.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Soporte declarado únicamente de inglés; no se confirman capacidades multilingües pese a la base XLM-RoBERTa.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento (no aplica a un modelo de embeddings).

## Casos de uso

- Búsqueda semántica en informes financieros: indexar memorias anuales y formularios 10-K y recuperar pasajes relevantes por similitud, aprovechando el ajuste sobre texto contable.
- Deduplicación de documentos corporativos: generar embeddings de cláusulas o secciones y detectar duplicados o versiones casi idénticas mediante umbrales de similitud coseno.
- Clasificación de disclosures regulatorios: usar los vectores como entrada a un clasificador ligero para etiquetar notas al pie, riesgos o políticas contables.
- Motor de recomendación de contenido financiero: emparejar consultas de usuarios con artículos o informes afines en un sistema de recomendación basado en embeddings.
- Enriquecimiento de pipelines RAG: servir como retriever en arquitecturas de generación aumentada por recuperación sobre corpus financieros, con despliegue vía text-embeddings-inference.
- Análisis de similitud entre ejercicios fiscales: comparar secciones de informes de distintos años para detectar cambios materiales en el lenguaje contable.
- Filtrado de candidatos en revisión documental: priorizar pasajes relevantes antes de una revisión humana en procesos de auditoría o compliance.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Triplet | triplet eval | Cosine Accuracy | 0.8667 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible; además, estos benchmarks no son aplicables a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos (567 M parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- En fp16/bf16: alrededor de 1,2 GB de pesos, apto para GPUs de consumo.
- Cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, así como en T4 y A10G para despliegue en cloud.
- Para lotes grandes o contextos largos se recomiendan A100 o H100, aunque el tamaño del modelo no lo exige.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference, Hugging Face Inference Endpoints, y potencialmente ONNX si se exporta.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| finvector/Test_bge_raw_finmodern_tri_merged | 567,8 M | no disponible | Apache 2.0 | Fine-tuning ligero (70 ejemplos) sobre BGE-M3 |
| BAAI/bge-m3 | ~568 M | 8192 tokens | MIT | Modelo base, multilingüe, dense+sparse+multi-vector |
| BAAI/bge-large-en-v1.5 | ~335 M | 512 tokens | MIT | Embeddings en inglés, muy usado en retrieval |
| intfloat/e5-large-v2 | ~335 M | 512 tokens | MIT | Embeddings en inglés, buen rendimiento general |

La comparativa se basa en características públicas de los modelos citados; no se dispone de resultados de benchmarks comparativos directos para este fine-tuning.

## Limitaciones y advertencias

- Entrenado con solo 70 ejemplos: riesgo alto de sobreajuste y de generalización limitada fuera del dominio financiero.
- El nombre incluye "Test", lo que sugiere un modelo experimental no validado para producción.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado pese a la base multilingüe.
- No se documenta la longitud máxima de contexto efectiva tras el fine-tuning; podría diferir de los 8192 tokens de BGE-M3.
- No hay información sobre sesgos, evaluación de robustez ni pruebas de alucinación (no aplica generación, pero sí recuperación errónea).
- Licencia Apache 2.0 permite uso comercial, pero al derivar de BGE-M3 conviene revisar las condiciones del modelo base.
- Ausencia de benchmarks independientes y de validación externa; el único dato (0,8667 de cosine accuracy) procede del propio autor y no está verificado.
- Recomendable evaluar en el corpus objetivo antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/Test_bge_raw_finmodern_tri_merged
- Modelo base BGE-M3: https://huggingface.co/BAAI/bge-m3
- Paper BGE-M3 (arXiv:2402.03216): https://arxiv.org/abs/2402.03216
- Paper Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper CachedMultipleNegativesRankingLoss / Multiple Negatives Ranking (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
