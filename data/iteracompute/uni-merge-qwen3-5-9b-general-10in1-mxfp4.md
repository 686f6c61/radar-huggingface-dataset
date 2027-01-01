# IteraCompute/Uni-Merge-Qwen3.5-9B-General-10in1-MXFP4

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1-MXFP4 es la cuantización en formato MXFP4 (`compressed-tensors`) del modelo multimodal Uni-Merge-Qwen3.5-9B-General-10in1, publicado por IteraCompute sobre el checkpoint upstream de inclusionAI. El modelo base es un VLM híbrido Gated DeltaNet + Full Attention de 9B parámetros, resultado de fusionar 10 checkpoints de dominio general bajo la clase `Qwen3_5ForConditionalGeneration`. Esta variante reduce el peso de los ficheros de 17,98 GiB (BF16) a 8,53 GiB, un 52,6 % menos, para poder ejecutarse en una única GPU de consumo de 8-12 GB.

IteraCompute protege los módulos sensibles (encoder de visión, cabeza especulativa MTP, puertas DeltaNet, embeddings, `lm_head` y normas) en BF16/FP32 nativos y solo cuantiza 200 matrices lineales (3,42 GiB empaquetados). El resultado se distribuye en dos shards safetensors con licencia Apache-2.0, compatible con vLLM mediante `compressed-tensors`, y pensado para despliegue de inferencia imagen-texto en entornos con VRAM limitada.

Su relevancia actual radica en la ausencia previa de versiones NVFP4, MXFP4 o FP8 publicadas de este checkpoint en Hugging Face, lo que convierte a esta entrega en la primera opción cuantizada de bajo consumo para el modelo fusionado. El formato MXFP4 (E2M1 con grupo de 32 y escala de exponente E8M0) permite ejecución W4A4 en Blackwell y W4A16 en Ampere/Hopper con Marlin, así como en ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido Gated DeltaNet + Full Attention (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | No disponible (el recuento del repo está sin verificar; el nombre indica 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; ejemplo de despliegue con `--max-model-len 16384` |
| Tipos de cuantizacion | MXFP4 (`OCP MXFP4`, E2M1, grupo 32, escala E8M0) sobre 200 matrices lineales; módulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 2 shards, 9,15 GB / 8,53 GiB |

## Arquitectura y entrenamiento

El modelo upstream es un VLM híbrido que combina bloques Gated DeltaNet (mecanismo de estado con compuertas y convolución) con capas de atención completa, siguiendo la arquitectura de la familia Qwen3.5. El checkpoint base se ha obtenido mediante fusión de 10 checkpoints de dominio general (model merging), y se ejecuta con la clase `Qwen3_5ForConditionalGeneration`. Incluye encoder de visión (`model.visual.*`) y una cabeza especulativa de decodificación MTP (`mtp.*`), y admite entradas de imagen y texto.

En esta variante de IteraCompute, la cuantización se aplica únicamente como weight-only MXFP4 a 200 matrices lineales (3,42 GiB empaquetados). Los 5,11 GiB restantes corresponden a módulos sensibles que mantienen su precisión nativa BF16/FP32: encoder de visión, cabeza MTP, puertas DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`), embeddings, `lm_head` y capas de normalización. La reconstrucción de pesos cuantizados se midió sobre 975 tensores de salida frente a la versión upstream `@4333adf6`, con un SQNR medio de 18,935 dB y mínimo de 18,23 dB (RMSE equivalente del 11,30 %). No se detalla en la ficha el número de tokens de entrenamiento ni el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes y respuesta texto a partir de ellas (pipeline `image-text-to-text`).
- Inferencia multimodal servida con vLLM usando `--dtype bfloat16`.
- Soporte de decodificación especulativa mediante la cabeza MTP incluida y protegida en BF16.
- Compatibilidad con `compressed-tensors` para ejecución MXFP4 (W4A4 en Blackwell, W4A16 Marlin en Ampere/Hopper, ROCm en AMD).
- Fusión de conocimientos de 10 checkpoints de dominio general (el modelo upstream es un merge 10-in-1).
- No se indica en la información disponible soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional multimodal en tarjeta gráfica de consumo: el modelo puede resolver consultas sobre imágenes en una GPU de 8-12 GB gracias a la reducción del 52,6 % en el peso de los ficheros, manteniendo intactos el encoder visual y los módulos críticos.
- Chatbot de atención al cliente con entrada de imagen: se puede desplegar con vLLM (`--max-model-len 16384`) para atender consultas en inglés o chino con capturas, recibos o fotografías como entrada.
- Servicio de descripción automática de imágenes en un pipeline interno: el pipeline `image-text-to-text` permite generar piezas descriptivas o etiquetas largas en aplicaciones de gestión documental.
- Prototipado rápido de aplicaciones VLM sin infraestructura de datacenter: el formato `compressed-tensors` MXFP4 es consumible directamente por vLLM, lo que reduce el tiempo de puesta en marcha en estaciones de trabajo.
- Evaluación comparativa de cuantizaciones FP4 frente a BF16: el SQNR medido por tensor (18,935 dB medio) permite validar la pérdida de fidelidad y decidir si es aceptable para la tarea antes de adoptar MXFP4 en producción.
- Inferencia multilingüe en inglés y chino para aplicaciones de contenido o soporte con público bilingüe.
- Despliegue en AMD ROCm o en GPUs Ampere/Hopper con W4A16: el formato está diseñado para funcionar también en estos objetivos, no solo en Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. El `model-index` del autor está vacío (`results: []`) y la propia ficha indica que la evaluación se limita a SQNR de reconstrucción offline, integridad estructural y ausencia de NaN/Inf.

| Metrica declarada | Valor |
|---|---|
| SQNR medio de reconstruccion | 18,935 dB |
| SQNR minimo | 18,23 dB |
| RMSE equivalente | 11,30 % |
| Tensores evaluados | 975 |
| Referencia upstream | inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1@4333adf6 |

## Requisitos de hardware

- Peso de ficheros: 8,53 GiB (9,15 GB) en 2 shards, frente a 17,98 GiB en BF16.
- VRAM objetivo: una única GPU de consumo de 8-12 GB; en el ejemplo de vLLM se recomienda `--gpu-memory-utilization 0.90`.
- GPU compatibles: Blackwell para W4A4, Ampere/Hopper con Marlin para W4A16, AMD ROCm.
- Caben en GPU de consumo: el propio autor indica 8-12 GB como objetivo mínimo; queda fuera el detalle de modelos concretos.
- Opciones de despliegue: vLLM (>=0.8.5) con `compressed-tensors` y `transformers>=4.53.0`, según la ficha.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1-MXFP4 | Sin verificar; el nombre indica 9B | No disponible | MXFP4 | Apache-2.0 | HF: IteraCompute |
| Uni-Merge-Qwen3.5-9B-General-10in1 (BF16) | 9B (nombre) | No disponible | Ninguna (BF16, 17,98 GiB) | Apache-2.0 | HF: inclusionAI |
| Uni-Merge-Qwen3.5-9B-General-10in1-NVFP4 | 9B (nombre) | No disponible | NVFP4 | Apache-2.0 | HF: IteraCompute |

No hay datos de benchmarks que permitan comparar rendimiento entre estas variantes. La diferencia documentada es estrictamente de peso y formato: BF16 ocupa 17,98 GiB, MXFP4 8,53 GiB, y la variante NVFP4 se ofrece como edición paralela en la colección de IteraCompute.

## Limitaciones y advertencias

- No hay evaluación de tareas downstream: el autor advierte explícitamente de que no reclama ningún resultado en leaderboards y recomienda evaluar en el hardware y la carga de trabajo propios antes de usar en producción.
- La cuantización introduce pérdida de fidelidad: SQNR medio de 18,935 dB y mínimo de 18,23 dB; el RMSE medido es del 11,30 %, lo que puede afectar a tareas que exijan precisión numérica fina.
- Idiomas limitados: solo inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- Requiere stack específico: `vllm>=0.8.5`, `transformers>=4.53.0` y `compressed-tensors`; no se menciona compatibilidad con llama.cpp, Ollama o TGI en la ficha.
- El modelo es una fusión (merge) de 10 checkpoints: las características de entrenamiento y alineación del resultado no están documentadas en la ficha.
- Riesgo de alucinación y sesgos: no se pueden cuantificar con los datos disponibles, pero aplican los habituales de modelos VLM de 9B, especialmente en descripciones de imagen.
- Licencia Apache-2.0: permite uso comercial con atribución; se hereda del upstream y no se documentan restricciones adicionales.
- Recuento de parámetros sin verificar: la ficha de Hugging Face advierte de que el conteo del repo no es fiable; no debe inferirse VRAM del recuento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-9B-General-10in1-MXFP4
- Modelo upstream: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Edición NVFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-9B-General-10in1-NVFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Colección de modelos FP4 y FP8: https://huggingface.co/IteraCompute/collections
- Plataforma de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio de `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
