# adityabhushannagar/Qwen4-0.8B-Dense-Engram-VL-Compat

## Resumen

Qwen4-0.8B-Dense-Engram-VL-Compat es un checkpoint derivado por poda estructural del modelo multimodal Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario adityabhushannagar en Hugging Face. El autor ha reducido el modelo original (55,94B parámetros en formato FP8) a un backbone denso multimodal de 802,74M parámetros más una memoria Engram (PLE) de capa 2 de 512,02M, sumando 1.314,76M de parámetros totales en bf16. La poda conserva el 100 % de la profundidad híbrida original (40 capas: 30 GDN + 10 QSA con residuales gateados de 4 flujos) y mantiene intacta la torre de visión junto con el proyector espacial.

El modelo se presenta como un checkpoint base "zero-shot" tras la poda estructural, antes de la fase de destilación de recuperación (Stage 2 Forward-KL). El autor incluye un notebook de destilación para Colab/Kaggle y scripts de conversión que permiten sincronización bidireccional sin pérdida con el checkpoint hermano. Se distribuye con licencia Apache 2.0 y es compatible con transformers, vLLM, SGLang y llama.cpp sin necesidad de `trust_remote_code` para la arquitectura de texto.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión agresiva MoE-a-denso con preservación de la topología híbrida; por otro, advierte de que el checkpoint no está listo para producción sin un ciclo de destilación previo, ya que no se han publicado resultados de benchmarks tras la poda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (30 capas GatedDeltaNet + 10 capas QSA) con residuales gateados de 4 flujos, torre de visión ViT y memoria Engram (PLE) de capa 2; `model_type: qwen4_moe` con `num_experts=1` (matemática 100 % densa) |
| Parámetros totales | 1.314.755.219 (1.314,76M) |
| Parámetros activos | No aplica: `num_experts=1`, `num_experts_per_tok=1`, enrutamiento `routing_weight == 1.0` (cero dispersión) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos publicados en bf16; el autor menciona compatibilidad con llama.cpp y dimensiones "QK_K=256 friendly", pero no se listan cuantizaciones publicadas (GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura nativa `qwen4_moe` del modelo base Qwen4-35B-A3B, pero con `num_experts=1` y `num_experts_per_tok=1`, lo que convierte el bloque MoE en un SwiGLU denso de 2560 dimensiones (2048 de `moe_intermediate_size` + 512 de `shared_expert_intermediate_size`). La profundidad de texto se mantiene en 40 capas: 30 capas GatedDeltaNet con cabezas QK/V reducidas de 16/32 a 6/12 (`head_dim=128`) y 10 capas QSA con atención GQA reducida de 16/2 a 8/2 (`head_dim=256`), manteniendo el indexador completo y el mRoPE 3D `[11, 11, 10]`. La dimensión oculta baja de 2048 a 768, el vocabulario se mantiene en 248.320 tokens y `embed_tokens`/`lm_head` pasan a estar atados. Los residuales gateados de 4 flujos reducen su rango bajo de 256 a 64.

La torre de visión se poda de 27 a 16 capas (bloques conservados `[0..14, 26]`), con `d=864`, 12 cabezas de dimensión 72 y RoPE axial 2D exacto; el proyector `merger` pasa de `4x1152 -> 4608 -> 2048` a `4x864 -> 3456 -> 768`. La memoria Engram (PLE) se re-pliega mediante SVD de Eckart-Young de rango 48 sobre 666.550 buckets base y 768 dimensiones, con re-folding de hash ponderado por `alpha_t^2` y cobertura del 100 % de buckets activos. La calibración se realizó sobre 25.600 tokens estratificados, 1,5M tokens de corpus hash y 64 imágenes multirresolución, aplicando metodologías HOPE, KRAFTON Raon-1-Nano DO-ACP, SlimQwen, Encode-Address Hybrids y Heterogeneity-Aware ViT Pruning. No se describe una fase de RLHF o DPO; el autor indica explícitamente que el checkpoint es previo a la destilación de recuperación Stage 2.

## Capacidades

- Generación de texto y razonamiento multilingüe heredado del modelo base Qwen4, sujeto a la pérdida de calidad tras la poda (no cuantificada).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`): la torre de visión y el proyector se mantienen funcionales, aunque con 16 capas en lugar de 27.
- Memoria Engram (PLE) de capa 2 con 512M de parámetros para recuperación de conocimiento factual a largo plazo.
- Compatibilidad drop-in con `transformers>=5.26.0`, vLLM, SGLang y llama.cpp sin `trust_remote_code` para la parte de texto.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como punto de partida para estudiar la recuperación de rendimiento tras poda MoE-a-denso mediante la destilación Stage 2 incluida en el notebook `distill_qwen4_0.8b_raon_kd.ipynb`.
- Despliegue en hardware de gama baja para experimentación: con 1,31B parámetros en bf16 (~2,6 GB de pesos), cabe en GPUs consumer de 8 GB y permite validar pipelines multimodales sin infraestructura dedicada.
- Prototipado de asistentes visión-lenguaje: al mantener la torre de visión y el proyector, puede usarse para probar flujos image-text-to-text en entornos de desarrollo antes de migrar a un modelo mayor.
- Reproducción de técnicas de poda: los scripts `convert_dense_compat.py` y la telemetría de calibración permiten reproducir la metodología HOPE/KRAFTON/SlimQwen sobre otros checkpoints Qwen4.
- Evaluación comparativa de checkpoints podados: útil para medir la degradación de perplejidad y benchmarks frente al modelo base Qwen4-35B-A3B antes y después de la destilación.
- Integración en pipelines de CI para validación de arquitecturas híbridas: la compatibilidad con vLLM y llama.cpp permite incluir el modelo en tests automáticos de serving sin `trust_remote_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el checkpoint es la versión "zero-shot" previa a la destilación de recuperación Stage 2, por lo que no se reportan métricas de MMLU, HumanEval, GSM8K ni de evaluación multimodal.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,6 GB solo para pesos, más overhead de activaciones y caché KV (no cuantificado en la información).
- En cuantización de 8 bits: ~1,3 GB de pesos; en 4 bits: ~0,7 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con ≥8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para bf16; A100/H100 no son necesarias para inferencia, pero sí útiles para la fase de destilación Stage 2.
- Cabe en GPU consumer: sí, en todas las RTX con ≥8 GB y en Apple Silicon con ≥8 GB de memoria unificada.
- Opciones de despliegue: transformers (`Qwen4MoeForConditionalGeneration`), vLLM, SGLang, llama.cpp (dimensiones compatibles con `QK_K=256`), Ollama y TGI no confirmados explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-0.8B-Dense-Engram-VL-Compat (este) | 1.314,76M | No disponible | Apache 2.0 | Hugging Face | Poda zero-shot, sin benchmarks |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 55,94B (3B activos aprox.) | No disponible | No disponible en la información | Hugging Face | Modelo original MoE multimodal |
| adityabhushannagar/Qwen4-0.8B-Dense-Engram-VL (hermano) | No disponible | No disponible | Apache 2.0 | Hugging Face | Checkpoint hermano del mismo autor |
| Alternativas de ~1B denso multimodal | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- Checkpoint zero-shot: el autor advierte que es la versión previa a la destilación Stage 2, por lo que el rendimiento downstream (perplejidad, benchmarks) está degradado y no debe usarse en producción sin completar el ciclo de destilación.
- Sin benchmarks publicados: no hay métricas que permitan comparar la calidad real frente al modelo base ni frente a alternativas.
- Sesgos: no documentados en la información disponible; se heredan potencialmente los del modelo base Qwen4-35B-A3B, pero no se detallan.
- Riesgo de alucinación: no cuantificado; la poda agresiva y la ausencia de destilación incrementan previsiblemente la degradación de la fidelidad factual.
- Idiomas soportados: no disponibles; no se confirma el mantenimiento del multilingüismo del modelo base.
- Longitud de contexto: no disponible; la poda de cabezas QK/V y QSA puede haber reducido la ventana efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 podría tener condiciones adicionales no reflejadas en esta ficha.
- Compatibilidad: aunque el autor afirma compatibilidad con vLLM, SGLang y llama.cpp, no se aportan pruebas de serving ni resultados de latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/adityabhushannagar/Qwen4-0.8B-Dense-Engram-VL-Compat
- Checkpoint hermano: https://huggingface.co/adityabhushannagar/Qwen4-0.8B-Dense-Engram-VL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Notebook de destilación: `distill_qwen4_0.8b_raon_kd.ipynb` (incluido en el repositorio)
- Script de conversión: `convert_dense_compat.py` (incluido en el repositorio)
- Papers citados en la model card: arXiv:2609.18916, arXiv:2605.28207, arXiv:2605.08738, arXiv:2611.01909, arXiv:2601.07372, arXiv:2610.35985, arXiv:2610.31646, arXiv:2607.03784
