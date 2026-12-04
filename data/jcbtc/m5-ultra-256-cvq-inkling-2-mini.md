# jcbtc/M5-Ultra-256-CVQ-Inkling-2-Mini

## Resumen

M5-Ultra-256-CVQ-Inkling-2-Mini es una cuantizacion del modelo thinkingmachines/Inkling-2-Mini (un modelo MoE de la familia Inkling de Thinking Machines) realizada por el usuario jcbtc/Ciru mediante la tecnica propietaria CVQ (Ciru Vector Quantization). El repositorio no contiene el modelo completo, sino unicamente los pesos de los expertos de las 24 capas en dos precisiones (3,13 y 4,13 bits por peso), que deben combinarse con el checkpoint original para poder ejecutarse.

La relevancia de esta publicacion es doble: por un lado demuestra una compresion agresiva de un MoE manteniendo una fidelidad alta respecto al modelo original (KL medio de 0,013 en la variante de 4 bits); por otro, esta atada a un ecosistema muy concreto, el motor Ciru RCS sobre Apple M5 Ultra con 256 GiB de memoria unificada. Los pesos no cargan en Transformers, MLX ni llama.cpp, lo que limita drasticamente su portabilidad.

El contexto declarado alcanza 1M de tokens y el rendimiento medido es notable para hardware de escritorio: 170,6 tok/s en decodificacion mono-stream con la variante de 3 bits y 11.118 tok/s de prefill para un prompt de 4K. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.000.000 tokens |
| Tipos de cuantizacion | CVQ a 3,13 bits/peso (CVQ-3), mixta 3,46 bits/peso (CVQ-3/4) y 4,13 bits/peso (CVQ-4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CVQ propietario (`.vq4`, `.g4`, `.sc` con escalas float32, `.tiers` con ganancias de 4 bits, `codebook256.u8`) |
| Capas con pesos cuantizados | 24 |
| Tamano de descarga | 21 GiB (289 archivos); repo de 22,2 GB |
| Memoria en uso (benchmark) | 25,8 GiB (3 bits) / 28,6 GiB (4 bits); 47-50 GiB con contexto de 1M |
| Hardware minimo | Apple M5 Ultra con 256 GiB de memoria unificada |
| Motor de inferencia | Ciru RCS (API compatible con OpenAI en `http://127.0.0.1:18753/v1`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Thinking Machines del que esta ficha no dispone de detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo unico confirmado es que la arquitectura es MoE y que el checkpoint original se referencia en el commit `c9d02830`. Esta publicacion no reentrena ni modifica el modelo: solo re-cuantiza los pesos de los expertos de las 24 capas.

La innovacion tecnica es CVQ, un esquema de cuantizacion vectorial con codebook compartido de 256 entradas. Los ficheros `.vq4` almacenan 12 bytes por cada 32 pesos (ocho indices de codebook de 8 bits y 32 bits de signo), es decir, 3,13 bits por peso, y cada matriz se acompana de escalas float32 (`.sc`) y ganancias de 4 bits por tiers (`.tiers`). La variante `.g4` usa un codigo de 4 bits por peso (4,13 bits efectivos). El autor declara que los pesos no estan cifrados ni ofuscados y que la decodificacion especulativa produce exactamente los mismos tokens que la decodificacion plana (256 de 256 en la comprobacion de 4 streams).

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Inkling-2-Mini.
- Soporte de tool calling / function calling: la model card reporta "pass" en la prueba de tool calling para las tres configuraciones.
- Recuperacion en contexto largo (needle-in-a-haystack): "pass" en las tres configuraciones, con ventana de hasta 1M de tokens.
- Modo de razonamiento del modelo base (etiquetas think) presumiblemente conservado, aunque no se detalla en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.
- Decodificacion especulativa soportada por el motor Ciru RCS, con aceleracion de 1,3x a 1,9x segun el numero de streams.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto se puede cargar un arbol de codigo extenso y hacer preguntas transversales sin trocear, algo inviable en modelos de 32K.
- Asistentes de codigo en local sobre Apple Silicon: el motor expone una API compatible con OpenAI, de modo que herramientas tipo Continue, Cline o Aider pueden apuntar a `127.0.0.1:18753/v1` sin cambios de codigo.
- Procesamiento de documentacion legal o cientifica de gran volumen: el prefill de 9.488 tok/s a 32K permite ingerir contratos o papers largos en segundos antes de responder.
- Servicio multiusuario en una sola maquina: con 8 streams la variante de 3 bits alcanza 403,1 tok/s agregados, suficiente para un pequeno equipo interno.
- Pipelines de agentes con tool calling: la prueba de function calling superada y la ventana larga permiten cadenas de razonamiento multi-paso con llamadas a herramientas externas.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye tres configuraciones con metricas de fidelidad (KL, top-1, top-10) utiles para investigar el compromiso precision/rendimiento en MoE.
- Prototipado de bajo coste energetico: al ejecutarse en un unico SoC Apple sin GPUs dedicadas, sirve para experimentar con modelos grandes en un escritorio.

## Benchmarks y rendimiento

Fidelidad respecto al modelo original (teacher-forced sobre 100 posiciones reservadas):

| Configuracion | Bits | Perplexity | KL medio (max) | Top-1 | Top-10 | Needle / tool calling |
|---|---|---|---|---|---|---|
| CVQ-4 | 4,13 | 16,799 | 0,01329 (0,1059) | 95,0% | 91,9% | pass / pass |
| CVQ-3/4 mix | 3,46 | 15,977 | 0,02060 (0,1535) | 87,0% | 90,9% | pass / pass |
| CVQ-3 | 3,13 | 16,130 | 0,03522 (0,1867) | 87,0% | 89,3% | pass / pass |

Velocidad en Apple M5 Ultra (generaciones de 256 tokens, ejecuciones emparejadas):

| Medicion | CVQ-3 | CVQ-4 |
|---|---|---|
| Prefill 4K (tok/s) | 11.118 | 11.016 |
| Prefill 32K (tok/s) | 9.488 | 9.428 |
| Decode 1 stream | 170,6 | 168,8 |
| Decode 1 stream, especulativo | 225-236 | 234-238 |
| Decode 4 streams | 288,4 | 271,6 |
| Decode 4 streams, especulativo | 403-460 | 325-410 |
| Decode 8 streams | 403,1 | 383,9 |
| Decode 8 streams, especulativo | 539-773 | 472-657 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware minimo declarado: Apple M5 Ultra con 256 GiB de memoria unificada. No hay soporte para GPUs NVIDIA, AMD ni para otras configuraciones Apple.
- Memoria en uso: 25,8 GiB (CVQ-3) y 28,6 GiB (CVQ-4) en la configuracion de benchmark; 47-50 GiB con contexto completo de 1M.
- No cabe en GPUs de consumo (RTX 4090, 3090, etc.) ni en Macs con menos de 256 GiB de memoria unificada.
- Motor obligatorio: Ciru RCS con soporte CVQ. Los pesos no cargan en Transformers, MLX, llama.cpp, vLLM, TGI ni Ollama.
- Espacio en disco: 21 GiB para los pesos CVQ mas el checkpoint original completo de Inkling-2-Mini (tamano no disponible).
- Latencia y throughput: los indicados en la tabla de benchmarks (170,6 tok/s mono-stream en CVQ-3, hasta 773 tok/s con 8 streams especulativos).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de Thinking Machines ni de otras cuantizaciones del mismo modelo base con las que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Portabilidad practicamente nula: los pesos solo funcionan en Ciru RCS sobre Apple M5 Ultra. No hay conversion a GGUF ni a safetensors.
- Dependencia de un motor propietario y de un unico fabricante de hardware; el proyecto puede quedar sin mantenimiento.
- El repositorio no es un modelo autonomo: requiere descargar por separado el checkpoint original de Inkling-2-Mini.
- La fila CVQ-3/4 mix procede de una version anterior del motor, por lo que sus metricas no son estrictamente comparables con las otras dos.
- La fidelidad se evaluo sobre solo 100 posiciones reservadas, una muestra pequena; el KL maximo de 0,1867 en CVQ-3 indica derivas puntuales relevantes.
- Riesgo de alucinacion inherente al modelo base; no se aportan evaluaciones de sesgo, toxicidad ni robustez.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto en castellano sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Thinking Machines; conviene verificar los terminos del modelo base.
- El rendimiento medido corresponde a una maquina inactiva y a prompts variados; en cargas reales con contexto de 1M el throughput caera de forma notable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcbtc/M5-Ultra-256-CVQ-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de instalacion y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Modelo hermano (M5 Ultra 512 - CVQ - Amazon Ergo 1.1T): https://huggingface.co/jcbtc/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
