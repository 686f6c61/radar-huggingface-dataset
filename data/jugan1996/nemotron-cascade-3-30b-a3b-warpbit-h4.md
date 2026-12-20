# Jugan1996/Nemotron-Cascade-3-30B-A3B-WarpBit-H4

## Resumen

Nemotron-Cascade-3-30B-A3B-WarpBit-H4 es una cuantización de 4 bits del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Jugan1996 mediante la herramienta WarpBit v0.9. El modelo base es un híbrido Mamba-2 + Attention con arquitectura MoE de 128 expertos, 31.400 millones de parámetros totales y aproximadamente 3.200 millones activos, con una ventana de contexto de 1 millón de tokens. La cuantización reduce el peso en disco a 17,48 GiB y el pico de VRAM en decodificación a 17,726 GiB, lo que permite ejecutar el modelo en GPU de 24 GB como la NVIDIA L4 o la RTX 4090.

La propuesta principal de esta edición es ofrecer una cuantización H4 (4,125 bits por peso) únicamente sobre los expertos MoE enrutados y el `lm_head`, manteniendo el backbone (Mamba-2, atención, expertos compartidos, normas y routers) en BF16/FP32 sin pérdida. El repositorio incluye kernels CUDA/HIP fusionados para Mamba-2, GQA NoPE y MoE top-6, con soporte para NVIDIA CUDA, AMD ROCm/HIP y Hygon DCU, además de un SDK nativo comercial para aceleradores domésticos. En L4 con `B=1` y CUDA Graph de 52 capas declara 58,33 tok/s, con paridad bit a bit de 20/20 tokens frente a la referencia de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Attention (GQA NoPE) + MoE de 128 expertos |
| Parámetros totales | 31,4 B (aprox.) |
| Parámetros activos | ~3,2 B (aprox.) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | WarpBit H4 (4,125 b/w) en expertos MoE enrutados y `lm_head`; backbone en BF16/FP32; embeddings en Q4 con almacenamiento en host |
| Idiomas soportados | No disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | Safetensors (bundle de 17,48 GiB) |
| Librería | warpbit |
| Tamaño del repositorio | 18,8 GB |
| Backends soportados | CUDA (`sm_75`–`sm_120`), ROCm/HIP (`gfx1100/1101/1200/1201/90a/942`), Hygon DCU (`gfx926/928/936`), SDK nativo comercial para Ascend 910B2, MetaX, Iluvatar, Moore Threads y Enflame |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 52 capas que combina 23 capas Mamba-2, 6 capas de atención con GQA NoPE, 23 expertos compartidos y una capa MoE con 128 expertos enrutados por capa (top-6 en inferencia). Los expertos enrutados concentran 29,37 B de parámetros, el 93,5 % del total. El contexto declarado alcanza 1.000.000 de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

La cuantización WarpBit v0.9 H4 aplica 4,125 bits por peso con `Rand-Sign H_128`, búsqueda en rejilla de 13 ratios y un SQNR de 19,92 dB en los expertos enrutados; el `lm_head` se cuantiza en H4 con 19,91 dB. Las embeddings (`131.072 × 2.688`) usan Q4 con almacenamiento en memoria fijada del host, sin ocupar VRAM. Los kernels fusionados (`csrc/nemotron_fast_kernels.cu`, `csrc/f2_256s_dualpipe.cu`, `csrc/h4_kernels.cu`) implementan Mamba-2 en paso `B=1` (unos 24–25 µs por capa, con `cos = 1.000000`), router top-6, MoE con kernel Marlin `hfma2` y GQA NoPE con KV estática, todo capturado en un único `torch.cuda.CUDAGraph` de 52 capas. El repositorio parchea además cuatro errores del fallback en PyTorch de `modeling_nemotron_h.py` (importación de `rmsnorm_fn`, broadcast 6D de 8 GiB y `B.repeat()`, bug de `.device` en `HybridMambaAttentionDynamicCache` y falta de reenvío de `past_key_value`).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con etiquetas think en el modelo base.
- Programación agéntica: el tag `agentic-coding` indica orientación a tareas de código con agentes.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de la cuantización).
- Razonamiento de contexto largo gracias a la ventana de 1.000.000 de tokens.
- Capacidades multilingües: no disponible.
- Sin capacidades de visión ni audio declaradas.
- Ejecución en GPU de consumo de 24 GB y en GPU de datacenter, con paridad bit a bit frente a la referencia de Hugging Face (20/20 tokens).

## Casos de uso

- Asistente de código agéntico en estación de trabajo: con 17,7 GiB de pico en VRAM cabe en una RTX 4090 o RTX 3090 de 24 GB, permitiendo ejecutar un modelo de 31,4 B con razonamiento y tool calling en local sin depender de la nube.
- Análisis de repositorios completos: la ventana de 1.000.000 de tokens permite cargar árboles de código extensos o documentación completa en una sola pasada para tareas de revisión, resumen o búsqueda semántica.
- Atención al cliente multi-turno: el contexto largo y la arquitectura híbrida Mamba-2 reducen el coste de memoria del historial frente a atención completa, útil en conversaciones largas con recuperación de documentos.
- Despliegue en servidores con GPU L4 o A10G: con 58,33 tok/s en L4 `B=1` y 17,7 GiB de VRAM, es viable servir el modelo en instancias cloud de 24 GB con un solo usuario concurrente por GPU.
- Portabilidad a hardware AMD y Hygon: los kernels HIP permiten desplegar en RX 7900 XTX (24 GB), MI250X o MI300X sin recompilar `mamba-ssm`, útil en entornos con flotas mixtas.
- Evaluación e investigación de cuantización: el repositorio incluye logs de benchmark (`warpbit_benchmark_l4.json`) y comparación con la edición T2.5 de 12 GB, lo que facilita reproducir estudios de calidad frente a velocidad.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la ejecución local permiten integrar el modelo en revisiones automáticas sin enviar código a servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor en NVIDIA L4 24 GB (`sm_89`), mismo harness:

| Métrica | WarpBit-H4 (24 GB) | WarpBit-T2.5 (12 GB) |
|---|---:|---:|
| Pesos en disco | 17,48 GiB | 10,72 GiB |
| VRAM estática cargada | 17,365 GiB | 10,611 GiB |
| Pico de VRAM en decodificación (grafo 52 capas) | 17,726 GiB | 10,899 GiB |
| Tiempo de carga en frío (L4) | 11,31 s | 9,21 s |
| Velocidad L4 `B=1` (CUDA Graph 52 capas) | 58,33 tok/s (57,96 sostenido) | 114,45 tok/s (112,50 sostenido) |
| Baseline L4 `B=1` (PyTorch sin grafo) | 13,28 tok/s | 13,16 tok/s |
| Perplejidad WikiText-2 (test) | 9,2635 | 12,0153 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor declara paridad bit a bit de 20/20 tokens frente a la referencia de Hugging Face y un 69,2 % de ancho de banda HBM de la L4 en la edición H4.

## Requisitos de hardware

- VRAM estimada: 17,365 GiB estática y 17,726 GiB de pico en decodificación con grafo de 52 capas; las embeddings residen en host (0,00 GiB de VRAM).
- GPU recomendadas: NVIDIA L4, RTX 3090, RTX 4090, RTX 5090, A10G, A100 y H100; AMD RX 7900 XTX (24 GB), W7900D (48 GB), MI250X y MI300X; Hygon DCU `gfx926/928/936`.
- GPU de consumo: sí, en cualquier GPU con al menos 24 GB de VRAM (RTX 3090/4090/5090). Para 12 GB existe la edición hermana WarpBit-T2.5 (10,899 GiB de pico).
- Opciones de despliegue: runtime propio `warpbit` con compilación mediante `warpbit build`, `bash csrc/build.sh` para CUDA y `bash csrc/build_hip.sh` para ROCm/HIP; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 58,33 tok/s en L4 `B=1` con CUDA Graph (57,96 tok/s sostenido en 256 tokens); 13,28 tok/s como baseline sin grafo; 24–25 µs por capa en el paso Mamba-2 fusionado.
- Multi-GPU: el tag `multi-gpu` está presente, aunque no se detalla la estrategia de paralelismo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-WarpBit-H4 | 31,4 B totales / ~3,2 B activos | 1.000.000 | H4, 17,726 GiB de pico | nvidia-open-model-license | Hugging Face (Jugan1996) |
| Nemotron-Cascade-3-30B-A3B-WarpBit-T2.5 | 31,4 B totales / ~3,2 B activos | 1.000.000 | T2.5, 10,899 GiB de pico | nvidia-open-model-license | Hugging Face (Jugan1996) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,4 B totales / ~3,2 B activos | 1.000.000 | BF16 sin cuantizar | nvidia-open-model-license | Hugging Face (NVIDIA) |

La edición T2.5 sacrifica calidad (perplejidad WikiText-2 de 12,0153 frente a 9,2635) a cambio de 114,45 tok/s y 10,9 GiB de VRAM. El modelo base sin cuantizar ofrece la referencia de calidad pero no cabe en GPU de 24 GB en BF16. No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización H4 introduce pérdida en los expertos MoE enrutados (SQNR de 19,92 dB) y en el `lm_head` (19,91 dB); la perplejidad WikiText-2 sube a 9,2635, sin dato de referencia del modelo base para cuantificar la degradación.
- El repositorio depende de código personalizado (`custom_code`, librería `warpbit`) y de kernels compilados manualmente; no es un despliegue estándar de transformers y requiere compilar `csrc/build.sh` o `csrc/build_hip.sh`.
- Los parches aplicados a `modeling_nemotron_h.py` indican errores conocidos en el fallback de PyTorch de NVIDIA; usar una versión distinta del código base puede reintroducirlos.
- El modelo base está orientado a programación agéntica y razonamiento; no se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia `nvidia-open-model-license` impone condiciones adicionales al uso comercial; debe revisarse antes de desplegar en producción.
- El autor es un usuario individual (Jugan1996) y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa independiente de los benchmarks declarados.
- El soporte para aceleradores domésticos (Ascend 910B2, MetaX, Iluvatar, Moore Threads, Enflame) se ofrece mediante un SDK nativo comercial, no incluido en el repositorio abierto.
- El tamaño del repo (18,8 GB) y la carga en frío de 11,31 s en L4 implican requisitos de almacenamiento y tiempos de arranque relevantes en entornos efímeros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jugan1996/Nemotron-Cascade-3-30B-A3B-WarpBit-H4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Edición hermana T2.5: https://huggingface.co/Jugan1996/Nemotron-Cascade-3-30B-A3B-WarpBit-T2.5
- Logs de benchmark: `warpbit_benchmark_l4.json` dentro del repositorio
