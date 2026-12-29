# colt2822/Qwen3-14B-NABI-3.25bit

## Resumen

Qwen3-14B-NABI-3.25bit es una cuantizacion especializada del modelo Qwen/Qwen3-14B publicada por el usuario colt2822 el 28 de diciembre de 2026. A diferencia de las cuantizaciones convencionales, no emplea GGUF ni safetensors: los pesos de proyeccion se almacenan en un formato propietario denominado NABI version 3, con 3,25 bits por peso y 13.210 millones de pesos, lo que reduce el archivo a 6,63 GB (3,59 bits por peso en el conjunto del fichero). El resultado es un modelo de 14.000 millones de parametros que cabe integramente en una GPU de consumo de 8 GB, como la RTX 3060 Ti.

El proceso de cuantizacion combina ajuste mediante GPTQ basado en el Hessian y destilacion por divergencia KL contra el modelo original. La ficha del autor reporta una perplejidad de 7,8063 frente a 7,3662 del modelo en FP16 (un 6,0 % superior) y 24 de 26 sondas objetivas superadas frente a 25 de 26 del original. Incluye ademas decodificacion especulativa sin modelo borrador, basada en n-gramas copiados del prompt y de la salida, con una aceleracion media de 1,45x en la RTX 3060 Ti.

Su relevancia reside en la combinacion de un modelo de 14B con contextos declarados de hasta 256K posiciones en menos de 7 GB de VRAM, a costa de una atencion aproximada y dependencia total del motor NABI (no es cargable con Transformers, llama.cpp ni vLLM). El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen/Qwen3-14B), 40 capas, 5.120 de dimension oculta, 17.408 intermedios, 40 cabezas de atencion y 8 cabezas KV |
| Parametros totales | 13.210 millones de pesos en proyecciones (modelo base de 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 posiciones declaradas; hasta 256K con escalado YaRN (factor max_seq / 32.768); Qwen validado hasta 131.072 tokens |
| Tipos de cuantizacion | Proyecciones INT3,25 (GPTQ + destilacion KL); embeddings Q4_0; head Q8_0; normas F32; activaciones INT8 con una escala por cada 128 entradas; KV cache en FP16, Q8_0 o Q4_0; 3,59 bits por peso en el fichero completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NABI version 3, little-endian, lectura in-place con mmap (fichero `qwen3-14b-3.25bit-kl.nabi`, 6.633.262.720 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-14B de Alibaba: 40 capas, dimension oculta de 5.120, capa intermedia de 17.408, 40 cabezas de atencion con GQA de 8 cabezas KV y 40.960 posiciones nativas. La cuantizacion se aplica a los pesos de proyeccion, que se ajustan con un metodo GPTQ guiado por informacion del Hessian y posteriormente se refinan mediante destilacion por divergencia KL contra el modelo original en FP16. Las partes sensibles se mantienen en mayor precision: embeddings en Q4_0, cabeza de salida en Q8_0 y normas en F32. Las activaciones se cuantizan a INT8 con una escala por cada 128 entradas.

El formato NABI v3 define una lectura directa mediante mmap y un modo de atencion aproximada: en cada paso de decodificacion se leen como maximo 4.096 posiciones (`--hot-tokens`), seleccionadas por pagina, mientras el resto de la cache KV reside en memoria RAM del host. El motor aplica escalado YaRN cuando la secuencia supera las 40.960 posiciones, con factor `max_seq / 32.768`. No hay informacion disponible sobre el dataset de cuantizacion ni sobre posteriores etapas de RLHF o DPO aplicadas especificamente en esta version; esas etapas corresponderian al modelo base.

## Capacidades

- Generacion de texto autoregresiva con modo chat y control de temperatura (el autor usa temperatura 0 en sus pruebas).
- Razonamiento y resolucion de problemas de matematicas: el autor evaluo una sonda de algebra con decodificacion greedy.
- Generacion de codigo: 7 de 8 sondas de codigo ejecutable superadas, igual que el modelo FP16.
- Edicion y generacion de pruebas (tests): los prompts de tipo edicion alcanzaron 89 % de borradores aceptados en decodificacion especulativa, lo que indica alta capacidad de copia fiel del contexto.
- Contexto largo hasta 256K posiciones con YaRN, con recuperacion exacta del codigo de cinco digitos colocado al 10 %, 50 % y 90 % de profundidad en las pruebas del autor.
- Decodificacion especulativa sin modelo borrador mediante copia de n-gramas del prompt y de la salida.
- No se documentan capacidades de vision, audio, tool calling, function calling ni ejecucion como agente; la model card no las menciona y no deben asumirse.
- Etiquetas think: la model card no menciona el modo de razonamiento de Qwen3, por lo que su disponibilidad en esta cuantizacion es no disponible.

## Casos de uso

- Generacion de codigo en produccion con GPU limitada: 6,7 GB de VRAM permiten servir conductor de 40 capas y contexto largo en una RTX 3060 Ti; util para autocompletado, refactorizacion y generacion de tests en estaciones de trabajo con 8 GB.
- Edicion de codigo repetitiva: con prompts de edicion la decodificacion especulativa llego a 165,6 tok/s (2,69x respecto a greedy puro), adecuado para tareas de diff y aplicacion de parches en pipelines locales.
- Analisis de documentos extensos: hasta 256K posiciones con solo 11,1 GiB de KV en RAM del host; sirve para resumen de manuales o registros donde el coste de GPU es el cuello de botella.
- Prototipado offline de asistentes conversacionales: el binario NABI y el script `tools/nabi_run.py` con `--chat` permiten un despliegue monoproceso en CUDA sin dependencias de vLLM ni de Frameworks pesados.
- Evaluacion academicaf de cuantizacion: la ficha publica SHA-256 de resultados, scripts y ficheros de grading, lo que lo convierte en un caso reproducible para comparar GPTQ + destilacion KL en 3,25 bits.
- Generacion de codigo en entornos sin red: al ser un unico fichero de 6,63 GB leido con mmap, se puede distribuir en aislacion, aunque requiere compilar NABI con nvcc y un tokenizer.json aparte.
- Servicio con contexto variable y presupuesto de VRAM fijo: el motor elige 4.096 posiciones "calientes" por paso y deja el resto en RAM, permitiendo atender hasta 256K manteniendo 6,2-6,3 GB de VRAM ocupada.

## Benchmarks y rendimiento

Calidad segun el autor (perplejidad sobre 128 pasajes, 20.245 tokens, conjunto privado):

| Metrica | Este modelo | Qwen3-14B FP16 |
|---|---:|---:|
| Perplejidad | 7,8063 | 7,3662 |
| Sondas objetivas | 24/26 | 25/26 |
| Sondas de codigo ejecutable | 7/8 | 7/8 |
| Respuestas exactas | 17/18 | 18/18 |
| Sondas de rubrica por palabras clave | 1/3 | 2/3 |

Rendimiento en NVIDIA RTX 3060 Ti (8 GB), greedy y sin especulacion:

| Contexto | KV cache | Decode tok/s | Prefill tok/s | VRAM del modelo (MiB) |
|---:|---|---:|---:|---:|
| 128 | FP16 | 61,5 | 271 | 6.711 |
| 1K | FP16 | 59,5 | 251 | 6.711 |

Contexto largo en RTX 3060 Ti, KV en Q4 y `--hot-tokens 4096`:

| Contexto | Escalado | Decode tok/s | Prefill tok/s | Pico MiB | KV en RAM (GiB) | Codigos encontrados |
|---:|---|---:|---:|---:|---:|---:|
| 4K | ninguno | 53,3 | 212 | 6.237 | 0,0 | 3/3 |
| 32K | ninguno | 52,2 | 180 | 6.239 | 1,3 | 3/3 |
| 128K | YaRN | 52,0 | 178 | 6.249 | 5,5 | 3/3 |
| 256K | YaRN | 48,3 | 177 | 6.261 | 11,1 | 3/3 |

Decodificacion especulativa en RTX 3060 Ti (`--spec`):

| Prompt | Greedy tok/s | Especulativo tok/s | Aceleracion | Borradores aceptados |
|---|---:|---:|---:|---:|
| code | 61,8 | 73,9 | 1,20x | 18/52 (35 %) |
| reasoning | 61,7 | 69,2 | 1,12x | 13/52 (25 %) |
| edit | 61,6 | 165,6 | 2,69x | 63/71 (89 %) |
| tests | 61,6 | 120,1 | 1,95x | 50/82 (61 %) |
| algebra | 61,7 | 72,8 | 1,18x | 18/66 (27 %) |
| Todos los prompts | 61,7 | 89,2 | 1,45x |  |

No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: 6,71 GiB para el modelo con cache KV FP16 en contexto de 128-1.024; 6.237-6.261 MiB en pruebas de contexto largo con KV Q4 y 4.096 posiciones calientes.
- Horas/plataforma recomendada: NVIDIA con soporte CUDA. Las unicas mediciones del autor corresponden a una RTX 3060 Ti de 8 GB; no se han medido otras tarjetas con este fichero.
- Cabe en GPU de consumo: si, la RTX 3060 Ti (8 GB) es la tarjeta con la que se valido. No se han publicado pruebas en RTX 4090, A100, H100 ni similares.
- Memoria del host: necesaria para el KV cache fuera de VRAM cuando se superan las 40.960 posiciones; 1,3 GiB a 32K, 5,5 GiB a 128K y 11,1 GiB a 256K.
- Opciones de despliegue: exclusivamente el motor NABI (`make -j2 cuda-engine`, `tools/nabi_run.py` y `tools/nabi_serve.py`). No compatible con vLLM, llama.cpp, Ollama ni TGI. Requiere `tokenizer.json` del modelo base junto al fichero.
- Latencia y throughput: 61,5 tok/s en decodificacion y 271 tok/s en prefill a 128 tokens de contexto; 48,3 tok/s con 256K de contexto. Leer el prompt de 256K tardo 25 minutos en la RTX 3060 Ti.

## Comparativa con modelos similares

| Aspecto | Qwen3-14B-NABI-3.25bit | Qwen3-14B FP16 | Cuantizaciones GGUF (Q4_K_M) |
|---|---|---|---|
| Parametros | 14B (13,21B en proyecciones) | 14B | 14B |
| Contexto | 40.960 nativo, 256K con YaRN (atencion aproximada) | 40.960 nativo, 131.072 validado por Qwen | Hasta el maximo que declare el runtime |
| Perplejidad | 7,8063 (+6,0 % sobre FP16) | 7,3662 | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Formato | NABI v3 (propietario) | Safetensors | GGUF |
| Herramientas compatibles | Solo motor NABI | Transformers, TGI, vLLM | llama.cpp, Ollama |
| VRAM aproximada | ~6,7 GB (modelo + KV) | No cabe en 8 GB en FP16 | Estimada en 9-10 GB para Q4_K_M; no confirmado en la informacion |

Las cifras de GGUF son orientativas y no proceden de la documentacion proporcionada; no hay datos de perplejidad ni velocidad para compara­ciones con otras cuantizaciones de Qwen3-14B.

## Limitaciones y advertencias

- Cuantizacion con perdida: la perplejidad es un 6,0 % superior al FP16, se fallan 2 de 26 sondas objetivas (una de ellas de exactitud y una de rubrica) y solo 1 de 3 sondas de rubrica pasa frente a 2 de 3 en FP16.
- La atencion es aproximada: cada paso lee como maximo 4.096 posiciones seleccionadas por pagina y el resto del KV cache espera en la RAM del host; el autor advierte que la prueba de recall es minima (un prompt por longitud, un codigo a tres profundidades) y no mide razonamiento sobre todo el contexto.
- Las cache KV Q4_0 y Q8_0 no son bit-exact; Q4_0 pierde mas. Las pruebas de calidad se hicieron con cache FP16 y las de contexto largo con Q4_0.
- El fichero no se puede cargar en Transformers, llama.cpp ni vLLM; depende del motor NABI (codigo abierto del propio autor, github.com/colt2822/nabi) y de compilar contra CUDA con nvcc.
- Las unicas mediciones de velocidad y VRAM son de una RTX 3060 Ti; no hay datos para placas de datacenter ni para multiplataforma.
- El conjunto de perplejidad es privado, por lo que los numeros solo son comparables con otros del mismo proyecto.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento de Qwen3; no deben darse por presentes.
- No hay informacion sobre sesgos, idiomas soportados ni etiquetado de seguridad; la unica garantia de licencia es Apache 2.0 heredada de Qwen3-14B.
- El repositorio no tiene descargas ni likes y el modelo se publico en diciembre de 2026: madurez y soporte no acreditados.

## Enlaces

- Hugging Face: https://huggingface.co/colt2822/Qwen3-14B-NABI-3.25bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Codigo del motor NABI: https://github.com/colt2822/nabi
- Ficheros de evidencia referenciados por el autor: `nabi3-kl-3.25.json`, `nabi3-kl-3.25.grades.json`, `nabi3-kl-3.25.meta.json`, `results/nabi_14b_verify_fp16.json`, `results/nabi_14b_reasoning_fp16.json`, `longctx_3060ti.log`, `longctx_yarn_128k.log`, `longctx_yarn_256k.log`, `spec_bench_3060ti.log` (mayoritariamente alojados en la libreria del autor).
