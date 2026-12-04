# Gavinbombay/cadence-reranker-v1

## Resumen

Cadence v1.0 (`cadence-reranker-v1`) es un cross-encoder de reranking de 33,36 millones de parametros desarrollado por Gavinbombay, destilado desde `BAAI/bge-reranker-v2-m3` (568M) sobre la arquitectura de `cross-encoder/ms-marco-MiniLM-L-12-v2`. Su proposito es servir como componente de reranking en pipelines de RAG local y en sistemas de memoria conversacional multi-sesion de agentes, operando sin GPU dedicada. El modelo esta disenado explicitamente para ejecutarse en aceleradores integrados (NPU Intel Core Ultra, iGPU AMD Radeon) y CPU, con artefactos precompilados en OpenVINO y ONNX.

El modelo resuelve el cuello de botella de memoria y latencia del reranking en entornos de borde: con 33,4M de parametros y pesos FP16 de 64 MB, cabe en cualquier equipo moderno. Frente al reranker stock de 568M del que se destila, el autor reporta una mejora de +4,93 pp en la media de dos benchmarks de memoria conversacional (Thaladex v0.3.3, LoCoMo 93 QA + LongMemEval 60 QA) ejecutando integramente en NPU con 0 MiB de VRAM de GPU.

Es relevante ahora porque los frameworks de agentes con memoria persistente necesitan rerankers que quepan en el mismo dispositivo que el modelo generador o que se ejecuten en paralelo sin competir por VRAM. El modelo se publica bajo licencia Apache-2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-style), cross-encoder de 12 capas, hidden 384, clasificacion de secuencia |
| Parametros totales | 33.360.385 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 posiciones maximas (`max_position_embeddings = 512`); calibrado para `max_length = 384` |
| Tipos de cuantizacion | FP16 (PyTorch, OpenVINO), FP32 (ONNX); no se listan GGUF ni INT8/INT4 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16), ONNX opset 17 (FP32), OpenVINO IR (FP16, dinamico y estatico `[20, 384]`) |
| Modelo base | `cross-encoder/ms-marco-MiniLM-L-12-v2` |
| Modelo profesor | `BAAI/bge-reranker-v2-m3` (568M) |
| Tamano del repo | 0,3 GB |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

La arquitectura es un cross-encoder clasico basado en MiniLM-L12: 12 capas de transformer con dimension oculta 384 y 33,36M de parametros, que recibe el par (query, documento) concatenado y emite un logit de relevancia por par. La tokenizacion es WordPiece con vocabulario de Hugging Face y truncamiento a 384 tokens en el uso recomendado. El modelo se distribuye como `AutoModelForSequenceClassification` con una unica salida escalar.

El entrenamiento consiste en destilacion desde `BAAI/bge-reranker-v2-m3` (568M) hacia la arquitectura MiniLM, usando un dataset de destilacion de memoria conversacional y recuperacion multi-dominio descrito como "zero-leakage" con `max_length = 384`. El autor menciona ademas una calibracion afin de logits aplicada tras el entrenamiento e integrada directamente en la capa de clasificacion final, pensada para mezcla hibrida con sigmoid en recuperacion (`Thaladex` / RAG local). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO.

Como innovacion practica destaca la publicacion de artefactos precompilados para hardware especifico: ONNX con paridad verificada frente a PyTorch (`max_abs_diff < 1e-5`), OpenVINO IR dinamico para CPU/iGPU y OpenVINO IR estatico con forma fija `[20, 384]` para la NPU de Intel Core Ultra, con correlacion de Spearman de 0,9982 frente a ONNX Runtime FP32.

## Capacidades

- Reranking de pares (query, documento) mediante cross-encoder, con salida de un logit de relevancia por par.
- Puntuacion calibrada para mezcla hibrida con recuperacion densa o dispersa (sigmoid blending).
- Recuperacion aumentada (RAG) local en dispositivos sin GPU dedicada.
- Memoria conversacional multi-sesion: seleccion de episodios relevantes en historiales largos de agente.
- Inferencia en NPU Intel Core Ultra, iGPU AMD (DirectML) y CPU x86 via ONNX Runtime y OpenVINO.
- Ejecucion en lotes estaticos de 20 documentos en la variante NPU (`[20, 384]`).
- Compatible con text-embeddings-inference y endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, tool calling, vision ni audio: es exclusivamente un modelo de ranking.

## Casos de uso

- RAG local en portatiles sin GPU: el modelo rerankea los 20 documentos recuperados por el retriever en unos 530 ms en NPU Intel Core Ultra o 1,2 s en CPU AMD Ryzen 9 8945H, sin consumir VRAM.
- Memoria de agentes conversacionales: selecciona los episodios relevantes de un historial multi-sesion antes de inyectarlos en el contexto del LLM generador, aprovechando su entrenamiento especifico en memoria conversacional.
- Asistentes de escritorio con NPU: integracion en aplicaciones que ya usan la NPU Intel para otras tareas, con artefacto estatico `[20, 384]` listo para compilar.
- Pipelines de busqueda hibrida: combinacion del score calibrado con similitud coseno de embeddings para reordenar resultados en un motor de busqueda documental en ingles.
- Filtrado de contexto en sistemas de preguntas y respuestas sobre documentacion tecnica: descarta pasajes irrelevantes antes de enviarlos al modelo generador, reduciendo tokens de entrada.
- Despliegue en entornos AMD con DirectML: reranking en iGPU Radeon 780M (1,21 s para 20 documentos) o en GPU NVIDIA RTX 4060 Laptop (133,8 ms, 176 MiB de VRAM) cuando se dispone de ella.
- Servicio de reranking en CPU para backend de bajo coste: 1,23 s por lote de 20 documentos en Ryzen 9 8945H con paridad numerica exacta (Spearman 1,0000) frente a FP32 de referencia.

## Benchmarks y rendimiento

Memoria conversacional de extremo a extremo (Thaladex v0.3.3, `Qwen3-30B-A3B-Instruct`, `reader_profile=auto`, `episode_decay=0.88`, `pack_format=compact`):

| Reranker | Parametros | Dispositivo | VRAM GPU | LoCoMo (93 QA) | LongMemEval (60 QA) | Media 2 benchmarks | Delta vs stock 568M |
|---|---|---|---|---|---|---|---|
| Cadence v1.0 (MiniLM-L12) | 33,4M | NPU Intel Core Ultra (FP16) | 0 MiB | 63,44% | 58,33% | 60,88% | +4,93 pp |
| Cadence v11 (bge-base MarginMSE) | 278,0M | NPU Intel Core Ultra (FP16) | 0 MiB | 64,52% | 51,67% | 58,09% | +2,14 pp |
| Cadence v13 (bge-m3 568M FT) | 567,8M | NPU Intel Core Ultra (FP16) | 0 MiB | 62,37% | 53,33% | 57,85% | +1,90 pp |
| Stock `bge-reranker-v2-m3` | 567,8M | iGPU Intel Arc 140T (FP16) | compartida | 60,22% | 51,67% | 55,95% | baseline |
| Stock `bge-reranker-v2-m3` | 567,8M | NPU Intel Core Ultra (FP16) | 0 MiB | 59,14% | 50,00% | 54,57% | -1,38 pp |

Latencia y paridad numerica (lote de 20 documentos, `seq_len = 384`):

| Hardware | Runtime / precision | Latencia p50 (20 docs) | Spearman vs ORT FP32 | VRAM GPU discreta |
|---|---|---|---|---|
| NPU Intel Core Ultra | OpenVINO estatico FP16 | 529,7 ms | 0,9982 | 0 MiB |
| iGPU AMD Radeon 780M | ONNX Runtime DirectML FP32 | 1.210,1 ms | 1,0000 | 0 MiB |
| CPU AMD Ryzen 9 8945H | ONNX Runtime CPU FP32 | 1.230,2 ms | 1,0000 | 0 MiB |
| GPU NVIDIA RTX 4060 Laptop | ONNX Runtime DirectML FP32 | 133,8 ms | 1,0000 | 176 MiB |

No se han publicado resultados en benchmarks estandar de reranking (MS MARCO, BEIR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 MiB en NPU Intel Core Ultra, iGPU AMD y CPU; 176 MiB en GPU NVIDIA RTX 4060 Laptop con ONNX Runtime DirectML.
- Pesos: 64 MB en FP16 (safetensors), 128 MB en ONNX FP32, 65 MB por carpeta OpenVINO IR.
- GPU recomendadas: no requiere GPU dedicada; funciona en iGPU Intel Arc 140T y AMD Radeon 780M. En GPU discreta, una RTX 4060 Laptop ya ofrece 133,8 ms por lote de 20 documentos.
- Cabe en cualquier GPU de consumo: el modelo completo ocupa menos de 200 MB en cualquiera de sus formatos.
- Opciones de despliegue: PyTorch/Transformers, ONNX Runtime (CPU y DirectML), OpenVINO (CPU, iGPU y NPU con `ov_fp16_npu_static`), text-embeddings-inference y endpoints de Hugging Face.
- Latencia: 529,7 ms (NPU, 20 docs), 1.210,1 ms (iGPU AMD, 20 docs), 1.230,2 ms (CPU Ryzen 9 8945H, 20 docs), 133,8 ms (RTX 4060, 20 docs). No se publica throughput en documentos por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence v1.0 | 33,4M | 512 (calibrado a 384) | Destilado de bge-reranker-v2-m3, artefactos NPU/ONNX/OpenVINO | Apache-2.0 | Hugging Face |
| `BAAI/bge-reranker-v2-m3` | 567,8M | no disponible en la informacion | Cross-encoder multilingue de referencia | no disponible en la informacion | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L-12-v2` | 33,4M | 512 | Cross-encoder base entrenado en MS MARCO | no disponible en la informacion | Hugging Face |

Frente a `bge-reranker-v2-m3`, Cadence v1.0 es 17 veces menor, obtiene +4,93 pp en la media de Thaladex v0.3.3 segun el autor y no requiere VRAM de GPU. Frente a su modelo base MiniLM-L12, anade destilacion desde un profesor mayor, calibracion de logits y artefactos precompilados para aceleradores integrados.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un modelo de ranking, no generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Los benchmarks reportados son internos del autor (Thaladex v0.3.3) y no incluyen resultados en MS MARCO, BEIR ni otros estandares de reranking, por lo que la comparacion con el estado del arte es limitada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- La ventana efectiva esta calibrada a 384 tokens; documentos mas largos se truncan y pueden perder informacion relevante.
- La variante NPU tiene forma estatica `[20, 384]`: requiere rellenar el lote a exactamente 20 documentos, lo que puede desperdiciar computo en lotes pequenos.
- Riesgo de alusiones y sesgos de dominio: el dataset de destilacion es de memoria conversacional y recuperacion, por lo que su comportamiento en dominios muy especializados (legal, medico, codigo) no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gavinbombay/cadence-reranker-v1
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-12-v2
- Modelo profesor: https://huggingface.co/BAAI/bge-reranker-v2-m3
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
