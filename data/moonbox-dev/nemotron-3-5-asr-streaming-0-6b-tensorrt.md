# moonbox-dev/nemotron-3.5-asr-streaming-0.6b-TensorRT

## Resumen

Nemotron 3.5 ASR Streaming 0.6B TensorRT es una compilación de motores TensorRT del modelo de reconocimiento automático del habla Nemotron 3.5 ASR Streaming 0.6B de NVIDIA, publicada por moonbox-dev. El modelo original es un sistema ASR de tipo cache-aware FastConformer con decodificador RNN-T, disenado para transcripcion en streaming de baja latencia en mas de 40 idiomas, con deteccion automatica de idioma, puntuacion y mayusculas. Esta version empaqueta el encoder, el decodificador y la red conjunta como tres motores TensorRT en precision fp16, junto con scripts en numpy para ejecutar el pipeline completo sin PyTorch.

La relevancia de esta ficha radica en que ofrece una via de despliegue optimizada para GPUs NVIDIA de consumo (Ampere y posteriores, es decir, RTX 30, 40 y 50 series) con compatibilidad de version para cualquier TensorRT 10.x desde 10.13. Frente a la build ONNX de referencia, la compilacion TensorRT reduce el factor de tiempo real (RTF) de 0,043 a 0,035 y mantiene una calidad de transcripcion practicamente identica (WER 3,27 % frente a 3,25 % en LibriSpeech test-clean). El modelo base tiene 0,6 mil millones de parametros y esta pensado para transcripcion en tiempo real, subtitulado y asistentes de voz.

La licencia es OpenMDW-1.1, una licencia de pesos abiertos de NVIDIA con condiciones especificas que conviene revisar antes de un uso comercial. El repositorio ocupa 1,5 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware con decodificador RNN-T (LSTM) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 4.001 frames de log-mel (40 s de audio por inferencia); ventana de atencion limitada por look-ahead de 0, 3, 6 o 13 frames |
| Tipos de cuantizacion | fp16 (unica precision disponible; no hay int8) |
| Idiomas soportados | 40+ idiomas (segun model card); lista concreta no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | motores TensorRT (.engine) + tokenizer.json + mel_filters.npy |
| Tamano del repositorio | 1,5 GB |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Salida del encoder | 640 dimensiones a 12,5 frames por segundo |
| Vocabulario | 13.088 tokens (el ultimo es blank) |
| Compatibilidad de hardware | Ampere y posteriores (RTX 30, 40, 50 series) |
| Compatibilidad de software | TensorRT 10.x desde 10.13 (runtime lean incluido) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer con atencion cache-aware y decodificador RNN-T. El encoder procesa log-mel spectrograms de 128 bandas a 100 frames por segundo y produce representaciones de 640 dimensiones a 12,5 frames por segundo. El decodificador es una red de prediccion LSTM con estado (h, c) de forma [2, 1, 640], y la red conjunta combina un frame del encoder con la salida del decodificador para producir logits sobre 13.088 tokens. La atencion utiliza una mascara chunked-limited que limita el contexto hacia la izquierda segun el look-ahead configurado, lo que permite streaming con latencia controlada.

La compilacion TensorRT conserva el pipeline original de la build ONNX: las features, la mascara de atencion y la decodificacion greedy RNN-T se ejecutan en numpy, mientras que los tres grafos pesados (encoder, decoder y joint) se ejecutan como motores. La unica modificacion funcional respecto a los grafos ONNX es el relleno de las puntuaciones enmascaradas en la atencion del encoder: en lugar de -inf se usa -65504, el valor minimo de fp16, porque la atencion fusionada de TensorRT convertia filas enteras en NaN cuando el contexto izquierdo de 56 frames empezaba a enmascarar claves en clips de mas de unos 7 segundos. Tras el softmax, ambos rellenos producen pesos nulos equivalentes. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades

- Reconocimiento automatico del habla en streaming con latencia configurable mediante look-ahead de 0, 3, 6 o 13 frames (chunks de 80, 320, 560 o 1.120 ms).
- Transcripcion en mas de 40 idiomas, con seleccion de idioma mediante prompt o deteccion automatica (`"auto"`).
- Puntuacion y mayusculas en la salida.
- Procesamiento de audio de hasta 40 segundos por inferencia (T de 11 a 4.001 frames); grabaciones mas largas deben dividirse antes.
- Decodificacion greedy RNN-T integrada en el pipeline.
- Ejecucion sin PyTorch: solo requiere numpy, tokenizers, TensorRT y Polygraphy.
- Compatibilidad de version con TensorRT 10.13 o superior y de hardware con Ampere y posteriores.

## Casos de uso

- Subtitulado en tiempo real: con look-ahead de 3 frames (chunks de 320 ms) el modelo puede generar subtitulos con latencia inferior al segundo, adecuado para retransmisiones y videoconferencias.
- Asistentes de voz y dictado: la deteccion automatica de idioma y la salida con puntuacion permiten integrar el modelo en aplicaciones de dictado multilingue sin configuracion manual por parte del usuario.
- Transcripcion de reuniones: dividiendo el audio en segmentos de hasta 40 segundos y encadenando inferencias, se puede transcribir una reunion completa en una RTX 30-series sin depender de servicios en la nube.
- Atencion al cliente con voz: el modelo sirve como capa ASR en pipelines de IVR o agentes conversacionales, donde la latencia baja y la ejecucion local reducen costes y mejoran la privacidad.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones para generar indices de texto searchable, aprovechando el RTF de 0,035 (unas 28 veces mas rapido que tiempo real en una RTX 3080).
- Analisis de llamadas y cumplimiento normativo: transcripcion local de llamadas para auditoria o deteccion de palabras clave, sin enviar audio a terceros.
- Prototipado en investigacion de ASR: al ser una build TensorRT del modelo de NVIDIA, permite comparar latencias y calidades frente a la version ONNX con el mismo pipeline.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la build fp16 en una RTX 3080, con look-ahead 3 y decodificacion greedy, sobre 400 clips de LibriSpeech test-clean (ingles, en-US) y 200 clips de AISHELL-1 test (chino, zh-CN).

| Metrica | TensorRT fp16 | ONNX (referencia) |
|---|---|---|
| WER LibriSpeech test-clean | 3,27 % | 3,25 % |
| CER AISHELL-1 test | 7,50 % | 7,74 % |
| Transcripciones identicas (LibriSpeech) | 391 de 400 | referencia |
| Transcripciones identicas (AISHELL-1) | 189 de 200 | referencia |
| RTF | 0,035 | 0,043 |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base frente a otros sistemas ASR (por ejemplo, Whisper o modelos de NVIDIA de la misma familia).

## Requisitos de hardware

- VRAM estimada: los motores suman aproximadamente 1,5 GB en disco (encoder 1,37 GB, decoder 75,6 MB, joint 61,2 MB); en ejecucion la VRAM necesaria es del orden de 1,5 a 2 GB, aunque no se especifica una cifra oficial.
- GPU compatibles: Ampere y posteriores, es decir, RTX 30, 40 y 50 series, y GPUs de datacenter como A100 y H100 (no se detalla compatibilidad explicita con estas ultimas, pero cumplen el requisito de arquitectura).
- Cabe en GPUs de consumo: si, en cualquier RTX 30-series o superior con al menos 2 GB de VRAM libre.
- Despliegue: TensorRT 10.13 o superior mediante `tensorrt-cu12` o `tensorrt-lean-cu12`, con Polygraphy y numpy. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo ASR de este tipo.
- Dependencias adicionales: soundfile para lectura de audio y soxr para remuestreo a 16 kHz.
- Latencia y throughput: RTF de 0,035 en RTX 3080 con look-ahead 3, lo que equivale a unas 28 veces tiempo real. La latencia percibida depende del look-ahead: 80 ms con look-ahead 0, 320 ms con 3, 560 ms con 6 y 1.120 ms con 13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron 3.5 ASR Streaming 0.6B TensorRT (esta ficha) | 0,6 B | hasta 40 s por inferencia; streaming con look-ahead 0-13 frames | 40+ | OpenMDW-1.1 | TensorRT fp16 |
| Nemotron 3.5 ASR Streaming 0.6B (ONNX, NVIDIA) | 0,6 B | mismo modelo base; streaming cache-aware | 40+ | OpenMDW-1.1 | ONNX |
| Whisper large-v3 (OpenAI) | 1,55 B | 30 s por ventana; no streaming nativo | ~99 | MIT | safetensors, GGUF, etc. |
| Whisper small (OpenAI) | 244 M | 30 s por ventana; no streaming nativo | ~99 | MIT | safetensors, GGUF, etc. |

La comparacion con Whisper es orientativa: Whisper no es un modelo de streaming nativo y su licencia y ecosistema de despliegue difieren. No se dispone de datos de benchmarks cruzados entre esta build y Whisper en la informacion proporcionada.

## Limitaciones y advertencias

- Solo precision fp16: no hay motores int8 porque TensorRT requiere activaciones calibradas, lo que limita la reduccion adicional de VRAM y latencia.
- Ventana maxima de 40 segundos por inferencia; grabaciones mas largas deben dividirse manualmente antes de pasarlas al encoder.
- El relleno de -65504 en la mascara de atencion es una solucion especifica para evitar NaN en la atencion fusionada de TensorRT; cambios en la version de TensorRT o en la GPU podrian requerir verificacion.
- La lista completa de idiomas soportados no esta disponible en la informacion proporcionada; la model card solo indica "40+ idiomas".
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento en acentos o audio con ruido.
- La licencia OpenMDW-1.1 impone condiciones especificas para uso comercial; es necesario revisar el texto completo en el enlace oficial antes de desplegar en produccion.
- El repositorio no registra descargas ni validacion de la comunidad, por lo que conviene verificar los hashes sha256 incluidos en la model card antes de usar los motores.
- La compilacion esta pensada para GPUs Ampere o posteriores; GPUs mas antiguas (Turing, Volta) no son compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/nemotron-3.5-asr-streaming-0.6b-TensorRT
- Modelo base en Hugging Face: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper de referencia (arxiv:2312.17279): https://arxiv.org/abs/2312.17279
- Paper de referencia (arxiv:2305.05084): https://arxiv.org/abs/2305.05084
