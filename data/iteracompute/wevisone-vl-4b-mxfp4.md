# IteraCompute/WeVisOne-VL-4B-MXFP4

## Resumen

WeVisOne-VL-4B-MXFP4 es una cuantización en formato OCP MXFP4 del modelo multimodal tencent/WeVisOne-VL-4B, publicada por IteraCompute. El modelo base es un vision-language model de 4.000 millones de parámetros desarrollado por Tencent (WeChat), diseñado para percepción visual unificada: descripción de imágenes, detección de objetos con grounding, OCR y segmentación semántica. Esta versión cuantizada reduce el peso de los pesos de 9,00 GiB (BF16) a 4,03 GiB, una reducción del 55,2 %, manteniendo el módulo visual completo y las capas críticas en BF16.

La relevancia inmediata del checkpoint reside en que permite ejecutar un VLM de 4B con soporte de grounding y OCR en una única GPU de 6-8 GB, tanto en GPU NVIDIA (Blackwell con MXFP4 nativo y Ampere/Ada/Hopper mediante Marlin W4A16) como en AMD ROCm. IteraCompute se presenta como el primer release en Hugging Face con compresión OCP MXFP4 usando `compressed-tensors` para este modelo base.

La arquitectura subyacente es `qwen3_vl`, un transformer multimodal con 24 bloques en el codificador visual y 36 capas en el decodificador de lenguaje. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `qwen3_vl` (ViT de 24 bloques + decodificador de 36 capas) |
| Parametros totales | Aproximadamente 4B (según nombre del modelo; no verificado en la información) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (según el ejemplo de despliegue con `--max-model-len 16384`) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, group_size=32, escala E8M0 con búsqueda MSE de 3 candidatos) para 252 matrices lineales del decodificador; BF16 nativo para el resto |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (1 shard), 4,03 GiB / 4,33 GB; librería `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen3_vl` de Qwen y consta de un codificador visual ViT con 24 bloques (`model.visual.*`), un `deepstack_merger_list` y una torre de decodificación de lenguaje con 36 capas. En esta versión MXFP4, IteraCompute cuantiza únicamente 252 matrices lineales del decodificador de lenguaje (1,80 GiB empaquetados) usando el formato OCP MXFP4 con `group_size=32` y un exponente compartido E8M0 elegido mediante búsqueda MSE de tres candidatos. El resto del modelo permanece en BF16: el ViT completo, los mergers, patch/pos embeddings, los embeddings de vocabulario (152K tokens), `lm_head` y todas las normalizaciones, sumando 2,23 GiB en precisión original.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens, ni si el modelo base utilizó RLHF o DPO. La model card de IteraCompute se centra exclusivamente en el proceso de cuantización y su verificación: se reporta una SQNR media de reconstrucción de 18,958 dB (mínimo 18,17 dB, equivalente a un RMSE del 11,28 %) medida sobre 966 tensores, además de comprobaciones de integridad SHA256SUMS y ausencia de NaN/Inf.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Detección de objetos con grounding (localización espacial de objetos referenciados en texto).
- OCR sobre imágenes.
- Segmentación de imágenes (la cabeza de segmentación a nivel de píxel, `mask_decoder.pt`, se distribuye por separado desde el modelo upstream).
- Conversación multimodal multi-turno.
- Capacidades multilingües limitadas a inglés y chino.
- Compatible con endpoints inference y despliegue en vLLM.

No se mencionan capacidades de tool calling, function calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- OCR documental en entornos con poca VRAM: el modelo puede procesar imágenes de documentos y extraer texto en inglés y chino, ejecutándose en una sola GPU de 6-8 GB gracias a la cuantización MXFP4.
- Grounding de objetos para anotación semántica: se pueden generar cuadros delimitadores y referencias a objetos descritos en texto en pipelines de etiquetado de datos, reduciendo el coste de revisión humana.
- Análisis de imágenes en edge o workstations de sobremesa: la huella de 4,03 GiB permite desplegarlo en estaciones con RTX de gama media sin requerir GPUs de centro de datos.
- Asistentes visuales sobre documentos y capturas de pantalla: con 16.384 tokens de contexto, el modelo puede gestionar interacciones multi-turno en aplicaciones de asistencia visual.
- Integración en pipelines de visión por computador para extracción de información estructurada (OCR más grounding combinados).
- Despliegue en infraestructura AMD ROCm: es una de las pocas opciones cuantizadas en FP4 preparadas para ROCm, útil en entornos que no disponen de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de IteraCompute declara una lista vacía de resultados (`results: []`) y solo reporta métricas de cuantización: SQNR media de 18,958 dB (mínimo 18,17 dB) sobre 966 tensores, frente a la referencia de `tencent/WeVisOne-VL-4B` en la revisión `6b44a458`.

## Requisitos de hardware

- VRAM estimada en inferencia: entre 6 y 8 GB en una sola GPU (según la model card). La huella de pesos es de 4,03 GiB.
- GPUs recomendadas: NVIDIA Blackwell (SM100+, MXFP4 nativo), Ampere/Ada/Hopper (mediante Marlin W4A16) y AMD ROCm.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB (gamas RTX de entrada y media).
- Opciones de despliegue: vLLM (>=0.8.5) con `transformers>=4.53.0` y `compressed-tensors`; ejemplo de arranque: `vllm serve IteraCompute/WeVisOne-VL-4B-MXFP4 --dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeVisOne-VL-4B-MXFP4 (IteraCompute) | ~4B | 16.384 tokens | MXFP4 + BF16, safetensors | Apache-2.0 | Hugging Face, vLLM |
| tencent/WeVisOne-VL-4B (upstream) | ~4B | 16.384 tokens | BF16, safetensors | Apache-2.0 | Hugging Face, +74K descargas/mes |
| WeVisOne-VL-4B-NVFP4 (IteraCompute) | ~4B | 16.384 tokens | NVFP4, safetensors | Apache-2.0 | Hugging Face |

La diferencia entre las versiones MXFP4 y NVFP4 es el formato de cuantización: MXFP4 está orientado a una portabilidad mayor entre NVIDIA y AMD ROCm, mientras que NVFP4 es específico de NVIDIA Blackwell.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medida de SQNR de 18,958 dB; podría afectar a tareas sensibles como la segmentación a nivel de píxel.
- El archivo `mask_decoder.pt` (36,75 MiB) necesario para segmentación y matting de píxeles no está incluido en este repositorio; debe descargarse del modelo upstream.
- Idiomas limitados a inglés y chino; no se garantiza buen rendimiento en otros idiomas.
- Riesgo de alucinación en descripciones visuales y OCR, como en cualquier VLM; no se han documentado evaluaciones de fiabilidad.
- No se dispone de resultados de benchmarks públicos para este checkpoint que permitan evaluar la degradación cuantitativa tarea por tarea.
- Requiere versiones concretas: `vllm>=0.8.5`, `transformers>=4.53.0` y `compressed-tensors`.
- El soporte de MXFP4 nativo requiere hardware Blackwell; en Ampere/Ada/Hopper se usa Marlin W4A16, con posibles diferencias de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/WeVisOne-VL-4B-MXFP4
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-4B
- Edición NVFP4: https://huggingface.co/IteraCompute/WeVisOne-VL-4B-NVFP4
- Repositorio de compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/45_colab_wevisone_vl_4b_nvfp4_mxfp4.ipynb
- Colección de modelos FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Plataforma de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
