# Gavinbombay/cadence-reranker-v1

## Resumen

Cadence v1.0 (publicado en Hugging Face como `Gavinbombay/cadence-reranker-v1`) es un cross-encoder reranker de 33,36 millones de parámetros diseñado especificamente para memoria conversacional en sistemas RAG y agentes multi-sesion. Lo desarrolla Gavinbombay y se obtiene por destilacion de `BAAI/bge-reranker-v2-m3` (568M) sobre la arquitectura MiniLM-L12 de `cross-encoder/ms-marco-MiniLM-L-12-v2`. Su propuesta central es ofrecer un reranker ligero que pueda ejecutarse integramente en la NPU de un Intel Core Ultra sin consumir VRAM de GPU discreta, manteniendo una calidad competitiva en tareas de ranking de documentos.

El modelo se distribuye en cuatro formatos listos para produccion: PyTorch FP16, ONNX FP32, OpenVINO FP16 dinamico y OpenVINO FP16 estatico `[20, 384]` optimizado para la NPU de Intel. Segun la model card, en el benchmark de memoria conversacional Thaladex v0.3.3 supera al modelo base de 568M en ambas configuraciones de hardware evaluadas (Intel Arc iGPU y Intel NPU). Es relevante ahora por la tendencia a desplegar pipelines RAG en equipos de borde y portatiles con NPU integrada, donde el coste energetico y la ausencia de GPU dedicada son restricciones reales.

La version v1.0 ha sido marcada como sustituida por Cadence v2.0 (512 tokens, ejecucion en 4 buckets sobre NPU), pero este repositorio se mantiene publico por compatibilidad con Thaladex v0.3.3 y Cadence v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (MiniLM-L12, BERT-like) |
| Parametros totales | 33.360.385 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_position_embeddings`), calibrado a 384 |
| Tipos de cuantizacion | FP16 (PyTorch, OpenVINO), FP32 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (opset 17), OpenVINO IR |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en MiniLM-L12, es decir, un transformer encoder de 12 capas con atencion bidireccional que recibe el par (query, documento) de forma conjunta y emite una puntuacion de relevancia mediante una cabeza de clasificacion de secuencias. El modelo se ha obtenido por destilacion desde `BAAI/bge-reranker-v2-m3` (568M parametros) hacia la arquitectura MiniLM-L12, lo que reduce el tamano en un factor de aproximadamente 17x. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible. Los pesos se describen como "calibrados" para `AutoModelForSequenceClassification`.

La innovacion tecnica destacable no esta en la arquitectura sino en el empaquetado de despliegue: el modelo se exporta a OpenVINO con una forma estatica `[20, 384]` especificamente pensada para la NPU de Intel Core Ultra, con una correlacion de Spearman de 0,998217 frente a la referencia FP32 de ONNX Runtime. Tambien se incluye una version ONNX dinamica (batch y secuencia) verificada con `max_abs_diff < 1e-5` respecto a PyTorch. El modelo se integra con el motor companero Cadence y con Thaladex v0.3.3, y es compatible con text-embeddings-inference.

## Capacidades

- Ranking de relevancia query-documento mediante cross-encoding (puntuacion escalar por par).
- Reranking de candidatos en pipelines RAG de dos etapas (retrieval + rerank).
- Memoria conversacional multi-sesion: seleccion de fragmentos relevantes de historiales largos.
- Ejecucion en Intel NPU sin VRAM de GPU dedicada (formato `ov_fp16_npu_static`).
- Ejecucion en iGPU y CPU via OpenVINO dinamico; en GPU discreta o CPU via ONNX Runtime (DirectML / CPU).
- Compatibilidad con `text-embeddings-inference` y con el servidor `cadence_rerank_server.py`.
- Soporte de lotes dinamicos en ONNX y OpenVINO dinamico; lotes estaticos de 20 en la variante NPU.
- No soporta tool calling, generacion de texto, vision ni audio: es exclusivamente un modelo de ranking.

## Casos de uso

- Reranking en RAG local sobre portatiles con Intel Core Ultra: el modelo se compila en la NPU (`ov_fp16_npu_static`) y rerankea los top-k candidatos de un retriever sin ocupar VRAM, lo que permite mantener un LLM generativo cargado en la iGPU o en memoria del sistema.
- Memoria de agentes conversacionales: dado un historial multi-sesion, el modelo puntua que fragmentos son relevantes para la consulta actual; encaja en arquitecturas tipo Thaladex o Cadence para seleccionar recuerdos antes de construir el prompt.
- Servicio de reranking en CPU para entornos sin acelerador: con ONNX Runtime CPU FP32 se obtienen latencias de aproximadamente 1,2 segundos para 20 documentos de hasta 384 tokens, suficiente para asistentes interactivos.
- Filtrado de contexto en pipelines de soporte tecnico: se rerankean articulos de base de conocimiento frente a la pregunta del usuario para inyectar solo los mas relevantes en el prompt del LLM.
- Busqueda semantica de segunda etapa en documentacion interna: combinado con un bi-encoder ligero, el cross-encoder refina el orden de resultados con coste de computo acotado por su tamano de 33M.
- Despliegue en edge o dispositivos con restricciones energeticas: al no requerir GPU discreta, encaja en mini-PCs, portatiles y equipos industriales donde el consumo y la disipacion son limitados.
- Evaluacion y experimentacion con motores de memoria conversacional: sirve como reranker de referencia para reproducir los benchmarks Thaladex v0.3.3 y comparar configuraciones de hardware.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark Thaladex v0.3.3 (Qwen3-30B-A3B-Instruct como lector, `reader_profile=auto`, LoCoMo 93 QA + LongMemEval 60 QA):

| Reranker | Parametros | Dispositivo | VRAM GPU | LoCoMo | LongMemEval | Media 2-bench | Delta vs stock 568M |
|---|---|---|---|---|---|---|---|
| Cadence v1.0 (MiniLM-L12) | 33,4M | Intel Core Ultra NPU FP16 | 0 MiB | 63,44% | 58,33% | 60,88% | +4,93 pp |
| Cadence v11 (bge-base MarginMSE) | 278,0M | Intel Core Ultra NPU FP16 | 0 MiB | 64,52% | 51,67% | 58,09% | +2,14 pp |
| Cadence v13 (bge-m3 568M FT) | 567,8M | Intel Core Ultra NPU FP16 | 0 MiB | 62,37% | 53,33% | 57,85% | +1,90 pp |
| Stock bge-reranker-v2-m3 | 567,8M | Intel Arc 140T iGPU FP16 | Compartida | 60,22% | 51,67% | 55,95% | Baseline |
| Stock bge-reranker-v2-m3 | 567,8M | Intel Core Ultra NPU FP16 | 0 MiB | 59,14% | 50,00% | 54,57% | -1,38 pp |

Latencia y paridad numerica (batch = 20, `seq_len = 384`):

| Hardware | Runtime / precision | p50 latencia (20 docs) | Spearman vs ORT FP32 | VRAM GPU discreta |
|---|---|---|---|---|
| Intel Core Ultra NPU | OpenVINO estatico FP16 | 529,7 ms | 0,9982 | 0 MiB |
| AMD Radeon 780M iGPU | ONNX Runtime DirectML FP32 | 1.210,1 ms | 1,0000 | 0 MiB |
| AMD Ryzen 9 8945H CPU | ONNX Runtime CPU FP32 | 1.230,2 ms | 1,0000 | 0 MiB |
| NVIDIA RTX 4060 Laptop | ONNX Runtime DirectML FP32 | 133,8 ms | 1,0000 | 176 MiB |

## Requisitos de hardware

- VRAM: 0 MiB en NPU Intel Core Ultra (OpenVINO estatico FP16) y en iGPU AMD Radeon 780M (DirectML FP32). Aproximadamente 176 MiB en una RTX 4060 Laptop con ONNX Runtime DirectML.
- GPU recomendadas: cualquier GPU con soporte DirectML u ONNX Runtime; la RTX 4060 Laptop obtiene la latencia mas baja registrada (133,8 ms para 20 documentos).
- Cabe en GPU de consumo: si, con un consumo de VRAM inferior a 200 MiB en la configuracion medida; tambien funciona en CPU sin acelerador.
- Opciones de despliegue: PyTorch/Transformers, ONNX Runtime (CPU y DirectML), OpenVINO (CPU, iGPU y NPU), `text-embeddings-inference`, servidor propio `cadence_rerank_server.py`.
- Latencia y throughput: 529,7 ms p50 para 20 documentos en NPU Intel Core Ultra; 1,2 s en CPU AMD Ryzen 9 8945H; 133,8 ms en RTX 4060 Laptop. El throughput no se especifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (2-bench Thaladex) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence v1.0 | 33,4M | 512 tokens (calibrado 384) | 60,88% | Apache 2.0 | Hugging Face, ONNX, OpenVINO |
| bge-reranker-v2-m3 (stock) | 567,8M | 8.192 tokens (segun modelo base) | 54,57%-55,95% | MIT (modelo base) | Hugging Face, ONNX |
| Cadence v11 (bge-base MarginMSE) | 278,0M | no disponible | 58,09% | no disponible | Hugging Face (mismo autor) |
| Cadence v13 (bge-m3 568M FT) | 567,8M | no disponible | 57,85% | no disponible | Hugging Face (mismo autor) |

La comparacion de contexto de los modelos del mismo autor no figura en la model card; el modelo base MiniLM-L12 tiene un limite de 512 posiciones. La calidad se mide exclusivamente sobre el benchmark propietario Thaladex v0.3.3, por lo que la comparacion con rerankers genericos en MTEB u otros benchmarks no esta disponible.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Ventana de contexto limitada a 512 tokens, con calibracion a 384; documentos mas largos se truncan y pueden perder informacion relevante.
- Es un modelo de ranking, no generativo: no puede usarse para responder preguntas ni para tool calling.
- Los benchmarks presentados son propios (Thaladex v0.3.3) y estan ligados a un lector concreto (Qwen3-30B-A3B-Instruct); no hay resultados publicados en MTEB, BEIR u otros benchmarks estandar, por lo que la comparacion con alternativas establecidas es limitada.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos/negativos en el ranking: el modelo puede puntuar alto documentos irrelevantes o descartar fragmentos utiles, especialmente con queries ambiguas.
- La version v1.0 esta marcada como sustituida por Cadence v2.0; se recomienda evaluar la migracion para nuevos despliegues.
- Las latencias reportadas dependen de hardware concreto (Intel Core Ultra, Ryzen 9 8945H, RTX 4060 Laptop) y no se garantizan en otras configuraciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `cross-encoder/ms-marco-MiniLM-L-12-v2` y el modelo de destilacion `BAAI/bge-reranker-v2-m3` tienen sus propias condiciones que conviene revisar antes de produccion.
- El repo tiene muy poca traccion (30 descargas, 0 likes) y un unico autor; no hay evidencia de validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gavinbombay/cadence-reranker-v1
- Version sucesora (v2.0): https://huggingface.co/Gavinbombay/cadence-reranker-v2
- Repositorio Cadence: https://github.com/Gavinbombay/Cadence
- Releases de Cadence: https://github.com/Gavinbombay/Cadence/releases
- Release Cadence v2.0.0: https://github.com/Gavinbombay/Cadence/releases/tag/v2.0.0
- Repositorio Thaladex: https://github.com/Gavinbombay/Thaladex
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-12-v2
- Modelo de destilacion: https://huggingface.co/BAAI/bge-reranker-v2-m3
