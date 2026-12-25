# dbstraffin/Swift-Qwen4-35B-A3B-Radiance

## Resumen

Swift-Qwen4-35B-A3B-Radiance es una familia de contenedores cuantizados en formato `.rad` del modelo ukisai/Swift-Qwen4-35B-A3B, un finetune en bf16 de Qwen/Qwen4-35B-A3B, publicado por el usuario dbstraffin. El objetivo no es entrenar un modelo nuevo, sino ofrecer una escalera completa de cuantizaciones calibradas para ejecutar un MoE multimodal de 35B parámetros en una única GPU de 32 GB mediante el runtime Radiance.

La escalera cubre seis anchos de expertos enrutados (IQ2R-V4 a IQ8R-V4, con trellis u2 hasta u6 e i8 GPTQ en el ultimo), cada uno con dos variantes de drafter para decodificacion especulativa: el bloque MTP nativo del finetune y un drafter DFlash2 fusionado. La actualizacion del 25 de diciembre de 2026 reempaqueta todos los rungs DF2 con el drafter de contexto largo incoai/Qwen4-35B-A3B-DFlash2.

Su relevancia radica en combinar tres cosas poco habituales: cuantizacion calibrada con evaluacion KL publica frente al contenedor bf16 de referencia, soporte multimodal real (la torre de vision permanece en bf16, 333 pesos sin cuantizar) y un rango de ocupacion de VRAM que va de unos 13 GiB a unos 35 GiB, permitiendo servir el modelo en una Radeon AI PRO R9700 con tp1 hasta IQ6R-V4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4-35B-A3B: mezcla de atencion y estado recurrente, con bloque MTP nativo) |
| Parametros totales | 35B (segun el ID del modelo base) |
| Parametros activos | 3B (segun el sufijo A3B del ID; dato no detallado en la model card) |
| Longitud de contexto | no disponible (el repositorio referencia un drafter de contexto largo, pero no se especifica ventana del modelo base) |
| Tipos de cuantizacion | IQ2R-V4 (trellis u2), IQ3R-V4 (u3), IQ4R-V4 (u4), IQ5R-V4 (u5), IQ6R-V4 (u6), IQ8R-V4 (i8 GPTQ); ademas tronco i8 RTN, atencion `attn_qg`/`ssm_inz` en u5 trellis, mezcladores HC y par fc MTP en fp8_e4m3, cabeza de drafter u2 y overlay BF16 de proteccion de outliers |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (runtime Radiance 2.6.0) mas recetas `.recipe` |
| Tamano total del repositorio | 934.3 GB |
| Variantes de drafter | MTP nativo (bloque 40) y DFlash2 (RadixArk original o incoai 1215) |
| Calibracion | 999,936 tokens (semilla 3540, 41 capas logicas, 9,150 gramas de expert down) |
| Torres de vision | bf16 sin cuantizar, 333 pesos |
| Requisito de runtime | radiance >= 2.6.0, layout tp1 |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B parametros totales y 3B activos, sobre el que ukisai realizo un finetune en bf16 con bloque MTP nativo para decodificacion especulativa. La model card menciona capas con atencion y modulos de estado recurrente (`attn_qg`, `ssm_inz`), lo que apunta a una arquitectura hibrida; no aporta el numero de capas ni la ventana de contexto.

Este repositorio no entrena el modelo, lo cuantiza. La receta se deriva de la propia IQ4R-V4 del autor (estructura de davetha, formatos de proyeccion y metodologia de calibracion de SDC) y varia una sola dimension, el ancho de expertos enrutados; las otras 22 reglas de no-expertos son identicas byte a byte entre todos los rungs. La calibracion usa 999,936 tokens con semilla 3540 sobre 41 capas logicas y 9,150 gramas de expert down, compartidas por todos los rungs. Se aplica un censo de outliers que protege 24 expertos en bf16 repartidos en 9 capas, con la restriccion de paridad (numero par por capa), y se entrega como overlay `.recipe` que debe aplicarse primero.

Los rungs IQ7R-V4 (trellis u7) se convirtieron pero se retiraron del repositorio: el kernel MoE de Qwen4 en Radiance 2.6.0 no sirve el tipo u7, de modo que IQ6R-V4 es el ancho trellis maximo utilizable en esta arquitectura.

## Capacidades

- Generacion de texto y razonamiento con 35B parametros totales y 3B activos.
- Capacidades multimodales de imagen y texto a texto: la torre de vision se mantiene integra en bf16 en todos los contenedores, no es un modelo solo-texto con un adaptador cuantizado.
- Decodificacion especulativa mediante dos opciones de drafter: bloque MTP nativo en la cabeza 40, o drafter DFlash2 fusionado mediante `--reuse` o `rad-convert --replace-draft`.
- Ejecucion en un unico dispositivo (tp1) con gestion de miembros en host: la tabla PLE (n-gram) de unos 19 GiB en fp8_e4m3 y los embeddings de tokens se fijan en RAM bajo `placement: auto`.
- Soporte de GPU AMD dentro del ecosistema ROCm y RDNA4 (la model card esta orientada a una Radeon AI PRO R9700).
- Edicion y ajuste de cuantizacion a nivel de receta: cada rung incluye `.recipe` base, overlay de proteccion de outliers y receta companion de DFlash2.
- Idiomas y soporte de tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia multilingue y multimodal en equipo de sobremesa con GPU AMD: servir IQ4R-V4 en una Radeon AI PRO R9700 de 32 GB con tp1, ocupando unos 20 GiB de VRAM mas 23 GiB de host para la tabla PLE, para prototipar tareas de imagen y texto sin depender de un cluster.
- Despliegue de minimo coste en memoria: IQ2R-V4 reduce la ocupacion de VRAM a unos 13 GiB con un KL medio de 0.2775 frente al bf16, suficiente para pruebas internas o entornos donde la latencia de calidad no es critica.
- Entorno de maxima calidad dentro de una sola tarjeta: IQ6R-V4 ofrece KL medio 0.0852 y top-1 generativo del 91.17% con unos 29 GiB de VRAM, siendo el rung mas alto que cabe en una tarjeta de 32 GB.
- Aceleracion de decodificacion en produccion: al llegar a 269.5 tokens/s en generacion a 4k de contexto con el drafter DFlash2 1215 (frente a 254.4 con el drafter antiguo), el modelo resulta adecuado para servicios de generacion interactiva donde el rendimiento de decodificacion marca la experiencia.
- Trabajo con prompts largos: a 16k de contexto se mantienen 252.4 tokens/s y una aceptacion del 37.0% con el drafter 1215; a 64k, 252.3 tokens/s y 41.0% de aceptacion, frente a 33.7% del drafter antiguo, lo que mejora el coste de inferencia en tareas con documentos extensos.
- Experimentacion en cuantizacion: por su estructura de receta con 22 reglas de no-expertos identicas y anchos de expertos como unica variable, es una base limpia para comparar quirks de cuantizacion, calibrar nuevos rungs o reproducir la evaluacion KL con `bench_api.py --canonical`.
- Analisis de imagenes con calidad de pesos completa de vision: cualquier tarea que dependa de la percepcion visual (descripcion, lectura de capturas, extraccion de informacion de imagenes) se beneficia de que la torre de vision no se cuantiza en ningun rung.
- Servicio sobre dos tarjetas para maxima fidelidad: IQ8R-V4, con KL medio 0.0836 y unos 54 GiB de contenedor (unos 35 GiB excluyendo PLE), requiere dos R9700, siendo la opcion para calidad casi bf16 en produccion.

## Benchmarks y rendimiento

Evaluacion KL sobre 500 documentos `test_sft` de No Robots retenidos, 156,497 posiciones, spec-0, KV en bf16 y `kld-top: 512`, tomando como referencia el contenedor bf16 del finetune:

| Rung | Ancho de expertos | MTP .rad | DF2 .rad | VRAM (sin PLE) | KL medio | KL mediana | KL p99 | Top-1 (Gen) |
|---|---|---|---|---|---|---|---|---|
| IQ2R-V4 | u2 trellis | 31.6 GiB | ~31 GiB | ~13 GiB | 0.2775 | 0.0817 | 3.447 | 80.96% |
| IQ3R-V4 | u3 trellis | 36.1 GiB | ~35 GiB | ~17 GiB | 0.1464 | 0.0325 | 2.056 | 87.24% |
| IQ4R-V4 | u4 trellis | 39.3 GiB | 39.4 GiB | ~20 GiB | 0.1097 | 0.0209 | 1.623 | 88.08% |
| IQ5R-V4 | u5 trellis | 43.8 GiB | ~43 GiB | ~25 GiB | 0.0900 | 0.0155 | 1.333 | 90.92% |
| IQ6R-V4 | u6 trellis | 47.6 GiB | ~47 GiB | ~29 GiB | 0.0852 | 0.0145 | 1.293 | 91.17% |
| IQ8R-V4 | i8 GPTQ | 54.2 GiB | ~54 GiB | ~35 GiB | 0.0836 | 0.0140 | 1.260 | 91.07% |

A/B del drafter en IQ4R-V4 con `bench_api.py --canonical`, mediana de 5 x2 ejecuciones, comparando cabeza RadixArk frente a 1215:

| Contexto | tg antiguo | tg nuevo | Aceptacion antigua | Aceptacion nueva |
|---|---|---|---|---|
| 4k | 254.4 | 269.5 (+5.9%) | 37.7% | 45.2% (+7.5pp) |
| 16k | 244.0 | 252.4 (+3.4%) | 37.2% | 37.0% (plano) |
| 64k | 257.2 | 252.3 (-1.9%) | 33.7% | 41.0% (+7.3pp) |

El procesamiento de prompt (pp) se mantiene practicamente plano en las tres longitudes. No se publican benchmarks estandar de tarea como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM de inferencia: entre ~13 GiB (IQ2R-V4) y ~35 GiB (IQ8R-V4) en GPU, ademas de unos 23 GiB de RAM de host libres por la tabla PLE de ~19 GiB en fp8_e4m3 fijada en memoria.
- GPU objetivo: una Radeon AI PRO R9700 de 32 GB sirve IQ2R-V4 a IQ6R-V4; IQ8R-V4 necesita dos R9700.
- DRAM de host: ~23 GiB libres y `unlimited memlock` configurado.
- GPU NVIDIA: no disponible; la model card esta orientada a ROCm y RDNA4.
- Runtime: `radiance >= 2.6.0`, imagen `stilldeadcode/radiance:2.6.0`, TP1.
- Despliegue: Radiance con `.rad` y receta `.recipe`; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Throughput de decodificacion: 252-270 tokens/s con drafter DFlash2 en IQ4R-V4 para contextos de 4k a 64k; latencia de prompt no cuantificada (se informa como plana).
- Espacio en disco: el repositorio completo ocupa 934.3 GB, por lo que conviene descargar solo el rung y la variante necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance (este) | 35B totales / 3B activos | no disponible | Escalera IQ2R a IQ8R en `.rad` | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | bf16 de referencia | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | bf16 original | no disponible | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 | drafter de decodificacion especulativa | contexto largo (sin cifra) | no aplica | no disponible | Hugging Face |

## Limitaciones y advertencias

- El rung IQ7R-V4 se retira porque el kernel MoE de Qwen4 en Radiance 2.6.0 no sirve el tipo trellis u7; intentar usarlo provoca error de serving.
- Vinculacion estricta de version: convertir y servir deben hacerse con la misma imagen; no se debe servir con una imagen mas nueva que la de conversion.
- La dependencia de 23 GiB de RAM de host y `unlimited memlock` tiene implicaciones en contenedores y en maquinas con memoria limitada; si la tabla PLE no cabe en RAM, falla el arranque.
- IQ8R-V4 no cabe en una tarjeta de 32 GB; requiere tp2.
- El repositorio de 934.3 GB hace inviable un clonado completo en muchos entornos; hay que seleccionar ficheros.
- Los datos de rendimiento son de una plataforma concreta (RDNA4), tp1 y una version de runtime determinada; no garantizan traslado a otro hardware.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni resultados de benchmarks de tarea; la unica metrica de calidad publicada es la divergencia KL respecto al contenedor bf16.
- La actualizacion del drafter a 1215 empeora ligeramente el throughput a 64k (-1.9%) a cambio de una aceptacion 7.3 puntos mayor; conviene medir el impacto en coste de servidor.
- El uso comercial esta permitido por licencia Apache 2.0 en este repositorio, pero las licencias del modelo base y de los drafter fusionados no se detallan en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Modelo base (finetune bf16): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 1215: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
