# hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW

## Resumen
DeepSeek-V4.1-Flash-1214-HTR-1.65BPW es una cuantización mixta comunitaria del modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el autor hstolte el 19 de diciembre de 2026. El checkpoint mantiene las 549 mil millones de parámetros del modelo base completo y comprime el almacenamiento a 1,65 bits por peso en promedio, con 114,45 GiB de pesos totales, de modo que cabe en una única APU AMD Strix Halo con 128 GB de memoria unificada (Radeon 8060s, arquitectura gfx1151, RDNA 24).
La propuesta técnica es un formato HTR-W1.1 con precisión asimétrica: el backbone denso usa K5/K4, los 14 niveles MoE con mayor curvatura de Fisher (L01, L23, L27, L29-L39) se refuerzan con esquemas K1.75 y K3.00, y los otros 26 niveles son idénticos byte a byte a la variante de 1.55 bpw. Incorpora además un borrador DSpark-5 y un módulo Engram de 196,6 mil millones de parámetros empaquetado en 1.024 MiB en NVMe.
La relevancia abierta es notable: según la model card, ocupa el primer puesto en la clasificación QuantMark entre todos los modelos de 1,75 bpw o menos (81,88 % de Top-1 exacto y KL fp64 de 0,2160), con un ahorro de 84,4 GiB frente a SAGE REXL3 1.55. No obstante, el checkpoint exige su propio runtime C++20, HTR-Loom-Serve-DeepSeek, y no se carga con llama.cpp, vLLM ni Transformers.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) del modelo DeepSeek-V4.1-Flash-1214 con decodificación especulativa DSpark-5 y módulo Engram |
| Parametros totales | 549B (más 196,6B en Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), con caché de prefijo KV en RAM y en NVMe (32 GiB Tier-2) |
| Tipos de cuantizacion | HTR-W1.1 a 1,65 bpw promedio; backbone denso K5/K4; niveles calientes K1.75 (k4=7) y K3.00 (k4=12); empaquetado Wave32-SoA |
| Idiomas soportados | en, zh, multilingual (según la model card; el campo de idiomas de la ficha de Hugging Face está vacío) |
| Licencia | MIT |
| Formato de pesos | safetensors HTR-W1.1 empaquetados (no GGUF, no BF16/FP8 estándar) |

## Arquitectura y entrenamiento
Se trata de una cuantización posterior al entrenamiento (PTQ) de tipo mixto con asignación guiada por Fisher sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. El autor mantiene la calibración exacta de la variante de 1,55 bpw, el mismo backbone denso K5/K4, el mismo borrador DSpark-5 y el mismo Engram en `lm4` sobre NVMe, e intensifica únicamente los 14 niveles MoE enrutados de mayor curvatura de Fisher. En esos niveles calientes se aplica un plan asimétrico: media de `w13` en K1.59 y de `w2` en K2.37, introduciendo cuantización de cuarto de bit K1.75 (`k4=7`) en `w13` y `w2`, y K3.00 (`k4=12`) en la proyección `w2`.
Los kernels nativos k4=7 (21 operaciones) y k4=12 (29 operaciones con `v_perm_b32`) en Wave32-SoA sobre gfx1151 no presentan regresiones de ocupación de VGPR (`qraw_c128=96V`, `w1w3_c256_w32=96V`, `soa_moe_gemv=95V`, `soa_moe_dedup=192V`, 0 spills) y añaden solo entre el 1,7 % y el 6,7 % de latencia bruta por paso frente a 1,55 bpw. La decodificación especulativa DSpark-5 aplica un esquema Dynamic Tree-Shrink.
En cuanto a los datos de entrenamiento originales del modelo base (tokens, composición, RLHF/DPO), no están disponibles en la información proporcionada. El sistema se complementa con componentes de memoria e inferencia eficiente: caché de embeddings `EmbedRowCache` Top-8K de 96 MiB en RAM caliente, indexador por trozos de 128 MiB, RoPE FP64 sin tablas y un cache de prefijo KV de 256 MiB en RAM más 32 GiB en NVMe con `O_DIRECT`.

## Capacidades
- Generación de texto y razonamiento en modo conversacional (pipeline `image-text-to-text`).
- Capacidad multimodal de entrada imagen-y-texto según la etiqueta del pipeline.
- Tool calling y function calling con el formato `|DSML|`, soportado por el runtime con endpoints HTTP/SSE compatibles con OpenAI y Anthropic.
- Razonamiento multi-paso y uso en agentes a través del bucle de llamadas a herramientas y contexto de 1M tokens.
- Capacidades multilingües, explícitamente en inglés, chino y adicionales no especificadas.
- Decodificación especulativa con DSpark-5 Dynamic Tree-Shrink para acelerar la generación.
- Engram: módulo de memoria/recuperación de 196,6B de parámetros con caché W-TinyLFU de 6,15 millones de filas.
- Ventana de 1M tokens con dos slots simultáneos y reconstrucción de contexto de prefijo en disco.

## Casos de uso
- Atención al cliente automatizada: con 1M de tokens de contexto y dos slots de sesión, el modelo puede mantener conversaciones multi-turno muy largas con historial completo y recuperación de documentos de soporte sin pérdida de contexto.
- Generación de código en producción: la model card reporta 95,73 % en HumanEval+ y soporte `|DSML|`; puede integrarse en pipelines de revisión o generación de código mediante los endpoints compatibles con OpenAI del runtime HTR-Loom-Serve-DeepSeek.
- Agentes autónomos con herramientas: la combinación de tool calling, razonamiento multi-paso y 91/100 en ToolEval Standard-69 lo hace adecuado para agentes que encadenan llamadas a API.
- Procesamiento de documentos extensos en lenguas europeas y chinas: el contexto de 1M permite análisis de contratos, informes o repositorios completos en una única pasada.
- Inferencia local en equipos de escritorio con GPU integrada AMD Strix Halo: el checkpoint cabe completamente en 128 GB de memoria unificada, permitiendo despliegues en el hogar u oficina sin GPUs discretas.
- Tareas de agente de terminal o automatización de CLI: al obtener 75,0 % en Terminal-Bench 2.1 S1, puede usarse como motor de agentes de shell en entornos acotados.
- Investigación en cuantización y roca experimental: el runtime y las comparativas públicas permiten reproducir experimentos de cuantización a muy baja precisión y validar metodologías de asignación por Fisher.

## Benchmarks y rendimiento
| Benchmark | Resultado | Comparación |
|---|---|---|
| QuantMark Top-1 exacto (fp64) | 81,88 % | SAGE REXL3 1.55: 81,74 % |
| QuantMark KL fp64 | 0,2160 | SAGE REXL3 1.55: 0,2225 |
| KLD4 KL de 6 dominios (reducción relativa) | −11,0 % frente a HTR 1.55; −35,5 % frente a SAGE-REXL3 1.55; −42,6 % frente a Mia EXL3 1.55; −50,4 % frente a tekosML EXL3 1.60 | — |
| HumanEval+ | 95,73 % (157/164) | — |
| AA-LCR | 84,0 % (84/100, 0 bucles) | — |
| Terminal-Bench 2.1 S1 | 75,0 % (6/8) | — |
| ToolEval Standard-69 | 91/100 | — |
| Throughput de generación (1M ctx, HTTP, codegen Python) | 42,0 tok/s greedy; 40,2 tok/s con T=1.0 en 8 prompts E2E; 52,7 tok/s en el mejor ciclo | — |
| Prefill a 4K con Engram activado | 1.181 tok/s | — |

El posicionamiento declarado es el número 1 de QuantMark entre modelos de 1,75 bpw o menos y el número 3 de 46 en Fidelity % / GiB.

## Requisitos de hardware
- VRAM/memoria: 114,45 GiB de pesos totales, de los cuales 112,27 GiB son slabs de GPU y 96 MiB de caché de embeddings en RAM; el Engram de 103 GiB `lm4` reside en NVMe.
- GPU objetivo: AMD Strix Halo con 128 GB de memoria unificada y Radeon 8060s (arquitectura gfx1151, RDNA 24). No hay datos de ejecución en NVIDIA (A100, H100, RTX 4090) en la información disponible.
- ¿Cabe en GPU de consumo? Sí, en equipos con APU Strix Halo de 128 GB; no está documentado para tarjetas gráficas discretas de consumo.
- Despliegue: el runtime obligatorio es HTR-Loom-Serve-DeepSeek (C++20, commit f5534b5 o posterior), con servidores HTTP/SSE compatibles con OpenAI y Anthropic. No carga en llama.cpp, vLLM ni Transformers. No requiere Docker ni PyTorch.
- Latencia y arranque: arranque completo con 1M de contexto × 2 slots y DSpark-5 en 28,9 s, con unos 3,2 GiB de `MemAvailable` libre. Latencia bruta por paso de los kernels k4=7/k4=12 un 1,7 %–6,7 % superior a la variante de 1,55 bpw.
- Almacenamiento: el repo pesa 276 GB; se recomienda NVMe para el Tier-2 KV (32 GiB) y el Engram (103 GiB).

## Comparativa con modelos similares
| Modelo | bpw / tamaño en disco | Contexto | Rendimiento QuantMark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTR 1.65 bpw (este) | 1,65 bpw / 114,45 GiB | 1M | 81,88 % Top-1, 0,2160 KL | MIT | Hugging Face + runtime propio |
| HTR 1.55 bpw | 1,55 bpw / ~112 GiB | 1M | inferior en KLD4 (−11 % este) | MIT | Hugging Face |
| SAGE REXL3 1.55 | 298,3 GiB | no disponible | 81,74 % Top-1, 0,2225 KL | no disponible | no disponible |
| Mia EXL3 1.55 | no disponible | no disponible | inferior en KLD4 (−42,6 % este) | no disponible | no disponible |
| tekosML EXL3 1.60 | no disponible | no disponible | inferior en KLD4 (−50,4 % este) | no disponible | no disponible |

El modelo base sin cuantizar (DeepSeek-V4.1-Flash-1214) se distribuye en Hugging Face por deepseek-ai, pero sus specs completas de tamaño y licencia no están en la información proporcionada.

## Limitaciones y advertencias
- El checkpoint solo puede servirse con el runtime específico HTR-Loom-Serve-DeepSeek; no es compatible con llama.cpp, vLLM, TGI ni Transformers.
- Formato experimental: HTR-W1.1 no es un estándar consolidado; requiere validación propia antes de uso en producción.
- Licencia MIT declarada, aunque el modelo base puede tener condiciones adicionales no especificadas en la información disponible; conviene revisar la ficha del modelo original antes de uso comercial.
- La cuantización a 1,65 bpw implica pérdida de fidelidad frente al original; los benchmarks miden divergencia respecto a fp64, no calidad absoluta en tareas abiertas.
- Riesgo de alucinación inherente a los modelos MoE de generación; no hay tasas reportadas.
- Idiomas: la ficha de HF no enumera idiomas y la model card solo cita en, zh y "multilingual"; no se garantiza un rendimiento equilibrado fuera de inglés y chino.
- Hardware restringido: los datos de rendimiento se han medido exclusivamente en gfx1151 (Strix Halo); su comportamiento en NVIDIA u otras arquitecturas no está documentado.
- La memoria unificada compartida con CPU y el uso intensivo de NVMe para KV y Engram pueden degradar el rendimiento si el sistema operativo compite por memoria.
- No se han publicado datos sobre sesgos, seguridad o filtrado de contenido del modelo base en la información disponible.

## Enlaces
- Checkpoint en Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime HTR-Loom-Serve-DeepSeek: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Commit de referencia del runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/commit/f5534b5
- Comparativas QuantMark y KLD4 (46 modelos): https://github.com/HawgAuto/DeepSeek-1214-HTR-Quant-Comparisons
- Leaderboard QuantMark: https://github.com/kindlingai/quantmark
- PR de QuantMark con este modelo: https://github.com/kindlingai/quantmark/pull/22
- Variante 1.55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
