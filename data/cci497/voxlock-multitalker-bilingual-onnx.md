# cci497/voxlock-multitalker-bilingual-onnx

## Resumen

VoxLock Multi-talker ONNX (crowd6 v2) es un modelo de extraccion de hablante objetivo (target-speaker extraction, TSE) en tiempo real para audio superpuesto de multiples hablantes, publicado por el usuario cci497 sobre el modelo base `arbazsiddiqui/voxlock`. Dado un fragmento de enrollment de 3 segundos que contiene unicamente al hablante objetivo y una mezcla mono de 16 kHz, el modelo aísla la voz de ese hablante concreto del resto de interferentes.

La version `offline_crowd6_v2` se entrena hasta el paso 12.000 sobre 196.066 escenas de solapamiento de entre 1 y 6 hablantes, con 27.000 escenas de validacion disjuntas por hablante. Se distribuye como dos ficheros ONNX (`enroll.onnx` y `chunk_int8.onnx`) con interfaz de streaming causal basada en estado LSTM, lo que permite su integracion en pipelines de audio en tiempo real mediante ONNX Runtime sin dependencias de PyTorch.

Su relevancia actual radica en que resuelve un problema practico de produccion (separacion de voz en reuniones, transcripcion multi-hablante y asistentes de voz) con un coste computacional bajo: el repo completo ocupa 0,4 GB y el separador en int8 ronda los 56 MB, con un RTF de 0,151 en CPU de 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para TSE con encoder de enrollment y separador causal en streaming con estado LSTM (6 capas, 32 unidades, 256 dimensiones) |
| Parametros totales | No disponible de forma explicita; el checkpoint PyTorch `avg_model.pt` ocupa 118.849.536 B (~119 MB en float32), lo que sugiere del orden de 30 M de parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; enrollment de 3 s (48.000 muestras a 16 kHz) y procesamiento por chunks causales (100 frames en la validacion Python, 40 ms en el probe C++) |
| Tipos de cuantizacion | int8 en el LSTM del separador (`chunk_int8.onnx`); el resto de tensores en float32 |
| Idiomas soportados | zh, en, yue, ja, ko, de, fr, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`enroll.onnx`, `chunk_int8.onnx`) y checkpoint PyTorch (`checkpoint/avg_model.pt`) |

## Arquitectura y entrenamiento

El modelo se compone de dos grafos ONNX. `enroll.onnx` (45,5 MB) codifica el fragmento de enrollment de 3 segundos a 16 kHz y produce un mapa TF (`enroll_n`, forma `[257, 376]`), junto con claves y valores de atencion (`k` de forma `[32, 2, 64, 298]` y `v` de forma `[32, 2, 298, 64]`). `chunk_int8.onnx` (56,6 MB) es un separador causal en streaming que recibe la mezcla, el mapa TF del enrollment y el estado LSTM (`h` y `c`, ambos `[6, 32, 256]`), y devuelve el estado actualizado mas los frames separados (`[1, K, 512]`). El llamador se encarga de STFT, reflect padding, overlap-add y ganancia; el modelo solo opera sobre frames.

El entrenamiento parte del checkpoint crowd6 previo y continua hasta el paso 12.000, con 196.066 escenas de 1 a 6 hablantes superpuestos y 27.000 escenas de validacion disjuntas por hablante. La validacion interna alcanza un score de 4,573 sin gradientes no finitos descartados. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, ni la composicion exacta del dataset por idioma o duracion. La innovacion tecnica principal es la exportacion a ONNX con estado LSTM explicito, que permite separacion causal por chunks con una correlacion media de 0,99992 frente a la inferencia PyTorch de fichero completo y una diferencia media de SI-SDR de -0,008 dB.

## Capacidades

- Extraccion de hablante objetivo (TSE) a partir de un enrollment de 3 segundos, en mezclas de 1 a 6 hablantes.
- Separacion de voz superpuesta en streaming causal por chunks, con estado LSTM persistente entre bloques.
- Procesamiento de audio mono a 16 kHz con salida de frames separados listos para overlap-add.
- Multilingue en 9 idiomas: chino, ingles, cantonés, japones, coreano, aleman, frances, espanol e italiano.
- Ejecucion via ONNX Runtime en CPU y GPU, con integracion C++ documentada en `hanmole_vision`.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo thinking: es un modelo exclusivamente de audio a audio.

## Casos de uso

- Transcripcion de reuniones multi-hablante: se usa un enrollment de 3 s por participante y se ejecuta el separador por chunks sobre la mezcla de la sala para entregar a un ASR una pista limpia por hablante, aprovechando el soporte de 1 a 6 hablantes y el bajo RTF (0,151 en CPU de 4 hilos).
- Asistentes de voz con ruido de fondo de otras personas: el modelo aisla al usuario registrado en un entorno con conversaciones cruzadas, y el estado LSTM permite mantener la coherencia entre chunks de 40 ms en tiempo real.
- Front-end para diarizacion y log diarization en 2 a 4 hablantes con solapamiento claro, donde la evaluacion holdout muestra mejoras de SI-SDR de +6 a +8 dB.
- Sistemas de captura en dispositivos embebidos o edge: los 56 MB del separador int8 y el RTF de 0,269 en un probe C++ con 2 hilos sobre una RTX 4070 lo hacen viable en equipos modestos.
- Preprocesado para modelos ASR multilingues en centros de contacto con llamadas en espanol, ingles, frances o italiano, usando el enrollment del agente para aislar su voz de la del cliente.
- Investigacion en separacion de voz: el checkpoint PyTorch y la configuracion permiten reentrenamiento y comparacion reproducible con la linea base VoxLock / REAL-TSE WeSep.
- Filtrado previo en pipelines de grabacion de podcasts o entrevistas con 5 a 6 participantes, siempre acompanado de diarizacion o beamforming segun las recomendaciones del autor.

## Benchmarks y rendimiento

Evaluacion en holdout disjunto por hablante con 410 escenas (300 con objetivo presente y 110 con objetivo ausente). Las metricas son mejora de SI-SDR en dB; leak mas negativo es mejor y la salida en escenas absent mas baja es mejor.

| Modelo | SI-SDR mejora | active SI-SDR | leak dB | distortion dB | absent salida dB | absent falso positivo |
|---|---:|---:|---:|---:|---:|---:|
| base | +1,403 | -1,684 | +0,835 | -0,160 | -4,727 | 0,958 |
| v1 best (step 1000) | +3,559 | -0,351 | -3,091 | -0,601 | -13,325 | 0,879 |
| v2 best (step 12000) | +5,383 | +1,140 | -5,712 | -1,746 | -15,032 | 0,769 |

Desglose de v2 por numero total de hablantes:

| Hablantes | Escenas con objetivo | SI-SDR mejora | active SI-SDR | leak dB |
|---:|---:|---:|---:|---:|
| 1 | 30 | -3,234 | +19,476 | -32,301 |
| 2 | 30 | +8,456 | +6,362 | -12,783 |
| 3 | 60 | +6,072 | -0,783 | -3,413 |
| 4 | 60 | +6,370 | -0,637 | -2,738 |
| 5 | 60 | +6,212 | -2,235 | -1,195 |
| 6 | 60 | +5,652 | -3,564 | +1,326 |

Validacion de la exportacion ONNX:

| Prueba | Resultado |
|---|---|
| Correlacion media PyTorch vs `chunk_int8.onnx` (8 escenas) | 0,99992 |
| Diferencia media SI-SDR | -0,008 dB |
| RTF medio Python ONNX Runtime (CPU 4 hilos, chunks de 100 frames) | 0,151 |
| Correlacion media C++ vs ONNX (6 escenas) | 0,99987 |
| Diferencia SI-SDR C++ vs ONNX | -0,011 dB |
| RTF probe C++ (RTX 4070, 2 hilos, chunks de 40 ms) | 0,269 medio, 0,283 maximo |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el separador int8 ocupa 56,6 MB y el encoder 45,5 MB, por lo que la huella de pesos es inferior a 150 MB y la memoria adicional depende del tamano de chunk y del estado LSTM (`h`/`c` de `[6, 32, 256]`).
- GPU recomendadas: no se documenta una lista oficial; el probe C++ se ejecuto en una RTX 4070 con RTF de 0,269.
- Cabe en GPU de consumo: si, cualquier GPU con soporte ONNX Runtime CUDA puede ejecutarlo dado el reducido tamano de pesos; tambien funciona en CPU (RTF 0,151 con 4 hilos).
- Opciones de despliegue: ONNX Runtime (Python y C++), con integracion de referencia en `hanmole_vision`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio.
- Latencia y throughput estimados: RTF 0,151 en CPU de 4 hilos con chunks de 100 frames y RTF 0,269 en C++ con chunks de 40 ms sobre RTX 4070; el procesamiento es causal, por lo que la latencia minima viene marcada por el tamano de chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / enrollment | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxLock crowd6 v2 (este) | ~30 M estimados (119 MB PyTorch) | Enrollment de 3 s, streaming causal | SI-SDR mejora +5,383 en holdout de 410 escenas | Apache-2.0 | ONNX y PyTorch en Hugging Face |
| VoxLock crowd6 v1 (step 1000) | No disponible | Enrollment de 3 s, streaming causal | SI-SDR mejora +3,559 | Apache-2.0 | Version previa del mismo autor |
| VoxLock base | No disponible | Enrollment de 3 s | SI-SDR mejora +1,403 | Apache-2.0 | Modelo base `arbazsiddiqui/voxlock` |

No se dispone en la informacion proporcionada de comparativas frente a otros modelos TSE externos (por ejemplo, sistemas de separacion tipo SepFormer o MossFormer), por lo que la comparacion se limita a las versiones de la misma familia.

## Limitaciones y advertencias

- En escenas de 5 a 6 hablantes con interferentes de energia similar al objetivo, el modelo no logra una separacion limpia; el leak llega a +1,326 dB con 6 hablantes.
- Voces con timbre muy parecido siguen produciendo cruce entre hablantes.
- El enrollment debe contener exclusivamente al hablante objetivo; un enrollment contaminado provoca que el modelo extraiga al interferente.
- En escenas de un solo hablante la mejora de SI-SDR es negativa (-3,234 dB), por lo que conviene habilitar un bypass en condiciones de bajo ruido.
- La tasa de falso positivo en escenas con objetivo ausente es del 76,9 %, por lo que no debe usarse como unico criterio de presencia; el autor recomienda mantener VAD o puerta de energia.
- Si el objetivo es mas debil que el interferente dominante en unos 5 dB o mas, una pasada unica de TSE puede colapsar hacia el dominante; se sugiere recuperacion residual en dos etapas.
- No se documentan sesgos especificos por idioma o acento, pero el entrenamiento no detalla la composicion por idioma, lo que limita evaluar el rendimiento relativo en espanol o italiano frente a chino e ingles.
- Licencia Apache-2.0: uso comercial permitido con atribucion; el modelo deriva de VoxLock / REAL-TSE WeSep y requiere respetar el fichero `NOTICE`.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cci497/voxlock-multitalker-bilingual-onnx
- Modelo base: https://huggingface.co/arbazsiddiqui/voxlock
- Repositorio upstream VoxLock: https://github.com/arbazsiddiqui/voxlock
- Integracion en `hanmole_vision`: https://github.com/Hanmole/hanmole_vision
