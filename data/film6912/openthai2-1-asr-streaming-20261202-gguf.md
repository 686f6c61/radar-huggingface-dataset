# FILM6912/OpenThai2.1-ASR-Streaming-20261202-GGUF

## Resumen

OpenThai2.1-ASR-Streaming-20261202-GGUF es una conversion no oficial al formato GGUF del modelo de reconocimiento automatico del habla (ASR) en streaming `iapp/OpenThai2.1-ASR-Streaming-20261202`, desarrollado originalmente por iApp Technology sobre el modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA. La conversion la firma FILM6912 y esta pensada para el runtime `nemotron_asr` de audio.cpp, no para llama.cpp ni whisper.cpp.

El modelo resuelve transcripcion de voz a texto en tailandes (con soporte para mezclar palabras en ingles en escritura latina mediante el prompt `th-mix`) con capacidad de streaming real: procesa audio en fragmentos con lookahead configurable de 0, 3, 6 o 13 tokens, lo que equivale a latencias de 80, 320, 560 y 1120 ms respectivamente. Con 640.432.269 parametros totales, es un modelo compacto que cabe holgadamente en CPU y en GPUs de consumo.

La relevancia de esta ficha esta en que ofrece siete variantes de cuantizacion mixta (Q8_0, Q6_K, Q5_K, Q4_K, Q3_K, Q2_K y TQ2_1) con tamanos entre 514,8 y 763,3 MiB, lo que permite desplegar ASR en tailandes en entornos con recursos muy limitados. Es la unica via publica conocida para ejecutar el modelo base de iApp en audio.cpp con pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron ASR (familia `nemotron_asr`, pesos NeMo convertidos a audio.cpp) |
| Parametros totales | 640.432.269 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio en streaming; lookahead de 0, 3, 6 o 13 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K, Q4_K, Q3_K, Q2_K, TQ2_1 (todas de precision mixta) |
| Idiomas soportados | Tailandes (th), ingles (en, mediante prompt `th-mix`) |
| Licencia | OpenThai Community License 1.0 (`openthai-community-license-1.0`) |
| Formato de pesos | GGUF (nativo de audio.cpp; no compatible con llama.cpp ni whisper.cpp) |

## Arquitectura y entrenamiento

El modelo original es un sistema ASR de la familia Nemotron de NVIDIA, con 640 millones de parametros en precision FP32 en su version NeMo. La conversion de FILM6912 no reentrena el modelo: transforma los pesos FP32 originales a los nombres de tensor de audio.cpp y los empaqueta en GGUF, preservando el sesgo de blank almacenado en el checkpoint, el tokenizer y todos los IDs de prompt de idioma, verificados contra el checkpoint fuente (revision `a487c4bb122da2dbb5e788a01c5e872a236ea560`). Los hashes SHA-256 de entrada y salida estan en `conversion.json` y `SHA256SUMS`.

La innovacion tecnica principal es la cuantizacion mixta: en las variantes Q3, Q2 y TQ2 el sufijo indica la precision mas baja usada, con 36, 12 y 6 matrices feed-forward respectivamente en ese tipo, mientras que la mayoria de matrices elegibles usan Q4_K. Esto mantiene los tamanos cerca de Q4. Las recetas exactas estan en `quant-recipes.json`. El modelo soporta modo streaming con control de lookahead, y el autor fija `max_symbols_per_step=2` segun recomienda la model card original. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en tailandes con salida en escritura tailandesa (prompt `th-TH`).
- Transcripcion mixta tailandes-ingles con palabras en ingles en escritura latina (prompt `th-mix`).
- Procesamiento en streaming con lookahead configurable (0, 3, 6, 13 tokens; 80, 320, 560, 1120 ms de latencia de chunk).
- Entrada de audio a 16 kHz mono WAV.
- Cada GGUF embebe tokenizer, configuracion, configuracion de procesador y especificacion de modelo.
- No incluye VAD, segmentacion, diarizacion ni postprocesado de texto del servidor original; deben aportarse en la aplicacion.
- No soporta tool calling, function calling, agentes ni vision: es exclusivamente ASR.

## Casos de uso

- Subtitulado en directo de contenido en tailandes: el modo streaming con lookahead de 6 tokens (560 ms) permite generar subtitulos con latencia subsegundo en emisiones o reuniones, usando la variante Q8_0 para maxima fidelidad de transcripcion.
- Transcripcion de reuniones y llamadas de atencion al cliente: el modelo convierte audio de 16 kHz en texto tailandes para alimentar sistemas de analitica o busqueda; conviene segmentar por pausas en la aplicacion, ya que el modelo no incluye VAD.
- Despliegue en dispositivos con recursos limitados: las variantes Q4_K (533,9 MiB) y Q3_K (514,8 MiB) caben en CPU y en GPUs de consumo, lo que habilita ASR local en portatiles o entornos edge sin GPU dedicada.
- Procesamiento por lotes de archivos de audio historicos: la variante Q8_0 (763,3 MiB) con lookahead 13 ofrece la mayor precision para transcripcion offline de archivos largos, dividiendo las grabaciones en pausas.
- Integracion en pipelines de transcripcion bilingue: con el prompt `th-mix` se obtienen terminos tecnicos en ingles en escritura latina dentro de un texto tailandes, util para documentacion tecnica o contenido educativo.
- Prototipado rapido en investigacion de ASR: el formato GGUF con tokenizer y configuracion embebidos permite ejecutar el modelo con `audiocpp_cli` en CPU sin dependencias pesadas, lo que facilita experimentos de comparacion de cuantizaciones.
- Transcripcion de voz para asistentes conversacionales en tailandes: la baja latencia del modo streaming (desde 80 ms con lookahead 0) permite alimentar un LLM de respuesta en tiempo real.

## Benchmarks y rendimiento

Resultados de CER en tailandes sobre las primeras 16 grabaciones del holdout de Thai FLEURS, con streaming en CPU y lookahead 6 (menor CER es mejor):

| Archivo | Tamano (MiB) | CER tailandes | Transcripciones vacias |
|---|---:|---:|---:|
| q8_0 | 763,3 | 9,93% | 0/16 |
| q6_k | 664,0 | 9,88% | 0/16 |
| q5_k | 588,8 | 10,16% | 0/16 |
| q4_k | 533,9 | 8,95% | 0/16 |
| q3_k | 514,8 | 9,65% | 0/16 |
| q2_k | 522,7 | 9,60% | 0/16 |
| tq2_1 | 526,8 | 9,88% | 0/16 |

El autor advierte que la muestra de 16 clips solo sirve como prueba de humo. Existe una evaluacion previa de 256 clips en `benchmark/README.md` que cubre las recetas protegidas Q8 y Q4 y lineas base historicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos, entre ~0,5 GB (Q3_K) y ~0,8 GB (Q8_0) en memoria, mas overhead del runtime.
- GPU recomendadas: no especificadas por el autor; el modelo se probo con build de CPU de audio.cpp (commit `be2cc80ae9f5a1432d15aa53107133e495b46aa8`).
- Cabe en cualquier GPU de consumo por el reducido tamano de los pesos.
- Opciones de despliegue: exclusivamente audio.cpp (`audiocpp_cli`, familia `nemotron_asr`); no es compatible con llama.cpp, whisper.cpp, vLLM, Ollama ni TGI.
- Latencia: controlada por el lookahead elegido (80, 320, 560 o 1120 ms de latencia de chunk para 0, 3, 6 y 13 tokens). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| OpenThai2.1-ASR-Streaming-20261202-GGUF (este) | 640,4 M | th, en (mixto) | GGUF audio.cpp | OpenThai Community License 1.0 | Disponible |
| iapp/OpenThai2.1-ASR-Streaming-20261202 (base) | 640,4 M | th, en | NeMo FP32 | OpenThai Community License 1.0 | Disponible |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6 B | no disponible | NeMo | Apache-2.0 / OpenMDW-1.1 (segun NOTICE) | Disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta respaldada por iApp Technology ni por NVIDIA.
- Solo funciona con audio.cpp; intentar cargarla en llama.cpp o whisper.cpp fallara.
- No incluye VAD, segmentacion, diarizacion ni postprocesado de texto; el autor recomienda dividir grabaciones largas en pausas y aplicar `text.replace("\u0e4d\u0e32", "\u0e33")` para recomponer el sara am tailandes descompuesto.
- Entrada limitada a WAV mono a 16 kHz.
- La evaluacion de cuantizaciones se basa en solo 16 clips; los resultados no son concluyentes y el autor recomienda Q8 para el prompt `th-mix`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia OpenThai Community License 1.0: es necesario leer el archivo `LICENSE` incluido para conocer usos permitidos y terminos comerciales; no se hereda unicamente la licencia de la version 2.0 anterior.
- Se conservan los avisos y licencias originales de NVIDIA (`NOTICE`, `LICENSE-OpenMDW-1.1`, `LICENSE-Apache-2.0`) en el directorio `nvidia/`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FILM6912/OpenThai2.1-ASR-Streaming-20261202-GGUF
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202
- Modelo NVIDIA de origen: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Resultados de cuantizacion por prompt: `quant-validation.json` (en el repositorio)
- Recetas de cuantizacion: `quant-recipes.json` (en el repositorio)
- Evaluacion de 256 clips: `benchmark/README.md` (en el repositorio)
- Registro de conversion y hashes: `conversion.json` y `SHA256SUMS` (en el repositorio)
