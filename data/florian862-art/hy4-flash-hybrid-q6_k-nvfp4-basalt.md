# florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt

## Resumen

Hy4-flash Hybrid Q6_K/NVFP4 es una cuantizacion hibrida del modelo multimodal Hy4-flash de Tencent, publicada por el usuario florian862-art para el motor de inferencia Basalt. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad image-text-to-text, orientado a despliegue local en estaciones de trabajo con GPU NVIDIA Blackwell y grandes cantidades de RAM. El pack combina capas cuantizadas en Q6_K (25 capas seleccionadas por sensibilidad) y NVFP4 (16 capas), reduciendo el peso en disco a 169,6 GiB frente a los 184 GiB de un Q6_K completo de 41 capas.

La relevancia de esta ficha radica en que ofrece un equilibrio medido entre calidad y requisitos de memoria: segun el autor, reduce la divergencia KLD media un 33,1 % respecto al pack oficial NVFP4 (0,13973 frente a 0,209) y eleva el Top-1 a 89,29 %, cerrando aproximadamente el 74 % de la brecha hacia el Q6_K completo con 14 GiB menos de RAM y un 20-25 % mas de velocidad. El modelo esta pensado para quienes necesitan ejecutar un MoE multimodal de gran tamano en hardware de consumo o workstation sin renunciar a calidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (25 capas), NVFP4 (16 capas), Q8_0, BF16, F8_E4M3_RAW (Engram) |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License v1.0) |
| Formato de pesos | .basalt v2 (formato nativo del motor Basalt) |
| Tamano del repo | 182,1 GB |
| Tamano en disco del pack | 169,6 GiB |
| RAM cargada | 100,0 GiB (+ ~7,2 GiB GPU) |
| RAM recomendada | 192 GB (128 GB justo) |

## Arquitectura y entrenamiento

El modelo base es `tencent/Hy4-flash`, un MoE multimodal de 41 capas segun la documentacion del pack. Esta cuantizacion se construye directamente desde el checkpoint oficial BF16 de Tencent con redondeo deterministico y sin datos de calibracion. La seleccion de capas se realizo mediante un barrido de sensibilidad en 5 bloques que mostro que aproximadamente el 95 % de la ganancia de calidad de Q6_K se concentra en las capas L01-08 y L17-33; esas 25 capas se cuantizan en Q6_K y las 16 restantes en NVFP4.

El pack incluye un componente Engram de 59,0 GiB en formato F8_E4M3_RAW sin perdida, que se mantiene mapeado en memoria (mmap) sobre SSD NVMe y no consume RAM. La inferencia se ejecuta en el motor Basalt, con soporte de decodificacion especulativa (`--spec 8`), KV cache en FP8 y modo multi-GPU con reparto por pesos de enrutamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto.
- Arquitectura MoE con enrutamiento de expertos.
- Soporte de decodificacion especulativa para acelerar la generacion.
- Ejecucion multi-GPU con `--gpu-mode split` y `--parallel N`.
- Compatibilidad directa con el motor Basalt sin parches (formato `.basalt` v2 estandar).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia multimodal local en workstation: el modelo procesa pares imagen-texto en equipos con 192 GB de RAM y GPU Blackwell, adecuado para prototipado de aplicaciones de vision-lenguaje sin depender de la nube.
- Despliegue en estaciones de trabajo con 2x RTX 5070 Ti: segun las mediciones del autor, alcanza 1.499 t/s en prefill de 16.384 tokens y 43-70 t/s en generacion, lo que permite uso interactivo en codigo y prosa.
- Evaluacion de calidad de cuantizacion: el pack sirve como referencia para comparar KLD y Top-1 frente a otros niveles de cuantizacion (Q5_K/Q4_K, Q4_K/Q3_K) en pipelines de investigacion sobre compresion de modelos.
- Generacion de codigo asistida: con ~45-52 t/s en streaming de codigo medidos por el autor, es viable como asistente de programacion local en entornos con hardware de gama alta.
- Procesamiento de documentos con imagenes: la combinacion de contexto multimodal y cuantizacion de alta calidad permite extraer y resumir informacion de capturas, diagramas o PDF renderizados en ingles y chino.
- Investigacion sobre MoE multimodales: el modelo permite estudiar el comportamiento de expertos y el enrutamiento en un MoE de gran escala ejecutado localmente, con metricas de KLD y perplejidad reproducibles mediante `basalt-bench`.

## Benchmarks y rendimiento

Datos medidos con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` (25.500 filas, perplejidad base 18,4162):

| Pack | Tamano disco | RAM cargada | KLD medio | p99 KLD | Top-1 |
|---|---|---|---|---|---|
| 25L-Q6_K / 16L-NVFP4 (este pack) | 169,6 GiB | 100,0 GiB | 0,13973 | 2,4752 | 89,29 % |
| 25L-Q5_K / 16L-Q4_K-Q5_K | 159,7 GiB | 91,0 GiB | 0,14435 | 2,4083 | 88,86 % |
| Hy4-flash-NVFP4 oficial | 147,8 GiB | 77,8 GiB | 0,209 | ~3,21 | 86,14 % |
| 25L-Q4_K / 16L-Q3_K | 139,7 GiB | 71,0 GiB | 0,23735 | 3,7949 | 85,08 % |

Rendimiento medido en 2x RTX 5070 Ti 16 GB + Intel Core Ultra 7 270K Plus + 192 GB DDR5 (`--gpu-mode split --kv fp8 --spec 8`):

| Metrica | Valor |
|---|---|
| Prefill (pp16384) | 1.499 t/s |
| Generacion conversacional | 43 t/s |
| Generacion estructurada | 70 t/s |
| Generacion de prosa | 49 t/s |
| Codigo en streaming | 45-52 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 100,0 GiB cargada (+ ~7,2 GiB en GPU); se recomienda 192 GB, con 128 GB como configuracion justa. El componente Engram de 59,0 GiB reside en SSD NVMe via mmap.
- GPU: orientado a NVIDIA Blackwell; el autor lo recomienda para configuraciones con 192 GB de RAM y GPU Blackwell.
- Configuracion medida: 2x RTX 5070 Ti 16 GB con reparto multi-GPU (`--gpu-mode split`).
- No cabe en una GPU de consumo individual; requiere reparto entre varias GPU o volcado a SSD.
- Despliegue: motor Basalt (formato `.basalt` v2), con soporte de KV cache FP8 y decodificacion especulativa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 1.499 t/s en prefill de 16K tokens y 43-70 t/s en generacion segun el tipo de tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash Hybrid Q6_K/NVFP4 (este pack) | no disponible (MoE) | no disponible | 0,13973 / 89,29 % | tencent-hy-license | Hugging Face, 13.988 descargas |
| Hy4-flash Hybrid Q5_K/Q4_K-Q5_K | no disponible (MoE) | no disponible | 0,14435 / 88,86 % | tencent-hy-license | Hugging Face |
| Hy4-flash-NVFP4 oficial (jesdga) | no disponible (MoE) | no disponible | 0,209 / 86,14 % | tencent-hy-license | Hugging Face |
| Hy4-flash Hybrid Q4_K/Q3_K | no disponible (MoE) | no disponible | 0,23735 / 85,08 % | tencent-hy-license | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de rendimiento en castellano.
- Licencia Tencent Hy License v1.0: es necesario revisar sus terminos antes de cualquier uso comercial, ya que es una licencia "other" con restricciones propias de Tencent.
- Requiere el motor Basalt y hardware especifico (GPU Blackwell, 192 GB de RAM recomendados); no es portable a otros runtimes sin conversion.
- El modelo es una cuantizacion de terceros, no oficial de Tencent; la calidad depende del esquema de seleccion de capas del autor y de la ausencia de calibracion.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se documentan evaluaciones de seguridad ni filtros de contenido.
- El componente Engram depende de almacenamiento NVMe rapido; un SSD lento degradara el rendimiento.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El pack esta marcado como compatible con Basalt "stock", pero las versiones del motor pueden afectar la reproducibilidad de los benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt (URL proporcionada: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt)
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md
- Informe de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Checkpoint Basalt oficial: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Pack Q5_K/Q4_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack Q4_K/Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Pull requests del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
