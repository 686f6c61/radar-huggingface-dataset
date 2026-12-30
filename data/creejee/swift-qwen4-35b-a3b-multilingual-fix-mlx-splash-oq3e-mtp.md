# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp es una compilación híbrida en formato MLX de un modelo MoE Qwen4 de 35.000 millones de parámetros totales y 3.000 millones activos, publicada por el usuario CreeJee el 15 de diciembre de 2026. Se trata de un "merge" de cuatro derivados: la base `ukisai/Swift-Qwen4-35B-A3B`, la versión cuantizada `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`, dos LoRA correctivas (`Baguvics langleak-fix` y `LPFchan Multilingual-Fix`) y el resultado se presenta como un único archivo de shards en MLX (`oQ3e-mtp`, 3 bits en expertos, 8 bits en trunk).

El modelo resuelve dos problemas concretos: por un lado, fusiona en una sola pasada las correcciones de "language leak" (fuga a otros idiomas) y multilingües y "multilingual-fix" que existían por separado; por otro, aplica cuantización mixta agresiva (expertos a 3 bits, trunk a 8 bits) para que un modelo de 35B-A3B pueda ejecutarse de forma residente en ~17,1 GiB de memoria unificada, lo que lo hace viable en Macs de 16 a 24 GB. Es relevante ahora para el ecosistema Apple Silicon porque habilita inferencia local de un MoE grande con decodificación especulativa DFlash2, optimización Splash y offload de PLE a SSD.

Según la model card, el repo ocupa 31,3 GB en disco (7 shards) y declara soporte de imagen-a-texto (pipeline `image-text-to-text`), pensado para ejecución con `mlx` y `oMLX`/`Splash`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Qwen4 (trunk tipo transformer con atención/GDN + capas MoE enrutadas + PLE N-gram; cuantización mixta 8-bit trunk / 3-bit experts) |
| Parametros totales | 35B (según nombre y base `Swift-Qwen4-35B-A3B`; recuento no verificado) |
| Parametros activos | 3B (A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e-mtp (3-bit experts, 4-bit N-gram PLE con group_size=32, 8-bit trunk y lm_head, gs=64) |
| Idiomas soportados | no disponible (tags indican "korean", "multilingual-fix") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards) |

## Arquitectura y entrenamiento

El modelo es un MoE de Qwen4 (identificador interno `qwen4_moe`), con un tronco que mezcla atención/GDN y capas MoE enrutadas y un mecanismo PLE (N-gram) de bajo rango. La model card indica que en la fusión se han aplicado dos LoRA: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (escala global 1,0) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (v3.2, r=37, escala 0,80). Estas se integraron en FP32 desde BF16 mezclando 190 pesos de atención/GDN del tronco y `lm_head`, y luego se cuantizó el tronco a 8 bits (gs=64). Los expertos MoE enrutados se cuantizaron a 3 bits (`oQ3e`), el módulo PLE a 4 bits con `group_size=32`, y los pesos restantes quedaron en BF16 o FP32 según el shard.

La verificación estática reportada en la model card: 573 claves parcheadas en 191 módulos, 2114 claves no objetivo byte a byte idénticas; `trunk_q8_min_cos = 0,999943` y `mlx_trunk_min_cos = 0,999883`. El modelo incluye soporte MTP (multi-token prediction) y decodificación especulativa con el modelo separado `RadixArk/Qwen4-35B-A3B-Dflash2`. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni fases de alineación.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento de múltiples pasos (modo "Thinking" y modo "Agent").
- Generación de código y uso de herramientas si el runtime lo permite, según la línea base Qwen4.
- Multilingüe: la base `Swift-Qwen4-35B-A3B` y las LoRA "Multilingual-Fix" y "langleak-fix" buscan corregir fugas de idioma; el tag "korean" indica cobertura reforzada de coreano.
- Capacidades de visión: pipeline declarada `image-text-to-text`, tag `vision`; la model card menciona integración de `Vision` en la variante Strata.
- Modo "Thinking" frente a no-thinking con ajustes de muestreo específicos descritos en la model card.
- Decodificación especulativa con DFlash2 y MTP (1207 tokens MTP según la matriz de variantes).
- Fusión de LoRA en una sola pasada, sin requerir carga de adaptadores separados.
- No consta soporte de audio ni de tool calling con formato específico en la información disponible.

## Casos de uso

- Inferencia local en Mac con 16–24 GB de memoria unificada: el modelo ocupa ~17,1 GiB residente gracias al offload `qwen4_ple_ssd_offload: true` y la cuantización oQ3e, lo que permite ejecutarlo en MacBook Air/Pro y Mac mini sin GPU dedicada.
- Asistentes conversacionales con contexto largo en Apple Silicon: integrado en `Splash` con KV cache int8, el modelo puede atender chat multi-turno local sin salir del equipo, con privacidad total.
- Razonamiento de agentes en local: los ajustes de sampling para "Agent mode" y el soporte DFlash2 permiten usar el modelo en flujos multi-paso con latencia reducida mediante decodificación especulativa.
- Aplicaciones multilingües con coreano: el merge incorpora dos LoRA de corrección (langleak-fix y multilingual-fix) específicas para evitar fugas a otros idiomas; adecuado para productos destinados a usuarios coreanos.
- Prototipado de modelos de visión-lenguaje en local: el pipeline `image-text-to-text` y el tag `vision` permiten probar tareas de captioning o VQA en Mac con un solo binario.
- Investigación de cuantización mixta: el modelo sirve como caso de estudio reproducible de fusión de LoRA en FP32 con doble cuantización (8-bit trunk + 3-bit experts) y verificación estática de fidelidad (coseno mínimo > 0,9998).
- Despliegue en estaciones de trabajo sin GPU NVIDIA: como alternativa MLX a los GGUF de CreeJee, permite servir el modelo con `oMLX` v0.8.6rc2 sobre Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card aporta únicamente métricas de fidelidad de la fusión de pesos (573 claves, coseno mínimo del tronco 0,999883) y latencias no cuantificadas.

## Requisitos de hardware

- VRAM/aprox. memoria unificada residente: ~17,1 GiB con `qwen4_ple_ssd_offload: true` y cuantización oQ3e-mtp; ~29,1 GiB en disco (7 shards, 31,3 GB de repo).
- Plataforma objetivo: Apple Silicon (M1/M2/M3/M4 en configuraciones de 16–24 GB de memoria unificada; también 32 GB o más).
- GPU compatibles: el runtime es MLX/Splash (Apple Silicon); no se distribuye para CUDA en esta variante (existen variantes GGUF/Basalt para CUDA en el resto de la matriz del autor).
- No cabe en GPUs consumer NVIDIA mediante este formato; para NVIDIA hay que recurrir a las variantes GGUF (`Multilingual-Fix-GSQ-RCO-GGUF`, `Unsloth-UD-GGUF`) o Basalt (`sm_120`).
- Opciones de despliegue: `splash serve`, `oMLX` v0.8.6rc2+, framework MLX. Requiere `trust_remote_code: true`.
- Latencia y throughput: se sugiere `--kv-format int8` y decodificación especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2`; no se publican cifras concretas de tokens/s.
- Offload de PLE a SSD obligatorio en Macs de 16 GB; opcional en equipos de 24–32 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix oQ3e-mtp (este) | 35B / 3B activos, cuantizado mixto | no disponible | sin benchmarks públicos | Apache 2.0 | MLX/Splash, Apple Silicon |
| Swift-Qwen4-35B-A3B oQ5e-mtp / oQ6e-mtp / oQ8e-mtp (CreeJee) | 35B / 3B activos, cuantización superior | no disponible | sin benchmarks | Apache 2.0 | MLX/Splash, requiere 24–64 GB |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF (CreeJee) | GGUF IQ2_S–IQ3_S, Q8_0 PLE | no disponible | sin benchmarks | Apache 2.0 | llama.cpp/vLLM en NVIDIA 8–16 GB+ |
| Swift-Qwen4-35B-A3B-Unsloth-UD-GGUF (CreeJee) | UD-IQ4_XS–UD-Q8_K_XL | no disponible | sin benchmarks | Apache 2.0 | llama.cpp/vLLM en NVIDIA 20–48 GB+ |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt | NVFP4, MXFP8, GSQ-RCO IQ3 | no disponible | sin benchmarks | Apache 2.0 | CUDA `sm_120` |

La variante aquí descrita es la más compacta del ecosistema Swift-Qwen4-35B-A3B orientada a Apple Silicon; las versiones oQ5e, oQ6e y oQ8e sacrifican footprint por fidelidad de pesos, y las variantes GGUF/Basalt cubren CUDA.

## Limitaciones y advertencias

- Cuantización muy agresiva en expertos (3 bits) y en el tronco (8 bits): puede degradar el razonamiento y el código en comparación con el modelo BF16 original aunque la fidelidad estática del tronco sea alta (coseno > 0,9998 sólo mide proximidad de pesos, no calidad de salida).
- No hay benchmarks públicos de calidad, por lo que no se puede garantizar el rendimiento frente al modelo base.
- Modelo de la comunidad ("merge" de LoRA de terceros) sin proceso de evaluación formal publicado; riesgo de alucinación y de sesgos heredados de la base Qwen4 y de las LoRA aplicadas.
- La model card no detalla la longitud de contexto soportada: si el uso requiere ventanas muy largas conviene verificar en la ficha de `ukisai/Swift-Qwen4-35B-A3B`.
- Soporte idiomático explícito limitado a lo indicado (coreano + multilingüe general); no se enumeran los idiomas cubiertos.
- Licencia Apache 2.0 permitida para uso comercial; aun así, quien la use debería verificar las condiciones de los LoRA de origen (`Baguvics`, `LPFchan`) y del modelo base.
- Dependencia de software especializado: requiere `oMLX`/Splash recientes, `trust_remote_code: true` y, en equipos de 16–24 GB, activar `qwen4_ple_ssd_offload: true`; sin esto puede no caber en memoria.
- En Macs de 16 GB la latencia puede ser notable por el offload de PLE a SSD y la decodificación especulativa; no hay cifras de throughput publicadas.
- El tag "korean" y las mejoras multilingües son afirmaciones del autor sin evaluación pública que las respalde.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Notebook unificado Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt (CUDA): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base cuantizada MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo DFlash2 para decodificación especulativa (enlace referido en la model card, no verificado en los datos): `RadixArk/Qwen4-35B-A3B-Dflash2`
