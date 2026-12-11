# iapp/OpenThai2.0-ASR-Streaming

## Resumen

OpenThai2.0-ASR-Streaming es un modelo de reconocimiento automatico del habla (ASR) en tiempo real para tailandes, desarrollado por iApp Technology dentro de la familia OpenThai (anteriormente OpenThaiGPT) y lanzado junto con AIEAT. Se trata de un ajuste fino del modelo base de NVIDIA `nvidia/nemotron-3.5-asr-streaming-0.6b`, sobre el que se ha adaptado el vocabulario y la fonetica al tailandes manteniendo la capacidad de transcribir tambien ingles. El modelo transcribe habla mientras las personas siguen hablando, con retardos configurables de 80, 320, 560 o 1120 ms seleccionables en el momento de la decodificacion.

La arquitectura es un encoder FastConformer con cache para streaming (24 capas, 1024 de anchura) acoplado a un decodificador RNN-Transducer de dos capas LSTM, con una capa de prompt de idioma que permite alternar entre salida totalmente en escritura tailandesa (`th-TH`) o con palabras inglesas en alfabeto latino (`th-mix`). El modelo tiene 640,4 millones de parametros y se distribuye en formato NeMo (`.nemo`) con pesos en 32 bits.

Es relevante porque cubre un hueco poco atendido: ASR de streaming de calidad para tailandes con licencia comunitaria, capacidad de despliegue en CPU y GPU de consumo, y un servidor de referencia incluido que sostiene decenas de flujos concurrentes en una sola H100. La version 2.1 (publicada en diciembre de 2026) mejora la mezcla de ingles y el rendimiento del servidor respecto a la 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cache para streaming + RNN-Transducer, condicionado por prompt (NeMo `EncDecRNNTBPEModelWithPrompt`) |
| Parametros totales | 640,4 millones (encoder 609,1 M; capa de prompt 4,5 M; decodificador RNN-T 16,2 M; red conjunta 10,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de cualquier duracion si se corta en pausas; ventana de atencion por `att_context_size` de 56 frames) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en 32 bits; existe exportacion ONNX de la version 2.0) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | OpenThai Community License 1.1 (base NVIDIA bajo OpenMDW 1.1) |
| Formato de pesos | `.nemo` (NeMo), dos ficheros de 2,56 GB cada uno; ONNX disponible para la version 2.0 |
| Tamano del repositorio | 10,3 GB |
| Tokenizer | 14.988 piezas (13.087 multilingues de NVIDIA + 1.901 nuevas tailandesas) |
| Entrada | audio mono a 16 kHz, 128 bandas log-mel |
| Latencia configurable | 80, 320, 560 y 1120 ms (`att_context_size` `[56,0]`, `[56,3]`, `[56,6]`, `[56,13]`) |
| Memoria | ~2,6 GB de pesos; ~6,5 GB de RAM total en CPU |

## Arquitectura y entrenamiento

El modelo sigue el esquema de NeMo para ASR en streaming: un encoder FastConformer de 24 capas y dimension 1024 que opera con atencion cacheada, lo que permite procesar audio de forma incremental sin recalcular el pasado. Sobre el encoder se situa un decodificador RNN-Transducer (dos capas LSTM de 640 unidades) y una red conjunta de 10,7 millones de parametros. La innovacion principal respecto al modelo base es la capa de prompt de idioma (4,5 M de parametros), que condiciona la salida para elegir entre escritura tailandesa completa o mezcla con palabras inglesas en latin.

El entrenamiento se realizo sobre 12.373 horas de habla tailandesa y 961 horas de ingles (LibriSpeech), partiendo del modelo de NVIDIA. El tokenizer se amplio con 1.901 piezas tailandesas sobre las 13.087 multilingues originales. La version 2.1 anade 6.000 pasos de entrenamiento adicionales con mas clips `th-mix` que contienen palabras inglesas, lo que eleva el F1 de deteccion de ingles en latin del 17,0% al 25,0% en TVSpeech a 560 ms. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en tailandes en tiempo real con latencia configurable entre 80 y 1120 ms.
- Transcripcion de audio pregrabado (ficheros) con velocidad muy superior al tiempo real.
- Mezcla de idiomas: prompt `th-TH` para salida integramente en escritura tailandesa; prompt `th-mix` para conservar palabras inglesas en alfabeto latino.
- Procesamiento de flujos concurrentes mediante el servidor de referencia incluido (hasta ~24 flujos por proceso en H100 a 560 ms).
- Deteccion de pausas y segmentacion de hablantes en el servidor de referencia.
- Funcion `transcribe()` para integracion en codigo propio.
- Ejecucion en CPU (8 hilos: ~4x tiempo real en ficheros), GPU NVIDIA (H100: ~257x tiempo real) y GPU Apple (M3 Max: ~3x tiempo real con 1 hilo; soporte `mps` en el servidor).
- No se documentan capacidades de tool calling, agentes ni vision; es un modelo exclusivamente de ASR.

## Casos de uso

- Subtitulado en directo de retransmisiones y reuniones en tailandes: el modelo transcribe con 560 ms de retardo, suficiente para subtitulos sincronizados, y el servidor de referencia gestiona multiples flujos concurrentes en una sola GPU.
- Atencion al cliente por voz: integracion en centralitas o chatbots telefonicos para transcribir llamadas en tailandes en tiempo real y alimentar sistemas de analisis o enrutamiento.
- Actas y notas de reuniones: el detector de pausas del servidor segmenta el audio y permite procesar reuniones de duracion arbitraria, con etiquetado de hablantes.
- Transcripcion por lotes de archivos de audio y video: en H100 procesa a ~257x tiempo real, lo que permite transcribir grandes archivos de archivo audiovisual en minutos.
- Sistemas de accesibilidad: generacion de subtitulos para personas con discapacidad auditiva en contenidos tailandeses, con soporte de mezcla de ingles para terminos tecnicos.
- Despliegue en entornos con recursos limitados: con ~6,5 GB de RAM en CPU y soporte en Apple Silicon, puede ejecutarse en servidores sin GPU o en estaciones de trabajo locales para prototipos y pruebas.
- Analisis de contenido mediatico: transcripcion de noticias y programas de television (evaluado en TVSpeech) para indexacion, busqueda y moderacion.

## Benchmarks y rendimiento

Resultados de porcentaje de caracteres erroneos (CER) a 560 ms de latencia, version 2.1:

| Conjunto de evaluacion | CER 2.1 (%) | CER 2.0 (%) |
|---|---:|---:|
| FLEURS | 8,23 | 8,47 |
| GigaSpeech2 | 15,42 | 15,35 |
| TVSpeech | 12,36 | 12,41 |
| LOTUSDIS | 20,56 | 20,77 |
| Isan | 34,64 | 34,90 |
| Media | 18,24 | no disponible |

Deteccion de palabras inglesas en latin con prompt `th-mix` en TVSpeech a 560 ms (recall / precision / F1):

| Modelo | Recall | Precision | F1 |
|---|---:|---:|---:|
| OpenThai 2.1 | 22,5% | 28,1% | 25,0 |
| OpenThai 2.0 | 13,7% | 22,6% | 17,0 |
| Typhoon | 16,1% | 30,6% | 21,1 |

Rendimiento del servidor de referencia (flujos en vivo simultaneos a 560 ms):

| Plataforma | Version 2.0 | Version 2.1 |
|---|---:|---:|
| NVIDIA H100 | 8 | 24 por proceso (48 con `CHINDA_WORKERS=2`) |

Robustez frente a ruido (12 grabaciones de TVSpeech, CER): sin ruido 12,4%; con ruido blanco a 5 dB SNR 23,0% (antes 38,4%); a 0 dB SNR 35,8% (antes 78,7%). No se han publicado resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada: ~2,6 GB para los pesos en 32 bits; ~6,5 GB de RAM total en CPU.
- GPU recomendadas: NVIDIA H100 para maximo throughput (~257x tiempo real en ficheros, ~24 flujos en vivo por proceso); GPU de consumo no especificadas en la informacion disponible, pero el tamano permite ejecucion en GPUs con 8 GB o mas.
- Cabe en GPU de consumo: si, dado el tamano de pesos (~2,6 GB), aunque el modelo solo documenta pruebas en H100, CPU y Apple GPU.
- Opciones de despliegue: NeMo (libreria nativa), servidor de referencia incluido (variable `CHINDA_DEVICE` para `mps`), exportacion ONNX de la version 2.0. No se documenta soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: H100 ~257x tiempo real en ficheros; CPU de servidor a 8 hilos ~4x tiempo real y mantiene un flujo en vivo a 560 y 320 ms; Apple M3 Max con 1 hilo ~3x tiempo real y mantiene un flujo en vivo a 560 y 320 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.0-ASR-Streaming (2.1) | 640,4 M | audio de cualquier duracion (corte en pausas) | th, en | OpenThai Community 1.1 (gratuita hasta 10 M USD de ingresos) | Hugging Face, NeMo, ONNX (v2.0) |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B | ~600 M | streaming por cache | multilingue (no detallado) | OpenMDW 1.1 | Hugging Face, NeMo |
| Typhoon (ASR) | no disponible | no disponible | th, en | no disponible | no disponible |

La comparativa se limita a los datos disponibles en la informacion proporcionada; no se dispone de especificaciones completas de alternativas como Whisper u otros modelos ASR tailandeses para una comparacion rigurosa.

## Limitaciones y advertencias

- El rendimiento cae notablemente en habla con acento o dialectos: el CER en Isan alcanza el 34,64%, muy por encima de la media del 18,24%.
- La deteccion de palabras inglesas en latin sigue siendo limitada (F1 del 25,0% en TVSpeech), aunque mejora respecto a la version 2.0.
- El ruido de fondo degrada la precision: el CER sube del 12,4% sin ruido al 23,0% a 5 dB SNR y al 35,8% a 0 dB SNR.
- Licencia restrictiva para grandes organizaciones: el uso comercial solo es gratuito para entidades con ingresos (o presupuesto) anuales de hasta 10 millones de USD; por encima se requiere licencia Enterprise.
- El servidor de referencia no ha sido probado en reuniones online reales; el etiquetado de hablantes puede fallar en grabaciones con muchas pausas casi silenciosas.
- La version 2.1 corrige problemas reportados por usuarios (caracter ำ, detector de pausas, soporte Apple GPU), pero el servicio alojado de iApp sigue ejecutando la version 2.0.
- Riesgo de alucinacion inherente a los modelos transducer en segmentos de silencio o ruido; no se documenta mitigacion especifica.
- Solo cubre tailandes e ingles; no es multilingue fuera de ese par.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Exportacion ONNX (version 2.0): https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming-ONNX
- Servicio alojado OpenThai ASR Realtime: https://iapp.co.th/docs/speech/speech-to-text/realtime
- Paper de referencia: arxiv:2509.18722
- Assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
