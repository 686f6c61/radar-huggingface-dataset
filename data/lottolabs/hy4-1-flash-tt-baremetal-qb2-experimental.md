# Lottolabs/Hy4.1-Flash-TT-Baremetal-QB2-Experimental

## Resumen

Hy4.1-Flash-TT-Baremetal-QB2-Experimental es un paquete de inferencia experimental publicado por Lottolabs para ejecutar el modelo Tencent Hy4.1-Flash (identificado en la model card como variante de 220B parametros) directamente sobre hardware Tenstorrent Blackhole en modo bare metal, sin pesos incluidos: el repositorio aporta el motor de ejecucion y el procedimiento de empaquetado, y el usuario debe descargar los pesos de `tencent/Hy4.1-flash` y convertirlos localmente.

El objetivo es habilitar la ejecucion local de un modelo de gran tamano sobre un Tenstorrent QuietBox 2 (dos Blackhole p300c, cuatro chips, 256 GB de DDR5 de host), un escenario de "localmaxxing" restringido a texto, una sola peticion simultanea y decodificacion greedy. La model card reporta metricas concretas en cuatro chips: 58,7 tokens/s en decodificacion greedy y 53,6 tokens/s en decodificacion especulativa con una pregunta corta en BF16, con prefill entre 1.233 y 1.535 tokens/s segun longitud de prompt, y soporte experimental de contexto de 1M tokens mediante KV cache en BFP8.

Es relevante para desarrolladores e investigadores que evaluan alternativas no-GPU para inferencia de modelos grandes: el paquete es Apache-2.0 pero el modelo base queda sujeto a la Tencent Hy License, y el propio autor lo marca como experimental, sin garantias de produccion ni reparto de carga entre peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (motor bare-metal para Tenstorrent Blackhole; modelo base Tencent Hy4.1-flash) |
| Parametros totales | 220B (segun el titulo de la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (modo 1M experimental con KV en BFP8); 16.384 tokens en configuracion por defecto |
| Tipos de cuantizacion | Empaquetado propio del motor: KV cache en BF16 o BFP8; el resto de precisiones de pesos no se detalla |
| Idiomas soportados | No disponibles; la model card indica "Text only" |
| Licencia | Motor: Apache-2.0; pesos del modelo base: Tencent Hy License |
| Formato de pesos | Formato empaquetado propio (`hy41-pack`, ~160 GB); descarga original desde `tencent/Hy4.1-flash` (~450 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Tencent Hy4.1-flash (tipo de transformer, atencion, composicion del dataset ni proceso de alineamiento como RLHF o DPO). Lo que si detalla es la capa de ejecucion: un motor en C (`libhy41_regen.so`, con API expuesta en `src/hy41_c_api.h`) y utilidades `hy41-pack` y `hy41-run` que empaquetan los pesos del modelo base y los ejecutan sobre los cuatro chips Blackhole del QuietBox 2.

La innovacion tecnica destacable es el predictor de expertos (`moe_pred_41L.bin`, generado con `--build-moe-pred`), que sugiere un modelo de mezcla de expertos de 41 capas y se emplea para la decodificacion especulativa. Segun la model card, la decodificacion especulativa y la greedy produjeron tokens y logits finales identicos en las tres comparaciones realizadas (39 tokens, 8K y 16K con contexto de 1M). El bundle incluye `reasoning_effort` con valores `none` (por defecto) o `high`; los parametros de muestreo como la temperatura se ignoran y la salida es siempre greedy.

## Capacidades

- Generacion de texto en modo solo texto (no se declaran capacidades de vision ni audio).
- Razonamiento configurable mediante `reasoning_effort` (`none` o `high`).
- Decodificacion especulativa con predictor de expertos para acelerar la generacion.
- Contexto extenso experimental: hasta 1M tokens con `--max-seq-len 1048576 --bfp8-kv`.
- Servicio compatible con API estilo OpenAI y estilo Anthropic a traves de TTMX (`ttmx serve hy4.1-flash --port 8010`).
- Inferencia una peticion cada vez, sin batching concurrente documentado.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes ni soporte multilingue explicito.

## Casos de uso

- Evaluacion de hardware alternativo a GPU: ejecutar un modelo de 220B sobre cuatro chips Blackhole permite medir el rendimiento real de Tenstorrent frente a GPUs en prefill (1.233-1.535 t/s) y decodificacion (42-59 t/s en texto real) antes de comprometer infraestructura.
- Prototipado local de razonamiento con contexto largo: el modo `reasoning_effort high` junto con 16K tokens por defecto (y 1M experimental en BFP8) sirve para analizar documentos extensos en un entorno sin GPU.
- Investigacion sobre decodificacion especulativa: el reparto en el repositorio permite reproducir la comparacion entre greedy y especulativa con logits identicos, util para validar predictores de expertos en modelos MoE.
- Integracion con clientes compatibles con OpenAI: mediante TTMX, un cliente existente puede apuntar a `http://localhost:8010` y consumir respuestas greedy sin reescribir codigo de aplicacion.
- Experimentacion con cuantizacion de KV cache: la configuracion `--bfp8-kv` permite estudiar el compromiso entre memoria por canal (4.063,55 de 4.064 MiB) y velocidad en prompts de 16K y 32K tokens.
- Formacion y benchmarking de ingenieros de sistemas: compilar el runtime con `python3 make.py` sobre el QuietBox 2 (con SFPI en `/opt/tenstorrent/sfpi`) sirve como caso practico de empaquetado de pesos y ejecucion bare metal.

## Benchmarks y rendimiento

Metricas declaradas por el autor en cuatro chips Blackhole (Milestone 19), decodificacion BF16 salvo indicacion:

| Prompt | KV cache | Prefill t/s | Decode especulativo t/s | Decode greedy t/s |
|---|---|---:|---:|---:|
| 39 tokens, texto real | BF16 | 417,0 | 53,6 | 58,7 |
| 512 tokens, texto repetido | BF16 | 1.459,1 | 103,9 | No disponible |
| 2K tokens, texto repetido | BF16 | 1.535,5 | 133,7 | No disponible |
| 8K tokens, texto repetido | BF16 | 1.325,9 | 127,4 | 42,3 |
| 16K tokens, texto repetido | BF16 | 1.277,4 | 128,9 | No disponible |
| 16K tokens, texto repetido, contexto 1M | BFP8 | 1.266,9 | 121,9 | 38,6 |
| 32K tokens, texto repetido, contexto 1M | BFP8 | 1.233,2 | 122,4 | No disponible |

Advertencias del propio autor sobre estas cifras: los prompts de 512 tokens o mas repiten una frase, de modo que casi todas las propuestas del borrador se aceptan y el throughput especulativo queda inflado. En texto real, el rendimiento baja a 53,9 t/s en una pregunta corta y 59,9 t/s en un documento de 9,7K tokens; en la pregunta corta la fase de borrador fue mas lenta que la decodificacion greedy. No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) para el modelo base en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 con dos Blackhole p300c (cuatro chips) y 256 GB de DDR5 en host.
- Almacenamiento: unos 450 GB para la descarga de `tencent/Hy4.1-flash` y unos 160 GB para el modelo empaquetado.
- Memoria de tarjeta: con contexto de 1M y KV en BFP8 el uso queda en 4.063,55 de 4.064 MiB por canal, practicamente al limite.
- No cabe en GPU consumer; no se documenta ejecucion en NVIDIA, AMD ni Apple Silicon con este bundle.
- Despliegue: ejecucion directa con `hy41-run` o servicio con TTMX (APIs estilo OpenAI y Anthropic). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Los binarios son x86_64 Linux compilados con `-march=native` en la CPU del QuietBox 2; en otra CPU deben recompilarse con SFPI instalado en `/opt/tenstorrent/sfpi`.
- Latencia y throughput: los valores de la tabla de benchmarks; una sola peticion simultanea, sin concurrencia ni batching documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-TT-Baremetal-QB2-Experimental (este repo) | 220B (modelo base) | 16K por defecto; 1M experimental | 42-59 t/s decode en texto real; 1.233-1.535 t/s prefill (4 chips Blackhole) | Apache-2.0 (motor); Tencent Hy License (pesos) | Repo de 0 GB: pesos no incluidos, deben empaquetarse |
| tencent/Hy4.1-flash (modelo base) | 220B | No disponible | No disponible | Tencent Hy License | Hugging Face |
| Alternativas de mismo tamano en GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con datos verificables de parametros y rendimiento.

## Limitaciones y advertencias

- Paquete experimental: el propio autor lo etiqueta como tal y no incluye los pesos; hay que descargar `tencent/Hy4.1-flash` y empaquetarlos con `hy41-pack`.
- Licencia dividida: el motor es Apache-2.0, pero los pesos del modelo base quedan bajo la Tencent Hy License, con condiciones distintas para uso comercial.
- Solo texto y una peticion a la vez; la decodificacion es siempre greedy y se ignoran temperatura y otros parametros de muestreo.
- El modo de 1M de contexto deja casi sin memoria libre por canal (4.063,55 de 4.064 MiB), por lo que no hay margen para cargas adicionales.
- El rendimiento especulativo medido con prompts repetidos sobreestima el caso real; en texto real puede ser inferior al greedy, como ocurre en la pregunta corta.
- Los binarios precompilados dependen de la CPU del QuietBox 2 (`-march=native`); en otra maquina hay que recompilar y disponer de SFPI.
- No hay datos de sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de calidad del modelo base en la informacion disponible; al no publicarse benchmarks estandar, no debe asumirse un nivel de calidad concreto en produccion.
- El repositorio no registra descargas ni likes y su tamano es de 0,0 GB, coherente con la ausencia de pesos; no es un artefacto listo para usar sin pasos previos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lottolabs/Hy4.1-Flash-TT-Baremetal-QB2-Experimental
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- TTMX (servidor compatible con APIs estilo OpenAI y Anthropic): https://github.com/LottoLottoLotto/ttmaxxing
- Log de benchmarks Milestone 19: benchmarks/hy4.1_flash_milestone19_4chip.txt (en el repositorio)
- Log de TTMX serving: benchmarks/hy4.1_flash_ttmx_serving_4chip.txt (en el repositorio)
