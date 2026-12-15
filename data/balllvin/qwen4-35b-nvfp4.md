# balllvin/Qwen4-35B-NVFP4

## Resumen

Qwen4-35B-NVFP4 es una cuantizacion en formato NVFP4 (W4A16, E2M1, group_size=16) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. Lo publica el usuario balllvin en Hugging Face y esta disenado especificamente para Macs Apple Silicon con memoria ajustada y GPU NVIDIA Blackwell (SM100/SM120).

El modelo resuelve el problema de ejecutar un MoE de 35B con contexto muy largo (hasta 1 millon de tokens) en hardware de consumo o estaciones de trabajo con 32-48 GB de RAM/VRAM. La cuantizacion NVFP4 reduce el peso en disco a unos 43,1 GB (44,0 GB con los extras opcionales) y, combinada con una KV cache en NVFP4, permite mantener 1M de contexto con solo 26,8 GiB de RAM total.

Es relevante porque incluye adaptadores LoRA opcionales (BS v2.2, 6,88M de parametros) para tool calling multi-turno, routing de subagentes y un drafter especulativo (dflash2), con mejoras documentadas de hasta +23,2 puntos porcentuales en pass@1 sobre tareas de codigo y terminal. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas DeltaNet y atencion; cuantizacion NVFP4 W4A16 |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | 3B (segun nombre del modelo y model card) |
| Longitud de contexto | Hasta 1M tokens (256K, 512K y 1M documentados) |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16, W4A16); KV cache en NVFP4, INT8 o FP8; PLE en FP8 o BF16 nativo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; adaptadores PEFT y MLX; drafter dflash2 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 3B de parametros activos, con capas DeltaNet (que mantienen estado fijo independiente de la longitud de contexto) combinadas con atencion. Sobre ese base, balllvin aplica una cuantizacion NVFP4 pura W4A16 con group_size=16, pesos atados (ws2) y sin fallbacks BF16 en las capas FFN, mediante un proceso de 3 pasadas STE-NVFP4 QAD (quantization-aware distillation). El modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED esta marcado como "abliterated", lo que indica que se han eliminado direcciones de rechazo del modelo original.

El repositorio incluye ademas un adaptador LoRA opcional BS v2.2 (6,88M de parametros) entrenado para tool calling multi-turno, pantalla de fondo virtual y subagentes paralelos, y un drafter especulativo dflash2-BS-r4 para decodificacion especulativa. Se documenta tambien un benchmark A/B entre PLE en FP8 y PLE en BF16 nativo: el BF16 nativo anade 42 GiB de almacenamiento SSD y ralentiza la suite un 20,4%, con ganancias de rubrica marginales (+0,0023 de media en 64 tareas), por lo que el autor recomienda FP8 PLE por defecto.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Tool calling y function calling multi-turno, potenciado por el adaptador BS v2.2 opcional.
- Razonamiento multi-paso y agentes, con routing de subagentes paralelos mediante LoRA.
- Modos de esfuerzo de razonamiento "high" y "low" evaluados en benchmarks.
- Decodificacion especulativa con el drafter dflash2-BS-r4.
- Capacidades de codigo y terminal (evaluado en tareas de coding/terminal y UltraTerminal-Hard).
- Soporte de contexto largo hasta 1M tokens con KV cache cuantizada.
- Modelo "abliterated": tasa de rechazo documentada de 0/40 en prompts de seguridad.
- Multilingue: solo ingles declarado.

## Casos de uso

- Asistente de codigo en terminal: el modelo puede ejecutar tareas de coding y terminal con pass@1 del 84,8% con el adaptador BS v2 en modo high effort, integrándose en flujos de trabajo de desarrollo local en Mac o GPU Blackwell.
- Agente autonomo multi-paso: con contexto de hasta 1M tokens y routing de subagentes paralelos, es adecuado para tareas de larga duracion (se documentan turnos 101-200+ con 97,57% de coincidencia con BF16).
- Atencion al cliente automatizada multi-turno: el adaptador BS v2.2 esta entrenado especificamente para tool calling multi-turno y conversaciones con pantalla de fondo virtual.
- Generacion de interfaz grafica (GenUI): el benchmark A/B muestra mejoras de rubrica de +0,090 en tareas genui_hard con PLE BF16 nativo.
- Routing de agentes: el modelo soporta routing de subagentes paralelos con una mejora de rubrica de +0,054 en agent_routing_hard.
- Codigo legal y financiero: el benchmark documenta tareas legal_coding_hard con mejora de +0,034 con PLE BF16.
- Despliegue en Mac Apple Silicon: con 32-48 GB de RAM y streaming de PLE desde SSD (--ple-memory 2G), el modelo cabe en un Mac de gama alta con 20,5 GiB residentes mas KV cache.
- Servicio multi-LoRA: mediante Splash Multi-LoRA Routing se pueden servir varios adaptadores PEFT sobre una sola imagen base Qwen4-35B-NVFP4.

## Benchmarks y rendimiento

| Metrica | Base | Base + BS v2 (opcional) |
|---|---:|---:|
| Held-out pass@1 (high effort, 46 tareas) | 61,6% | 84,8% (+23,2 pp) |
| Held-out pass@1 (low effort, 46 tareas) | 61,6% | 82,6% (+21,0 pp) |
| UltraTerminal pass@1 (high, 18 tareas) | 20,4% | 77,8% (3,8x) |
| Multi-agent teamwork pass@1 (high/low) | 46,3% | 79,2% |
| UltraTerminal-Hard dev75 (high/low) | 29,3% / 29,3% | 33,3% / 30,7% |
| Trajectory quality (BSD-1.0-Flash, 0-4) | 2,64 / 1,57 | 3,20 / 1,98 |
| Refusal rate (40 prompts seguridad / 20 gate v2.2) | 0/40 (0,0%) | 0/20 (0,0%) |
| Screen + parallel subagent quality/efficiency | 2,44 / 3,07 (v2) | 2,65 / 3,22 (v2.2) |
| Long-horizon BF16 match (72 probes) | 96,79% (PTQ) | 97,57% / 98,70% (KL=0,0387, top-5 99,83%) |

Benchmark A/B PLE FP8 vs BF16 nativo (suite Hard v2, 64 tareas, Apple M5 Pro):

| Metrica | FP8 PLE | BF16 PLE nativo | Delta |
|---|---:|---:|---:|
| RAM residente (--ple-memory 512M) | baseline | +4,69 MiB | 25 GiB total |
| Almacenamiento SSD incremental | baseline | +42 GiB | tablas sin cuantizar |
| Hard v2 Avg Rubric | 0,6296 | 0,6319 | +0,0023 |
| Hard v2 Strict Pass | 21/64 (32,8%) | 19/64 (29,7%) | -2 |
| Wall clock 64 tareas | 449,5 s | 541,4 s | +20,4% |
| Velocidad decode (DFlash2) | 128,6-132,3 tok/s | 128,6-132,3 tok/s | plano |

## Requisitos de hardware

- VRAM/RAM estimada: 20,5 GiB residentes en streaming de PLE desde SSD (--ple-memory 2G) mas KV cache; 22,1 GiB totales a 256K con KV NVFP4, 23,6 GiB a 512K y 26,8 GiB a 1M.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) con 48 GB+; Apple Silicon Mac con 32-48 GB+ de RAM unificada.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) con cuantizacion NVFP4 y KV cache NVFP4; no en GPUs de 24 GB sin streaming.
- Opciones de despliegue: Balllvin/qwen4-mac (Splash serve, con --lora-adapters y --draft-model), transformers (library_name declarado), adaptadores PEFT y MLX.
- Latencia y throughput: 128,6-132,3 tok/s en decode con DFlash2 en Apple M5 Pro; 449,5 s de wall clock para 64 tareas en la suite Hard v2 con FP8 PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-NVFP4 (este) | 35B MoE (3B activos) | hasta 1M | Apache 2.0 | Hugging Face (255 descargas) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B MoE (3B activos) | no disponible | no disponible | Hugging Face (base del modelo) |
| Qwen4-35B-A3B (base original) | 35B MoE (3B activos) | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Modelo "abliterated": se ha eliminado el comportamiento de rechazo, lo que puede incrementar el riesgo de generar contenido no deseado en produccion.
- La cuantizacion NVFP4 W4A16 introduce perdida de precision respecto al BF16 original; el autor documenta 96,79% de coincidencia con BF16 en long-horizon.
- Requiere hardware especifico: GPU NVIDIA Blackwell (SM100/SM120) o Apple Silicon; no es un modelo portable a GPUs Ampere o anteriores sin conversiones adicionales.
- El adaptador BS v2.2 y el drafter dflash2 son opcionales y anaden complejidad de despliegue; los benchmarks con adaptador no reflejan el rendimiento del modelo base.
- El modelo base es un modelo "obliterated" de terceros; la trazabilidad del entrenamiento original no esta disponible en la informacion proporcionada.
- La longitud de contexto de 1M requiere KV cache cuantizada en NVFP4 para caber en 32-48 GB; con BF16 KV se necesitan 41,1 GiB.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio de inferencia: https://github.com/Balllvin/qwen4-mac
