# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt es un merge de derivados del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario CreeJee en Hugging Face. El modelo combina variantes "abliterated" (con los rechazos del modelo original suprimidos mediante ortogonalizacion de las proyecciones de rechazo), parches de fuga multilingue (langleak-fix y multilingual-fix) y cuantizaciones especificas para NVIDIA Blackwell (sm_120).

El repositorio distribuye cinco "packs" Basalt con distintos esquemas de cuantizacion (GSQ-RCO IQ3_XXS, IQ3_S, NVFP4, NVFP4-Q8PLE y MXFP8) que permiten ejecutar el modelo desde GPUs de 12-16 GB de VRAM hasta configuraciones de 48 GB o multi-GPU. Incluye capacidades de vision (pipeline image-text-to-text), decodificacion especulativa con DFlash2 y MTP (1207), y esta orientado a investigacion, evaluacion de alineamiento y escritura creativa.

La relevancia actual del modelo radica en su enfoque practico: ofrece un MoE de 35B con solo 3B parametros activos, cuantizaciones optimizadas para hardware Blackwell y una ventana de contexto amplia, aunque carece de datos publicados sobre ventana de contexto exacta, composicion de entrenamiento y benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), vision(image-text-to-text) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3.25 bpw), GSQ-RCO IQ3_S (3.50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8 (8-bit); PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | no disponibles (tag korean; parche Multilingual-Fix integrado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), con secciones GGUF internas, mmproj para vision, DFlash2 y MTP 1207 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de la familia Qwen4-35B-A3B, con 40 capas y 40 expertos enrutados (segun las referencias del model card a "layers 18..39" y "0 / 40 routed experts touched"). El merge se realizo en una sola pasada en FP32 a partir de BF16 puro, combinando tres derivados: OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (abliteracion mediante ortogonalizacion de rechazo en 44 tensores de proyeccion en las capas 18..39), Baguvics langleak-fix (scale=1.0) y LPFchan Multilingual-Fix v3.2 (rank=37, scale=0.80, aplicado en lm_head).

La arquitectura incorpora decodificacion especulativa mediante DFlash2 y MTP (multi-token prediction) con 1207 parametros auxiliares, ademas de un modulo mmproj para vision. El sistema de cuantizacion Basalt distribuye secciones que permiten offload de la PLE (Positional Language Embeddings) a RAM del host, con opciones IQ4_NL (10.73 GiB) o Q8_0 (20.27 GiB). No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multiple.
- Capacidad de vision: pipeline image-text-to-text con mmproj integrado.
- Codigo y matematicas: heredadas de la familia Qwen4, aunque sin benchmarks publicados.
- Tool calling / function calling: compatible mediante el runtime Basalt, aunque no se detallan funcionalidades especificas.
- Razonamiento multi-paso y uso como agente: soportado por la arquitectura MoE y MTP.
- Capacidades multilingues mejoradas mediante el parche Multilingual-Fix v3.2.
- Supresion sustancial de rechazos de seguridad (abliterated/Heretic v3) para escritura creativa sin restricciones.
- Decodificacion especulativa con DFlash2 y MTP para acelerar la inferencia.
- Modo de Pensamiento (etiquetas think) no documentado explicitamente en la informacion disponible.

## Casos de uso

- Escritura creativa sin censura: el modelo Heretic v3 suprime los rechazos del modelo base, permitiendo generar narrativa, poesia o guiones sin bloqueos, ideal para autores que necesitan libertad expresiva en entornos locales controlados.
- Evaluacion de alineamiento y seguridad: investigadores pueden analizar el comportamiento del modelo abliterado para estudiar los efectos de la ortogonalizacion de rechazo en las capas 18..39.
- Asistentes de vision en local: gracias al pipeline image-text-to-text y mmproj, permite describir imagenes, extraer texto o responder preguntas visuales sin servicios en la nube.
- Investigacion multilingue: el parche Multilingual-Fix v3.2 en lm_head corrige fugas de idioma en coreano y otros idiomas, adecuado para pruebas de calidad linguistica.
- Prototipado de agentes MoE: los 3B parametros activos y la decodificacion especulativa con DFlash2 habilitan despliegues de agentes multi-paso en GPUs consumer con latencia reducida.
- Generacion de codigo en pipelines locales: como modelo de 35B/3B activos, puede integrarse en entornos de desarrollo con cuantizacion IQ3_S (16-24 GB VRAM) para autocompletado y revision de codigo.
- Investigacion en cuantizacion: el repositorio proporciona cinco tiers (GSQ-RCO, NVFP4, Q8PLE, MXFP8) con checksums SHA-256 para evaluar el impacto de cada esquema en calidad y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card incluye una imagen de barras (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) pero sin datos numericos extraibles del texto proporcionado. Si se puede consultar la verificacion interna: los 5 packs pasan verificaciones de seccion (NVFP4 y NVFP4-Q8PLE: 20/20 PASS, T1 pre_cos_min=0.993792; MXFP8: 19/19 PASS, 0.997054-0.999457; GSQ-RCO: 18/18 PASS), lo que confirma integridad del merge cuantizado pero no rendimiento frente a otros modelos.

## Requisitos de hardware

- VRAM estimada (segun tier Basalt):
  - GSQ-RCO IQ3_XXS: 12-16 GB VRAM (PLE IQ4_NL, 10.73 GiB).
  - GSQ-RCO IQ3_S: 16-24 GB VRAM (PLE IQ4_NL, 10.73 GiB).
  - NVFP4: 24-32 GB VRAM + 32 GB RAM.
  - NVFP4-Q8PLE: 24-32 GB VRAM + 64 GB RAM.
  - MXFP8: 48 GB+ VRAM o multi-GPU / host offload.
- GPU recomendadas: RTX 5070, 5070 Ti, 5080 (12-16 GB); RTX 5090 (24-32 GB + 64 GB RAM); RTX PRO 6000 o 96 GB Blackwell para MXFP8.
- Compatibilidad con GPU consumer: si, en tiers IQ3_XXS e IQ3_S para 12-16 GB; NVFP4 en 24-32 GB.
- Opciones de despliegue: runtime Basalt (`bin/basalt serve`) en Blackwell sm_120; variantes GGUF del mismo autor para llama.cpp/Ollama (hubs `Multilingual-Fix-GSQ-RCO-GGUF`, `Unsloth-UD-GGUF`, `Heretic-GGUF`); variantes oMLX para Apple Silicon.
- Flags recomendados: `--kv int8 --drafter dflash --spec 4 --checkpoint-pool-mib 512` para tiers bajos; `--kv int8 --ple-io ram --drafter dflash` para NVFP4/MXFP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt | 35B totales / 3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (Basalt, GGUF, oMLX) |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B-Multilingual-Fix | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es "abliterated" o "uncensored": los rechazos de seguridad estandar estan sustancialmente reducidos o eliminados. No debe desplegarse en produccion orientada al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el merge de multiples LoRA puede introducir degradaciones en tareas de razonamiento factual.
- Uso estrictamente "AS IS" bajo Apache 2.0: el autor declara que los usuarios asumen responsabilidad total sobre las salidas; destinado a investigacion, evaluacion de alineamiento y escritura creativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el disclaimer etico del autor recomienda solo investigacion y experimentacion controlada.
- Dependencia de hardware: las optimizaciones Basalt estan orientadas a NVIDIA Blackwell (sm_120); en otras arquitecturas sera necesario recurrir a las variantes GGUF o oMLX.
- Idiomas: el tag indica korean y el parche Multilingual-Fix, pero la lista oficial de idiomas no esta disponible; no se garantiza cobertura multilingue homologada.
- Ventana de contexto: no disponible; no es posible evaluar tareas de contexto largo.
- Integridad del merge: se documentan verificaciones por seccion (18/18, 19/19, 20/20 PASS) pero no comparaciones de calidad contra el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Modelos base:
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
  - https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
  - https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
  - https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Hubs relacionados del autor:
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
