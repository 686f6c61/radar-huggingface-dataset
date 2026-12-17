# hipfire-models/inkling2-mini

## Resumen

Inkling-2-Mini (hipfire MQ4 XTS) es una cuantización de 4 bits del modelo base `thinkingmachines/Inkling-2-Mini` (arch id 24), publicada por el usuario `hipfire-models` para el runtime hipfire, orientado a GPUs AMD con ROCm. El artefacto principal es un fichero `inkling2-mini.mq4-xts` de 14,44 GB en formato propietario MQ4V2 XT (symmetric, FWHT-rotated 4-bit, group 256), acompañado de un borrador especulativo DFlash 2 convertido a contenedor HFQ y un manifiesto de identidad que lo vincula al trunk.

El modelo es text-only (se excluyen el vision tower y la cabeza MTP del checkpoint original) y está pensado para generación de texto de un solo stream, totalmente residente en memoria. Su relevancia radica en que ofrece una alternativa de cuantización calibrada (GPTQ por experto con escalado AWQ) que reduce la divergencia KL respecto al checkpoint fuente NVFP4/MXFP8 en un 37-38% frente a una cuantización RTN uniforme, con un coste de rendimiento prácticamente nulo (ratios de 1,03-1,07).

La licencia es Apache-2.0, heredada del modelo base de Thinking Machines, aunque el autor no reclama derechos sobre los pesos y remite a la Model Acceptable Use Policy del proveedor original. El modelo no es legible por llama.cpp: requiere builds de hipfire con soporte para Inkling-2 y el loader MQ4 XTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (arch id 24 en hipfire; el checkpoint original almacena pesos NVFP4 y MXFP8) |
| Parametros totales | no disponible (el fichero cuantizado ocupa 14.442.113.024 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan chunks de 2048 tokens) |
| Tipos de cuantizacion | MQ4V2 XT symmetric, FWHT-rotated 4-bit, group 256; routers en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con Model Acceptable Use Policy separada del autor original) |
| Formato de pesos | MQ4 XTS (`.mq4-xts`), HFQ (`.hfq`) para los borradores especulativos |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini` (número de capas, dimensiones, si es transformer denso o MoE, datos de entrenamiento, tokens, RLHF/DPO). La model card indica únicamente que el checkpoint original almacena pesos empaquetados en NVFP4 y MXFP8, y que la cuantización descomprime esos formatos antes de resolver la calibración.

La innovación técnica destacable está en el proceso de cuantización: MQ4V2 XT symmetric con rotación FWHT a 4 bits y grupo 256 para proyecciones densas y expertos enrutados, con calibración H2 (GPTQ por experto con escalado AWQ, resuelto por experto contra las activaciones del checkpoint fuente). Los routers se mantienen en F16. El autor reporta que la cuantización resultante reduce la KLD emparejada frente al checkpoint NVFP4/MXFP8 en un 38,4% en WikiText-2 y un 37,0% en code24, comparado con una línea base RTN uniforme (`Raufaser/Inkling-2-Mini-hipfire-MQ4`), con intervalos de confianza al 95% que excluyen el cero y streams de KLD por token byte-idénticos en tres ejecuciones independientes.

El borrador especulativo DFlash 2 (`incoai/Inkling-2-Mini-DFlash2`, Apache-2.0, revisión `4f9088ea...`) se convierte a HFQ sin reentrenar ni recuantizar, y se vincula al trunk mediante un manifiesto que fija digests de embedding, embed-norm y unembed. hipfire rechaza el borrador si alguno de los digests no coincide.

## Capacidades

- Generación de texto en modo single-stream, totalmente residente en memoria.
- Decodificación especulativa con DFlash 2 (activada por defecto en `auto` sobre gfx1201/R9700, gfx1100/7900 XTX y gfx1151/Strix Halo; salida greedy idéntica a la decodificación plana).
- Modo text-only: la torre de visión y la cabeza MTP del checkpoint original no están incluidas.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible en la información proporcionada.
- Thinking mode: no disponible.

## Casos de uso

- Generación de texto en servidores AMD con ROCm: el artefacto está diseñado para GPUs AMD (gfx1201, gfx1100, gfx1151) y se carga con `hipfire pull inkling2:mini` y `hipfire run`, lo que permite desplegar un modelo de 14,4 GB en hardware AMD sin depender de CUDA.
- Inferencia de baja latencia con decodificación especulativa: al activar DFlash 2 en `auto`, el runtime acelera la decodificación greedy manteniendo salida idéntica a la decodificación plana, útil en aplicaciones interactivas donde la latencia por token es crítica.
- Evaluación comparativa de cuantizaciones: el par de artefactos (RTN uniforme frente a MQ4V2 XT calibrado) permite medir el impacto de la calibración GPTQ/AWQ en la calidad de salida sobre un mismo modelo base, con métricas KLD reproducibles.
- Generación de código en pipelines internos: el modelo base se evalúa en el corpus code24 y el artefacto mantiene la calidad en ese dominio (KLD 0,014402 frente a 0,022878 de la línea base RTN), lo que lo hace adecuado para tareas de generación de código siempre que el runtime hipfire esté disponible.
- Prototipado en estaciones de trabajo AMD de gama alta: con 14,4 GB de pesos, el modelo cabe en una Radeon AI PRO R9700 (32 GB) o una 7900 XTX (24 GB), lo que permite ejecutar el modelo completo en una sola GPU sin paralelismo.
- Investigación en cuantización de modelos: el recetario (FWHT-rotated 4-bit, group 256, calibración H2 por experto, routers F16) y los datos de KLD/velocidad publicados sirven como referencia reproducible para estudiar el compromiso calidad-rendimiento en cuantización de 4 bits.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0 con una política de uso aceptable separada, el modelo puede integrarse en productos comerciales siempre que se respete dicha política.

## Benchmarks y rendimiento

Calidad (KLD emparejada frente al checkpoint fuente NVFP4/MXFP8 como profesor, 24 chunks de 2048 tokens, Radeon AI PRO R9700 gfx1201):

| Corpus | RTN (`inkling2-mini-mq4.hfq`) | Este fichero | Cambio |
|---|---:|---:|---:|
| WikiText-2 | 0,032794 | 0,020197 | −38,4% |
| code24 | 0,022878 | 0,014402 | −37,0% |

Velocidad (ratio de este fichero frente al RTN en la misma R9700, cargas emparejadas en orden ABBA):

| Medición | Ratio |
|---|---:|
| Decode, contexto de 128 tokens | 1,066 |
| Decode, contexto de 2048 tokens | 1,028 |
| Prefill, 128 tokens | 1,031 |
| Prefill, 2048 tokens | 1,031 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa 14,44 GB; el borrador DFlash 2 añade 990 MB y el sidecar DSpark 739 MB (este último no se descarga con `hipfire pull` y hipfire no puede ejecutarlo en Inkling). Con overhead de runtime, se recomienda al menos 16-18 GB de VRAM para el trunk solo.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201), Radeon RX 7900 XTX (gfx1100), Strix Halo (gfx1151). Son las arquitecturas donde se ha validado el runtime y la especulación.
- Cabe en GPU de consumo: sí, en GPUs AMD con 24 GB o más (7900 XTX); no se reporta soporte para GPUs NVIDIA ni para llama.cpp.
- Opciones de despliegue: exclusivamente hipfire (builds con soporte para Inkling-2 y el loader MQ4 XTS). llama.cpp no puede leer estos ficheros. No hay soporte para vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput estimados: no se publican valores absolutos, solo ratios frente a la línea base RTN (decode 1,028-1,066×, prefill 1,031× en la R9700).
- Limitaciones de runtime: sin batching multi-slot ni pipeline split; solo generación de un único stream.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hipfire-models/inkling2-mini` (este) | no disponible (14,44 GB en MQ4) | no disponible | 0,020197 (WikiText-2) / 0,014402 (code24) | Apache-2.0 | hipfire únicamente |
| `Raufaser/Inkling-2-Mini-hipfire-MQ4` (RTN) | mismo base | no disponible | 0,032794 / 0,022878 | Apache-2.0 | hipfire únicamente |
| `thinkingmachines/Inkling-2-Mini` (fuente) | no disponible | no disponible | referencia (profesor) | Apache-2.0 | Hugging Face, pesos NVFP4/MXFP8 |
| `incoai/Inkling-2-Mini-DFlash2` (borrador) | no disponible (990 MB en HFQ) | no disponible | no aplica (borrador especulativo) | Apache-2.0 | Hugging Face |

No se dispone de modelos comparables fuera del ecosistema Inkling-2 en la información proporcionada.

## Limitaciones y advertencias

- El formato MQ4 XTS es propietario de hipfire: no es legible por llama.cpp ni por otros runtimes estándar, lo que limita la portabilidad.
- Solo funciona en GPUs AMD con ROCm; no hay soporte documentado para NVIDIA.
- El modelo es text-only: no incluye la torre de visión ni la cabeza MTP del checkpoint original.
- Sin batching multi-slot ni pipeline split: no apto para servir múltiples usuarios concurrentes en un mismo proceso.
- El sidecar DSpark se publica pero hipfire no puede ejecutarlo en Inkling; el registro no lo declara y `hipfire pull` no lo descarga.
- La especulación DFlash 2 solo se arma en gfx1201, gfx1100 y gfx1151; en otras arquitecturas queda desactivada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0, pero sujeta a la Model Acceptable Use Policy de Thinking Machines, que puede restringir usos concretos en producción.
- El autor no reclama derechos sobre los pesos; cualquier uso comercial debe verificar el cumplimiento de la política del proveedor original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte documentado más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/hipfire-models/inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Línea base RTN: https://huggingface.co/Raufaser/Inkling-2-Mini-hipfire-MQ4
- Repositorio hipfire: https://github.com/warpfront/hipfire
- Prior art de formatos MQ: https://github.com/warpfront/hipfire/blob/master/PRIOR-ART.md
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
