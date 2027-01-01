# ktquant/gemma4-12b-ktq

## Resumen

Gemma 4 12B-it KTQ es una coleccion de contenedores cuantizados en v1 de la familia KTQ (Knapsack Trellis Quant, esquema hibrido `cub` + `mad` con pasos fraccionarios de 1/8 bpp) creada por ktquant a partir del modelo multimodal google/gemma-4-12B-it. El modelo base es un Gemma 4 de 12.000 millones de parametros con capacidad image-text-to-text, torres de vision, video y audio, y un borrador especulativo Assistant MTP de 4 capas integrado por Google. La cuantizacion busca reducir el peso de 23,02 GiB en BF16 a un rango de 8,23 a 12,05 GiB segun el nivel, manteniendo intactas las torres multimodales en BF16.

El proyecto es relevante por su orientacion explicita al hardware AMD con ROCm y RDNA 4: los niveles hibridos `m644`, `d575`, `m487` y `m412` combinan proyecciones FFN en `mad <= K6.0` con `a8g128` (WMMA de RDNA 4 para prefill) y proyecciones de atencion mas la cabeza LM en `cub` FP16 sin perdida, lo que permite ejecutar un modelo multimodal de 12B en una unica GPU de 12 a 16 GiB con velocidades de prefill de 4.849 a 4.970 tok/s a 2K y de 4.415 a 4.483 tok/s a 16K en una Radeon AI PRO R9700.

La ficha describe los niveles publicados, sus metricas de divergencia (KLD y Top-1) frente a la referencia BF16, los requisitos de ejecucion (Radiance 2.14.0+ y el plugin radiance-ktq r0.7.18+) y las limitaciones derivadas de la cuantizacion agresiva y de la dependencia de un runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Gemma 4 multimodal (texto, vision, video y audio) con cabeza LM de orden natural `cub + hout` (`softcap=30.0`) y borrador especulativo Assistant MTP de 4 capas; arquitectura interna del transformer no detallada en la informacion disponible |
| Parametros totales | 12.000 millones (modelo base Gemma 4 12B-it); distribucion exacta de parametros por torre no disponible |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible como valor nominal; se verifican pruebas con needle de 114.004 tokens y se reportan metricas de prefill a 2K, 16K y 64K |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) mixto, hibrido `cub` + `mad`, pasos fraccionarios de 1/8 bpp; niveles `m687` (FP16 `cub` puro), `m644`, `m575`, `m487` y `m412` (FFN en `a8g128` con `mad <= K6.0`); torres de vision, video y audio en BF16, `token_embd` en BF16 sin perdida |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Gemma |
| Formato de pesos | Contenedores `.rad` para Radiance (runtime stilldeadcode/radiance 2.14.0+ con plugin radiance-ktq r0.7.18+); no se indican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un modelo multimodal de Google de 12.000 millones de parametros con pipeline image-text-to-text y torres dedicadas de vision, video y audio, ademas de un borrador especulativo Assistant MTP de 4 capas pensado para decodificacion especulativa. La model card de esta cuantizacion no detalla la arquitectura interna del transformer del modelo base ni el proceso de entrenamiento original de Gemma 4 (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos figuran como no disponibles.

La innovacion de esta publicacion es el esquema de cuantizacion KTQ-v1: una asignacion mixta de precision mediante optimizacion tipo knapsack sobre trellis cuantizados, con granularidad fraccionaria de 1/8 de bit por parametro y dos formatos internos combinados (`cub` y `mad`). Los niveles `m644`, `m575`, `m487` y `m412` aplican `mad <= K6.0` (formato `a8g128`) al 100 % de las proyecciones FFN para habilitar WMMA de RDNA 4 en el prefill, mientras que las proyecciones de atencion y la cabeza LM se mantienen en `cub` FP16 (`K6.5..K8.0`) o BF16 segun el caso. Todos los contenedores conservan las torres multimodales en BF16, el `token_embd` en BF16 sin perdida, la cabeza LM en orden natural (`cub + hout`, `softcap=30.0`) y el Assistante MTP de Google. La verificacion se realizo con KV en BF16 contra la referencia BF16 intacta de 23,02 GiB sobre 262.144 entradas de vocabulario, con `top-512 + tail` y softmax exacta.

## Capacidades

- Generacion de texto y conversacion multimodal de entrada image-text-to-text, con torres de vision, video y audio preservadas en BF16.
- Procesamiento de imagenes: la model card reporta verificacion de OCR sobre PNG con la torre de vision en BF16.
- Procesamiento de audio: verificacion de sondeo sobre WAV con la torre de audio en BF16.
- Razonamiento con modo de pensamiento activable y desactivable (verificado tanto con Thinking ON como con Thinking OFF en las pruebas de completitud del silicio).
- Soporte de llamadas a herramientas y salida estructurada (`structured tool call` verificado en todos los niveles).
- Decodificacion especulativa mediante el borrador Assistant MTP de 4 capas incluido, con prueba de paridad frente a la referencia.
- Manejo de contextos largos: verificacion superada con un needle de 114.004 tokens y metricas de prefill a 2K, 16K y 64K.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Inferencia multimodal local en una unica GPU de consumo o estacion de trabajo: con los niveles `m575` (10,46 GiB), `m487` (9,26 GiB) o `m412` (8,23 GiB), el modelo cabe en una GPU AMD de 12 o 16 GiB y mantiene vision y audio en BF16, lo que permite desplegar un asistente image-text-to-text sin servidor externo.
- Procesamiento de documentos con OCR y resumen: la torre de vision en BF16 verificada con OCR sobre PNG permite extraer texto de imagenes o capturas y continuar con preguntas de seguimiento dentro de la ventana de contexto.
- Transcripcion y analisis de audio en flujo local: la torre de audio en BF16, verificada con WAV, habilita tareas de analisis de grabaciones combinadas con razonamiento textual en el mismo modelo.
- Agentes con llamadas a herramientas en produccion: el soporte verificado de tool calling estructurado en el nivel de 114.004 tokens de contexto y el borrador MTP permiten construir agentes multi paso con latencia reducida en prefill (4.415 a 4.483 tok/s a 16K en 1x R9700).
- Atendimiento de contextos muy largos: la prueba de needle de 114.004 tokens y el rendimiento sostenido a 64K (2.522 a 3.080 tok/s segun nivel) son adecuados para analisis de repositorios, expedientes o transcripciones extensas.
- Investigacion sobre cuantizacion de grano fino: los cinco niveles publicados con metricas de KLD, Top-1 y perplejidad en dos corpus (`eval160_v2` y `wikitext-2`) permiten estudiar el compromiso entre tamano, velocidad de prefill y fidelidad de distribucion.
- Despliegue sobre hardware AMD con ROCm: el diseno para WMMA de RDNA 4 y la integracion en Radiance 2.14.0+ con el plugin radiance-ktq convierten a esta cuantizacion en una opcion especifica para servidores y estaciones con GPUs Radeon AI PRO R9700 (`gfx1201`).

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K). Publica en su lugar metricas de divergencia frente a la referencia BF16 y metricas de velocidad de prefill en una Radeon AI PRO R9700.

Dual-corpus KLD (vocabulario completo de 262.144 entradas, referencia BF16, KV en BF16, `spec=0`):

| Nivel | Tamano exacto | `eval160_v2` KLD | `eval160_v2` Top-1 | `wikitext-2` KLD | `wikitext-2` Top-1 | Prefill 2K / 16K / 64K |
|---|---:|---:|---:|---:|---:|---:|
| `m687` | 12,05 GiB | 0,124960 | 91,77 % | 0,195536 | 87,61 % | 3.650 / 3.408 / 2.522 tok/s |
| `m644` | 11,50 GiB | 0,133388 | 91,03 % | 0,208726 | 86,68 % | 4.849 / 4.415 / 3.045 tok/s |
| `m575` | 10,46 GiB | 0,173517 | 89,52 % | 0,359902 | 80,64 % | 4.871 / 4.435 / 3.052 tok/s |
| `m487` | 9,26 GiB | 0,228679 | 87,60 % | 0,402536 | 79,75 % | 4.921 / 4.463 / 3.067 tok/s |
| `m412` | 8,23 GiB | 0,348441 | 83,43 % | 0,596051 | 73,20 % | 4.970 / 4.483 / 3.080 tok/s |

Detalle adicional de las mediciones:

| Nivel | `eval160_v2` PPL (ref. 86,2621) | `wikitext-2` PPL (ref. 1.032,7651) | Delta Top-1 `eval160_v2` | Delta Top-1 `wikitext-2` |
|---|---:|---:|---:|---:|
| `m687` | 86,6932 | 1.006,6993 | -8,23 pp | -12,39 pp |
| `m644` | 86,5267 | 997,9559 | -8,97 pp | -13,32 pp |
| `m575` | 87,2261 | 976,6091 | -10,48 pp | -19,36 pp |
| `m487` | 87,2348 | 1.031,0609 | -12,40 pp | -20,25 pp |
| `m412` | 88,1105 | 999,0476 | -16,57 pp | -26,80 pp |

Los corpus empleados son `eval160_v2` (160 documentos, 267.823 posiciones evaluadas) y `wikitext-2-raw-v1` (488 documentos, 292.281 posiciones evaluadas). La mejora de prefill anunciada para los niveles hibridos INT8-FFN frente al nivel `m687` es de +32,9 % a +36,2 % a 2K y de +29,6 % a +31,6 % a 16K.

## Requisitos de hardware

- VRAM estimada: entre 8,23 GiB (`m412`) y 12,05 GiB (`m687`) solo para pesos; a ello se suma la cache KV, el estado de vision y audio en BF16 y los buffers del runtime. La referencia BF16 completa ocupa 23,02 GiB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (`gfx1201`), unica plataforma sobre la que se publican mediciones; los niveles `m644` y `m687` apuntan a 1x 16-32 GiB, `m575` y `m487` a 1x 16 GiB y `m412` a 1x 12-16 GiB.
- GPU de consumo: los niveles `m412`, `m487` y `m575` caben en el rango de 12 a 16 GiB; la model card no documenta pruebas en GPUs NVIDIA ni en Radeon de gama de consumo, por lo que la compatibilidad fuera de RDNA 4 no esta confirmada.
- Opciones de despliegue: Radiance 2.14.0 o superior con el plugin ktquant/radiance-ktq r0.7.18 o superior; se distribuye un YAML de referencia TP1 (`examples/gemma4-12b-tp1.yaml`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con 1x R9700, TP1, KV `i8`, MTP activado y cache de prefijo en frio, se reportan 4.849 a 4.970 tok/s de prefill a 2K y 4.415 a 4.483 tok/s a 16K en los niveles hibridos, frente a 3.650 y 3.408 tok/s en `m687`. La tabla de velocidad de generacion en vivo queda truncada en la informacion disponible, por lo que el throughput de decodificacion no esta disponible.
- Memoria de repo: el repositorio ocupa 153,0 GB al contener los cinco contenedores junto con los archivos auxiliares y las sumas de comprobacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ktquant/gemma4-12b-ktq (`m644`) | 12.000 millones (base) | No disponible | Contenedor `.rad` (KTQ-v1) | Gemma | Hugging Face, 485 descargas, 1 like; requiere Radiance 2.14.0+ |
| google/gemma-4-12B-it | 12.000 millones | No disponible | Pesos BF16 originales de Google | Gemma | Hugging Face |
| Referencia BF16 de la model card | 12.000 millones | No disponible | BF16 sin cuantizar, 23,02 GiB | Gemma | No publicada como artefacto de este repo |
| Niveles `m687`, `m575`, `m487`, `m412` del mismo repo | 12.000 millones (base) | No disponible | Contenedor `.rad` (KTQ-v1) | Gemma | Hugging Face, mismo repositorio |

No se dispone de datos de benchmarks comparativos frente a cuantizaciones alternativas (GGUF, AWQ o GPTQ) ni frente a otros modelos de 12B, por lo que la comparacion se limita a los niveles del propio repositorio y al modelo base BF16. En terminos de calidad medida, `m644` es el nivel mas equilibrado con 11,50 GiB, KLD de 0,133388 en `eval160_v2` y 0,208726 en `wikitext-2`, mientras que `m687` ofrece la fidelidad maxima (0,124960 y 0,195536) a cambio de un prefill un 32,9 % a 36,2 % mas lento a 2K.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia medible frente a BF16: incluso en `m687` la KLD media en `wikitext-2` es 0,195536 y el Top-1 cae 12,39 puntos porcentuales; en `m412` el Top-1 cae 26,80 puntos y la KLD sube a 0,596051.
- Los niveles `m487` y `m412` muestran colas de error notables (p99 de 4,5970 y 5,9853; p99.9 de 13,5504 y 15,5687 en `eval160_v2`), lo que puede manifestarse en generaciones concretas degradadas aunque la media sea aceptable.
- La cabecera de la model card esta truncada en la informacion proporcionada, por lo que el ultimo nivel listado del README (`m412`) no tiene velocidad de decodificacion documentada.
- Dependencia fuerte de un runtime especifico: los contenedores `.rad` solo se ejecutan con Radiance 2.14.0+ y el plugin radiance-ktq r0.7.18+; no hay conversion a GGUF ni a safetensors y las mediciones son exclusivamente sobre ROCm en RDNA 4.
- No se documentan sesgos conocidos, comportamiento multilingue ni evaluaciones de seguridad; las pruebas de completitud del silicio se limitaron a modo think, tool calling, needle, OCR, audio y paridad MTP.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de veracidad en la informacion disponible.
- Licencia Gemma: uso comercial sujeto a los terminos de esa licencia, que el desarrollador espanol o europeo debe revisar antes de produccion; la cuantizacion no modifica dichos terminos.
- El repositorio pesa 153,0 GB, por lo que la descarga y el almacenamiento de los cinco niveles exigen espacio considerable.
- Las capacidades de video se mencionan en la model card como torre preservada en BF16, pero no se aporta ninguna verificacion concreta de tareas de video.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/ktquant/gemma4-12b-ktq
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Runtime Radiance (RO): https://git.stilldeadco.de/radiance/radiance-ro
- Plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Releases del plugin: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML de referencia TP1: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/gemma4-12b-tp1.yaml
- Sumas de comprobacion: https://huggingface.co/ktquant/gemma4-12b-ktq/blob/main/SHA256SUMS
- Contenedor `m687`: https://huggingface.co/ktquant/gemma4-12b-ktq/blob/main/gemma4-12b-ktq-v1-m687.rad
- Contenedor `m644`: https://huggingface.co/ktquant/gemma4-12b-ktq/blob/main/gemma4-12b-ktq-v1-m644.rad
- Contenedor `m575`: https://huggingface.co/ktquant/gemma4-12b-ktq/blob/main/gemma4-12b-ktq-v1-m575.rad
- Contenedor `m487`: https://huggingface.co/ktquant/gemma4-12b-ktq/blob/main/gemma4-12b-ktq-v1-m487.rad
- Contenedor `m412`: https://huggingface.co/ktquant/gemma4-12b-ktq/blob/main/gemma4-12b-ktq-v1-m412.rad
