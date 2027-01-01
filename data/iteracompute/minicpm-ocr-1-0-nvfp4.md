# IteraCompute/MiniCPM-OCR-1.0-NVFP4

## Resumen

MiniCPM-OCR-1.0-NVFP4 es la cuantización NVFP4 en formato `compressed-tensors` del modelo openbmb/MiniCPM-OCR-1.0, publicada por IteraCompute bajo licencia Apache-2.0. El modelo base es un VLM compacto para OCR y comprensión de documentos que combina un tower de visión con un LLM híbrido DeltaNet/Attention. La cuantización reduce los pesos de 2,42 GiB (BF16) a 1,76 GiB (-27,5%), manteniendo los módulos sensibles (vision tower, merger, compuertas DeltaNet, embeddings y norms) en precisión nativa BF16/FP32.

En cuanto a arquitectura y tamaño, la model card describe el modelo base como un modelo multimodal compacto (`MiniCPMOcrForConditionalGeneration`) con tower de visión, merger y LLM híbrido DeltaNet/Attention. El repo pesa 1,9 GB. No se detalla el número de parámetros totales ni la longitud de contexto nativa del modelo base; el comando de vLLM de la model card usa `--max-model-len 16384`.

El modelo resuelve tareas de OCR y document understanding en GPUs de borde. La cuantización está pensada para GPUs de 2-4 GB (edge/laptop) y mantiene compatibilidad con vLLM y `compressed-tensors`. La model card no declara mejoras a nivel de tarea sobre el modelo upstream, solo verificación de reconstrucción de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal: tower de vision + merger + LLM hibrido DeltaNet/Attention (`MiniCPMOcrForConditionalGeneration`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el modelo base; la configuracion de vLLM usa 16384 |
| Tipos de cuantizacion | NVFP4 (W4A16, `compressed-tensors`), 150 matrices lineales cuantizadas; modulos sensibles en BF16/FP32 |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (`compressed-tensors`), 1 shard |

## Arquitectura y entrenamiento

El modelo base combina un tower de visión y un merger con un LLM híbrido DeltaNet/Attention, según la model card. La distribución propuesta por IteraCompute aplica cuantización NVFP4 de dos niveles (E2M1, grupo de 16, escala de bloque FP8 E4M3 y escala global FP32, W4A16 Marlin/Blackwell) a 150 matrices lineales (0,26 GiB empaquetados) y deja 1,50 GiB de módulos sensibles sin cuantizar: `model.vision_tower.*`, `model.merger.*`, las compuertas DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`) y embeddings y norms.

La model card no describe el procedimiento de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), ya que este repositorio solo publica una cuantización de pesos. La verificación declarada es de tipo offline: SQNR de reconstrucción de pesos de 20,469 dB de media (mínimo 20,43 dB, RMSE equivalente 9,47%) sobre 1.079 tensores de salida frente a openbmb/MiniCPM-OCR-1.0@883ca368, además de comprobaciones de integridad estructural y ausencia de NaN/Inf.

## Capacidades

- OCR y comprensión de documentos a partir de imagen (pipeline image-text-to-text).
- Generación de texto multimodal conversacional (tag `conversational`).
- Extracción y estructuración de contenido de documentos, según los tags `ocr` y `document-understanding`.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con vLLM y `compressed-tensors`.
- Capacidades de tool calling, agentes, visión general, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de documentos con GPU de borde: el modelo puede ejecutar OCR sobre imágenes de documentos en equipos con GPU de 2-4 GB gracias a los 1,76 GiB de pesos.
- Procesamiento de documentos en portátiles: al mantener los módulos de visión en BF16, resulta adecuado para pipelines locales de lectura de documentos sin subir datos a la nube.
- Extracción de texto de capturas o escaneos en aplicaciones de escritorio: el formato `compressed-tensors` es compatible con vLLM y puede integrarse en un backend local de escritorio.
- Clasificación y comprensión de documentos en entornos con recursos limitados: los tags `document-understanding` y `ocr` indican su uso para tareas de lectura y comprensión.
- Servicios de inferencia de OCR con vLLM: el comando de la model card permite servir el modelo con `--dtype bfloat16` y `--gpu-memory-utilization 0.90`.
- Evaluación comparativa de cuantizaciones: el modelo sirve para medir el impacto de NVFP4 frente al BF16 upstream en una tarea OCR concreta antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se declara ningún resultado de precisión a nivel de tarea más allá del modelo upstream y recomienda ejecutar evaluación downstream en el hardware y la carga de trabajo de destino.

| Metrica de cuantizacion | Upstream BF16 | IteraCompute NVFP4 |
|---|---|---|
| Huella del artefacto | 2,42 GiB | 1,76 GiB (-27,5%) |
| Matrices lineales cuantizadas | 0 | 150 |
| Módulos protegidos en BF16/FP32 | — | 1,50 GiB |
| SQNR de reconstrucción | referencia | 20,469 dB medio (min. 20,43 dB) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,76 GiB; con overhead de activaciones, se puede usar en GPUs de 2-4 GB según la model card.
- GPU recomendadas: GPUs de borde o portátiles de 2-4 GB; la model card menciona W4A16 Marlin/Blackwell. No se enumeran modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, según el objetivo declarado de 1x 2-4 GB de edge GPU o laptop.
- Opciones de despliegue: vLLM (`vllm>=0.8.5`), `transformers>=4.53.0` y `compressed-tensors`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card afirma "ultra-fast document parsing" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM-OCR-1.0-NVFP4 | no disponible | no disponible (vLLM: 16384) | NVFP4 `compressed-tensors` | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la información dada) |
| openbmb/MiniCPM-OCR-1.0 | no disponible | no disponible | BF16 nativo (2,42 GiB) | Apache-2.0 | Hugging Face |
| IteraCompute/MiniCPM-OCR-1.0-MXFP4 | no disponible | no disponible | MXFP4 | Apache-2.0 | Hugging Face (enlace en la model card) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en esta cuantización; la model card no aporta métricas de precisión.
- Limitaciones de idioma: solo inglés y chino.
- Restricciones de licencia: Apache-2.0; no se indican restricciones comerciales adicionales.
- La cuantización puede introducir degradación frente al BF16 upstream; la model card recomienda evaluación downstream antes de producción.
- La model card indica que la cuantización está verificada por SQNR de reconstrucción y comprobaciones de integridad, pero no incluye benchmarks de tareas.
- El modelo base fija la revisión `883ca368d17335b9ce5aa6fef4d000ef0684fcaa`; los cambios posteriores en upstream no están cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-OCR-1.0-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Edición MXFP4: https://huggingface.co/IteraCompute/MiniCPM-OCR-1.0-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Colección FP4/FP8: https://huggingface.co/IteraCompute/collections
- Plataforma IteraCompute: https://iteracompute.com/models/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
