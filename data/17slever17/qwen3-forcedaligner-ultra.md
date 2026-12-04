# 17slever17/Qwen3-ForcedAligner-Ultra

## Resumen

Qwen3-ForcedAligner-Ultra es un modelo de alineamiento forzado (forced alignment) multilingue a nivel de palabra, desarrollado por el usuario 17slever17 como un fine-tuning del checkpoint oficial Qwen/Qwen3-ForcedAligner-0.6B de Alibaba Qwen. Resuelve el problema de asignar marcas temporales precisas de inicio y fin a cada palabra de una transcripcion dada, incluso cuando el texto no coincide literalmente con el audio (sustituciones, omisiones o inserciones tipicas de una salida ASR imperfecta) y cuando el audio presenta acentos, ruido, reverberacion o cambios de idioma dentro de la misma locucion.

El modelo parte de una arquitectura Qwen3 de tipo ASR con 917.728.896 parametros totales (segun los pesos en safetensors del repositorio), lo que lo situa por encima de los 0,6B nominales del checkpoint base. Incorpora un componente opcional denominado Local Head que refina los limites dentro de la isla acustica seleccionada con resolucion de 10 ms, compensando la granularidad nativa de 80 ms de las marcas temporales de Qwen. Su relevancia actual radica en que reduce drasticamente la cola de errores catastroficos respecto al modelo oficial: el MAE baja de 124,95 ms a 34,95 ms y los errores superiores a 1000 ms pasan del 1,565 % al 0,195 % sobre la misma evaluacion multilingue.

La licencia Apache 2.0 y su compatibilidad con la API de forced-aligner de `qwen-asr` lo convierten en un sustituto directo (drop-in) para pipelines de subtitulado, reparacion de transcripciones y preparacion de datasets de voz. Soporta once idiomas, con cobertura de fine-tuning y evaluacion mas directa en chino, ingles, frances, aleman, italiano, japones, coreano, ruso y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 para ASR (qwen3_asr) con alineamiento forzado; componente opcional Local Head de refinamiento de limites |
| Parametros totales | 917.728.896 (pesos safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh, fr, de, it, ja, ko, ru, es, pt, yue (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre el checkpoint Qwen3-ForcedAligner-0.6B, un modelo de la familia Qwen3 orientado a ASR y alineamiento forzado que recibe audio y transcripcion y emite marcas temporales de palabra sobre una rejilla de 80 ms. El fine-tuning anade un Local Head opcional que opera dentro de una vecindad acotada de +/-60 ms alrededor del limite seleccionado por el modelo principal, refinando la frontera a resolucion de 10 ms. El modelo principal se encarga del alineamiento global palabra-audio; el Local Head solo corrige la posicion exacta del limite dentro de la isla acustica ya elegida.

El entrenamiento incluye robustez explicita frente a desajustes de transcripcion: sustituciones, inserciones y patrones de division/fusion reales procedentes de ASR, ademas de ejemplos con palabras ausentes. Tambien incorpora aumentacion acustica controlada (cambios de velocidad, ruido, reverberacion y ganancia) conservando las marcas de referencia exactas, y utterances con mezcla de idiomas para sostener el comportamiento code-switching. No se detalla en la informacion disponible el numero de tokens de audio ni la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Alineamiento forzado a nivel de palabra: genera marcas de inicio y fin para cada palabra a partir de audio y transcripcion.
- Refinamiento local de limites: el Local Head opcional mejora la precision hasta 10 ms dentro de una ventana de +/-60 ms.
- Robustez ante transcripciones imperfectas: tolera sustituciones, inserciones, omisiones y divisiones/fusiones de palabras propias de una salida ASR.
- Robustez acustica: entrenado con velocidad alterada, ruido, reverberacion y cambios de ganancia.
- Multilingue: once idiomas (chino, ingles, cantonés, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol).
- Code-switching: soporte explicito de locuciones con mezcla de idiomas.
- Integracion drop-in: en modo base funciona con la API estandar de forced-aligner de `qwen-asr`.
- No se documentan capacidades de generacion libre de texto, tool calling, agentes, vision ni audio-to-text sin transcripcion.

## Casos de uso

- Subtitulado automatico: el modelo recibe el audio y la transcripcion existente y devuelve marcas de palabra que se agrupan en cues de subtitulo; su cola de errores >1000 ms del 0,195 % evita desincronizaciones graves en emisiones largas.
- Reparacion de transcripciones ASR: cuando la salida del reconocedor contiene sustituciones u omisiones, el entrenamiento con desajustes permite alinear igualmente las palabras correctas y detectar las ausentes.
- Preparacion de datasets de voz: genera etiquetas temporales a nivel de palabra para corpus de entrenamiento TTS/ASR, con precision del 78,3 % de extremos dentro de 25 ms usando el Local Head.
- Doblaje y localizacion: los limites refinados a 10 ms facilitan el ajuste de duracion de cada frase doblada al habla original.
- Verificacion de calidad de transcripciones: las palabras con limites anomales o con errores de alineamiento senalan posibles fallos del ASR y permiten priorizar la revision humana.
- Contenido multilingue y code-switching: entrevistas o podcasts con cambios de idioma dentro de la misma locucion, gracias al entrenamiento con utterances mixtas.
- Indexacion y busqueda en archivos audiovisuales: las marcas de palabra permiten busqueda por termino con salto exacto al instante del audio.

## Benchmarks y rendimiento

Evaluacion multilingue disjunta por grabacion: 6,5 h de audio, 105.022 extremos de marca temporal, nueve idiomas y limites anotados o corregidos manualmente. `FIXED` indica el postprocesado oficial `fix_timestamp()` de Qwen aplicado una vez.

Precision de alineamiento [%]:

| Modelo | t <= 10 ms | t <= 25 ms | t <= 50 ms | t <= 100 ms |
|---|---:|---:|---:|---:|
| Qwen3-ForcedAligner-0.6B oficial, FIXED | 22,087 | 46,203 | 77,597 | 91,050 |
| Qwen3-ForcedAligner-Ultra, FIXED | 26,148 | 55,207 | 89,886 | 96,663 |
| Qwen3-ForcedAligner-Ultra + Local Head, FIXED | 47,113 | 78,315 | 91,821 | 96,768 |
| MMS-300M-1130 | 9,188 | 26,144 | 55,769 | 84,202 |

Error de limite y cola catastrofica:

| Modelo | MAE, ms | P90 | P95 | P97 | P99 | >240 ms | >500 ms | >1000 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-ForcedAligner-0.6B oficial, FIXED | 124,949 | 90,688 | 185,122 | 347,882 | 2106,159 | 4,017 % | 2,379 % | 1,565 % |
| Qwen3-ForcedAligner-Ultra, FIXED | 34,947 | 50,425 | 75,684 | 110,000 | 260,908 | 1,113 % | 0,509 % | 0,195 % |
| Qwen3-ForcedAligner-Ultra + Local Head, FIXED | 26,590 | 43,335 | 71,108 | 105,958 | 261,325 | 1,122 % | 0,505 % | 0,195 % |
| MMS-300M-1130 | 98,179 | 132,240 | 207,041 | 315,325 | 1016,740 | 4,094 % | 1,912 % | 1,020 % |

Test externo con audio conversacional ruidoso (solo limites de inicio):

| Modelo | MAE, ms | P90, ms | >500 ms | t <= 50 ms |
|---|---:|---:|---:|---:|
| Qwen3-ForcedAligner-0.6B oficial, FIXED | 89,66 | 105,20 | 4,10 % | 75,25 % |
| Qwen3-ForcedAligner-Ultra, FIXED | 60,94 | 81,40 | 2,12 % | 76,10 % |
| Qwen3-ForcedAligner-Ultra + Local Head, FIXED | 58,63 | 81,88 | 1,98 % | 82,32 % |
| MMS-300M-1130 | 373,86 | 321,38 | 8,49 % | 59,69 % |

Velocidad en NVIDIA GeForce RTX 5070 Ti: el checkpoint oficial Qwen3-ForcedAligner-0.6B alcanza 150x RTFx end-to-end; el dato correspondiente a Ultra aparece truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 917 millones de parametros en safetensors, la inferencia en fp16 requiere aproximadamente 1,8 GB solo para pesos, mas activaciones y cache del encoder de audio; en fp32 en torno a 3,7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 4090, A100 y H100 son adecuadas para lotes mayores y mayor throughput.
- GPU de consumo: si, cabe en tarjetas de 8 GB o superiores; el autor reporta mediciones en una RTX 5070 Ti.
- Despliegue: libreria transformers y la API de forced-aligner de `qwen-asr`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 150x RTFx end-to-end en RTX 5070 Ti para el checkpoint oficial; el valor de Ultra no esta completo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (ms) | >1000 ms | Idiomas | Licencia |
|---|---|---:|---:|---:|---|---|
| Qwen3-ForcedAligner-Ultra + Local Head | 917,7 M | no disponible | 26,59 | 0,195 % | 11 | Apache 2.0 |
| Qwen3-ForcedAligner-0.6B oficial | 0,6 B | no disponible | 124,95 | 1,565 % | 11 | Apache 2.0 |
| MMS-300M-1130 | 300 M | no disponible | 98,18 | 1,020 % | no disponible | no disponible |
| WhisperX | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

WhisperX aparece mencionado como referencia en la evaluacion, pero sus resultados numericos no se incluyen en la informacion disponible. El autor recomienda ademas Nemotron-3.5-ForcedAligner-Ultra como alternativa mas rapida con soporte de grabaciones largas, transcripciones etiquetadas por hablante y habla solapada.

## Limitaciones y advertencias

- Requiere disponer de audio y transcripcion: no es un modelo ASR autonomo y no genera texto a partir de audio.
- Resolucion nativa de 80 ms en el modelo principal; sin el Local Head, los limites no bajan de esa granularidad.
- El Local Head solo refina dentro de +/-60 ms del limite seleccionado; si la isla acustica elegida es erronea, el refinamiento no la corrige.
- Cobertura desigual entre idiomas: cantonés y portugues conservan el soporte heredado de Qwen sin fine-tuning ni evaluacion directa, por lo que deben validarse en el dominio objetivo.
- El test de audio conversacional ruidoso es una prueba pequena de solo limites de inicio y el autor lo presenta como evidencia de apoyo, no como benchmark principal.
- No se documentan sesgos demograficos ni linguisticos especificos; al derivar de Qwen3, hereda los sesgos del modelo base.
- Riesgo de alineamiento incorrecto en audio con habla solapada, musica o ruido extremo; el autor remite a Nemotron-3.5-ForcedAligner-Ultra para habla solapada.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre precision en dominios no evaluados.
- No se publican datos de contexto maximo ni de cuantizaciones soportadas, lo que limita la planificacion de despliegues de bajo consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/17slever17/Qwen3-ForcedAligner-Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Alternativa recomendada por el autor: https://huggingface.co/17slever17/Nemotron-3.5-ForcedAligner-Ultra
- Banner del modelo: https://huggingface.co/17slever17/Qwen3-ForcedAligner-Ultra/resolve/main/assets/qwen3-forced-aligner-ultra-banner.png
