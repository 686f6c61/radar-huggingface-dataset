# ashe-wb/Hy4.1-Flash-Sushi-STQ-4bpw

## Resumen

Hy4.1-Flash-Sushi-STQ-4bpw es una cuantizacion a 4 bits por peso (4bpw) del modelo multimodal `tencent/Hy4.1-flash` de Tencent, publicada por el usuario `ashe-wb`. El pack emplea el esquema Sushi Trellis Quant (STQ) generado con Sushi 2.0 / Bento y ocupa 135,93 GiB repartidos en 89 shards de safetensors. Su objetivo es permitir que un modelo MoE multimodal de gran tamano quepa integramente en un Mac con Apple Silicon y 96 GiB de memoria unificada, manteniendo los 512 de los 512 expertos enrutados residentes en memoria junto con el tronco, el drafter DFly2.1 y el codificador visual ViT.

El modelo combina arquitectura MoE con capacidades de imagen-texto a texto, un drafter de decodificacion especulativa (DFly2.1) y tablas Engram cuantizadas a int8 simetrico por fila que se leen en streaming desde SSD. Con estas optimizaciones el autor reporta un pico de 84,7 GB en Metal con contexto de 64k y decodificacion de entre 70 y 159 tok/s segun la carga, sin intercambio a disco de expertos.

Es relevante ahora porque demuestra que una cuantizacion de 4 bits con calibracion por capas y Hessian de activaciones a 64k tokens permite servir modelos frontier en hardware de consumo de gama alta, algo hasta ahora reservado a clusters con GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer disperso) con drafter especulativo DFly2.1, torre de vision ViT y tablas Engram; tag de arquitectura `hy_v4_flash` |
| Parametros totales | No disponible (el autor no publica recuento de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (configuracion de referencia del autor) |
| Tipos de cuantizacion | STQ 4bpw en expertos enrutados (PAIR1 K=4), SPEC1 K=6 en tronco/embedding/lm_head, SPEC1 K=4 en DFly2.1, FAST8 en ViT, `sym_i8_row` en tablas Engram; KV cache `sushi-int8` con grupo de 16 |
| Idiomas soportados | No disponible |
| Licencia | `tencent-hy-license` (licencia propia de Tencent, heredada del modelo base) |
| Formato de pesos | safetensors (89 shards, 135,93 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos dispersa con 41 capas MoE y 512 expertos enrutados por capa, segun los datos de la receta de cuantizacion. Incluye un tronco denso con embedding y `lm_head`, un codificador visual Huanyuan Hy4.1 ViT, un drafter de decodificacion especulativa denominado DFly2.1 y cuatro capas de tablas Engram. El pack cuantizado se construyo con Sushi 2.0 / Bento (rama `feat/hy41-flash`, commit `49d4664`) y `pack_revision: capture-08779ec65317`.

La calibracion se realizo sobre 65.536 tokens en 32 ventanas de 2.048 tokens: 16 ventanas de WikiText-103 en bruto y 16 de codigo extraido de `src/bento/calib/code.txt`. La captura del Hessian de activaciones se hizo en modo `layer-major` a contexto completo de 64k con KV sin cuantizar (`--kv-quant off`). Los 41 bloques MoE (69,55 GiB) usan cuantizacion uniforme PAIR1 K=4 con `tile_order: pair_major`; el tronco, embedding y `lm_head` (465 bancos, 5,85 GiB) usan SPEC1 K=6; el drafter DFly2.1 (476 MiB) usa SPEC1 K=4 salvo `logit_correction.out_proj`, que se mantiene en K=6; el ViT (506 MiB) usa FAST8 con 162 bancos; y las tablas Engram (4 capas, 60,2 GiB en disco) se almacenan en `sym_i8_row`, con cache de filas en RAM de aproximadamente 0,45 GiB servida en streaming desde SSD. No hay informacion sobre el proceso de entrenamiento del modelo base (datos, RLHF/DPO, etapas de alineamiento).

## Capacidades

- Generacion de texto multimodal a partir de imagen y texto (`image-text-to-text`).
- Razonamiento conversacional multi-turno en modo instruct.
- Ventana de contexto de hasta 131.072 tokens.
- Decodificacion especulativa integrada mediante el drafter DFly2.1 para acelerar la generacion.
- Soporte de tablas Engram con cache parcial en RAM y lectura en streaming desde disco.
- No disponible: soporte de tool calling, agentes, multilingueismo o modos de razonamiento extendido, ya que la informacion del pack no los documenta.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: el pack cabe completo en 96 GiB de memoria unificada con contexto de 131.072 tokens, lo que permite trabajar con un modelo multimodal frontier sin depender de la nube.
- Analisis de documentos e imagenes en contexto largo: el modelo puede ingerir imagenes y texto extenso en una sola sesion, util para revision de contratos, informes tecnicos o contenidos audiovisuales anotados.
- Generacion de codigo asistida en estaciones de trabajo: la decodificacion alcanza entre 87,5 y 159,2 tok/s en la carga de codigo del autor, suficiente para autocompletado y refactorizacion interactiva.
- Procesamiento de corpus de investigacion con privacidad: al ejecutarse localmente y con cuantizacion int8 de tablas Engram, permite analizar datos sensibles sin enviarlos a servicios externos.
- Evaluacion de cuantizaciones para investigacion: el pack publica la receta completa de calibracion, revision y presupuesto de memoria, lo que sirve como linea base reproducible para comparar tecnicas de cuantizacion STQ frente a alternativas.
- Prototipado de agentes multimodales con memoria larga: la ventana de 131.072 tokens y la decodificacion especulativa permiten mantener historiales extensos sin reentrenamiento.
- Co-servicio en estaciones de desarrollo: con `--prefix-cache-disk 40GB` se puede reutilizar cache de prefijo entre peticiones, reduciendo el coste de prefill en cargas repetitivas.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M5 Ultra de 96 GiB con `sushi bench --memory-budget-gb 86 --ctx-size 131072 --kv-quant 8` (512 de 512 expertos residentes, DFly2.1 activo, KV `sushi-int8` con gs=16, 84,7 GB de pico en Metal a 64k y cero swapouts):

| Arm | Rung | Prefill | TTFT | Decode (DFly2.1) |
|---|---|---:|---:|---:|
| Code | 4k | 2.015 tok/s | 2,08 s | 159,2 tok/s |
| Code | 16k | 2.285 tok/s | 3,61 s | 133,8 tok/s |
| Code | 32k | 2.259 tok/s | 3,68 s | 157,1 tok/s |
| Code | 64k | 2.144 tok/s | 4,17 s | 87,5 tok/s |
| Prose | 4k | 1.978 tok/s | 2,10 s | 69,9 tok/s |
| Prose | 16k | 2.169 tok/s | 3,80 s | 73,1 tok/s |
| Prose | 32k | 2.095 tok/s | 4,14 s | 69,1 tok/s |
| Prose | 64k | 2.074 tok/s | 4,02 s | 73,1 tok/s |

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Presupuesto de memoria recomendado: 86 GiB en Apple Silicon de 96 GiB de memoria unificada; el pack completo son 135,93 GiB en disco y el pico medido en Metal a 64k es de 84,7 GB.
- GPU recomendadas: no hay datos para GPUs NVIDIA; el unico perfil medido es Apple M5 Ultra de 96 GiB.
- Cabe en GPU de consumo: si, en Apple Silicon de 96 GiB (y presumiblemente configuraciones superiores), siempre que el runtime Sushi 2.0 con soporte `hy_v4_flash` y `DFly2.1` este disponible.
- Opciones de despliegue: `sushi serve` con `--memory-budget-gb 86 --ctx-size 131072 --kv-quant 8 --prefix-cache-disk 40GB`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el formato de cuantizacion STQ es propio de Sushi.
- Latencia y throughput: TTFT de 2,08 s a 4,17 s y decodificacion de 69,1 a 159,2 tok/s segun arm y tamano de contexto.
- Sampling recomendado por Tencent para Hy4.1-Flash: `temperature=0.9`, `top_p=1.0`, `top_k=0`, `min_p=0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Sushi-STQ-4bpw | No disponible | 131.072 | 69-159 tok/s (Apple M5 Ultra, 64k max) | `tencent-hy-license` | Hugging Face, 0 descargas, 0 likes |
| tencent/Hy4.1-flash (BF16) | No disponible | No disponible | No disponible | `tencent-hy-license` | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Hereda licencia base | No disponible en la informacion |

La comparacion con otras alternativas de cuantizacion del mismo modelo no esta disponible en la informacion proporcionada. Tampoco se identifican modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Requiere una build especifica de Sushi 2.0 con soporte `hy_v4_flash` y `DFly2.1` (rama `feat/hy41-flash` o release posterior); no es compatible con runtimes estandar como vLLM, llama.cpp u Ollama.
- El pack hereda la licencia `tencent-hy-license` del modelo base, con condiciones de uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en produccion.
- El parametro de cuantizacion es de 4 bits por peso con calibracion de 65.536 tokens, lo que puede introducir degradaciones en tareas sensibles a precision numerica, especialmente en codigo y matematicas.
- La calibracion combina 16 ventanas de WikiText-103 y 16 de codigo, lo que puede sesgar el esquema hacia esos dominios y penalizar otros idiomas o generos.
- El modelo es conversacional y multimodal, pero no se documentan mitigaciones frente a sesgos ni comportamientos de rechazo; el riesgo de alucinacion y de sesgos es el propio del modelo base, no evaluado aqui.
- No hay datos de idiomas soportados ni de evaluacion en castellano, por lo que el rendimiento en espanol no esta verificado.
- El size del repo (146,0 GB) exige almacenamiento de la misma magnitud y una lectura en streaming de las tablas Engram; el rendimiento dependera de la velocidad del SSD.
- El recuento de descargas y likes es 0; se trata de un artefacto recien publicado, sin validacion comunitaria.
- No hay resultados de benchmarks academicos que permitan comparar calidad frente al modelo BF16 original.

## Enlaces

- Pack cuantizado: https://huggingface.co/ashe-wb/Hy4.1-Flash-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Repositorio Sushi (rama `feat/hy41-flash`, commit `49d4664`): https://github.com/beamivalice/sushi (ramas/referencias no verificadas en la informacion proporcionada)
