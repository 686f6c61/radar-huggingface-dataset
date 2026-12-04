# infosave/GigaAM-v4-cmf

## Resumen

GigaAM-v4-cmf es un paquete de inferencia del modelo de reconocimiento automatico del habla (ASR) GigaAM-v4, desarrollado originalmente por ai-sage y redistribuido por infosave en formato CMF (Cortiq Model Format) para su uso con cortiq, un motor de inferencia escrito en Rust que no depende de Python ni de frameworks de machine learning. El modelo base es un encoder Zapformer de 238 millones de parametros con dos cabezas de reconocimiento superpuestas: una que produce texto formateado con mayusculas, puntuacion y digitos, y otra que emite palabras en minusculas, disponibles ambas como RNN-T o CTC.

El paquete resuelve un problema practico: ejecutar un ASR de calidad en hardware muy diverso (GPUs NVIDIA via CUDA o Vulkan, GPUs AMD e Intel via Vulkan/DX12, Apple Silicon via Metal y CPU) sin el lastre de un stack Python. Cada fichero CMF incluye la red de actividad de voz del propio modelo, que segmenta audio largo en fragmentos de hasta 30 segundos, de modo que se puede transcribir una grabacion de cualquier duracion en una sola pasada.

Es relevante ahora porque demuestra que un modelo de reconocimiento de voz en ruso e ingles puede cuantizarse a 8 bits sin perdida perceptible de precision (WER practicamente identico al de la implementacion de referencia en float32) y ejecutarse cientos de veces mas rapido que tiempo real en una GPU de gama media como la L4. La licencia MIT y la disponibilidad de binarios precompilados lo hacen directamente utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Zapformer (238 M de parametros) con cabezas de reconocimiento RNN-T y CTC; incluye red de actividad de voz y front end mel convolucional |
| Parametros totales | 238 M (encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 30 s por corte de la red de actividad de voz; grabaciones de cualquier duracion mediante segmentacion |
| Tipos de cuantizacion | 8-bit (ficheros `q8_2f`); no se publica version de 4 bits |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | CMF (Cortiq Model Format); ficheros `GigaAM-v4-rnnt-q8_2f.cmf` (260 MB) y `GigaAM-v4-ctc-q8_2f.cmf` (246 MB) |
| Tamano del repositorio | 0,5 GB |
| Cabezas incluidas | RNN-T y CTC, cada fichero contiene ambas cabezas |
| Backends de ejecucion | CUDA, Vulkan, DX12, Metal, CPU |

## Arquitectura y entrenamiento

El modelo base es un encoder de tipo Zapformer con 238 millones de parametros sobre el que se montan dos cabezas de reconocimiento: una RNN-T (mas precisa, opcion por defecto del autor original) y una CTC (decodificacion en una sola pasada, mas rapida). Cada fichero CMF empaqueta el encoder, ambas cabezas, el banco de filtros del front end mel y la red de actividad de voz, lo que permite procesar audio de entrada de cualquier duracion segmentandolo automaticamente en tramos de hasta 30 segundos.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion corresponde al modelo base ai-sage/GigaAM-v4 y no se incluye en esta ficha. La innovacion destacable de esta distribucion es el propio formato CMF y el motor cortiq: inferencia sin Python ni framework de ML, con el front end convolucional y el encoder ejecutandose en la GPU (productos en TF32 en CUDA) mientras el host calcula las caracteristicas mel y la decodificacion greedy. La cuantizacion a 8 bits se aplica sin reentrenamiento y preserva practicamente el rendimiento del modelo en float32.

## Capacidades

- Reconocimiento automatico del habla en ruso e ingles con dos modos de salida: transcripcion formateada (mayusculas, puntuacion y numeros en digitos) y palabras en minusculas.
- Dos estrategias de decodificacion: RNN-T (mayor precision) y CTC (mayor velocidad, una sola pasada).
- Segmentacion automatica de audio largo mediante red de actividad de voz integrada: acepta grabaciones de cualquier duracion.
- Entrada de audio flexible: WAV leido directamente; mp3, flac, ogg, m4a y otros formatos via ffmpeg. Cualquier frecuencia de muestreo y numero de canales (se mezcla a mono a 16 kHz).
- Ejecucion multiplataforma: CUDA y Vulkan en NVIDIA, Vulkan/DX12 en AMD e Intel, Metal en Apple Silicon y CPU.
- Interfaz de linea de comandos (`cortiq transcribe`) y binarios precompilados para Linux, macOS y Windows.
- No incluye cabeza de traduccion, diarizacion de hablantes, vision ni tool calling; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas: la red de actividad de voz segmenta automaticamente grabaciones de una o dos horas en tramos de 30 segundos, y en una L4 con CUDA dos horas de audio se transcriben en 12,3 segundos con RNN-T, lo que permite procesar lotes grandes en minutos.
- Subtitulado y generacion de actas en ruso: la cabeza formateada produce texto con mayusculas, puntuacion y numeros en digitos, adecuado para publicar transcripciones legibles sin postprocesado intensivo.
- Servicios de atencion al cliente con grabaciones telefonicas: el modelo maneja audio de cualquier frecuencia de muestreo y numero de canales, mezclando a mono a 16 kHz, lo que encaja con grabaciones de call center heterogeneas.
- Despliegue en portatiles Apple Silicon: en un MacBook Air M4 un clip de 30 segundos se transcribe en 154 ms via Metal y 269 ms en CPU, suficiente para dictado o notas de voz en local sin GPU dedicada.
- Procesamiento por lotes en infraestructura sin CUDA: el backend Vulkan ofrece 388 veces tiempo real en una L4 y permite usar GPUs AMD o Intel con DX12, util en entornos con hardware mixto.
- Transcripcion en tiempo casi real de contenido en ingles: con CTC en CUDA, un clip de 30 segundos tarda 25 ms (1200 veces tiempo real), lo que permite pipelines de indexacion o busqueda sobre audio grabado.
- Integracion en aplicaciones Rust: al ser un motor nativo sin Python, se puede embeber en servicios de produccion con dependencias minimas y binarios ligeros.

## Benchmarks y rendimiento

Tasa de error de palabra (WER) de la transcripcion formateada, comparada con la implementacion de referencia en PyTorch float32 sobre los mismos clips:

| Modelo / fichero | Golos Farfield | Golos Crowd | Russian LibriSpeech |
|---|---:|---:|---:|
| GigaAM-v4-rnnt-q8_2f (8-bit) | 4,93 | 14,15 | 4,29 |
| GigaAM-v4-ctc-q8_2f (8-bit) | 5,29 | 14,80 | 4,65 |
| Referencia PyTorch RNN-T (float32) | 4,96 | 14,19 | 4,27 |
| Referencia PyTorch CTC (float32) | 5,27 | 14,81 | 4,72 |

Rendimiento medido (segunda pasada en un proceso, pesos ya en dispositivo):

| Backend / hardware | Grabacion | RNN-T q8_2f | CTC q8_2f | Memoria pico |
|---|---|---:|---:|---:|
| CUDA, NVIDIA L4 | 30 s | 0,095 s (316x) | 0,025 s (1200x) | 1,4 GB |
| CUDA, NVIDIA L4 | 30 min | 2,73 s (660x) | 1,87 s (963x) | 1,6 GB |
| CUDA, NVIDIA L4 | 2 h | 12,3 s (588x) | 8,72 s (825x) | 1,6 GB |
| Vulkan, NVIDIA L4 | 30 min | 4,64 s (388x) | 3,80 s (474x) | 1,4 GB |
| Metal, MacBook Air M4 | 30 s | 0,154 s | no disponible | memoria compartida |
| CPU, MacBook Air M4 | 30 s | 0,269 s | no disponible | no disponible |

Comparativa directa contra el codigo PyTorch de los autores en la misma L4: un audio de 30 minutos tarda 7,71 s en float32 y 4,78 s con el encoder en media precision, frente a 2,73 s con cortiq.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,6 GB de memoria pico en GPU para los ficheros de 8 bits (medido en L4 con CUDA y Vulkan).
- GPU recomendadas: NVIDIA L4 (referencia medida); cualquier GPU NVIDIA con soporte CUDA o Vulkan; GPUs AMD e Intel via Vulkan/DX12; Apple Silicon via Metal.
- Cabe en GPU de consumo: si, con margen amplio, dado el consumo de 1,2-1,6 GB; cualquier GPU consumer con 4 GB o mas es suficiente.
- Opciones de despliegue: CLI `cortiq` (instalacion via `cargo install cortiq-cli`, con `--features cuda` para el backend CUDA); binarios precompilados para Linux, macOS y Windows en la pagina de releases; seleccion de backend mediante la variable `CMF_GPU`.
- Latencia y throughput: en L4 con CUDA, 660x tiempo real con RNN-T y 963x con CTC en audio de 30 minutos; en MacBook Air M4, 154 ms para 30 segundos via Metal.
- Requiere cortiq 0.9.23 o superior. Para formatos distintos de WAV se necesita ffmpeg en el PATH.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| GigaAM-v4-cmf (este) | 238 M | ru, en | MIT | CMF, motor Rust cortiq, CUDA/Vulkan/Metal/CPU | 8-bit sin perdida de WER; sin streaming |
| GigaAM-v4 (base, ai-sage) | 238 M | ru, en | no disponible en esta ficha | PyTorch | Referencia float32; incluye revision ssl y modos streaming de 160/320/640 ms |
| Whisper (OpenAI) | 39 M - 1,55 B | multilingue | MIT | PyTorch, GGUF, ONNX | Cobertura multilingue amplia; no comparable directamente en ruso sin datos |
| Vosk | variable | multilingue | Apache 2.0 | Kaldi, modelos ligeros | Orientado a ASR offline en dispositivos; sin datos comparativos en esta ficha |

Los datos de WER de alternativas como Whisper o Vosk no se han publicado en la informacion disponible, por lo que no se ofrece comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no es un modelo multilingue general.
- No incluye la revision `ssl` (encoder sin cabeza de reconocimiento) ni los modos streaming con look-ahead de 160, 320 o 640 ms; estos ficheros ejecutan modo de contexto completo.
- No se publica version de 4 bits: el redondeo a 4 bits sin reentrenamiento degrada la precision (RNN-T en Russian LibriSpeech: 4,90 % frente a 4,27 %).
- El WER en Golos Crowd es notablemente alto (14,15 %), lo que sugiere dificultades en audio con ruido de multitud o solapamiento de hablantes.
- Riesgo de alucinacion y errores en nombres propios, terminos tecnicos y numeros, comun en modelos ASR; la cabeza formateada puede introducir puntuacion incorrecta.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base ai-sage/GigaAM-v4, no detallada en esta ficha.
- Requiere el motor cortiq 0.9.23 o superior y, para formatos distintos de WAV, ffmpeg instalado; no es compatible con stacks Python estandar (transformers, PyTorch).
- Los benchmarks de rendimiento se midieron en hardware concreto (L4, MacBook Air M4); el rendimiento en otras GPUs o CPUs puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/GigaAM-v4-cmf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio del formato CMF y motor cortiq: https://github.com/infosave2007/cmf
- Pagina de releases con binarios precompilados: https://github.com/infosave2007/cmf/releases
