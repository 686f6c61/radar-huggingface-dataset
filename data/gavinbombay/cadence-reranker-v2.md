# Gavinbombay/cadence-reranker-v2

## Resumen

Cadence v2.0 (`cadence-reranker-v2`) es un cross-encoder de reordenamiento (reranker) de 33,36 millones de parámetros especializado en memoria conversacional, desarrollado por Gavinbombay. Se trata de un modelo destilado desde `BAAI/bge-reranker-v2-m3` (568 millones de parámetros) sobre la arquitectura de `cross-encoder/ms-marco-MiniLM-L12-v2`, con un esquema de mezcla calibrada a 512 tokens (`v2i_blend65_v8_v2a`). Su función es puntuar pares consulta-documento para reordenar resultados en pipelines RAG y, de forma destacada, en sistemas de memoria conversacional de largo plazo.

El modelo se distribuye listo para ejecutarse en cuatro formatos: PyTorch (safetensors FP32), ONNX FP32 (opset 17), OpenVINO IR FP16 dinámico y OpenVINO IR FP16 estático para Intel NPU con forma `[1, 512]`. La propuesta central es ejecutar un reranker de calidad competitiva sin consumir VRAM de GPU, aprovechando la NPU de los procesadores Intel Core Ultra, una iGPU o la propia CPU.

Es relevante ahora porque demuestra que un modelo de 33 millones de parámetros puede acercarse al rendimiento de uno 17 veces mayor (568 millones) en tareas de memoria conversacional, con latencias por documento de 6,12 ms a 29,61 ms en NPU según el bucket de longitud, y con paridad de ranking exacta (Spearman 1.0000) frente a ONNX FP32 en los cuatro buckets evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L12), cross-encoder para clasificacion de pares |
| Parametros totales | 33.360.385 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_position_embeddings = 512`) |
| Tipos de cuantizacion | FP32 (safetensors, ONNX), FP16 (OpenVINO IR dinamico y estatico NPU) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (opset 17), OpenVINO IR (FP16) |
| Modelo base | cross-encoder/ms-marco-MiniLM-L12-v2 |
| Modelo profesor (destilacion) | BAAI/bge-reranker-v2-m3 (568M) |
| Tamano del repositorio | 0,3 GB |
| Vocabulario | WordPiece |
| Backends soportados | PyTorch, ONNX Runtime, OpenVINO (NPU, iGPU, CPU), ONNX DirectML |
| Compatibilidad de endpoints | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura MiniLM-L12, un transformer encoder de 12 capas y 33,36 millones de parámetros que procesa conjuntamente el par (consulta, documento) y produce una puntuación de relevancia mediante una cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`). La innovación técnica declarada es la destilación desde `BAAI/bge-reranker-v2-m3` (568M) hacia esta arquitectura mucho menor, con un esquema de mezcla calibrada a 512 tokens identificado como `v2i_blend65_v8_v2a`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El aspecto técnico más destacable es la optimización para inferencia en hardware Intel: se incluyen artefactos OpenVINO FP16 con ejecución por buckets de longitud (`128, 256, 384, 512`) para la NPU de Intel Core Ultra, además de una variante estática `[1, 512]`. La ejecución por buckets reduce la latencia de compilación en LoCoMo un factor de 4,8x (de 1207 ms a 251 ms) gracias al almacenamiento en caché de blobs de OpenVINO (arranque en caliente de 0,477 s). El modelo ONNX admite batch y secuencia dinámicos con `max_length = 512`.

## Capacidades

- Reordenamiento de pares consulta-documento mediante puntuación de relevancia (cross-encoder).
- Recuperación aumentada por generación (RAG): reordenamiento de candidatos recuperados por un retriever previo.
- Memoria conversacional: selección de recuerdos relevantes en sistemas de memoria de largo plazo (integrado en el motor Thaladex).
- Ejecución sin VRAM de GPU en Intel NPU, iGPU o CPU mediante OpenVINO.
- Salida de puntuaciones compatibles con servidores de reordenamiento con endpoint `/v1/rerank`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Procesamiento de pares de hasta 512 tokens.
- No soporta tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido; es un modelo exclusivamente de ranking.

## Casos de uso

- Reordenamiento en pipelines RAG: dado un conjunto de fragmentos recuperados por un retriever vectorial, Cadence v2.0 puntúa cada par consulta-fragmento y reordena los resultados antes de pasarlos al generador, mejorando la precisión del contexto inyectado con un coste de 6-30 ms por documento en NPU.
- Memoria conversacional de largo plazo: en asistentes multi-turno, el modelo selecciona qué recuerdos previos del usuario son relevantes para la consulta actual; la integración con Thaladex v0.4.0 muestra una mejora de +13,3 pp en LongMemEval al activar el reranking en NPU.
- Despliegue en equipos sin GPU dedicada: portátiles y mini-PC con Intel Core Ultra pueden ejecutar el reranker en la NPU con 0 MB de VRAM de GPU, liberando la GPU integrada o dedicada para el modelo generativo.
- Servicio local de reordenamiento: el servidor complementario `cadence_rerank_server.py` expone un endpoint `/v1/rerank` en loopback, adecuado para aplicaciones de escritorio o entornos de privacidad estricta donde los datos no deben salir del dispositivo.
- Reducción de contexto en sistemas con ventana limitada: según la model card, combinar Thaladex v0.4.0 con Cadence v2.0 sobre un contexto de 4K alcanza 63,0% frente al 47,9% de un contexto bruto de 128K en Qwen4-35B-A3B, con un TTFT 42 veces menor (0,36 s frente a 15,3 s).
- Filtrado de candidatos en búsqueda semántica: puntuar y descartar documentos irrelevantes antes de etapas costosas de generación, reduciendo el consumo de tokens del modelo principal.
- Evaluación de relevancia en datasets de memoria: uso del modelo como componente de puntuación en benchmarks como LoCoMo y LongMemEval dentro de pipelines de evaluación reproducibles.

## Benchmarks y rendimiento

Latencia en Intel NPU con ejecución por 4 buckets (`B=1`, OpenVINO FP16, 0 MB de VRAM de GPU), sobre 20 documentos:

| Bucket (B=1) | Intel NPU (20 docs) | Latencia por documento | CPU FP16 (20 docs) | Aceleración NPU | Paridad de ranking |
|---|---:|---:|---:|---:|---|
| S=128 | 122,4 ms | 6,12 ms/doc | ~295 ms | 2,41x | 1,0000 Spearman |
| S=256 | 274,2 ms | 13,71 ms/doc | ~620 ms | 2,26x | 1,0000 Spearman |
| S=384 | 417,0 ms | 20,85 ms/doc | ~1.020 ms | 2,45x | 1,0000 Spearman |
| S=512 | 592,2 ms | 29,61 ms/doc | 1.471,5 ms | 2,48x | 1,0000 Spearman |

Rendimiento extremo a extremo en memoria conversacional (Thaladex v0.4.0):

| Escenario | Resultado |
|---|---|
| Cadence v2.0 (33M) en NPU frente a BAAI/bge-reranker-v2-m3 (568M) en iGPU | 56,23% (59,14% LoCoMo / 53,33% LongMemEval) frente a 56,48%; diferencia de 0,25 pp, 182 ms más rápido en p50 de LongMemEval |
| Gemma 4 12B Q8_0 con reranking desactivado frente a activado | LongMemEval +13,3 pp (41,7% a 55,0%); media de 2 benchmarks +6,1 pp (51,5% a 57,6%); CL-bench-Life 27 a 71,3% (+3,7 pp); Behavioral Logs +10,8 pp (48,9% a 59,7%) |
| Qwen4-35B-A3B (4-bit, 96 GB GPU) con contexto 4K + Cadence frente a contexto bruto 128K | 63,0% con TTFT de 0,36 s frente a 47,9% con TTFT de 15,3 s (+15,1 pp, 42x más rápido) |

Paridad de ranking declarada: 1,0000 Spearman frente a ONNX Runtime FP32 en los cuatro buckets, y `spearman_rho = 0,998687` en la variante estática NPU `[1, 512]`.

## Requisitos de hardware

- VRAM de GPU: 0 MB en ejecución OpenVINO NPU; el modelo pesa 64,3-64,4 MB en FP16 y 127,5-128 MB en FP32.
- NPU recomendada: Intel Core Ultra con NPU (ejecución estática `[1, 512]` o dinámica por buckets `128, 256, 384, 512`).
- GPU: funciona en iGPU Intel mediante `openvino-gpu` u `onnx-dml`; no requiere GPU dedicada.
- CPU: ejecutable en CPU con `openvino-cpu` u `onnx-cpu`; latencias de referencia de 295 ms a 1.471,5 ms para 20 documentos según bucket.
- GPU de datacenter (A100, H100) o consumer (RTX 4090): no son necesarias; el modelo cabe holgadamente en cualquier GPU consumer, pero su diseño apunta a ejecución sin GPU.
- Despliegue: PyTorch/Transformers, ONNX Runtime, OpenVINO (NPU, iGPU, CPU), ONNX DirectML, servidor complementario con endpoint `/v1/rerank`, y compatibilidad con text-embeddings-inference.
- Latencia: 6,12 ms por documento en bucket de 128 tokens y 29,61 ms en bucket de 512 tokens en NPU; arranque en caliente con caché de blobs de 0,477 s.
- Throughput: no se publica una cifra de documentos por segundo agregada; se deduce de las latencias por documento indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en memoria conversacional | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Cadence v2.0 | 33,36M | 512 tokens | 56,23% en NPU (59,14% LoCoMo / 53,33% LongMemEval) | Apache 2.0 | Hugging Face, ONNX, OpenVINO |
| BAAI/bge-reranker-v2-m3 | 568M | no disponible en la informacion | 56,48% en iGPU | no disponible en la informacion | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L12-v2 | ~33M | 512 tokens | no disponible en la informacion | no disponible en la informacion | Hugging Face |

Cadence v2.0 se posiciona como alternativa ligera al reranker de 568M de BAAI, con una diferencia de 0,25 pp en la métrica agregada de memoria conversacional y sin consumo de VRAM de GPU. Frente a su modelo base MiniLM-L12, la diferencia principal es la destilación calibrada y los artefactos optimizados para NPU.

## Limitaciones y advertencias

- Solo soporta inglés; no se han validado capacidades multilingües.
- Ventana de contexto limitada a 512 tokens; documentos o recuerdos más largos deben truncarse o dividirse.
- Es un modelo de ranking, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de puntuaciones erróneas en pares fuera de distribución (dominio distinto al de entrenamiento).
- Los benchmarks de rendimiento extremo a extremo proceden del autor y no se han verificado de forma independiente; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- La ejecución en NPU depende de hardware Intel Core Ultra y de la pila OpenVINO; la variante estática `[1, 512]` impone batch fijo de 1.
- El modelo se distribuye bajo Apache 2.0, lo que permite uso comercial, pero las licencias de los modelos base y profesor deben verificarse por separado si se redistribuyen derivados.
- La fecha de creación del repositorio (2026-12-08) y la referencia a modelos como Gemma 4 o Qwen4 en la model card deben tratarse con cautela; no se dispone de verificación independiente de esos resultados.
- Para producción, conviene validar la paridad de ranking en el dominio concreto antes de sustituir un reranker mayor.

## Enlaces

- Hugging Face: https://huggingface.co/Gavinbombay/cadence-reranker-v2
- Repositorio GitHub Cadence: https://github.com/Gavinbombay/Cadence
- Release Cadence v2.0.0: https://github.com/Gavinbombay/Cadence/releases/tag/v2.0.0
- Repositorio GitHub Thaladex: https://github.com/Gavinbombay/Thaladex
- Release Thaladex v0.4.0: https://github.com/Gavinbombay/Thaladex/releases/tag/v0.4.0
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L12-v2
- Modelo profesor: https://huggingface.co/BAAI/bge-reranker-v2-m3
