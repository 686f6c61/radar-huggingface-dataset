# gostar77/muse-glimmer-30b-iq4r-s-v4-radiance

## Resumen

Muse Glimmer 30B IQ4R-S-V4 — Radiance es una cuantización agresiva del modelo base Meta Muse Glimmer 30B, publicada por el usuario gostar77. No se distribuye como checkpoint de Transformers, GGUF ni safetensors, sino como contenedores de inferencia nativos de Radiance (`.rad`) pensados para el runtime Radiance 2.3.0 o superior. El objetivo es ofrecer el modelo completo, incluida la torre de visión y un drafter de decodificación especulativa DFlash2, en un tamaño de aproximadamente 18-21 GB, lo que permite desplegarlo en GPU de consumo con suficiente VRAM.

El repositorio contiene dos variantes que comparten el mismo tronco y los mismos pesos del drafter: `i8vision/` (visión en int8, 19,16 GB, recomendada) y `bf16vision/` (visión en BF16, 21,05 GB). La cuantización IQ4R-S-V4 aplica trellises U4 en atención y U3 GPTQ en las capas MLP, manteniendo embeddings y cabeza de salida en BF16. La licencia declarada es Apache-2.0, heredada del modelo base.

La relevancia de esta ficha radica en que documenta un punto de despliegue muy concreto: cuantización de 4 bits con decodificación especulativa integrada y soporte de visión, validada con métricas de fidelidad (KL medio de 0,0268 y 94,24% de acuerdo top-1 frente a la referencia BF16) y con cifras de rendimiento en una Radeon AI PRO R9700 (2.313 tok/s de prefill y 70,78 tok/s de decode).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Meta Muse Glimmer 30B) con drafter de decodificación especulativa DFlash2 |
| Parametros totales | 30B (modelo base); número exacto de parámetros del contenedor no disponible |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R-S-V4: atención U4 trellis `fwht128` (tcq=16, act-order, escala f32 por fila); MLP gate/up/down U3 GPTQ trellis; drafter U3 trellis y cabeza de draft U2; embeddings y cabeza de salida en BF16; visión int8 (variante `i8vision`) o BF16 (variante `bf16vision`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con política de uso del modelo base de Meta) |
| Formato de pesos | Contenedores `.rad` nativos de Radiance (no Transformers, no GGUF, no safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es Meta Muse Glimmer 30B, un transformer denso de 30.000 millones de parámetros del que esta ficha no dispone de detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí documenta el autor es el proceso de cuantización: el tronco de atención se cuantiza con trellises U4 calculados mediante `fwht128` y act-order, con una escala f32 por fila y un fallback de redondeo sin Gram porque la captura de Hessians no incluye la atención. Las capas MLP gate/up y down usan trellises U3 GPTQ ajustados sobre Hessians RADGRAM2 del compañero de calibración (2,5 millones de tokens con plantilla de Muse). El drafter DFlash2 emplea trellises U3 en las lineales densas y una cabeza de draft U2 copiada. Los embeddings de tokens y la cabeza de salida objetivo permanecen en BF16, con `tie_word_embeddings=false`.

La innovación principal es la integración de decodificación especulativa mediante el drafter DFlash2 dentro del propio contenedor cuantizado, junto con una torre de visión cuantizada a int8 con escala bf16 por cada 128 columnas de K. Las dos variantes comparten 652 pesos no visuales byte a byte, de modo que la calidad y la velocidad del lado texto son idénticas; solo cambia el almacenamiento y la precisión de los pesos de visión. El autor no proporciona detalles sobre la arquitectura interna del modelo base más allá de su naturaleza transformer.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa activa mediante DFlash2.
- Procesamiento de imágenes: la variante `i8vision` incluye torre de visión en int8 y la `bf16vision` en BF16; se validaron pruebas funcionales de campo de color y OCR de imagen local.
- Razonamiento y generación de código: capacidades heredadas del modelo base Meta Muse Glimmer 30B, sin benchmarks específicos publicados en esta ficha.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo con 24 GB de VRAM: el contenedor `i8vision` ocupa 19,16 GB, lo que deja margen para caché KV en int8 y el drafter, permitiendo ejecutar un modelo de 30B en una única GPU consumer de gama alta.
- Inferencia de texto de baja latencia en producción: con 70,78 tok/s de decode medidos en una Radeon AI PRO R9700, el modelo es adecuado para asistentes conversacionales y generación de texto interactiva donde la latencia por token es crítica.
- Procesamiento por lotes con prompts largos: los 2.313 tok/s de prefill medidos con un prompt de 32.495 tokens lo hacen viable para tareas de resumen, análisis de documentos largos o extracción de información sobre contextos extensos.
- Análisis de imágenes con OCR: la variante `i8vision` respondió correctamente a pruebas de campo de color y OCR de texto local, por lo que puede usarse para clasificación visual básica, lectura de documentos escaneados o verificación de contenido gráfico.
- Evaluación e investigación de cuantización: las recetas incluidas en `data/recipes/` y el dataset de calibración permiten reproducir el proceso y comparar el compromiso entre tamaño, KL y perplejidad frente a la variante IQ4R-V4 de mayor calidad.
- Despliegue en entornos AMD RDNA4: el tag `amd-rdna4` y el plugin `museglimmer_ct` con kernels `libr4d` indican soporte específico para GPUs AMD de esa generación, útil en clústeres o estaciones de trabajo con hardware AMD.
- Servicio con caché KV en int8: al no soportar Muse E4M3/fp8 KV, el uso de caché int8 es obligatorio, lo que encaja en despliegues con memoria limitada y sesiones multi-turno de longitud moderada.

## Benchmarks y rendimiento

| Modelo | KL medio (BF16 vs. modelo) | Acuerdo top-1 | PPL del modelo | PPL referencia BF16 |
|---|---:|---:|---:|---:|
| IQ4R-S-V4 (ambas variantes) | 0,026803 | 94,236% | 4,1975 | 4,2099 |
| IQ4R-V4 (release separado, 24,40 GiB) | 0,012134 | 96,099% | 4,2289 | 4,2099 |

Mediciones de velocidad (bf16vision, TP1 en una Radeon AI PRO R9700, KV int8, DFlash2 activo, sin caché de prefijo, prompt único de 32.495 tokens + 2.048 tokens generados): 2.313 tok/s de prefill y 70,78 tok/s de decode, con 1.622 de 5.010 tokens de draft aceptados. La misma medición sobre IQ4R-V4 dio 2.295 / 70,24 tok/s. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,16 GB para `i8vision` y 21,05 GB para `bf16vision`, más la caché KV en int8 y el overhead del runtime.
- GPU recomendadas: Radeon AI PRO R9700 (validada por el autor); GPUs AMD RDNA4 en general según el tag del repositorio.
- Cabe en GPU consumer de 24 GB de VRAM (por ejemplo, gama alta de AMD RDNA4); en GPUs de 16 GB no cabe el contenedor completo.
- Opciones de despliegue: runtime Radiance 2.3.0 o superior con el plugin `museglimmer_ct`, kernels `libr4d` y caché KV en int8 (Muse no soporta E4M3/fp8 KV). No es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser GGUF ni safetensors.
- Latencia y throughput: 2.313 tok/s de prefill y 70,78 tok/s de decode en TP1 sobre Radeon AI PRO R9700 con DFlash2 activo.
- La torre de visión puede colocarse en RAM (`vision-tower-placement ram`) para liberar VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---:|---|---:|---|---|
| Muse Glimmer 30B IQ4R-S-V4 (este) | 30B | no disponible | `.rad` (Radiance) | 19,16-21,05 GB | Apache-2.0 | KL 0,0268; 70,78 tok/s decode |
| Muse Glimmer 30B IQ4R-V4 | 30B | no disponible | `.rad` (Radiance) | 24,40 GiB | Apache-2.0 | KL 0,0121; 70,24 tok/s decode |
| Meta Muse Glimmer 30B (BF16) | 30B | no disponible | no disponible | no disponible | Apache-2.0 | Referencia de calidad (PPL 4,2099) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El contenedor solo funciona con el runtime Radiance; no es un checkpoint estándar y no puede cargarse con Transformers, llama.cpp, Ollama, vLLM ni TGI.
- Requiere el plugin `museglimmer_ct` y los kernels `libr4d`, además de Radiance 2.3.0 o superior para la variante `i8vision`.
- Muse no soporta caché KV en E4M3/fp8; es obligatorio usar caché KV en int8.
- La cuantización IQ4R-S-V4 prioriza el tamaño sobre la fidelidad: su KL medio es aproximadamente 2,2 veces el de IQ4R-V4, aunque su perplejidad es un 0,29% inferior a la referencia BF16.
- Las métricas de calidad son específicas del corpus KLD de Muse (271.810 posiciones), no benchmarks de tareas amplios.
- No se ha ejecutado ningún benchmark de calidad de imagen a gran escala; solo pruebas funcionales de humo.
- No hay datos publicados sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto del modelo base en la información disponible.
- La licencia Apache-2.0 se hereda del modelo base, pero el repositorio no concede derechos adicionales a los términos upstream; debe revisarse la política de uso de Meta (`USAGE_POLICY.md`).
- El autor no proporciona el número exacto de parámetros del contenedor ni la longitud de contexto soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/muse-glimmer-30b-iq4r-s-v4-radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante IQ4R-V4 (mayor calidad): https://huggingface.co/gostar77/muse-glimmer-30b-iq4r-v4-radiance
- Dataset de calibración: https://huggingface.co/datasets/gostar77/muse-glimmer-30b-iq4r-v4-calibration
- Pull request de Radiance que integra el soporte: https://codeberg.org/StillDeadcode/radiance/pulls/564
