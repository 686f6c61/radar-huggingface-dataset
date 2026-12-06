# ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini

## Resumen

M5-Ultra-256-CVQ-Inkling-2-Mini es una cuantizacion del modelo Thinking Machines Inkling-2-Mini, publicada por Ciru bajo el formato propietario CVQ (Ciru Vector Quantization). No se trata de un modelo nuevo, sino de una reempaquetado de los pesos de las proyecciones de expertos del modelo original en dos precisiones (3,13 y 4,13 bits por peso) optimizadas para ejecutarse en un Apple M5 Ultra con 256 GiB de memoria unificada. El repositorio contiene unicamente los pesos de los expertos de las 24 capas; el resto del modelo se lee del checkpoint original de Thinking Machines.

El modelo base es un transformer de tipo mixture-of-experts (MoE) segun las etiquetas del repositorio, con una ventana de contexto que el autor declara de hasta 1 millon de tokens en la configuracion de 256K o 1M. La propuesta de valor es el rendimiento en hardware Apple Silicon: el autor reporta 170,6 tok/s en decodificacion de un solo stream y 11.118 tok/s de prefill para un prompt de 4K, con una calidad medida como mean KL de 0,01329 frente al modelo original en la variante de 4 bits.

Su relevancia es acotada pero clara: demuestra que es posible servir un MoE de gran tamano en un unico equipo de escritorio Apple de gama alta con perdida de calidad medible y baja, aunque el formato CVQ solo carga en el motor Ciru RCS y no es compatible con Transformers, MLX ni llama.cpp. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, segun etiquetas del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.000.000 tokens (presets de 256K y 1M) |
| Tipos de cuantizacion | CVQ-3 (3,13 bits/peso), CVQ-3/4 mix (3,46 bits/peso), CVQ-4 (4,13 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CVQ (`.vq4`, `.g4`, `.sc`, `.tiers`, `codebook256.u8`); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE de Thinking Machines, del que la model card no detalla numero de parametros, capas de atencion, ni composicion del dataset de entrenamiento. La unica informacion arquitectonica concreta que aporta el repositorio cuantizado es que el modelo tiene 24 capas y que cada capa contiene proyecciones de entrada (`w13`) y de salida (`w2`) de expertos, que son precisamente las matrices re-cuantizadas. No se dispone de datos sobre tokens de entrenamiento, uso de RLHF/DPO ni innovaciones de atencion.

La innovacion tecnica del repositorio es el formato CVQ: cada matriz se almacena en tres ficheros, un fichero de codigos empaquetados, un `.sc` de escalas en `float32` y un `.tiers` de ganancias de 4 bits. Los ficheros `.vq4` guardan 12 bytes por cada 32 pesos (ocho indices de 8 bits sobre un codebook compartido de 256 entradas mas 32 bits de signo), mientras que los `.g4` guardan un codigo de 4 bits por peso. El autor declara que la decodificacion especulativa produce los mismos tokens que la decodificacion plana (256 de 256 en la comprobacion de 4 streams) y que el codebook es compartido entre todas las capas.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`.
- Razonamiento multi-paso y tool calling: el autor reporta que las pruebas de needle y tool calling pasan en las tres configuraciones de cuantizacion.
- Capacidad de contexto largo: presets de 256K y 1M tokens, con un uso de memoria de 47 a 50 GiB en la configuracion de 1M.
- Decodificacion especulativa soportada por el motor Ciru RCS, con incrementos de throughput de hasta 2x en 8 streams.
- Servicio de API compatible con OpenAI en `http://127.0.0.1:18753/v1` con modelo `main`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente local de codigo en un Mac Studio o Mac Pro con M5 Ultra: el modelo cabe en 25,8 GiB en CVQ-3 y ofrece 170 tok/s en un solo stream, suficiente para autocompletado interactivo y generacion de funciones sin salir del equipo.
- Analisis de repositorios completos: con contexto de 1M tokens y 47-50 GiB de memoria en uso, se puede cargar un arbol de codigo extenso o una base de documentacion entera en una sola ventana para tareas de revision y refactorizacion.
- Procesamiento por lotes en local: con 8 streams y decodificacion especulativa batched, el autor reporta entre 539 y 773 tok/s en CVQ-3, adecuado para clasificacion, extraccion de entidades o resumen de grandes volumenes de texto.
- Agentes con tool calling: las pruebas de tool calling pasan en las tres configuraciones, lo que permite integrar el modelo en flujos de agente que invocan APIs o ejecutan comandos mediante el servidor OpenAI-compatible de Ciru RCS.
- Prototipado e investigacion en privacidad: al ejecutarse integramente en local sin llamadas externas, es apto para experimentos con datos sensibles que no pueden salir del equipo.
- Evaluacion de cuantizacion extrema: util para investigadores que quieran medir el impacto de 3,13 bits por peso en un MoE, con metricas de KL, top-1 y top-10 frente al modelo original ya publicadas por el autor.
- Sustitucion de un servidor GPU en entornos Apple: para equipos que ya disponen de un M5 Ultra de 256 GiB, evita el coste y la complejidad de un cluster con A100/H100 para inferencia de un modelo de este tamano.

## Benchmarks y rendimiento

Calidad frente al modelo original, medida por el autor con teacher forcing sobre 100 posiciones reservadas:

| Configuracion | Bits | Perplejidad | Mean KL (max) | Top-1 | Top-10 | Needle / tool calling |
|---|---|---|---|---|---|---|
| CVQ-4 | 4,13 | 16,799 | 0,01329 (0,1059) | 95,0% | 91,9% | pass / pass |
| CVQ-3/4 mix | 3,46 | 15,977 | 0,02060 (0,1535) | 87,0% | 90,9% | pass / pass |
| CVQ-3 | 3,13 | 16,130 | 0,03522 (0,1867) | 87,0% | 89,3% | pass / pass |

Velocidad en Apple M5 Ultra con Ciru RCS, generaciones de 256 tokens:

| Medicion | CVQ-3 | CVQ-4 |
|---|---|---|
| Prefill, prompt 4K | 11.118 tok/s | 11.016 tok/s |
| Prefill, prompt 32K | 9.488 tok/s | 9.428 tok/s |
| Decode, 1 stream | 170,6 tok/s | 168,8 tok/s |
| Decode, 1 stream, especulativo | 225-236 tok/s | 234-238 tok/s |
| Decode, 4 streams | 288,4 tok/s | 271,6 tok/s |
| Decode, 4 streams, especulativo batched | 403-460 tok/s | 325-410 tok/s |
| Decode, 8 streams | 403,1 tok/s | 383,9 tok/s |
| Decode, 8 streams, especulativo batched | 539-773 tok/s | 472-657 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware minimo declarado: Apple M5 Ultra con 256 GiB de memoria unificada.
- Memoria en uso: 25,8 GiB en CVQ-3 y 28,6 GiB en CVQ-4 en la configuracion de benchmark; 47-50 GiB con contexto de 1M tokens.
- Tamano de descarga: 21 GiB (289 ficheros) para este repositorio mas 20,2 GiB del checkpoint original de Inkling-2-Mini.
- GPU: no aplica; el formato CVQ solo se ejecuta en Apple Silicon mediante Ciru RCS. No hay soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no es compatible con ninguna GPU de consumo; no carga en llama.cpp, MLX ni Transformers.
- Despliegue: exclusivamente Ciru RCS 0.2.0-beta.23 o superior, con API OpenAI-compatible en `http://127.0.0.1:18753/v1`.
- Latencia y throughput: ver tabla de benchmarks; 170,6 tok/s en un stream y hasta 773 tok/s en 8 streams con decodificacion especulativa batched.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| M5-Ultra-256-CVQ-Inkling-2-Mini | no disponible (MoE, 24 capas) | 256K / 1M | Apache 2.0 | Solo Ciru RCS en Apple M5 Ultra | Cuantizacion propietaria, 3,13-4,13 bits |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato original | Modelo de referencia, requiere hardware mayor |
| M5-Ultra-512-CVQ-Amazon-Ergo-1.1T | 1,1T (segun nombre) | no disponible | no disponible | Solo Ciru RCS en Apple M5 Ultra 512 GiB | Hermano mayor del mismo autor |

La comparacion con alternativas de la misma categoria (otros MoE cuantizados para hardware Apple) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El formato CVQ no es portable: solo carga en Ciru RCS sobre Apple M5 Ultra. No funciona en Transformers, MLX, llama.cpp, vLLM ni TGI.
- El repositorio no contiene el modelo completo; requiere descargar tambien el checkpoint original de Thinking Machines (20,2 GiB adicionales).
- La perdida de calidad es medible: mean KL de 0,03522 en CVQ-3 frente a 0,01329 en CVQ-4, y top-1 del 87% frente al 95% en CVQ-4.
- El autor advierte que la fila CVQ-3/4 mix proviene de una version anterior del motor, por lo que sus numeros no son directamente comparables con las otras dos.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del motor Ciru RCS (propietario) condiciona el despliegue en produccion.
- El modelo esta pensado para un unico equipo de gama muy alta; no es una solucion escalable horizontalmente sin multiples maquinas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Modelo hermano mayor: https://huggingface.co/jcbtc/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
