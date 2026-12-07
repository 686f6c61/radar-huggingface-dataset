# HisyamN/Qwen4-35B-A3B-NVFP4

## Resumen

HisyamN/Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado de forma mixta (NVFP4 + MXFP8 + FP8) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario HisyamN. Se trata de un PTQ (post-training quantization) calibrado directamente desde la release oficial en BF16, diseñado para ejecutarse en vLLM estándar sobre hardware NVIDIA Blackwell (DGX Spark GB10 / SM121, RTX 50-series, B200). El modelo base es un MoE multimodal con arquitectura híbrida (atención lineal Gated DeltaNet combinada con Full QSA) y capacidades de imagen-texto-a-texto.

La relevancia de esta ficha radica en que resuelve una limitación concreta de las releases NVFP4 previas: en lugar de dejar los 40 bloques `mlp.shared_expert` y la capa draft MTP en BF16, este checkpoint los cuantiza de forma nativa a MXFP8/NVFP4, manteniendo solo routers, hyper-connections, embeddings, `lm_head` y la torre visual en BF16 sin pérdida. El resultado es un footprint de 41,27 GiB en disco que permite alojar hasta 3.134.651 tokens de caché KV en una única DGX Spark de 128 GB.

El modelo conserva la licencia Apache 2.0 del original y declara soporte para inglés, malayo (Bahasa Melayu) y multilingüe. Está pensado para despliegues en producción sobre vLLM con el flag `--quantization modelopt_mixed`, sin kernels personalizados ni parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet (atención lineal) + 10 capas Full QSA, con shared experts y capa MTP (Multi-Token Prediction) |
| Parametros totales | 35B (según denominación del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 262K tokens (contexto completo del base; la caché KV permite 11,96× ese contexto en DGX Spark) |
| Tipos de cuantizacion | NVFP4 W4A4 (group_size=16) para expertos enrutados; MXFP8 (group_size=32) para atención y shared experts; FP8 E4M3 para tabla PLE/Engram; BF16 sin pérdida para visión, lm_head, embed_tokens, routers, hyper-connections e indexers |
| Idiomas soportados | en, ms, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards), 41,27 GiB en disco; 41,84 GiB cargados en VRAM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida con 40 capas, de las cuales 30 son Gated DeltaNet (atención lineal) y 10 son Full QSA (atención completa). Cada capa contiene 256 expertos enrutados más un shared expert siempre activo, y se añade una capa MTP (Multi-Token Prediction) para decodificación especulativa. Esta combinación busca equilibrar eficiencia en contextos largos (atención lineal) con capacidad expresiva (atención completa en capas seleccionadas).

El proceso de cuantización de HisyamN es un PTQ calibrado capa por capa sobre 128 secuencias de 512 tokens (65.536 tokens totales), con una composición del 40% inglés (incluyendo razonamiento y JSON), 30% código y 30% Bahasa Melayu. Se alcanzó una cobertura de 249–256 de 256 expertos enrutados por capa. La innovación técnica principal es la cuantización nativa de los shared experts y de la capa MTP draft (que las releases NVFP4 previas dejaban en BF16), junto con la tabla PLE/Engram a FP8 E4M3 con escala global BF16 (reduciendo de 38,2 GiB a 19,1 GiB). El checkpoint carga 299 capas cuantizadas nativamente sin fallback, usando kernels FlashInfer CUTLASS para NVFP4 y MXFP8.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Generación de código, con calibración específica en un 30% del dataset y throughput medido de 85,8–87,1 tok/s en mediana y 90,7 tok/s en pico.
- Procesamiento de imágenes mediante torre visual mantenida en BF16 sin pérdida.
- Soporte multilingüe: inglés, malayo (Bahasa Melayu) y multilingüe general.
- Decodificación especulativa mediante capa MTP cuantizada, con tasa de aceptación global del 67,5% y hasta 82,1% a concurrencia ×8.
- Capacidad de contexto largo: 262K tokens nativos, con caché KV escalable hasta 3.134.651 tokens en DGX Spark.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en DGX Spark: el checkpoint está optimizado para una única GB10 con 128 GB de memoria unificada, permitiendo servir imagen-texto-a-texto con `--quantization modelopt_mixed` sin kernels personalizados. Es adecuado porque el footprint de 41,84 GiB en VRAM deja ~29 GiB de RAM host libre y habilita una caché KV masiva.
- Generación de código en producción: con 85,8–87,1 tok/s de mediana y 90,7 tok/s de pico en un solo stream, y calibración con 30% de código, encaja en asistentes de programación o pipelines de CI/CD que requieran baja latencia por token.
- Procesamiento de documentos largos con contexto de 262K tokens: la caché KV de 3.134.651 tokens (11,96× el contexto completo) permite mantener múltiples sesiones concurrentes con historiales extensos en un solo nodo, útil para análisis de contratos, informes o bases de código completas.
- Atención al cliente multilingüe (inglés y malayo): el modelo está calibrado específicamente con 30% de Bahasa Melayu, lo que lo hace adecuado para mercados del sudeste asiático donde se requiera conversación multi-turno con contexto largo.
- Servicio de inferencia de alta concurrencia: con 409,0 tok/s agregados a 16 streams concurrentes y 6.983 tok/s en prefill en frío, es viable para APIs con múltiples usuarios simultáneos sobre una sola GPU Blackwell.
- Evaluación e investigación de cuantización: al documentar exhaustivamente el mapa de precisión por capa y comparar contra baseline NVFP4, sirve como referencia para estudiar el impacto de cuantizar shared experts y capas MTP en modelos MoE.
- Prototipado de agentes multimodales con decodificación especulativa: la capa MTP cuantizada con 67,5% de aceptación permite acelerar la generación en flujos de razonamiento multi-paso, aunque el soporte explícito de tool calling no está documentado.

## Benchmarks y rendimiento

Los datos proceden de una única NVIDIA DGX Spark (GB10 / SM121, 128 GB memoria unificada) con vLLM stock (`v0.1.dev26393+gf247de72b`, CUDA 13.2) y flags idénticos entre baseline y checkpoint.

Decode throughput (mediana de 3 ejecuciones, 500 tokens/stream):

| Concurrencia | Baseline NVFP4 (tok/s) | HisyamN NVFP4 (tok/s) | Por stream (tok/s) | TTFT (ms) | Ganancia |
|---|---:|---:|---:|---:|---:|
| ×1 | 68,5 | 70,2 | 71,0 | 85 | +2,5% |
| ×2 | 112,3 | 114,2 | 59,5 | 191 | +1,7% |
| ×3 | 140,8 | 152,3 | 52,3 | 282 | +8,2% |
| ×4 | 174,2 | 182,8 | 48,5 | 255 | +4,9% |
| ×6 | 225,4 | 231,4 | 40,2 | 361 | +2,7% |
| ×8 | 272,8 | 279,7 | 36,4 | 260 | +2,5% |
| ×16 | 396,9 | 409,0 | 26,6 | 278 | +3,0% |

Generación de código (5 prompts × 600 tokens, ×1): mediana 85,8–87,1 tok/s (baseline 83,5–85,3), pico 90,7 tok/s (baseline 86,9). Tasa de aceptación MTP global del 67,5% (37.786 / 55.941 tokens draft), hasta 82,1% a ×8. Prefill en frío: hasta 6.983 tok/s. Paridad de calidad: 22/22 (100%) y 0 fugas de CJK.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 41,84 GiB cargados en VRAM (41,27 GiB en disco, 9 shards safetensors).
- GPU recomendadas: NVIDIA Blackwell — DGX Spark GB10 / SM121, RTX 50-series, B200. Los kernels FlashInfer CUTLASS NVFP4 y MXFP8 requieren SM121.
- Cabe en consumer GPU: sí, en RTX 50-series con suficiente VRAM; en DGX Spark ocupa 41,84 GiB de los 128 GB unificados con `--gpu-memory-utilization 0.72`, dejando ~29 GiB de RAM host libre.
- Opciones de despliegue: vLLM stock (`vllm/vllm-openai:qwen4-arm64-cu132`) con `--quantization modelopt_mixed`, `--kv-cache-dtype fp8`, `--engram-config '{"cpu_offload":false}'`, `--max-num-batched-tokens 8192` y `draft_lm_head_quantization: nvfp4`. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 85 ms a ×1; 70,2 tok/s single-stream en prosa; 409,0 tok/s agregados a ×16; prefill en frío de hasta 6.983 tok/s; caché KV de 3.134.651 tokens (11,96× el contexto de 262K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HisyamN/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | 262K | NVFP4 + MXFP8 + FP8 mixta | Apache 2.0 | Hugging Face (vLLM) |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos | 262K | BF16 | Apache 2.0 | Hugging Face |
| Baseline NVFP4 (shared experts y MTP en BF16) | 35B totales / 3B activos | 262K | NVFP4 con shared experts y MTP en BF16 | no disponible | no disponible |

El checkpoint de HisyamN mejora al baseline NVFP4 en +1,7% a +8,2% de throughput según concurrencia, reduce el TTFT de 98 ms a 85 ms a ×1 y cuantiza 299 capas sin fallback frente a las 40 capas shared expert y la capa MTP que el baseline deja en BF16. No se dispone de datos de benchmarks académicos para comparar calidad frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell (SM121); no es ejecutable en GPUs Ampere, Ada o Hopper con los kernels documentados.
- Depende de una imagen específica de vLLM (`qwen4-arm64-cu132`) y del flag `--quantization modelopt_mixed`; no se documenta compatibilidad con otras versiones o backends.
- La calibración se realizó con solo 65.536 tokens (40% inglés, 30% código, 30% malayo), lo que puede introducir sesgo hacia esos dominios y idiomas.
- El soporte de tool calling, agentes y modo thinking no está documentado en la información disponible; no debe asumirse en producción.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de factualidad ni de sesgos.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen4-35B-A3B.
- El rendimiento medido corresponde a una única DGX Spark; el throughput agregado y la latencia pueden variar en otros entornos.
- La cuantización NVFP4 W4A4 de los expertos enrutados puede degradar la calidad en tareas sensibles a precisión; el autor reporta paridad 22/22 pero no detalla la metodología de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/HisyamN/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- vLLM: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
- Repositorio: no disponible en la información proporcionada
