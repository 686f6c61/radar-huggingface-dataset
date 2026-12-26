# ibrahima2222/mmbert-reranker-base

## Resumen

mmbert-reranker-base es un modelo de reranking multilingüe con arquitectura cross-encoder, desarrollado por el usuario de Hugging Face ibrahima2222 sobre la base de `jhu-clsp/mmBERT-base`. Con 307,5 millones de parámetros, está diseñado para reordenar documentos candidatos recuperados por un sistema de búsqueda (por ejemplo, BM25) en pipelines de recuperación aumentada por generación (RAG). Clasifica pares consulta-pasaje mediante `text-classification`, devolviendo una puntuación de relevancia por pasaje.

Su relevancia radica en combinar tres características poco comunes en un modelo de su tamaño: soporte multilingüe de más de 40 idiomas (con 20 idiomas listados explícitamente), contexto largo (entrenado a 1.024 tokens con RoPE nativo de 8.192) y licencia Apache-2.0 permisiva. Además, viene destilado a partir de las probabilidades blandas de Qwen3-Reranker-4B y se publica con exportaciones ONNX verificadas (FP32 y QUInt8), lo que facilita su despliegue en entornos de producción y en el navegador mediante transformers.js.

El modelo se entrenó conjuntamente con documentos largos de recuperación en 13 idiomas (`MLDR`) y tripletas con negativos duros de `MS-MARCO`, lo que lo hace especialmente adecuado para tareas de recuperación multilingüe donde los pasajes superan la longitud típica de un cross-encoder estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (mmBERT-base) |
| Parametros totales | 307.531.009 (307,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado a 1.024 tokens; RoPE nativo de 8.192 |
| Tipos de cuantizacion | FP32, ONNX FP32, ONNX QUInt8 |
| Idiomas soportados | Multilingüe (40+ idiomas); listados: en, ar, de, es, fr, hi, it, ja, ko, pt, ru, th, zh, nl, pl, tr, vi, id, uk, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y QUInt8) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura ModernBERT (familia mmBERT) como base, con 307,5M de parámetros y cabeza de clasificación para `text-classification`. Es un cross-encoder que procesa pares (consulta, pasaje) de forma conjunta, a diferencia de los bi-encoders que codifican por separado, lo que permite capturar interacciones token a token entre consulta y documento. El contexto de entrenamiento es de 1.024 tokens, aunque el uso de RoPE nativo permite extender hasta 8.192 tokens.

El entrenamiento se realizó en dos fases complementarias: destilación de las probabilidades blandas de Qwen3-Reranker-4B sobre 40+ idiomas, y entrenamiento conjunto sobre 1.573.264 pares consulta-pasaje que combinan datos de `Horizon-Labs/multilingual-rerank-distill`, documentos largos multilingües de `MLDR` (13 idiomas) y negativos duros de `msmarco-bm25`. Los benchmarks BEIR utilizados para evaluación quedaron 100 % fuera del conjunto de entrenamiento. El código de reproducción está publicado en el repositorio `github.com/ibusnowden/cookbook`. No requiere `trust_remote_code` y es compatible de forma nativa con `sentence-transformers` `CrossEncoder` y `transformers`.

## Capacidades

- Reranking de pasajes en pipelines de recuperación (puntuación de relevancia consulta-pasaje).
- Soporte multilingüe real en 40+ idiomas, con evaluación en 13 idiomas de documentos largos (MLDR).
- Contexto largo (entrenado a 1.024 tokens, extensible hasta 8.192 con RoPE nativo).
- Compatibilidad nativa con `sentence-transformers` `CrossEncoder` y `transformers`.
- Exportaciones ONNX (FP32 y QUInt8) con acuerdo del 100 % frente a PyTorch.
- Compatibilidad con transformers.js para inferencia en navegador.
- Compatible con Text Embeddings Inference (TEI) y endpoints compatibles.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.

## Casos de uso

- Reranking en RAG multilingüe: reordenar los top-50 candidatos recuperados por BM25 o un retriever bi-encoder antes de pasarlos a un LLM generador, mejorando la precisión de la respuesta final en consultas en español, francés, alemán, árabe, japonés y otros idiomas.
- Búsqueda empresarial multilingüe: ordenar resultados de búsqueda en bases de conocimiento internas donde los documentos pueden estar en varios idiomas y tener longitud considerable (hasta 1.024 tokens).
- Recuperación de documentos largos: gracias a su entrenamiento específico en MLDR, es adecuado para reordenar fragmentos de documentos extensos donde la información relevante está dispersa.
- Atención al cliente con base de conocimiento: reordenar artículos de ayuda para emparejar la consulta del usuario con el artículo más relevante antes de la generación de respuesta.
- Pipelines de búsqueda legal o financiera: ranking con datos BEIR como FiQA, donde se requiere priorizar pasajes financieros relevantes para una consulta.
- Despliegue en navegador o edge con ONNX/transformers.js: integración en aplicaciones web del lado del cliente para búsqueda semántica sin backend dedicado, gracias a las exportaciones ONNX de 641 MB (QUInt8) y 1.230 MB (FP32).
- Filtrado y deduplicación de candidatos: usar las puntuaciones de relevancia para descartar pasajes irrelevantes antes de un paso de generación costoso.

## Benchmarks y rendimiento

Resultados zero-shot en BEIR (reranking sobre top-50 de BM25) y precisión pairwise en MLDR de 13 idiomas:

| Benchmark | Base (307M) | Small (141M) | BGE-v2-m3 (568M) | GTE-ModernBERT (149M, EN) | Horizon small (141M, 384-tok) |
|---|---:|---:|---:|---:|---:|
| Parámetros | 307,5M | 140,6M | 567,8M | 149,6M | 140,6M |
| BEIR SciFact NDCG@10 | 0.8056 | 0.8081 | 0.8269 | **0.8489** | 0.8348 |
| BEIR NFCorpus NDCG@10 | 0.4400 | 0.4484 | 0.4425 | 0.4420 | **0.4579** |
| BEIR FiQA NDCG@10 | 0.5619 | 0.5645 | 0.6140 | **0.6366** | 0.5689 |
| BEIR 3-Set Macro NDCG@10 | 0.6025 | 0.6070 | 0.6278 | **0.6425** | 0.6206 |
| MLDR 13-Lang Long-Doc Pairwise Acc | 0.9110 | 0.9132 | **0.9514** | 0.8781 | 0.8816 |

Rendimiento por idioma en MLDR (test held-out):

| Idioma | Este modelo (base) | Horizon small (384-tok) | BGE-v2-m3 (568M) |
|---|---:|---:|---:|
| ar | 0.9375 | 0.8934 | **0.9743** |
| de | 0.9386 | 0.8773 | **0.9675** |
| en | 0.9133 | 0.8853 | **0.9507** |
| es | 0.9438 | 0.9201 | **0.9615** |
| fr | 0.9710 | 0.9419 | 0.9710 |
| hi | 0.8760 | 0.8554 | **0.9421** |
| it | 0.9161 | 0.8913 | **0.9720** |
| ja | 0.9263 | 0.9086 | **0.9528** |
| ko | 0.9119 | 0.8845 | **0.9483** |
| pt | 0.9348 | 0.9457 | **0.9710** |
| ru | 0.9176 | 0.8889 | **0.9821** |
| th | 0.9288 | 0.8644 | **0.9695** |
| zh | 0.8733 | 0.8440 | **0.9240** |

Exportaciones ONNX y latencia (CPU, 128 tokens, 4 hilos):

| Artefacto | Tamaño | Acuerdo vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| onnx/model.onnx (FP32) | 1230,7 MB | 100,00 % | 122,84 ms |
| onnx/model_quantized.onnx (QUInt8) | 641,1 MB | 100,00 % | 129,04 ms |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB de parámetros más activaciones; el modelo es pequeño y cabe en cualquier GPU consumer.
- VRAM en FP16/BF16: alrededor de 0,6 GB de pesos.
- ONNX FP32: 1.230,7 MB; ONNX QUInt8: 641,1 MB (apto para CPU y edge).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A10, L4, A100, H100 funcionan sobradamente). El modelo no requiere GPU de gama alta.
- Cabe en GPU consumer sin problema; también en CPU (latencia de 122-129 ms por par de 128 tokens con 4 hilos).
- Opciones de despliegue: `sentence-transformers` `CrossEncoder`, `transformers`, ONNX Runtime, transformers.js, Text Embeddings Inference (TEI), endpoints compatibles.
- Latencia y throughput: 122,84 ms (FP32) y 129,04 ms (QUInt8) en CPU con 128 tokens y 4 hilos; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MLDR 13-Lang Acc | BEIR Macro NDCG@10 | Licencia |
|---|---:|---|---:|---:|---|
| mmbert-reranker-base | 307,5M | 1.024 (RoPE 8.192) | 0.9110 | 0.6025 | Apache-2.0 |
| mmbert-reranker-small | 140,6M | 1.024 (RoPE 8.192) | 0.9132 | 0.6070 | Apache-2.0 |
| BGE-reranker-v2-m3 | 567,8M | no disponible en la información | 0.9514 | 0.6278 | no disponible en la información |
| GTE-ModernBERT | 149,6M | no disponible en la información | 0.8781 | 0.6425 | no disponible en la información |
| Horizon small (384-tok) | 140,6M | 384 tokens | 0.8816 | 0.6206 | no disponible en la información |

BGE-v2-m3 rinde mejor en MLDR multilingüe (0.9514) y en BEIR (0.6278), pero tiene 568M de parámetros (1,85× más que este modelo). GTE-ModernBERT rinde mejor en BEIR en inglés pero es monolingüe y peor en MLDR. Este modelo se posiciona como una opción equilibrada entre tamaño, licencia permisiva y rendimiento multilingüe de contexto largo.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de relevancia; no genera respuestas.
- El rendimiento en BEIR zero-shot es inferior al de modelos más grandes como BGE-v2-m3 y al de GTE-ModernBERT en inglés.
- En MLDR multilingüe, BGE-v2-m3 supera a este modelo en todos los idiomas evaluados, por lo que en entornos con presupuesto de cómputo amplio podría ser preferible.
- El contexto de entrenamiento es de 1.024 tokens; aunque RoPE nativo llega a 8.192, no se han publicado resultados de rendimiento más allá de 1.024 tokens.
- Riesgo de sesgo y alucinación no documentado en la información disponible; como clasificador, no alucina texto pero puede asignar puntuaciones sesgadas según los datos de entrenamiento.
- Licencia Apache-2.0: uso comercial permitido, sin restricciones conocidas.
- Datos de evaluación en BEIR y MLDR proceden del autor del modelo; conviene validar en el dominio de aplicación antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente y no cuenta con validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahima2222/mmbert-reranker-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano: https://huggingface.co/ibrahima2222/mmbert-reranker-small
- Repositorio de código: https://github.com/ibusnowden/cookbook
- Dataset de destilación: https://huggingface.co/datasets/Horizon-Labs/multilingual-rerank-distill
- Dataset MLDR: https://huggingface.co/datasets/sentence-transformers/mldr
- Dataset MS-MARCO BM25: https://huggingface.co/datasets/sentence-transformers/msmarco-bm25
