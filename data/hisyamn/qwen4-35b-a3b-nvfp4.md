# HisyamN/Qwen4-35B-A3B-NVFP4

## Resumen

HisyamN/Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado en precisión mixta (NVFP4 + MXFP8 + FP8) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario HisyamN. El objetivo es doble: reducir la huella de memoria del modelo base BF16 hasta unos 41,27 GiB en disco (9 shards de safetensors) y habilitar inferencia nativa con kernels de cuantización de NVIDIA Blackwell (SM121) en vLLM estándar, sin parches ni kernels personalizados.

El modelo base es un transformer híbrido tipo MoE con atención lineal Gated DeltaNet y atención completa QSA, además de una capa de predicción multi-token (MTP) para decodificación especulativa, y una torre de visión que lo convierte en un modelo image-text-to-text. La cuantización mantiene en BF16 las partes sensibles (lm_head, embed_tokens, router gates, hyper-connections, indexers y toda la torre visual), mientras que cuantiza los 40 bloques de expertos enrutados a NVFP4 W4A4, los expertos compartidos, las proyecciones de atención y la capa MTP a MXFP8, y la tabla PLE/Engram a FP8 E4M3.

Su relevancia actual radica en que permite desplegar un modelo multimodal de gran tamaño en hardware consumer de gama alta y estaciones Blackwell (DGX Spark GB10, RTX 50-series, B200), con una caché KV que alcanza los 3.125.421 tokens en una única DGX Spark de 128 GB, lo que equivale a 11,92 veces el contexto completo de 262K. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal Gated DeltaNet (30 capas) y atención completa QSA (10 capas), capa MTP y torre de visión |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 262K tokens (contexto completo del modelo base; la caché KV soporta hasta 3.125.421 tokens en DGX Spark de 128 GB) |
| Tipos de cuantización | NVFP4 W4A4 (group_size=16), MXFP8 (group_size=32), FP8 E4M3 (tabla PLE/Engram), BF16 para capas sensibles |
| Idiomas soportados | en, ms, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (9 shards), compatible con vLLM (`modelopt_mixed`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 40 capas de tipo MoE con expertos enrutados y expertos compartidos siempre activos, junto con 30 capas de atención lineal Gated DeltaNet y 10 capas de atención completa QSA. Incluye una capa de predicción multi-token (MTP) para decodificación especulativa y una torre de visión que habilita la modalidad image-text-to-text. La cuantización de este checkpoint se realizó mediante un script PTQ personalizado en PyTorch/CUDA que escribe tensores y esquemas compatibles con ModelOpt directamente, sin importar `nvidia-modelopt` en tiempo de ejecución; el campo `producer` en `hf_quant_config.json` se conserva para compatibilidad con el cargador `modelopt_mixed` de vLLM.

La calibración se realizó capa por capa sobre 512 × 1024 = 524.288 tokens, con una composición del 35% English Wikipedia + FineWeb-Edu, 25% código, 20% Bahasa Melayu y 20% de estrés OOD (GSM8K, UltraChat, JSON, LaTeX, logs, Unicode). Se aplicaron escalas de activación por capa (layer-max) y escalas calibradas de caché KV en FP8. La tabla PLE/Engram se cuantizó a FP8 E4M3 con escala global BF16, reduciéndola de 38,2 GiB a 19,1 GiB. Las capas de router, hyper-connections, `embed_tokens`, `lm_head`, la torre visual y los indexers de atención se mantienen en BF16 idénticos al modelo fuente. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multilingüe (inglés, malayo y otros idiomas).
- Procesamiento multimodal image-text-to-text gracias a la torre de visión conservada en BF16.
- Generación de código, con rendimiento medido en el checkpoint (86–87,9 tok/s de mediana en generación de código).
- Razonamiento matemático y tareas de tipo GSM8K (incluidas en el corpus de calibración).
- Decodificación especulativa mediante la capa MTP cuantizada, que acelera la generación.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información proporcionada.
- Modo thinking: no confirmado en la información proporcionada.
- Capacidad de contexto largo: hasta 262K tokens nativos, con caché KV ampliable a más de 3,1M de tokens en hardware de 128 GB.

## Casos de uso

- Despliegue en DGX Spark GB10: el checkpoint está optimizado para SM121 y cabe en 128 GB de memoria unificada con unos 45,1 GiB de memoria residente total, lo que permite ejecutar el modelo completo con vLLM estándar y dejar unos 29 GiB de RAM de host libres.
- Inferencia multimodal en estaciones Blackwell: al conservar la torre visual en BF16, se puede usar para tareas de image-text-to-text (descripción de imágenes, VQA, extracción de información de documentos escaneados) en RTX 50-series o B200.
- Generación de código en producción: con 86–87,9 tok/s de mediana y hasta 91,3 tok/s de pico en generación de código, es adecuado para asistentes de programación y pipelines de CI/CD que requieran baja latencia.
- Servicio de chat multilingüe con contexto largo: la caché KV de 3.125.421 tokens permite gestionar conversaciones multi-turno muy extensas o analizar corpus documentales completos sin truncamiento.
- Procesamiento por lotes de alto rendimiento: el prefill en frío alcanza hasta 7.031 tok/s, lo que lo hace apto para indexación, resumen y clasificación de grandes volúmenes de texto.
- Despliegue en malayo (Bahasa Melayu): el corpus de calibración incluye un 20% de malayo y el modelo base soporta `ms`, por lo que es utilizable en aplicaciones para ese idioma, con la advertencia de filtrado CJK.
- Prototipado e investigación en hardware consumer: al caber en una única GPU Blackwell de gama alta con cuantización NVFP4/MXFP8, permite experimentar con un MoE multimodal de 56,8B parámetros sin clústeres multi-GPU.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento (throughput) y perplejidad, no de benchmarks estándar tipo MMLU o HumanEval.

| Métrica | Resultado |
|---|---|
| Throughput agregado a 16 streams (código) | 407–415 tok/s |
| Generación de código, mediana | 86–87,9 tok/s |
| Generación de código, pico | 90,4–91,3 tok/s |
| Prefill en frío | hasta 7.031 tok/s |
| Prefill a 52K | 6.832–6.882 tok/s |
| Perplejidad en código (vs local-inference-lab) | 1,7820 vs 1,7820 (+0,00% a +0,03%) |
| Perplejidad en malayo | 11,2186–11,3087 vs 11,1968 (+0,19%–1,00%) |
| Perplejidad en inglés | 5,0924–5,0967 vs 5,0475 (+0,89%–0,97%) |
| Huella en disco | 41,27 GiB (9 shards) |
| Memoria residente total | ~45,1 GiB |
| Caché KV en DGX Spark 128 GB (utilización 0,72) | 3.125.421 tokens (11,92× contexto de 262K) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~45,1 GiB de memoria residente total para el checkpoint cuantizado; en disco ocupa 41,27 GiB.
- GPU recomendadas: NVIDIA DGX Spark GB10 (SM121), RTX 50-series, B200. Los kernels NVFP4 y MXFP8 requieren arquitectura Blackwell.
- Cabe en GPU consumer: sí, en GPUs Blackwell de gama alta con suficiente memoria (RTX 50-series con 24 GB o más no bastan para los 45 GiB residentes; se requiere una GPU de 48 GB o más, o memoria unificada como la DGX Spark de 128 GB).
- Opciones de despliegue: vLLM estándar con `--quantization modelopt_mixed` (imagen `vllm/vllm-openai:qwen4-arm64-cu132`); no se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 86–87,9 tok/s de mediana y 90,4–91,3 tok/s de pico en generación de código; 407–415 tok/s agregados a 16 streams; prefill en frío de hasta 7.031 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HisyamN/Qwen4-35B-A3B-NVFP4 | 56,8B (3B activos según nombre) | 262K | NVFP4 + MXFP8 + FP8 | Apache 2.0 | Hugging Face, vLLM |
| local-inference-lab/Qwen4-35B-A3B-NVFP4 | mismo base | 262K | NVFP4 (shared_expert y MTP en BF16) | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | 262K | BF16 | Apache 2.0 | Hugging Face |

Frente a local-inference-lab, este checkpoint cuantiza también los 40 bloques `shared_expert` y la capa `mtp.layers.0`, reduce la huella y mejora el throughput de ×3 a ×16 en código y prefill, con perplejidad prácticamente idéntica. Frente al modelo base BF16, ofrece una reducción de memoria de aproximadamente 4× (de ~113 GiB teóricos a 41,27 GiB en disco) con pérdida de calidad medida por debajo del 1% en perplejidad.

## Limitaciones y advertencias

- Fuga de caracteres CJK: como el modelo base, las respuestas informales en malayo pueden incluir ocasionalmente caracteres chinos (5/120 respuestas sin filtro en v2, frente a 10/120 en local-inference-lab). Para despliegues en malayo o solo inglés, se recomienda activar `BLOCK_CJK=1` en la receta de DGX Spark, que elimina la fuga (0/120) sin coste medible de velocidad.
- Dependencia de hardware Blackwell: los kernels NVFP4 y MXFP8 requieren SM121 o superior; no es desplegable en GPUs Ampere o Hopper sin fallback a BF16.
- Requiere vLLM con soporte `modelopt_mixed`; no se documentan alternativas como llama.cpp u Ollama.
- La cuantización se generó con un script PTQ personalizado que no importa `nvidia-modelopt`; el campo `producer` se conserva solo por compatibilidad, lo que puede generar dudas de reproducibilidad.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos en la información disponible.
- Idiomas: el soporte está centrado en inglés y malayo; el rendimiento en otros idiomas no está medido.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El checkpoint tiene pocas descargas (155) y 0 likes, por lo que la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/HisyamN/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Receta DGX Spark: https://github.com/LowKey88/Qwen4-35B-A3B-NVFP4-DGX-Spark
