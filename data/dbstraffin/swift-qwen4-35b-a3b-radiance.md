# dbstraffin/Swift-Qwen4-35B-A3B-Radiance

## Resumen

Swift-Qwen4-35B-A3B-Radiance es un paquete de contenedores cuantizados en formato `.rad` del modelo ukisai/Swift-Qwen4-35B-A3B, un finetune en bf16 del modelo MoE Qwen/Qwen4-35B-A3B. Lo publica el usuario dbstraffin y está pensado para el motor de inferencia Radiance sobre una única GPU de 32 GB, específicamente una Radeon AI PRO R9700 (tensor parallel 1) en entornos ROCm/RDNA4.

El aporte principal del repositorio es una escalera completa de cuantizaciones IQR-V4 (IQ2R-V4, IQ3R-V4, IQ4R-V4, IQ5R-V4, IQ6R-V4 e IQ8R-V4), en la que cada escalón modifica la anchura de cuantización de los expertos enrutados del MoE manteniendo la misma receta de calibración y de componentes no-expertos. Cada escalón incluye además dos variantes de drafter para decodificación especulativa: el bloque MTP nativo del finetune y un drafter DFlash2 fusionado a partir de incoai/Qwen4-35B-A3B-DFlash2.

Es relevante ahora porque demuestra que un MoE de la familia Qwen4 de 35B totales con 3B activos puede servirse íntegro (con el cuerpo no-experto en bf16 y la tabla PLE alojada en RAM del host) bajo el límite de 32 GB de VRAM mediante cuantización selectiva, pero con datos medidos de degradación de calidad (KL frente a bf16) para cada anchura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse mixture-of-experts) con bloque MTP nativo para decodificación especulativa; variantes adicionales con drafter DFlash2 |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | No disponible (el drafter DFlash2 es un finetune de contexto largo, pero no se publica la ventana del modelo principal) |
| Tipos de cuantizacion | IQR-V4: IQ2R-V4 (u2 trellis), IQ3R-V4 (u3 trellis), IQ4R-V4 (u4 trellis), IQ5R-V4 (u5 trellis), IQ6R-V4 (u6 trellis), IQ8R-V4 (i8 GPTQ); PLE en fp8_e4m3; cuerpo no-experto en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (contenedores Radiance); modelo base en bf16 |

## Arquitectura y entrenamiento

El modelo subyacente (ukisai/Swift-Qwen4-35B-A3B) es un finetune en bf16 de Qwen/Qwen4-35B-A3B, un transformer MoE sparse con 35B parámetros totales y 3B activos. Este repositorio no reentrena el modelo: convierte y empaqueta el finetune en contenedores Radiance `.rad`, aplicando una receta de calibración común a toda la escalera y cuantizando selectivamente los expertos enrutados (anchura u2–u6 trellis o i8 GPTQ en IQ8R-V4) mientras mantiene el cuerpo no-experto (lineales del tronco, atención, mezcladores HC, proyecciones PLE y lm_head) en bf16. Una tabla PLE (n-gram) de aproximadamente 19 GiB en fp8_e4m3 se aloja en RAM del host mediante `ngram-placement: auto` (RAM bloqueada, con memlock ilimitado y ~23 GiB libres) o vía page cache con `ngram-placement: disk`.

La inferencia incorpora decodificación especulativa con dos opciones de drafter por escalón: el bloque MTP nativo del finetune y un drafter DFlash2 (incoai/Qwen4-35B-A3B-DFlash2, el finetune de contexto largo de 1215 pasos del drafter de RadixArk), reempaquetado con `rad-convert 2.13.0 --replace-draft` sustituyendo 76 pesos del drafter. El 2026-12-26 se corrigió un fallo de protección: los contenedores DF2 construidos el 2026-12-13 y 15 se habían generado sin la receta de protección de outliers en bf16, dejando 24 expertos censales (9 capas) a la anchura del escalón en lugar de bf16; todos los `-df2.rad` fueron re-mergeados con la cadena completa de 57 reglas y la cabeza de 1215 pasos.

En la evaluación A/B de IQ4R-V4 con la cabeza 1215 frente a la anterior (mediana de 5×2 ejecuciones con `bench_api.py --canonical`), los resultados fueron: en 4k, tg 254.4 → 269.5 tok/s (+5.9%) y aceptación 37.7% → 45.2%; en 16k, tg 244.0 → 252.4 (+3.4%) y aceptación 37.2% → 37.0%; en 64k, tg 257.2 → 252.3 (−1.9%) y aceptación 33.7% → 41.0%. Un experimento adicional rechazado en el que se mantuvo la tabla PLE en bf16 (38.15 GiB en disco, contenedor de 62.8 GiB) solo movió el KL medio de 0.0900 a 0.0880 (−2.2% relativo) con top-1 plano (0.8949 → 0.8947), por lo que no se publican contenedores con PLE en bf16.

## Capacidades

- Entrada multimodal imagen + texto a texto (pipeline declarado `image-text-to-text`), heredada del modelo base Swift-Qwen4-35B-A3B.
- Generación de texto y razonamiento mediante arquitectura MoE con 3B parámetros activos.
- Decodificación especulativa integrada: drafter MTP nativo y drafter DFlash2 de contexto largo en cada escalón.
- Servicio sobre ROCm con optimizaciones específicas para RDNA4 (p. ej. Radeon AI PRO R9700) y arquitectura de memoria mixta GPU+host para la tabla PLE.
- No se ha publicado en la model card información sobre tool calling, function calling, agentes, capacidades específicas de código o matemáticas, ni multilingüismo; estos puntos figuran como no disponibles.

## Casos de uso

- Inferencia en local con una sola GPU de 32 GB: los escalones IQ2R-V4 a IQ6R-V4 caben en una Radeon AI PRO R9700 con aproximadamente 13–29 GiB de footprint de GPU (excluyendo PLE en host), lo que permite servir un MoE de 35B sin infraestructura de centro de datos.
- Servicio de modelo multimodal con entrada de imagen y texto: el pipeline `image-text-to-text` del modelo base permite tareas de descripción, extracción o razonamiento sobre imágenes servidas vía Radiance en ROCm.
- Experimentación con cuantización selectiva en MoE: la escalera IQ2R–IQ8R con curvas KL medidas permite elegir el punto de ancho óptimo según tolerancia de calidad (KL medio de 0.2775 a 0.0836 frente a bf16) y presupuesto de VRAM.
- Investigación en decodificación especulativa en entornos ROCm: los dos drafter por escalón permiten comparar MTP nativo y DFlash2 con valores de aceptación reportados (p. ej. 45.2% a 4k y 41.0% a 64k en IQ4R-V4).
- Evaluación de despliegues con memoria heterogénea GPU+host: `ngram-placement: auto` o `disk` para la tabla PLE permite estudiar throughput y latencia cuando se reservan ~23 GiB de RAM bloqueada cableada.
- Prototipado de aplicaciones conversacionales o de razonamiento en hardware AMD, replicando el modelo base sin depender de kernels CUDA, siempre que se acepte el formato `.rad` y el runtime Radiance.

## Benchmarks y rendimiento

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de calidad son de divergencia KL frente al contenedor bf16 del finetune, con 500 documentos held-out de No Robots `test_sft`, 156.497 posiciones, spec-0, KV en bf16 y `kld-top: 512`:

| Escalon | Anchura expertos | MTP .rad | DF2 .rad | VRAM (excl. PLE) | KL medio | KL mediana | KL p99 | Top-1 (Gen) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2R-V4 | u2 trellis | 31.6 GiB | ~31 GiB | ~13 GiB | 0.2775 | 0.0817 | 3.447 | 80.96% |
| IQ3R-V4 | u3 trellis | 36.1 GiB | ~35 GiB | ~17 GiB | 0.1464 | 0.0325 | 2.056 | 87.24% |
| IQ4R-V4 | u4 trellis | 39.3 GiB | 39.4 GiB | ~20 GiB | 0.1097 | 0.0209 | 1.623 | 88.08% |
| IQ5R-V4 | u5 trellis | 43.8 GiB | ~43 GiB | ~25 GiB | 0.0900 | 0.0155 | 1.333 | 90.92% |
| IQ6R-V4 | u6 trellis | 47.6 GiB | ~47 GiB | ~29 GiB | 0.0852 | 0.0145 | 1.293 | 91.17% |
| IQ8R-V4 | i8 GPTQ | 54.2 GiB | ~54 GiB | ~35 GiB | 0.0836 | 0.0140 | 1.260 | 91.07% |

El KL mejora monótonamente con la anchura de los expertos (0.2775 → 0.0836). El experimento con PLE en bf16 rechazado no se publica como contenedor. No hay resultados de throughput más allá de los valores de tok/s (tg) del A/B de IQ4R-V4: 269.5 tok/s a 4k, 252.4 a 16k y 252.3 a 64k con la cabeza 1215.

## Requisitos de hardware

- VRAM de GPU por escalón (excluyendo PLE, que reside en RAM del host): ~13 GiB (IQ2R-V4), ~17 GiB (IQ3R-V4), ~20 GiB (IQ4R-V4), ~25 GiB (IQ5R-V4), ~29 GiB (IQ6R-V4) y ~35 GiB (IQ8R-V4).
- GPU objetivo: una Radeon AI PRO R9700 (32 GB, RDNA4/ROCm, tp1). Los escalones IQ2R-V4 a IQ6R-V4 caben en una sola tarjeta de 32 GB; IQ8R-V4 requiere dos R9700.
- RAM de host: ~23 GiB libres con memlock ilimitado en `ngram-placement: auto` (la tabla PLE fp8_e4m3 ocupa ~19 GiB y no debe residir en VRAM, ya que en tarjeta reduce la memoria para el plano de expertos a ~4–8 GiB). `ngram-placement: disk` evita la RAM bloqueada a costa de lecturas más lentas desde page cache.
- Contenedor en disco: entre 31.6 GiB (IQ2R-V4 MTP) y 54.2 GiB (IQ8R-V4 MTP), aproximadamente; el repo ocupa 1163.2 GB en total por incluir los 12 contenedores (6 escalones × MTP + DF2).
- Opciones de despliegue: runtime Radiance, imagen 2.13.0 o compatible (`rad-convert 2.13.0` para la herramienta de conversión); entornos ROCm/RDNA4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los únicos datos publicados son generación de tok/s con decodificación especulativa en IQ4R-V4 (269.5 tok/s a 4k, 252.4 a 16k, 252.3 a 64k, mediana de 5×2 ejecuciones); prefill (`pp`) reportado como ~plano sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance (este repo) | 35B totales / 3B activos | no disponible | Ladder IQ2R–IQ8R v4 (.rad) | Apache-2.0 | `.rad` (Radiance) | Hugging Face, chamber ROCm/RDNA4 |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B | no disponible | bf16 | no indicada en la información | bf16 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo origen) | 35B / 3B | no disponible | bf16 (oficial) | no indicada en la información | no disponible | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 (drafter) | no disponible (drafter) | contexto largo (finetune 1215 pasos) | no disponible | no indicada | no disponible | Hugging Face |

La información proporcionada no incluye comparativas de rendimiento frente a otros modelos; los datos de KL y aceptación son frente al contenedor bf16 del mismo finetune.

## Limitaciones y advertencias

- Dependencia de un runtime propietario o dedicado: los contenedores `.rad` solo se sirven con Radiance (2.13.0 para el re-merge del drafter); no hay conversión publicada a GGUF, safetensors ni otros formatos estándar.
- Requisitos de infraestructura no triviales: 32 GB de VRAM en una GPU RDNA4/ROCm, ~23 GiB de RAM bloqueada para PLE y `memlock` sin límite en modo `auto`; IQ8R-V4 exige dos GPUs.
- Calidad degradada frente a bf16: el escalón IQ2R-V4 presenta un KL medio de 0.2775 y una aceptación top-1 del 80.96%; incluso IQ8R-V4 baja a 0.0836 y 91.07%. La cuantización no es neutral.
- Riesgo histórico de contenedores DF2 sin protección: antes del 2026-12-26 algunos archivos carecían de la receta bf16 protectora de outliers en 24 expertos censales; se recomienda usar solo los `-df2.rad` actualizados.
- Riesgo de alucinación, sesgos y capacidades multilingües: no hay documentación publicada en la información disponible; debe evaluarse de forma independiente antes de producción.
- La licencia Apache-2.0 se declara para este repositorio y el base_model ukisai/Swift-Qwen4-35B-A3B; la de Qwen/Qwen4-35B-A3B no aparece en la información, verifíquese antes de uso comercial.
- No se publica la ventana de contexto oficial del modelo principal ni datos de tool calling; no debe asumirse compatibilidad con APIs de function calling.
- El repositorio ocupa 1163.2 GB a causa de los 12 contenedores; prever espacio en disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Modelo base (finetune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Discusión del autor sobre el fallo de protección: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance/discussions/2 (citada en la model card como discussion #2)
