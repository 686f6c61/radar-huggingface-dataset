# flintglass/PrismRerank-Large

## Resumen

PrismRerank-Large es un reranker de tipo cross-encoder desarrollado por flintglass, construido sobre el backbone `answerdotai/ModernBERT-large` (395 millones de parámetros). Su función es reordenar documentos recuperados en pipelines RAG (retrieval-augmented generation), asignando una puntuación de relevancia conjunta a cada par consulta-documento. Frente a los rerankers convencionales, su propuesta diferencial es una licencia Apache-2.0 limpia y un entrenamiento sin MS MARCO, lo que lo hace utilizable en entornos comerciales sin las restricciones de licencia que arrastran muchos modelos de reranking populares.

El modelo maneja una ventana de contexto nativa de 8.192 tokens gracias al uso de RoPE en ModernBERT, lo que permite reordenar pasajes largos o documentos completos sin truncado agresivo. Está orientado principalmente al inglés, aunque su entrenamiento incorpora datos multilingües (MIRACL, Mr.TyDi, MLDR) que amplían su cobertura más allá del inglés puro. El autor reporta que supera a `BAAI/bge-reranker-v2-m3` (568M) en los cuatro benchmarks BEIR de RAG estándar con un 30% menos de parámetros.

La relevancia actual del modelo radica en dos factores: la creciente demanda de componentes RAG con licencias permisivas para producción comercial, y la inclusión de pesos ONNX preexportados (FP32 e INT8) que facilitan el despliegue en CPU con latencias de 304 ms por par de 256 tokens en 4 hilos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre ModernBERT-large (transformer encoder bidireccional con RoPE) |
| Parámetros totales | 395.832.321 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantización | ONNX FP32 y ONNX INT8 (per-channel QUInt8); cuantización adicional vía herramientas estándar no documentada |
| Idiomas soportados | Inglés principal; entrenamiento con datos de 20+ idiomas (MIRACL, Mr.TyDi, MLDR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que procesa conjuntamente consulta y documento en una única pasada por el encoder ModernBERT-large, produciendo una puntuación de relevancia. ModernBERT emplea atención bidireccional con codificación posicional rotatoria (RoPE), lo que le permite extrapolar a secuencias de 8.192 tokens de forma nativa sin las limitaciones de los transformers clásicos con posiciones absolutas. La cabeza de clasificación se entrena para text-ranking (pipeline `text-ranking`).

El entrenamiento se realizó exclusivamente sobre 105.558 grupos de 8 documentos (844.464 pares consulta-documento) procedentes de seis fuentes con licencias permisivas: `allenai/gooaq` (Apache-2.0, 30.000 grupos), `miracl/miracl` (Apache-2.0, 19.200), `castorini/mr-tydi` (Apache-2.0, 19.108), `qiaojin/PubMedQA` (MIT, 16.000), `ServiceNow/repliqa` (CC-BY-4.0, 14.000) y `Shitao/MLDR` (MIT, 8.450). La destilación se hizo con logits suaves de `Qwen/Qwen3-Reranker-4B` (Apache-2.0), y el dataset se deduplicó por SHA-256 contra los siete benchmarks de evaluación para garantizar una evaluación estrictamente zero-shot. La exclusión total de MS MARCO es la innovación central del modelo desde el punto de vista de licencias.

## Capacidades

- Reordenación de documentos (reranking) en pipelines RAG, con puntuación de relevancia consulta-documento.
- Manejo de contexto largo: hasta 8.192 tokens por par, útil para pasajes extensos o documentos completos.
- Evaluación zero-shot sobre dominios diversos (biomedicina, finanzas, ciencia, QA abierto).
- Cobertura multilingüe parcial derivada de los datos de entrenamiento (Mr.TyDi de 11 idiomas, MLDR de 13 idiomas, MIRACL de 16 idiomas), aunque el modelo está declarado como English-first.
- Inferencia en CPU viable gracias a los pesos ONNX INT8 preexportados (556 MB, paridad de ranking del 100%).
- Integración con `transformers` (AutoModelForSequenceClassification) y con Text Embeddings Inference (tag `text-embeddings-inference`, `endpoints_compatible`).
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador de ranking.

## Casos de uso

- Reranking en pipelines RAG comerciales: al ser Apache-2.0 y sin MS MARCO, puede integrarse en productos SaaS sin revisión legal adicional por restricciones de datos de entrenamiento. Se coloca tras el retriever (BM25 o embeddings) para reordenar los top-k candidatos.
- Búsqueda documental en dominios científicos y biomédicos: el entrenamiento con PubMedQA y su rendimiento en SciFact (74,01 NDCG@10) lo hacen adecuado para reordenar literatura médica.
- Atención al cliente con base de conocimiento: el contexto de 8.192 tokens permite reordenar artículos de ayuda largos o hilos de documentación sin truncar.
- Búsqueda multilingüe en mercados internacionales: aunque English-first, los datos de Mr.TyDi y MLDR le permiten operar como reranker secundario en 11-13 idiomas, con el modelo Multilingual de la misma familia como alternativa dedicada.
- Despliegue en CPU en entornos con recursos limitados: los pesos ONNX INT8 (556 MB) y la latencia de 304 ms por par de 256 tokens en 4 hilos permiten servir el reranker en servidores sin GPU.
- Recuperación de aguja en pajar sobre documentos largos: el rendimiento en LongDoc-8K (97,09) lo habilita para reordenar fragmentos de contratos, informes o expedientes extensos.
- Filtrado de resultados en motores de búsqueda internos: como cross-encoder, puede afinar el orden final de resultados de un buscador corporativo antes de presentarlos al usuario.

## Benchmarks y rendimiento

Resultados de NDCG@10 en evaluación zero-shot sobre 2.498 consultas retenidas (max_length=4096 para modelos de contexto largo, 512 nativo para mxbai):

| Modelo | Params | Contexto | SciFact | NFCorpus | FiQA | TREC-COVID | BEIR-4 Avg | ArguAna | Mr.TyDi (11 idiomas) | LongDoc-8K | All-7 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BM25 | — | ∞ | 66,45 | 35,45 | 22,84 | 58,27 | 45,75 | 33,16 | 24,36 | 18,13 | 36,95 |
| mxbai-rerank-large-v1 | 435M | 512 | 72,70 | 41,55 | 35,41 | 83,53 | 58,30 | 16,28 | 95,05 | 83,57 | 61,15 |
| BAAI/bge-reranker-v2-m3 | 568M | 8.192 | 72,36 | 38,94 | 35,86 | 77,60 | 56,19 | 44,58 | 99,73 | 98,00 | 66,72 |
| Qwen3-Reranker-0.6B | 600M | 32K | 75,05 | 41,12 | 35,49 | 82,88 | 58,64 | 49,07 | 97,99 | 91,72 | 67,62 |
| PrismRerank-Small | 140M | 8.192 | 73,31 | 37,95 | 33,31 | 76,05 | 55,16 | 21,78 | 98,23 | 97,39 | 62,57 |
| PrismRerank-Multilingual | 307M | 8.192 | 70,23 | 37,31 | 34,79 | 77,85 | 55,05 | 26,66 | 98,37 | 97,91 | 63,30 |
| **PrismRerank-Large** | **395M** | **8.192** | **74,01** | **39,24** | **36,50** | **81,10** | **57,71** | **19,89** | **97,16** | **97,09** | **63,57** |

El autor reconoce explícitamente que el rendimiento en ArguAna (19,89) es bajo porque esta tarea evalúa recuperación de contraargumentos, no de respuestas, y los rerankers de QA sin ajuste en argumentación puntúan peor. Los datos proceden de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM para inferencia en FP16/BF16: aproximadamente 0,8 GB para los pesos (395M parámetros), más overhead de activaciones; una GPU con 2-4 GB es suficiente.
- VRAM en ONNX FP32: 1.584 MB de pesos; en ONNX INT8: 556 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; para alto throughput, A100 o H100 con vLLM/TEI para batching.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM.
- Despliegue en CPU: viable con ONNX INT8; latencia de 304 ms por par de 256 tokens en 4 hilos.
- Opciones de despliegue: `transformers`, ONNX Runtime, Text Embeddings Inference (TEI), Hugging Face Endpoints (tag `endpoints_compatible`). El autor no documenta soporte explícito de vLLM ni llama.cpp.
- Throughput: el autor afirma 2,3× más rápido en GPU que `bge-reranker-v2-m3`, pero no se publican cifras absolutas de pares por segundo.

## Comparativa con modelos similares

| Modelo | Params | Contexto | BEIR-4 Avg | Licencia | Comercial seguro |
|---|---:|---:|---:|---|---|
| PrismRerank-Large | 395M | 8.192 | 57,71 | Apache-2.0 | Sí (sin MS MARCO) |
| BAAI/bge-reranker-v2-m3 | 568M | 8.192 | 56,19 | Apache-2.0 (pesos) | No (entrenado con MS MARCO) |
| Qwen3-Reranker-0.6B | 600M | 32K | 58,64 | Apache-2.0 | Mixto |
| mxbai-rerank-large-v1 | 435M | 512 | 58,30 | no disponible en la información | No (MS MARCO) |

PrismRerank-Large ofrece el mejor equilibrio entre rendimiento BEIR-4 (57,71) y garantía de licencia limpia, con menos parámetros que bge y Qwen3. Su punto débil es ArguAna y su menor cobertura multilingüe frente a bge y Qwen3.

## Limitaciones y advertencias

- Modelo English-first: aunque entrenado con datos multilingües, su rendimiento óptimo es en inglés; para multilingüe puro conviene la variante PrismRerank-Multilingual.
- Rendimiento bajo en ArguAna (19,89), por lo que no es adecuado para recuperación de contraargumentos o debate.
- Riesgo de alucinación no aplica directamente (no genera texto), pero las puntuaciones de relevancia pueden ser erróneas en dominios muy alejados de los datos de entrenamiento.
- Sesgos potenciales derivados de los datasets de origen (PubMedQA biomédico, gooaq de QA abierto) que pueden infrarrepresentar ciertos dominios.
- No es un modelo generativo: no sirve para resumir, responder ni razonar; solo puntúa pares consulta-documento.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; las cifras deben tomarse con cautela.
- La licencia Apache-2.0 cubre los pesos, pero conviene verificar las licencias de los datasets de entrenamiento en despliegues comerciales estrictos.
- Sin soporte documentado de vLLM ni llama.cpp; el despliegue estándar es transformers, ONNX Runtime o TEI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-Large
- Demo en CPU (ONNX INT8): https://huggingface.co/spaces/flintglass/PrismRerank-Demo
- Variante multilingüe: https://huggingface.co/flintglass/PrismRerank-Multilingual
- Variante small: https://huggingface.co/flintglass/PrismRerank-Small
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Modelo de destilación: https://huggingface.co/Qwen/Qwen3-Reranker-4B
