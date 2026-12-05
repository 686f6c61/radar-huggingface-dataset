# Frosty40/Inkling-2-Mini-Turbo

## Resumen

Inkling-2-Mini Turbo es una receta de servicio (serving recipe) para el modelo de lenguaje `thinkingmachines/Inkling-2-Mini` de Thinking Machines Lab, publicada por el desarrollador Frosty40 bajo el paraguas de OmniSpace Technologies. No es un modelo nuevo entrenado desde cero: los pesos son exactamente los del checkpoint upstream Apache-2.0 (`ed40e7da...`, 18,8 GiB), y lo que aporta el repositorio son parches de kernel Triton sin pérdida (lossless) para GPUs NVIDIA Blackwell (`sm_120` y `sm_121`), junto con una compilación preexportada del runtime Helios `flare` de NVIDIA para DGX Spark.

El objetivo es acelerar la inferencia del modelo base en hardware Blackwell aprovechando los tensor cores con escalado por bloques NVFP4/MXFP8 y decodificación especulativa (speculative decoding) con `mtp-draft-tokens`. Según la model card, en una RTX PRO 6000 Blackwell (96 GB) alcanza 252,5 tok/s en decodificación en solitario (+59,8% frente a Hyperflare estándar) y 719,4 tok/s con 8 streams concurrentes; en DGX Spark (GB10) llega a 51,73 tok/s y 6.999 tok/s de prefill en lote de 16k.

Es relevante ahora porque demuestra que es posible obtener ganancias de rendimiento sustanciales en hardware de consumo/prosumer Blackwell sin tocar los pesos ni degradar la calidad (target-lossless), algo poco habitual en recetas de cuantización. El repositorio pesa 19,8 GB e incluye kernels precompilados, grafos CUDA y un manifiesto de publicación firmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `thinkingmachines/Inkling-2-Mini`); receta de servicio con kernels Triton para Blackwell |
| Parametros totales | 57.805.036 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; la receta soporta pools KV de 3,42M tokens (RTX PRO 6000) y 2,23M tokens (DGX Spark) entre agentes |
| Tipos de cuantizacion | NVFP4 y MXFP8 (block-scaled tensor cores); pesos upstream sin modificar; tag `8-bit` / `modelopt` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint upstream sin modificar) + núcleo Flare preexportado (`model.safetensors`, `deployments/`, `weights/`, `publisher.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 57,8 millones de parámetros publicado por Thinking Machines Lab. La receta Turbo no reentrena ni modifica los pesos: aplica dos parches sobre revisiones fijas del ecosistema Hyperflare. El primero (`frontier_v6_exact_sm12x.patch`) introduce kernels Triton lossless para `sm_120`/`sm_121` en `hyperflare-recipes` (commit `c79199b1`). El segundo (`helios_tml_thinking_budget.patch`) modifica el runtime Helios `flare` de NVIDIA (commit `84ac035c`) para añadir soporte nativo de `thinking_token_budget` y cierre limpio en fronteras UTF-8 del canal de razonamiento TMLv0.

La innovación técnica principal es la combinación de decodificación especulativa con `mtp-draft-tokens 7` (verificación no adaptativa), kernels con escalado por bloques NVFP4/MXFP8 y grafos CUDA precompilados. El resultado es una exportación por arquitectura de GPU (`ignition export`) que se puede arrancar en unos 9 segundos en RTX PRO 6000 y 14 segundos en DGX Spark. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto con canal de razonamiento TMLv0 (etiquetas think) y control de presupuesto de tokens de pensamiento (`thinking_token_budget`, `reasoning_effort`, `enable_thinking`).
- Modos de razonamiento configurables: `reasoning_effort="none"`, `enable_thinking=false`, `minimal..max` y valor por defecto `0.9`.
- Decodificación especulativa con 7 tokens de borrador (`mtp-draft-tokens 7`) y verificación no adaptativa.
- Servicio multi-agente con pools KV de hasta 3,42M tokens (RTX PRO 6000) y 2,23M tokens (DGX Spark).
- Inferencia en lote con prefill de 16k tokens por agente (medido a 33.795 tok/s en RTX PRO 6000).
- Compatibilidad con el runtime Helios `flare` de NVIDIA y con el stack Hyperflare.
- Capacidades de tool calling, agentes o multilingües del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de razonamiento en producción sobre Blackwell: desplegar el modelo base con el canal de pensamiento TMLv0 y presupuesto de tokens ajustable para equilibrar latencia y calidad en tareas de razonamiento multi-paso.
- Atención al cliente automatizada con múltiples agentes: el pool KV de 3,42M tokens en RTX PRO 6000 permite 856k tokens por agente con C=4 y 428k con C=8, suficiente para conversaciones multi-turno con contexto largo.
- Generación de código en pipelines CI/CD: la receta ofrece prefill rápido (33.795 tok/s en lote 16k) y decodificación a 252,5 tok/s, adecuado para revisiones automáticas y generación de parches.
- Despliegue en estación de trabajo con DGX Spark: el núcleo precompilado `sm_121` arranca en 14 segundos y ofrece 51,73 tok/s en solitario, útil para prototipado local sin infraestructura cloud.
- Evaluación de modelos con control de razonamiento: usar `thinking_token_budget` y `reasoning_effort` para comparar calidad frente a coste computacional en pipelines de investigación.
- Servicio multi-tenant con 8 streams concurrentes: 719,4 tok/s agregados en RTX PRO 6000 permiten atender varias sesiones simultáneas con latencia aceptable.
- Investigación en inferencia eficiente: la receta sirve como referencia reproducible (prompts congelados `prompts_heldout_v1.jsonl`) para medir mejoras de kernels Triton en Blackwell.

## Benchmarks y rendimiento

Datos publicados en la model card sobre pesos sin modificar y conjunto de prompts congelado:

| Hardware | Metrica | Stock Hyperflare | Turbo (d=7) | Mejora |
|---|---|---|---|---|
| RTX PRO 6000 (96 GB, sm_120) | Decode C=1 | 158,0 tok/s | 252,5 tok/s | +59,8% |
| RTX PRO 6000 | Decode C=8 (adaptativo) | 483,1 tok/s | 719,4 tok/s | +48,9% |
| RTX PRO 6000 | TTFT cold C=4 16k/agente | 4,61 s | 1,94 s | -57,9% (33.795 tok/s prefill) |
| RTX PRO 6000 | Arranque en frío | — | 9,0 s | — |
| DGX Spark (GB10, sm_121) | Decode C=1 | 42,30 tok/s | 51,73 tok/s | +22,3% |
| DGX Spark | Decode C=8 | 109,37 tok/s | 115,58 tok/s | +5,7% |
| DGX Spark | TTFT cold C=4 16k/agente | 18,89 s | 9,36 s | -50,4% (6.999 tok/s prefill) |
| DGX Spark | Arranque en frío | — | 14,0 s | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria: `sm_120` (RTX PRO 6000) o `sm_121` (DGX Spark GB10).
- Memoria mínima: 24 GB disponibles (18,8 GiB de pesos + pool KV).
- RTX PRO 6000 (96 GB): pool KV máximo de 3,42M tokens; 252,5 tok/s en solitario y 719,4 tok/s con 8 streams.
- DGX Spark (128 GB): pool KV de 2,23M tokens; 51,73 tok/s en solitario y 115,58 tok/s con 8 streams.
- No compatible con GPUs consumer Ampere o Ada (no se mencionan RTX 4090 ni A100/H100 en la receta).
- Despliegue mediante runtime Helios `flare` (Rust) y stack Hyperflare; opciones de Docker para DGX Spark (`Dockerfile.spark_sm121`, `Dockerfile.spark_sm121_tmlcut`).
- Arranque en frío: 9,0 s en RTX PRO 6000 y 14,0 s en DGX Spark con el núcleo preexportado.
- No se indican opciones para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Turbo | 57,8M | no disponible | Apache-2.0 | Blackwell sm_120/sm_121 | Receta de servicio con kernels Triton y speculative decoding |
| thinkingmachines/Inkling-2-Mini | 57,8M | no disponible | Apache-2.0 | Genérico | Modelo base sin optimizaciones Turbo |
| Hyperflare estándar (mismo base) | 57,8M | no disponible | Apache-2.0 | Blackwell | Referencia de rendimiento sin parches (158,0 tok/s en RTX PRO 6000) |
| SGLang DSpark (mismo base) | 57,8M | no disponible | Apache-2.0 | Blackwell | Referencia de rendimiento (204,1 tok/s implícitos, +23,7% Turbo) |

No se dispone de comparativas con modelos de la misma categoría fuera del ecosistema Inkling en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en GPUs NVIDIA Blackwell (`sm_120`/`sm_121`); no hay soporte para arquitecturas anteriores.
- Requiere aplicar parches a revisiones fijas de `hyperflare-recipes` y `hyperflare-inference`; cualquier actualización upstream puede romper la compatibilidad.
- El arranque con `--dangerously-approve-key` y `--dangerously-accept-publisher` implica confiar en una clave de publicación concreta; conviene verificar el manifiesto `publisher.json`.
- No se han publicado evaluaciones de calidad, sesgos ni tasas de alucinación del modelo base en esta información.
- La receta no modifica los pesos, por lo que las limitaciones del modelo base (idiomas, contexto, sesgos) se heredan sin cambios.
- El tag `8-bit` y `modelopt` sugieren cuantización, pero la model card afirma que los pesos permanecen sin modificar; conviene verificar la configuración exacta antes de producción.
- El número de descargas (166) y likes (1) es bajo, lo que reduce la validación comunitaria de la receta.
- No se dispone de datos sobre latencia en entornos multi-tenant reales más allá de los benchmarks sintéticos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Frosty40/Inkling-2-Mini-Turbo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub de parches, Dockerfiles y benchmarks: https://github.com/newjordan/inkling-2-mini-turbo
- Hyperflare recipes: https://github.com/local-inference-lab/hyperflare-recipes
- Runtime Helios flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Conjunto de prompts: `prompts/prompts_heldout_v1.jsonl` (incluido en el repositorio)
