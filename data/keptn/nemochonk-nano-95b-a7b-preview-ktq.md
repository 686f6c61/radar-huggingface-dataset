# keptn/nemochonk-nano-95B-a7b-preview-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Preview KTQ es una cuantizacion de cuatro bits en formato trellis-coded MXFP4 (denominada HEPH) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario keptn bajo el identificador `keptn/nemochonk-nano-95B-a7b-preview-ktq`. Se distribuye como cuatro ficheros de pesos para el runtime radiance sobre tarjetas AMD RDNA 4 (`gfx1201`), con el objetivo de reducir el peso de un modelo MoE de 95.000 millones de parametros totales y 7.000 millones activos hasta un rango de 46,5 a 54,3 GB sin alejarse demasiado de los pesos originales.

El paquete sustituye a los ficheros previos `h382` y `h406`: a igual tamano ofrece menor divergencia KL respecto al modelo original y mayores velocidades de prefill y decodificacion. Cada variante (`m382`, `m357`, `m332`, `m313`) corresponde a un numero distinto de bits reales por peso en los expertos enrutados, incluidas las escalas, multiplicado por 100, promediado sobre todas las capas de expertos. El modelo conserva capacidad de vision y se expone con el pipeline `image-text-to-text`.

Es relevante ahora porque demuestra que un MoE multimodal de 95B/A7B puede ejecutarse en dos GPU de consumo profesional de 32 GB (por ejemplo, Radeon R9700) manteniendo contextos efectivos superiores al millon de tokens en cache KV FP8, con una divergencia respecto al original de solo 0,00045 sobre el suelo de ruido en el fichero `m382`. La actualizacion del repositorio es del 29 de diciembre de 2026 y acumula 12.322 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capacidad de vision (hereda la del modelo base) |
| Parametros totales | 95B (segun nombre del modelo base) |
| Parametros activos | 7B (segun nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens por sesion (limite single-session del runtime) |
| Tipos de cuantizacion | KTQ-v1 trellis-coded MXFP4 (HEPH); variantes `m382`, `m357`, `m332`, `m313` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | Ficheros propietarios KTQ/HEPH para el runtime radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts multimodal (pipeline `image-text-to-text`) con 95.000 millones de parametros totales y 7.000 millones activos por token, lo que se corresponde con un ratio de activacion entorno al 7,4 %. La model card del pack cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se empleo RLHF, DPO o una fase de razonamiento adicional sobre el modelo base.

La innovacion tecnica del pack es la cuantizacion trellis-coded MXFP4 con escalas compartidas por bloques, implementada como plugin `radiance-ktq`. Ademas, el runtime soporta un drafter MTP (multi-token prediction) que acelera la decodificacion; el pack reporta entre 2,35 y 2,45 tokens aceptados por paso frente a 2,39 del fichero legacy `h382` sobre 104 textos. Los ficheros se han codificado y leido una sola vez, y las metricas KL se han medido sobre los documentos propios del autor, no sobre WikiText, por lo que no son directamente comparables con cifras de otras fichas.

## Capacidades

- Generacion de texto, razonamiento y codigo, heredadas del modelo base MoE/Nano 95B/A7B.
- Entrada de imagen y texto (pipeline `image-text-to-text`): admite prompts multimodales.
- Soporte de tool calling: la model card menciona explicitamente "tool-use texts" en la evaluacion de KL, lo que implica capacidad de funcionamiento con herramientas.
- Sesiones de agente largas: se han evaluado documentos de hasta 761.000 tokens descritos como "an agent session, a code repository, a book".
- Contexto efectivo enorme: hasta 1.048.576 tokens por sesion y entre 678.784 y 1.699.440 tokens totales segun la variante y el tipo de cache KV (`fp8` o `bf16`).
- Decodificacion especulativa mediante drafter MTP incluido en el runtime.
- Capacidades multilingues: no disponible (no se detalla lista de idiomas).

## Casos de uso

- Sesiones de agente de larga duracion: el fichero `m357` permite mas de 1,3 millones de tokens totales de contexto en cache FP8 sobre dos tarjetas de 32 GB, suficiente para mantener un agente activo con historial extenso y multiples llamadas a herramientas.
- Analisis de repositorios de codigo completos: los ficheros `m382` y `m357` se han evaluado sobre documentos de 536k a 761k tokens, por lo que soportan ingestas de repositorios enteros con decodificacion de 98,00 % de coincidencia top-1 frente al modelo original.
- Asistencia multimodal en produccion: el pipeline `image-text-to-text` habilita tareas de descripcion de imagenes, extraccion de informacion de capturas o razonamiento sobre diagramas combinado con el contexto largo.
- Atencion al cliente automatizada: la ventana de 1.048.576 tokens y el soporte de tool calling permiten gestionar conversaciones multi-turno con historial extenso y consultas a sistemas externos en un mismo contexto.
- Cuantizacion y despliegue en infraestructura AMD: para entornos con Radeon R9700 u otras GPU RDNA 4 (`gfx1201`), el pack ofrece un camino de despliegue directo con prefill aproximado de 13,3k tok/s a 8k de profundidad.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de cuatro variantes con curvas KL publicas (0,00316 a 0,00788 en textos cortos) permite escoger el punto de operacion segun el presupuesto de VRAM y las necesidades de contexto.
- Servicio concurrente con 8 usuarios: el pack reporta 766-834 tok/s de decodificacion con ocho usuarios concurrentes sobre dos R9700, cifra relevante para dimensionar un servicio multi-cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente metricas de divergencia KL respecto al modelo original y rendimiento del runtime, presentadas a continuacion.

| Fichero | KL (corto) | KL 99 % | Top-1 | Prefill (tok/s) | 1 usuario | 8 usuarios | Contexto FP8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| m382 | 0,00316 | 0,034 | 97,81 % | 13,3k | 288 | 766 | 1,10M |
| m357 | 0,00423 | 0,046 | 97,49 % | 13,3k | 287 | 793 | 1,32M |
| m332 | 0,00601 | 0,067 | 97,04 % | 13,3k | 289 | 826 | 1,54M |
| m313 | 0,00788 | 0,089 | 96,65 % | 13,2k | 292 | 834 | 1,70M |
| Legacy h406 | 0,00444 | 0,045 | 97,40 % | 12,1k | 274 | 690 | 0,87M |
| Legacy h382 | 0,00622 | 0,067 | 97,00 % | 11,8k | 267 | 724 | 1,07M |
| Suelo de ruido | 0,00271 | 0,029 | 98,01 % | - | - | - | - |

| Fichero | KL (34k-180k) | KL (536k-761k) | Top-1 (536k-761k) |
|---|---:|---:|---:|
| m382 | 0,00225 | 0,00271 | 98,00 % |
| m357 | 0,00283 | 0,00339 | 97,78 % |
| m332 | 0,00382 | 0,00454 | 97,49 % |
| m313 | 0,00472 | 0,00569 | 97,21 % |
| Legacy h406 | 0,00318 | 0,00389 | 97,64 % |
| Legacy h382 | 0,00431 | 0,00518 | 97,31 % |
| Suelo de ruido | 0,00188 | 0,00228 | 98,19 % |

Las cifras de velocidad proceden de BetterBench `--quick` sobre dos Radeon R9700 a 210 W con el drafter MTP activado; el autor señala que el release `r0.7.13` del plugin es entre un 5 y un 10 % mas rapido que las cifras mostradas.

## Requisitos de hardware

- VRAM por tarjeta con TP2 (dos GPU de 32 GB, reparto de pesos):

| Fichero | Peso por tarjeta | Contexto `fp8` KV | Contexto `bf16` KV |
|---|---:|---:|---:|
| m382 | 23,1 GiB | 1.097.280 | 678.784 |
| m357 | 21,8 GiB | 1.316.256 | 814.240 |
| m332 | 20,5 GiB | 1.535.216 | 949.696 |
| m313 | 19,5 GiB | 1.699.440 | 1.051.296 |
| Legacy h406 | 24,3 GiB | 869.184 | 537.792 |
| Legacy h382 | 23,1 GiB | 1.068.608 | 661.152 |

- GPU recomendadas: dos AMD Radeon R9700 de 32 GB con arquitectura RDNA 4 (`gfx1201`), configuracion probada por el autor. Las cifras de TP4 solo aparecen en la fila legacy h406 para documentos largos.
- GPUs consumer: el modelo no cabe en una tarjeta consumer de 24 GB (peso por tarjeta minimo de 19,5 GiB con TP2); requiere como minimo dos GPU de 32 GB.
- Opciones de despliegue: exclusivamente el runtime radiance en su version `stilldeadcode/radiance:2.13.0` con el plugin `radiance-ktq` `ktq-2.13.0-r0.7.10` o superior (recomendado `ktq-2.13.0-r0.7.13`). No se ofrecen pesos safetensors, GGUF ni compatibilidad con vLLM, llama.cpp u Ollama.
- Rendimiento: prefill de 13,3k tok/s a 8k de profundidad, 287-292 tok/s en decodificacion con un usuario y 766-834 tok/s con ocho usuarios, medidos sobre dos R9700 a 210 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview KTQ m382 (este) | 95B / 7B activos | 1.048.576 tokens por sesion | KL 0,00316 frente al original; 97,81 % top-1 | mistral-5-ecosystem-open-weight-license | HF, solo runtime radiance |
| NemoChonk-Nano-95B-A7B-Preview KTQ m357 | 95B / 7B activos | 1.048.576 tokens por sesion | KL 0,00423; 97,49 % top-1 | mistral-5-ecosystem-open-weight-license | HF, 51,5 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B / 7B activos | no disponible en la informacion | referencia (KL 0 frente a si mismo) | mistral-5-ecosystem-open-weight-license | HF (modelo base) |
| No disponible | - | - | - | - | - |

No se disponen de datos de rendimiento frente a otros modelos de la misma categoria (por ejemplo MoE de ~95B/A7B de otros fabricantes), por lo que la comparativa se limita a las variantes internas del pack y al modelo base.

## Limitaciones y advertencias

- Solo funcionan con el runtime radiance 2.13.0 y el plugin radiance-ktq (version recomendada r0.7.13); no son ficheros safetensors ni GGUF y no pueden cargarse en vLLM, llama.cpp, Ollama ni TGI.
- Requieren hardware AMD RDNA 4 (`gfx1201`); no se garantiza su ejecucion en GPU NVIDIA ni en generaciones AMD anteriores.
- La licencia es `mistral-5-ecosystem-open-weight-license`, etiquetada como `other` en Hugging Face; deben revisarse sus condiciones antes de uso comercial.
- Los datos de KL se han medido sobre documentos propios del autor y no sobre conjuntos publicos como WikiText, de modo que no son directamente comparables con metricas de otras fichas de cuantizacion.
- La variante `m313` presenta una divergencia claramente superior (KL 0,00788 frente a 0,00316 de `m382`); util solo si la VRAM es critica.
- En textos cortos, `h406` legacy ofrece un peor caso (99,9 % de tokens) un 11 % inferior a `m357`; para textos de 34k a 180k son equivalentes.
- En textos de uso de herramientas, `m332` es ligeramente peor que `h382` (7 % de diferencia en la metrica reportada).
- El modelo hereda el riesgo de alucinacion y los sesgos del modelo base, que no se documentan en la ficha del pack.
- No se detallan los idiomas soportados; no debe asumirse cobertura multilingue completa sin validacion.
- Los ficheros se han codificado y leido una sola vez; no hay proceso de re-evaluacion independiente publicado.
- El limite de contexto single-session es de 1.048.576 tokens; el contexto total con concurrencia depende del tipo de cache KV (`fp8` o `bf16`) y decrece en `bf16` hasta 678.784 tokens en `m382`.

## Enlaces

- Ficha del pack: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-preview-ktq
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq (release recomendada): https://git.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.7.13
- BetterBench (herramienta de evaluacion): https://github.com/GGZ14/BetterBench
