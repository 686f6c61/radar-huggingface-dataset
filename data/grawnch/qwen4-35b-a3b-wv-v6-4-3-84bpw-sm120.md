# Grawnch/Qwen4-35B-A3B-WV-v6.4-3.84bpw-SM120

## Resumen

Grawnch/Qwen4-35B-A3B-WV-v6.4-3.84bpw-SM120 es una cuantización vectorial de alta fidelidad del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario Grawnch. El objetivo es claro: hacer que un modelo MoE de 56,82B parámetros totales (con torre de visión y tabla de embeddings N-gram) quepa íntegramente en la VRAM de una GPU de consumo de 24 GB o superior, manteniendo la mayor parte de la calidad del modelo original en BF16.

La cuantización emplea el códec propietario WV-v6.4, que combina bancos Lloyd-Max de 8 bancos y cuantización vectorial VQ-4096 sobre las capas MoE enrutadas, logrando 3,844 bits por peso en el núcleo disperso. El resultado son 18,11 GiB de pesos residentes en GPU, con la tabla PLE N-gram de 20,50B parámetros ubicada en SSD mediante O_DIRECT y una caché LRU en RAM de 1 GiB como máximo.

El modelo es relevante porque demuestra que es posible ejecutar un MoE multimodal de casi 57B parámetros en hardware consumer con contexto largo, algo que hasta ahora requería GPUs de centro de datos. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el runtime necesario (wv_runtime) y el formato propietario WV-v6.4 introducen dependencias específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal con atención híbrida (GDN + QSA), torre de visión ViT y MTP de 1 capa |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE N-gram, torre de visión de 27 bloques y MTP nativo de 1 capa) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible (la model card menciona "long context" y headroom de KV-cache, sin cifra concreta) |
| Tipos de cuantizacion | WV-v6.4 a 3,844 bpw en MoE enrutado (WV6_4B38 4,375b + VQ-4096 3,3125b); SWZ8_G32 a 8,5 bpw en núcleo denso y torre de visión; BF16 sin pérdida en mHC, routers, norms, indexadores QSA y embed_tokens; PLE en q8_0 (8,5 bpw) o q4_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato propietario WV-v6.4, requiere wv_runtime) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas y 256 expertos enrutados (32,21B parámetros), complementado por un núcleo denso que combina 30 capas GDN y 10 capas QSA, más SharedExp y lm_head. Incluye una torre de visión de 27 bloques ViT con merger, un MTP nativo de 1 capa para decodificación especulativa y una tabla PLE N-gram de 20,50B parámetros distribuida en 128 shards. El modelo activa 3B parámetros por token, lo que explica su eficiencia en inferencia pese al tamaño total.

La cuantización WV-v6.4 aplica sobre las 40 capas MoE enrutadas una combinación de 128 codecs WV6_4B38 (4,375 bits, banco Lloyd-Max de 8 bancos) y 128 codecs VQ-4096 (3,3125 bits), más un refinamiento Top-32 Rank-8 SVD, alcanzando 3,844 bpw con calidad comparable a NVFP4 según el autor. El núcleo denso y la torre de visión se cuantizan a 8,5 bpw con SWZ8_G32, y el MTP se cuantiza on-policy a 3,84 bpw. La tabla PLE se mantiene en q8_0 (34 bytes por 32 pesos, ~0,005 de relRMSE frente a BF16) y reside en SSD con O_DIRECT, con una política automática de colocación según RAM disponible. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multietapa, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de visión: la torre ViT de 27 bloques se preserva a 8,5 bpw con coseno E2E de 0,99965 frente a BF16.
- Generación de código y matemáticas, con evaluaciones específicas en el suite de benchmarks del autor (dominios Code y Math).
- Decodificación especulativa mediante el MTP nativo de 1 capa, con aceleración de hasta 2,5-3,9x en modo B=1.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-step: no confirmadas explícitamente.
- Soporte multilingüe: no disponible.
- Modo thinking: no disponible.
- Ejecución con contexto largo gracias al headroom de KV-cache que permiten los 18,11 GiB de pesos.

## Casos de uso

- Despliegue de un MoE multimodal de 57B en una estación de trabajo con GPU de 24 GB: el modelo cabe íntegramente en VRAM (18,11 GiB), permitiendo inferencia local sin offloading de pesos activos y con contexto largo.
- Asistentes multimodales en local: la torre de visión preservada a 8,5 bpw permite procesar imágenes y texto en entornos sin conexión, útil para análisis de documentos escaneados o capturas.
- Generación de código en pipelines de desarrollo: el modelo base está evaluado en dominios Code (HumanEval, MBPP) y el formato cuantizado mantiene KLD de 0,0351 en ese dominio, adecuado para autocompletado y revisión en IDE.
- Razonamiento matemático asistido: con KLD de 0,0542 en el dominio Math, puede emplearse en tutoría o verificación de problemas, aunque con mayor degradación que en otros dominios.
- Servicio de inferencia con batching: el rendimiento agregado de 230,4 tok/s a B=4 y 336,2 tok/s a B=8 en A100 permite montar un endpoint para varios usuarios concurrentes.
- Investigación en cuantización: el checkpoint sirve como referencia para estudiar el impacto de la cuantización vectorial en MoE multimodales, con un archivo de benchmarks completo disponible.
- Prototipado de agentes con contexto largo: la ventana de contexto del modelo base y el headroom de KV-cache permiten conversaciones multi-turno extensas o análisis de repositorios completos.

## Benchmarks y rendimiento

Resultados del suite ciego de 4 dominios (49.152 tokens) del autor, comparando con el profesor BF16 (PPL combinada 5,3902):

| Variante | VRAM pesos | KLD combinada | PPL (Δ vs BF16) | Top-1% | Top-5% | Prefill 2K/8K/32K (tok/s) | B=1 raw (tok/s) | B=1 especulativa (tok/s) | B=4/B=8 agregado (tok/s) |
|---|---|---|---|---|---|---|---|---|---|
| Strata Ultra | 27,33 GiB | 0,0276 | 5,4615 (+0,0713) | 94,14% | 99,87% | 1.693/1.658/1.637 | 80,2 | 99,8 | no disponible |
| Unsloth UD-Q4_K_XL | 23,86 GiB | 0,0347 | 5,3852 (-0,0050) | 93,19% | 99,82% | no disponible | no disponible | no disponible | no disponible |
| ExLlamaV3 4.17bpw | 18,83 GiB | 0,0408 | 5,4114 (+0,0211) | 92,46% | 99,77% | no disponible | no disponible | no disponible | no disponible |
| Strata Balanced | 22,26 GiB | 0,0434 | 5,4532 (+0,0630) | 92,76% | 99,72% | 1.750/1.717/1.693 | 72,4 | 97,9 | no disponible |
| Unsloth UD-Q3_K_XL | 18,87 GiB | 0,0495 | 5,2083 (-0,1820) | 91,77% | 99,69% | no disponible | no disponible | no disponible | no disponible |
| WV-v6.4 3.84bpw (default) | 18,50 GiB | 0,0532 | 5,2715 (-0,1187) | 91,77% | 99,65% | 4.347/3.775/3.443 | 105,9 | 134,3 | 230,4/336,2 |
| ExLlamaV3 3.65bpw | 16,69 GiB | 0,0552 | 5,4255 (+0,0353) | 91,47% | 99,68% | no disponible | no disponible | no disponible | no disponible |
| RadixArk NVFP4 (W4A4) | 25,32 GiB | 0,0776 | 5,4620 (+0,0718) | 90,24% | 99,44% | pendiente | no disponible | no disponible | no disponible |

Desglose KLD por dominio de WV-v6.4 3.84bpw: WikiText-2 0,0713; C4 0,0435; Math 0,0542; Code 0,0351. El throughput se midió en una NVIDIA A100-SXM4-40GB con wv_runtime v1.5.7 frente a strata-q4-lite 0.1.74.

## Requisitos de hardware

- VRAM estimada: 18,11 GiB de pesos en GPU (18,50 GiB contando el total del checkpoint en el benchmark), más KV-cache para contexto largo. Recomendado 24 GB o más.
- GPU recomendadas: RTX 3090/4090 (24 GB), RTX 5090, A100-40GB, H100. El sufijo SM120 del nombre apunta a compatibilidad con arquitectura Blackwell (sm_120).
- Cabe en GPU consumer: sí, en cualquier GPU con 24 GB o más de VRAM (RTX 3090, 4090, 5090).
- Almacenamiento: la tabla PLE requiere 20,27 GiB en SSD/NVMe con O_DIRECT; el resto del checkpoint suma aproximadamente 41 GiB adicionales (tamaño total del repo 62 GB).
- RAM: caché LRU de hasta 1 GiB para PLE; en hosts con HDD se recomienda precargar PLE en RAM si hay 36 GiB disponibles (q8_0) o 24 GiB (q4_0).
- Opciones de despliegue: requiere wv_runtime v1.5.7 (runtime propietario del autor). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en A100-40GB, 105,9 tok/s en B=1 raw, 134,3 tok/s con decodificación especulativa, 230,4 tok/s a B=4 y 336,2 tok/s a B=8. Prefill de 4.347 tok/s a 2K y 3.443 tok/s a 32K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD combinada | VRAM pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WV-v6.4 3.84bpw (este) | 56,82B totales / 3B activos | no disponible | 0,0532 | 18,50 GiB | Apache 2.0 | Hugging Face |
| Unsloth UD-Q4_K_XL | 56,82B totales / 3B activos | no disponible | 0,0347 | 23,86 GiB | Apache 2.0 | Hugging Face |
| ExLlamaV3 4.17bpw | 56,82B totales / 3B activos | no disponible | 0,0408 | 18,83 GiB | Apache 2.0 | Hugging Face |
| Strata Ultra | 56,82B totales / 3B activos | no disponible | 0,0276 | 27,33 GiB | Apache 2.0 | Hugging Face |

La comparativa se limita a otras cuantizaciones del mismo modelo base, ya que no se dispone de información sobre modelos alternativos de la misma categoría. Destaca que WV-v6.4 ofrece el mejor throughput medido (105,9 tok/s en B=1) pese a no ser la cuantización de mayor fidelidad, y que su licencia Apache 2.0 es la misma que la del modelo base.

## Limitaciones y advertencias

- La cuantización WV-v6.4 es un formato propietario que requiere el runtime wv_runtime v1.5.7; no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- La fidelidad es inferior a otras cuantizaciones del mismo modelo: KLD combinada de 0,0532 frente a 0,0276 de Strata Ultra o 0,0347 de Unsloth UD-Q4_K_XL, con degradación especialmente notable en el dominio WikiText-2 (0,0713).
- El modelo base puede presentar sesgos y alucinaciones habituales en modelos de lenguaje; la cuantización no los corrige y puede amplificarlos ligeramente en dominios con mayor KLD.
- La tabla PLE reside en SSD, lo que introduce dependencia de almacenamiento NVMe y puede añadir latencia en hosts con HDD (40-80 ms/token de stalls si no se precarga en RAM).
- El sufijo SM120 sugiere optimización para arquitecturas Blackwell; el rendimiento en GPUs más antiguas puede variar.
- No se dispone de información sobre idiomas soportados, longitud de contexto exacta, soporte de tool calling ni modo thinking.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el runtime wv_runtime y el formato WV-v6.4 podrían tener condiciones adicionales no especificadas en la información disponible.
- El modelo tiene solo 26 descargas y 0 likes, por lo que su validación por la comunidad es prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-3.84bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo de benchmarks (referenciado en la model card): benchmarks/qwen4_35b_head_to_head_benchmark.json (ruta relativa dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
