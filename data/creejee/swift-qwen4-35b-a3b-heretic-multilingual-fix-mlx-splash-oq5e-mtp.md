# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix MLX Splash oQ5e-mtp es una cuantizacion para Apple Silicon (formato MLX) de un merge de variantes del modelo Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con vision y pipeline image-text-to-text. Lo publica CreeJee a partir de pesos derivados de ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic y mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp, incorporando ademas dos LoRA de correccion (Baguvics langleak-fix y LPFchan Multilingual-Fix) fusionadas en una sola pasada.

El objetivo del modelo es ofrecer una variante "uncensored" (con los rechazos de seguridad ortogonalizados mediante la tecnica Heretic v3) y multilingue corregida, ejecutable de forma local en Macs de 48-64 GB de memoria unificada gracias a un esquema de cuantizacion mixta de 5 bits en expertos enrutados, 5 bits en PLE, 8 bits en el tronco y vision en BF16, con decodificacion especulativa MTP y offload de PLE a SSD.

Es relevante ahora porque combina tres tendencias tecnicas: cuantizacion agresiva de expertos MoE para portar modelos de ~35B totales a hardware de consumo, eliminacion de capas de rechazo para investigacion de alineamiento, y pipelines de razonamiento con modo thinking y soporte de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Qwen4 (qwen4_moe), con vision, PLE y cabezal MTP |
| Parametros totales | No disponible (el ID indica 35B-A3B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (el ID sugiere A3B, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5 bits en expertos enrutados (group_size=64, affine), 5 bits en PLE (gs=32), 8 bits en tronco/head/MTP (gs=64 y gs=128 en shared_expert), vision en BF16, formato oQ5e con MTP |
| Idiomas soportados | No disponible (tags: korean, multilingual-fix) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (10 shards, ~39,1 GiB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con componente de vision y pipeline image-text-to-text. El checkpoint MLX parte de mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp como esqueleto y le sobrepone una fusion single-pass en FP32 de dos derivados: Heretic v3 (44 tensores de proyeccion BF16 en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados) combinado con Baguvics langleak-fix (scale=1.0) y LPFchan Multilingual-Fix v3.2 (rank=37, scale=0.80, sobre lm_head).

Tecnicamente integra PLE (probablemente Paged Linear Experts o capa de expertos segregada) con cuantizacion de 5 bits y opcion de offload a SSD (`qwen4_ple_ssd_offload: true`), lo que reduce la memoria residente a ~24,7 GiB frente a los ~39,1 GiB del checkpoint completo. Ademas incluye un cabezal MTP (Multi-Token Prediction) de 8 bits, compatible con `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificacion especulativa, y un modo thinking explicito con parametros de muestreo diferenciados. No se detalla el dataset, numero de tokens de entrenamiento ni uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Razonamiento en modo thinking y modo no-thinking con parametros de muestreo recomendados (temperature 0.75/0.70, top_p 0.90/0.80).
- Comprension de imagenes y texto (vision en BF16).
- Soporte multilingue con correcciones especificas (Multilingual-Fix v3.2, tag korean).
- Razonamiento de agentes y multi-step mediante el cabezal MTP y decodificacion especulativa con DFlash2.
- Fusion de LoRA en precision FP32 sin doble cuantizacion (132 arrays parcheados, coseno minimo 0.999932).
- Variante Heretic v3 con rechazos de seguridad ortogonalizados (comportamiento uncensored), orientada a investigacion de alineamiento.

## Casos de uso

- Investigacion de alineamiento y evaluacion de robustez de politicas de seguridad: el proceso Heretic v3 elimina los rechazos integrados y permite estudiar el comportamiento del modelo sin filtros, con la advertencia de uso responsable.
- Desarrollo local en Apple Silicon: la combinacion de cuantizacion mixta (5 bits en expertos, 8 bits en el tronco) y offload de PLE a SSD permite ejecutar un modelo MoE de ~35B en Macs de 48-64 GB, escenario no viable con pesos BF16.
- Escritura creativa y generacion larga: la ausencia de filtros permite produccion literaria sin interrupciones por moderacion, siempre que el usuario asuma la responsabilidad de los outputs.
- Asistentes locales multilingues: las correcciones Multilingual-Fix (v3.2, rank 37) sobre lm_head mejoran tareas en coreano y otros idiomas, util para profesionales no angloparlantes.
- Pipelines de razonamiento con decodificacion especulativa: la compatibilidad con DFlash2 y el cabezal MTP reducen la latencia en tareas multi-step, util en entornos on-device donde no hay servidores GPU.
- Experimentacion con PLE y cuantizacion de expertos: el checkpoint sirve como banco de pruebas para medir el impacto de cuantizar expertos enrutados a 5 bits frente a mantener el tronco en 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion: coseno minimo de 0.999932 (media 0.999956) en el merge single-pass, coseno ~0.9989-0.9990 en la cuantizacion de expertos MoE, y T1 min 0.993984 previo a la escritura.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~39,1 GiB de disco para el checkpoint completo; ~24,7 GiB residentes con offload de PLE a SSD; recomendado 48-64 GB de Apple Silicon.
- GPU: Apple Silicon (M-series) unicamente; el formato MLX no es ejecutable en NVIDIA/AMD sin conversion previa.
- En GPU consumer: no aplica directamente; requiere Mac con memoria unificada. El autor enlaza variantes GGUF y ROCm para otras plataformas.
- Despliegue: libreria mlx y runtime Splash/oMLX (`splash serve ... --kv-format int8`). Requiere `trust_remote_code: true` y el modelo auxiliar `RadixArk/Qwen4-35B-A3B-Dflash2` para especulacion.
- Latencia y throughput: no disponibles de forma numerica; el uso de MTP + decodificacion especulativa se indica como optimizacion de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| Este modelo (oQ5e-mtp MLX) | 35B-A3B (no verificado) | no disponible | Apache-2.0 | Apple Silicon MLX |
| mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp | equivalente | no disponible | Apache-2.0 | Apple Silicon MLX |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | equivalente | no disponible | no disponible | multiplataforma |
| CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX (multitier) | equivalente | no disponible | Apache-2.0 | Apple Silicon MLX |
| Variantes GGUF GSQ-RCO / Unsloth-UD del mismo autor | equivalente | no disponible | Apache-2.0 | CPU/GPU via llama.cpp |

No hay modelos comparables independientes con datos verificables en la informacion disponible; las alternativas son variantes del mismo linaje Qwen4-35B-A3B publicadas por el propio autor o por los autores base.

## Limitaciones y advertencias

- Modelo uncensored/Heretic v3: los rechazos de seguridad estan sustancialmente reducidos o eliminados. No es adecuado para produccion sin capas de moderacion externas.
- Uso estrictamente "AS IS" y responsabilidad total del usuario sobre los outputs; el autor lo declara solo para investigacion, alineamiento y escritura creativa controlada.
- Riesgo de alucinacion no cuantificado; no hay benchmarks que respalden calidad frente al modelo original.
- Limitaciones de contexto e idiomas no documentadas; solo se menciona coreano y multilingue corregido.
- Restriccion de plataforma: MLX solo funciona en Apple Silicon; para CUDA/ROCm hay que usar variantes GGUF o Radiance del mismo autor.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo del repositorio; revisar permisos antes de usar en entornos sensibles.
- Licencia Apache-2.0 permite uso comercial, pero la orientacion uncensored puede incumplir politicas de proveedores o marcos regulatorios segun el pais.
- Parametros y contexto no verificados: el ID sugiere 35B totales y 3B activos, pero no hay confirmacion en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA Baguvics langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA LPFchan Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificacion especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Portfolio Unified oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante Unified Radiance (ROCm): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Variante GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- verificacion estatica MLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp/blob/main/verification/mlx_heretic_oQ5e_mtp_static_verify.json
