# Chottokun/ruri-v3-reranker-310m-lite

## Resumen

ruri-v3-reranker-310m-lite es un paquete de despliegue optimizado del cross-encoder japonés cl-nagoya/ruri-v3-reranker-310m, publicado por el usuario Chottokun. El modelo subyacente es un reranker de alta precisión para japonés basado en la arquitectura ModernBERT-Ja con 315 millones de parámetros, disenado para reordenar documentos candidatos en pipelines de recuperación de información (RAG, búsqueda semántica).

La aportación de esta variante "lite" no es un reentrenamiento, sino una reingeniería del runtime: elimina por completo la dependencia de PyTorch y Transformers, sustituyéndolos por ONNX Runtime, sentencepiece_lite y NumPy. El resultado es un entorno de ejecución que pasa de más de 2,5 GB a aproximadamente 70 MB, con ruedas precompiladas que evitan cualquier compilación de C++ en el despliegue.

El paquete ofrece cinco niveles de cuantización y poda (fp32, fp16, int8, int8_full y pruned_16l int8), con el objetivo declarado de mantener equivalencia matemática con la implementación oficial de PyTorch (diferencia máxima de logits inferior a 6,32e-6 y coincidencia del 100% en el ordenamiento top-k). Es relevante para equipos que necesitan servir un reranker japonés en entornos con recursos limitados, contenedores mínimos o infraestructura sin soporte de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-Ja (cross-encoder, text-classification) |
| Parametros totales | 315 M (modelo base); variante pruned_16l con 16 capas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int8 (dinámica), int8_full, pruned_16l int8 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx, model_int8.onnx, model_int8_full.onnx, model_pruned_16l_int8.onnx); tokenizador SentencePiece Lite con diccionario FlatBuffers (.spm.fb) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT-Ja: recibe un par (consulta, documento) y produce una puntuación de relevancia mediante clasificación de texto. La variante lite no modifica los pesos originales en los niveles fp32, fp16, int8 e int8_full; solo los exporta a ONNX y los cuantiza. La variante pruned_16l reduce la profundidad a 16 capas y aplica cuantización int8, conservando el top-1 según la model card.

La innovación técnica está en el pipeline de despliegue: tokenización C++ de copia cero mediante SentencePiece Lite (3,8x–4,5x más rápida que AutoTokenizer de Hugging Face), descompresión Gzip en streaming de forma transparente, selección automática de FP16 en GPUs con Compute Capability >= 7.0 (Turing/Ampere o superior) y FP32 en Pascal o CPU. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Reordenamiento (reranking) de pares consulta-documento en japonés con puntuaciones de relevancia normalizables.
- Clasificación de texto mediante cross-encoding, con API de puntuación directa (`score`) y de ordenamiento (`rerank` con top_k).
- Recuperación de precisión en pipelines RAG de dos etapas: recuperación gruesa con bi-encoder y refinamiento con este cross-encoder.
- Ejecución sin PyTorch ni Transformers, con dependencias mínimas (onnxruntime, sentencepiece_lite, numpy, huggingface_hub).
- Aceleración por GPU opcional mediante onnxruntime-gpu, con carga automática de FP16.
- Tokenización rápida de copia cero y diccionario FlatBuffers empaquetado.
- No soporta generación de texto, tool calling, agentes ni visión: es exclusivamente un clasificador de relevancia.

## Casos de uso

- RAG sobre documentación corporativa en japonés: recuperar 20–30 candidatos con un bi-encoder ligero (por ejemplo, ruri-v3-30m-lite) y reordenarlos con este cross-encoder para entregar los 3–5 pasajes más relevantes al generador.
- Búsqueda semántica en sitios de comercio electrónico japoneses: reordenar resultados de búsqueda por relevancia real respecto a la consulta del usuario, con latencia de aproximadamente 1,2 s para Top-10 en CPU de 4 hilos.
- Atención al cliente y bases de conocimiento: seleccionar el artículo correcto de una FAQ japonesa antes de que un LLM genere la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Despliegue en contenedores mínimos o entornos edge: el runtime de ~70 MB y el modelo int8_full de 301 MB (202 MB comprimido) permiten ejecutarlo en imágenes Docker reducidas sin GPU.
- Servicios sin PyTorch en producción: equipos que han estandarizado su stack en ONNX Runtime pueden integrar el reranker sin arrastrar dependencias de deep learning pesadas.
- Evaluación y filtrado de datasets japoneses: puntuar pares consulta-documento a gran escala para deduplicar, filtrar o etiquetar corpus de entrenamiento.
- Sistemas con GPU modesta (Turing/Ampere en adelante): cargar automáticamente FP16 (601 MB) para acelerar el reordenamiento en Tensor Cores.

## Benchmarks y rendimiento

Datos publicados en la model card (Linux x86_64, CPU, 4 hilos, documentos de ~150 caracteres):

| Top-N documentos | PyTorch (Transformers) | Zero-Torch Lite | Aceleración tokenización | Throughput Lite |
|---|---|---|---|---|
| Top-5 | 567,3 ms | 540,4 ms | 4,24x | 9,3 docs/s |
| Top-10 | 1.104,7 ms | 1.277,4 ms | 4,51x | 7,8 docs/s |
| Top-20 | 2.343,2 ms | 2.479,5 ms | 4,18x | 8,1 docs/s |
| Top-50 | 5.828,6 ms | 6.215,3 ms | 3,79x | 8,0 docs/s |
| Top-100 | 11.214,4 ms | 12.452,8 ms | 4,55x | 8,0 docs/s |

| Precisión | Tamano en disco | Descarga (Gzip) | Latencia CPU (Top-10) | Aceleración | Coincidencia Top-1 |
|---|---|---|---|---|---|
| fp32 | 1.202,6 MB | — | 2.589 ms | 1,00x | 100% (base) |
| fp16 | 601,4 MB | — | (GPU Tensor Core) | — | 100% |
| int8 | 526,0 MB | — | 2.072 ms | 1,25x | 100% |
| int8_full | 301,0 MB | 202,7 MB | 2.116 ms | 1,22x | 100% |
| pruned_16l | 220,6 MB | 178,1 MB | 1.382 ms | 1,87x | 100% (top-1 preservado) |

No se han publicado resultados de benchmarks de calidad de recuperación (NDCG, MRR, MMLU u otros) en la información disponible; los datos anteriores miden latencia y equivalencia numérica frente a PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamano de pesos, fp16 requiere aproximadamente 0,6 GB y fp32 alrededor de 1,2 GB, más overhead de activaciones y tokenización.
- GPU recomendadas: cualquier GPU con Compute Capability >= 7.0 (Turing/Ampere o superior) para FP16; Pascal o inferior usan FP32.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2 GB de VRAM; también funciona íntegramente en CPU.
- Despliegue: ONNX Runtime (CPU) u onnxruntime-gpu; rueda precompilada cp311-abi3 para Python 3.11–3.14 en manylinux_2_28 x86_64; no requiere compilación de C++.
- Latencia y throughput: aproximadamente 7,8–9,3 docs/s en CPU de 4 hilos con documentos de ~150 caracteres; 1,2–1,3 s para Top-10 y 12,5 s para Top-100.
- Almacenamiento: entre 178 MB (pruned_16l comprimido) y 1,2 GB (fp32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruri-v3-reranker-310m-lite | 315 M (16 capas en pruned) | No disponible | ONNX, sin PyTorch | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-reranker-310m (base) | 315 M | No disponible | PyTorch/Transformers | Apache 2.0 | Hugging Face |
| Chottokun/ruri-v3-30m-lite | No disponible | No disponible | ONNX, sin PyTorch | No disponible | Hugging Face |

El modelo base es la referencia directa de calidad: la variante lite busca equivalencia numérica con él, no superarlo. El modelo de 30 M es un bi-encoder ligero pensado para la etapa de recuperación gruesa, no como alternativa de reranking. No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento con otros rerankers japoneses.

## Limitaciones y advertencias

- Solo soporta japonés; no es adecuado para consultas o documentos en otros idiomas.
- Es exclusivamente un clasificador de relevancia: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- El coste de inferencia es O(N) por consulta; con Top-100 en CPU supera los 12 s, por lo que se recomienda encadenarlo tras una recuperación gruesa.
- La variante pruned_16l preserva el top-1 según el autor, pero no se documenta el impacto en el resto del ordenamiento ni en métricas de recuperación estándar.
- Los benchmarks publicados miden latencia y equivalencia numérica, no calidad de reordenamiento (NDCG, MRR); no hay evidencia independiente de calidad.
- Riesgo de alucinación no aplica directamente (no genera texto), pero un reranking deficiente puede degradar la calidad del RAG aguas abajo.
- La rueda precompilada solo cubre Linux x86_64 (manylinux_2_28) y Python 3.11+; otros sistemas requieren compilación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución al modelo base cl-nagoya/ruri-v3-reranker-310m.

## Enlaces

- Hugging Face: https://huggingface.co/Chottokun/ruri-v3-reranker-310m-lite
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Bi-encoder ligero recomendado para la etapa 1: https://huggingface.co/Chottokun/ruri-v3-30m-lite
- Paper de referencia (arXiv:2409.07737): https://arxiv.org/abs/2409.07737
