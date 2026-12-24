# eniga/muse-glimmer-1.5-30b-dyn8-i8

## Resumen

Muse Glimmer 1.5 30B dyn8-i8 es un contenedor de inferencia del modelo Muse-Glimmer-1.5-30B (desarrollado por meta-models) cuantizado en int8 dinamico y preparado para ejecutarse con el motor Radiance. Lo publica el usuario eniga en Hugging Face y anade al tronco del modelo original un drafter DFlash-2 de 5 capas para decodificacion especulativa, pensado para servir el modelo en dos GPU de 32 GB con tensor parallel 2.

El paquete empaqueta el peso en un unico fichero de 37 GB (IQ8R: codigos int8 tras una rotacion de Hadamard de 128 dimensiones, con escalas u8 por fila y bloque de 256 columnas). Los bloques de atencion de las capas 0-6 y 8, los MLP de las capas 0, 1, 3 y 5 y todas las proyecciones k/v se mantienen en bf16 segun un analisis de sensibilidad, lo que suma 2,25 GB sobre un IQ8R completo. El resultado medido es una divergencia KL de 0,00200 frente al release bf16 y un acuerdo top-1 del 98,81%.

Su relevancia practica es que permite servir un modelo de 30B con contexto de hasta 262.144 tokens y vision en hardware de 2x32 GB, con decodificacion especulativa integrada (142,1 t/s agregados en 8 secuencias) y sin parches sobre el motor. Es una ficha de interes para equipos que despliegan modelos grandes en infraestructura AMD R9700 o similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica si MoE; la model card no indica parametros activos) con drafter DFlash-2 de 5 capas para decodificacion especulativa |
| Parametros totales | 30B (nombre del modelo base; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (max-model-len configurado; needle-in-a-haystack 3/3 a 256k) |
| Tipos de cuantizacion | IQ8R (int8 con rotacion Hadamard, escalas u8 y escala bf16 por fila); bloques selectivos en bf16; cabeza de borrador a 2 bits; embedding, normas y torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye LICENSE y USAGE_POLICY.md) |
| Formato de pesos | Radiance container (`.rad`), unico fichero de 37 GB con sha256; receta `.recipe` |
| Libreria de inferencia | Radiance 2.12.0+ (2.13.0+ recomendada para tool calling) |
| Modo multimodal | Si, torre de vision incluida en bf16 (mm-max-patches 16384) |

## Arquitectura y entrenamiento

La ficha describe un transformer de 30B parametros (Muse-Glimmer-1.5-30B) al que se le anaden dos componentes: un drafter DFlash-2 de 5 capas cuantizado en IQ8R con cabeza de borrador a 2 bits y un esquema de cuantizacion mixta por bloques. La rotacion de Hadamard de 128 dimensiones sobre los codigos int8 permite multiplicar int8 x int8 contra activaciones int8 rotadas, manteniendo bf16 solo en los bloques identificados como sensibles por un analisis de sensibilidad: atencion en capas 0-6 y 8, MLP en capas 0, 1, 3 y 5 y las proyecciones k/v de todas las capas. La cabeza de salida se mantiene en int8 porque su coste en calidad es minimo (KL +0,000008).

El checkpoint base se identifica como `meta-models/Muse-Glimmer-1.5-30B` con su variante assistant, pero la informacion disponible no detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta la arquitectura interna del modelo base mas alla de su nombre y tamano. La plantilla de chat 1.5 incluye un parametro `reasoning_effort` con valores low, medium, high y xhigh (por defecto xhigh) y no ofrece interruptor para desactivar el razonamiento; la propia model card menciona etiquetas think en la plantilla de chat.

## Capacidades

- Generacion de texto en dominios variados, con datos de velocidad especificos para codigo, razonamiento, prosa, JSON, edicion de ficheros, matematicas, chat y resumen.
- Razonamiento en modo extendido controlable con `reasoning_effort` (low, medium, high, xhigh; por defecto xhigh), sin opcion de desactivar el modo pensamiento.
- Generacion de codigo: 152/164 en HumanEval+ (pass@1, greedy, reasoning_effort low).
- Capacidad multimodal: la torre de vision se sirve en bf16 y el motor admite hasta 16.384 parches por peticion.
- Tool calling y function calling: soportados a partir de Radiance 2.13.0, donde `tool_choice` (required o funcion concreta) y `parallel_tool_calls: false` se respetan; en versiones anteriores se aceptaban pero se ignoraban en la mayoria de casos.
- Contexto largo real: needle-in-a-haystack 3/3 a 256k tokens y prefill de hasta 47k tokens medido a 2.718 t/s.
- Decodificacion especulativa integrada con hasta 15 tokens de borrador por paso y acoplamiento activado (`draft-coupling: on`).
- Cifrado/compresion no aplica; si se documenta soporte de video comprimido en Radiance 2.12.0.
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite arrastrar historial extenso y documentacion de producto sin truncar; el TTFT p50 de 128 ms con prompts de ~1.600 tokens es adecuado para chat interactivo.
- Generacion de codigo en produccion: HumanEval+ 152/164 a reasoning_effort low y decodificacion especulativa a 125,1 t/s en la categoria de codigo, integrable en pipelines de CI/CD o asistentes de IDE con Radiance 2.13.0+ para tool calling.
- Edicion de ficheros y agentes multi-paso: la categoria file_edit alcanza 189,8 t/s y 5,86 tokens por actualizacion, con `parallel_tool_calls: false` respetado en la version 2.13.0; adecuado para agentes que leen y parchean repositorios grandes.
- Procesamiento de documentos largos (legal, financiero, tecnico): needle-in-a-haystack 3/3 a 256k y prefill a ~2.800 t/s permiten ingerir contratos o informes extensos y responder preguntas con citas.
- Extraccion y validacion de JSON estructurado: 175,9 t/s en la categoria json con 5,85 tokens por actualizacion, util para pipelines de extraccion de datos y transformacion de documentos en formatos estrictos.
- Analisis de imagenes y video comprimido: la torre de vision en bf16 con hasta 16.384 parches por peticion soporta descripcion y QA sobre imagenes o fotogramas clave.
- Resumen de documentos y actas: 226,2 t/s en summarization, la categoria mas rapida del modelo, viable para resumir lotes de documentos en servidores con 2x32 GB.
- Investigacion matematica asistida: 173,6 t/s en la categoria math y razonamiento con reasoning_effort configurable, adecuado para asistir demostraciones o verificacion de razonamientos paso a paso.

## Benchmarks y rendimiento

Calidad frente al release bf16 (evaluado el 2026-12-20 sobre 415 documentos, incluidos 24 a ~10k tokens):

| Metrica | Valor |
|---|---|
| KL media (top-1024 + cola) | 0,00200 |
| Acuerdo top-1 | 98,81 % |
| Perplejidad vs bf16 | 4,1196 vs 4,1155 |
| KL de un IQ8R completo de referencia | 0,00233 |
| KL de una cuantizacion int8 por 128 completa | 0,00410 |
| KL del KV cache en int8 en lugar de bf16 | 0,00596 |
| HumanEval+ (pass@1, greedy, reasoning_effort low) | 152/164 |
| Needle in a haystack a 256k | 3/3 |

Velocidad (BetterBench 26.12.1.1, 8 secuencias, KV en bf16, 15 borradores, 2x R9700 a 210 W):

| Metrica | Valor |
|---|---|
| Decodificacion combinada (mediana ponderada) | 142,1 t/s |
| TTFT p50 | 128 ms |
| Intervalo entre actualizaciones p50 / p99 | ~36 / 37,9 ms |
| Decodificacion de flujo unico, 512 tokens | 67,6 t/s |

| Categoria | Decodificacion (t/s, mediana) | Tokens por actualizacion |
|---|---:|---:|
| summarization | 226,2 | 7,72 |
| file_edit | 189,8 | 5,86 |
| json | 175,9 | 5,85 |
| math | 173,6 | 5,99 |
| chat | 171,6 | 4,73 |
| code | 125,1 | 4,44 |
| prose | 106,9 | 3,48 |
| reasoning | 102,6 | 3,36 |

| Peticiones concurrentes | t/s agregados | Decodificacion por peticion (mediana) |
|---:|---:|---:|
| 1 | 128,2 | 164,7 |
| 2 | 206,4 | 129,8 |
| 4 | 273,5 | 93,1 |
| 8 | 435,2 | 80,1 |

| Tokens de prompt (mediana) | TTFT p50 | Prefill (t/s, mediana) |
|---:|---:|---:|
| 1.646 | 585 ms | 2.823 |
| 6.064 | 2,10 s | 2.897 |
| 11.890 | 4,14 s | 2.881 |
| 23.692 | 8,38 s | 2.830 |
| 47.183 | 17,4 s | 2.718 |

La model card advierte que las pruebas de velocidad limitan la longitud de salida y que, con el `reasoning_effort` por defecto, el modelo seguia razonando cuando se corto la mayoria de peticiones; son medidas de velocidad, no de calidad de respuesta.

## Requisitos de hardware

- VRAM: el fichero ocupa 37 GB en disco; la configuracion de referencia reserva 31.232 MiB por GPU (`gpu-memory-mib: 31232`) en tensor parallel 2 sobre dos GPU de 32 GB, con colocacion `all_vram`.
- GPUs probadas: 2x AMD R9700 a 210 W de TDP; el motor Radiance y la cuantizacion IQ8R estan orientados a inferencia en GPU (el fabricante probo sobre R9700, no se documentan resultados en NVIDIA).
- GPU de consumo: no cabe en una unica GPU de 24 GB en su configuracion medida; el requisito documentado son 2x32 GB. No se documenta compatibilidad con RTX 4090 ni otros modelos de consumo.
- Motor de despliegue: Radiance 2.12.0 o superior (obligatorio) y 2.13.0 o superior recomendado para tool calling. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de referencia: `tp: 2`, `tp-wire: exact`, `kv-cache-dtype: bf16`, `max-model-len: 262144`, `max-num-seqs: 8`, `max-num-batched-tokens: 2048`, `num-speculative-tokens: 15`, `prefix-cache-mib: 4096`, `checkpoint-slots: 32`, `draft-coupling: "on"`, `mm-max-patches: 16384`, `temp: 1.0`, `top-p: 0.95`, `top-k: 64`.
- Latencia y throughput medidos: 128 ms de TTFT p50 y 67,6 t/s en flujo unico con 512 tokens; 435,2 t/s agregados con 8 peticiones concurrentes; prefill a ~2.800 t/s hasta 47k tokens.
- El KV cache en int8 en lugar de bf16 ahorra memoria a cambio de una KL adicional de 0,00596, por lo que es una palanca de reduccion de VRAM con coste acotado.

## Comparativa con modelos similares

No se dispone de resultados de modelos comparables de 30B cuantizados en el conjunto de datos proporcionado. Las unicas referencias internas de la model card son variantes de cuantizacion del mismo modelo base, que se recogen como comparativa de configuracion:

| Variante | KL vs bf16 | Notas |
|---|---:|---|
| Este fichero (int8 dinamico + bloques bf16 + DFlash-2) | 0,00200 | 37 GB de fichero, TP2 en 2x32 GB |
| IQ8R completo del tronco | 0,00233 | Sin los bloques bf16 de sensibilidad |
| int8 por 128 completo del tronco | 0,00410 | Peor calidad que IQ8R |
| KV cache int8 sobre este fichero | 0,00596 (adicional) | Ahorra memoria de KV cache |

Alternativas comparables de terceros: no disponible.

## Limitaciones y advertencias

- Version del motor obligatoria: las versiones de Radiance anteriores a 2.12.0 no pueden cargar el fichero; usar una version mas antigua produce un fallo de carga, no una degradacion silenciosa.
- Tool calling incompleto antes de Radiance 2.13.0: `tool_choice` y `parallel_tool_calls` se aceptaban pero se ignoraban mayoritariamente, lo que puede causar comportamiento incorrecto en agentes en produccion.
- Razonamiento forzado: la plantilla 1.5 no permite desactivar el pensamiento y, con el valor por defecto `reasoning_effort: xhigh`, el modelo puede seguir razonando cuando se alcanza el limite de salida; en las pruebas de velocidad muchas peticiones se cortaron durante el razonamiento.
- Sesgos: no se documentan evaluaciones de sesgo; el origen de datos de entrenamiento es no disponible.
- Riesgo de alucinacion: la cuantizacion int8 introduce una divergencia KL de 0,00200 frente a bf16, concentrada en la distribucion de tokens; el impacto en tareas factuales no se ha medido en los datos disponibles.
- Contexto e idioma: el soporte de contexto largo se valido con needle-in-a-haystack 3/3 a 256k, una prueba sintetica; no hay evaluaciones de razonamiento a esa longitud. Los idiomas soportados no estan documentados.
- Licencia Apache 2.0 con USAGE_POLICY.md incluidos: el modelo base incluye una politica de uso adicional que debe revisarse antes de uso comercial.
- Dependencia de hardware: la cuantizacion y el motor estan optimizados y medidos para AMD R9700; el comportamiento en otras arquitecturas de GPU no esta documentado.
- Volumen de uso: el checkpointer registra 13 descargas y 0 likes en el momento de la consulta, por lo que el fichero esta poco validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eniga/muse-glimmer-1.5-30b-dyn8-i8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante assistant del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Fichero de pesos: `muse-glimmer-1.5-30b-dyn8-i8-df2.rad` (37 GB) con `muse-glimmer-1.5-30b-dyn8-i8-df2.rad.sha256`
- Receta de cuantizacion: `muse-glimmer-1.5-30b-dyn8-i8.recipe`
- Documentacion del motor Radiance: no disponible en el material proporcionado
- Paper o blog de DFlash-2: no disponible en el material proporcionado
