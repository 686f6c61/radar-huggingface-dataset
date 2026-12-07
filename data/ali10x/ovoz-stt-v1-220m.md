# ali10x/ovoz-stt-v1-220m

## Resumen

Ovoz STT v1 220M es un modelo de reconocimiento automatico del habla (ASR) especializado en uzbek, desarrollado por OvozAI. Se trata de un ajuste fino del modelo GigaAM Multilingual 220M de ai-sage, que emplea una arquitectura CTC (Connectionist Temporal Classification) sobre un encoder tipo transformer. El modelo transcribe audio en uzbek escribiendo en alfabeto latino, con mayusculas y puntuacion, y es el mismo que ejecuta la demo web de OvozAI en formato ONNX de 8 bits.

El modelo resuelve el problema de la transcripcion automatica de uzbek, un idioma con recursos limitados en comparacion con lenguas mayoritarias. El ajuste se realizo sobre aproximadamente 1.600 horas de audio en uzbek, combinando los pesos ajustados al 50/50 con los pesos originales del modelo base y reentrenando la capa de salida. Con 220 millones de parametros, esta pensado para inferencia eficiente, incluso en navegador mediante WebAssembly.

Su relevancia actual radica en que ofrece una mejora sustancial frente al modelo base en dominios dificiles como podcasts y contenido espontaneo (reduccion del WER del 48,3% al 31,5% en podcasts de YouTube), manteniendo un tamano reducido que permite despliegue en entornos con recursos limitados y en el propio navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabecera CTC (basado en GigaAM Multilingual) |
| Parametros totales | 220 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; entrenado con clips de hasta 30 s, recomendado procesar fragmentos de hasta ~25 s |
| Tipos de cuantizacion | 8 bits (ONNX int8); pesos PyTorch en precision original |
| Idiomas soportados | Uzbek (uz) |
| Licencia | Apache-2.0 (modelo base y `modeling_gigaam.py` bajo MIT) |
| Formato de pesos | PyTorch (safetensors/bin via transformers) y ONNX (features.onnx, ctc.onnx, ctc.int8.onnx) |

## Arquitectura y entrenamiento

El modelo parte de GigaAM Multilingual 220M, un sistema ASR con encoder transformer y decodificacion CTC. La salida consta de 60 clases: 59 caracteres del alfabeto uzbeko en latin mas el token blank de CTC en el indice 59. El pipeline se divide en dos etapas ONNX: un extractor de caracteristicas (`features.onnx`, 0,5 MB) que convierte audio float32 a 16 kHz mono en features de 64 dimensiones, y el modelo CTC propiamente dicho (`ctc.onnx`, 885 MB; version int8 de 235 MB).

El ajuste fino se realizo sobre aproximadamente 1.600 horas de habla en uzbek. El proceso consistio en promediar al 50/50 los pesos ajustados con los pesos originales del modelo base y posteriormente reentrenar la capa de salida. No se menciona en la informacion disponible el uso de RLHF ni DPO, lo cual es coherente con un modelo ASR basado en CTC. La decodificacion es greedy: argmax por paso, fusion de repeticiones y eliminacion del blank. El modelo fue entrenado con clips de hasta 30 segundos, y la memoria de atencion crece con el cuadrado de la longitud, por lo que se recomienda cortar grabaciones largas en pausas.

## Capacidades

- Transcripcion de voz a texto en uzbek con salida en alfabeto latino, incluyendo mayusculas y puntuacion.
- Reconocimiento de habla espontanea y de dominios diversos (podcasts, noticias, contenido tecnologico).
- Inferencia eficiente en CPU y en navegador mediante ONNX de 8 bits y WebAssembly.
- Procesamiento de audio a 16 kHz mono con fragmentos de hasta ~25-30 segundos.
- Decodificacion CTC greedy sin necesidad de modelo de lenguaje externo.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de podcasts en uzbek: el modelo reduce el WER al 31,5% en podcasts de YouTube frente al 48,3% del base, lo que lo hace adecuado para generar transcripciones de contenido conversacional largo dividiendo el audio en fragmentos de 25 segundos.
- Subtitulado de noticias y videos informativos: con un WER del 12,3% en noticias de YouTube, puede integrarse en pipelines de generacion automatica de subtitulos para medios uzbekos.
- Transcripcion en el navegador sin servidor: la version ONNX int8 funciona a 13x tiempo real en Chrome con 4 hilos, permitiendo dictado y transcripcion local en aplicaciones web sin enviar audio a la nube.
- Procesamiento por lotes en servidor: la version nativa int8 alcanza 62x tiempo real en un Apple M2 Pro con 4 hilos, adecuada para transcribir archivos de audio a gran escala en CPU.
- Accesibilidad y documentacion: conversion de reuniones, entrevistas y material audiovisual en uzbek a texto para archivo y busqueda.
- Integracion en asistentes de voz y bots: al ser un modelo ligero de 220M, puede formar parte de pipelines de voz en produccion con requisitos de latencia moderados.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para ajustes en otras lenguas turquicas o para estudiar tecnicas de promediado de pesos y reentrenamiento de capa de salida.

## Benchmarks y rendimiento

Word error rate (%) con texto normalizado (minusculas, sin puntuacion):

| Modelo | Benchmark uzbeko | YouTube podcasts | YouTube news | YouTube IT | FLEURS | Common Voice | USC |
|---|---|---|---|---|---|---|---|
| GigaAM 220M, original | 15,3 | 48,3 | 17,3 | 29,5 | 15,2 | 8,9 | 11,3 |
| Ovoz STT v1 220M | 12,0 | 31,5 | 12,3 | 21,1 | 14,9 | 9,3 | 12,3 |

El benchmark uzbeko de referencia es el Uzbek Spontaneous Speech ASR Benchmark (311 clips, 2 horas). La version ONNX de 8 bits obtiene un 11,85% en ese benchmark ejecutandose en Chrome. Se observa una ligera degradacion en Common Voice (8,9 a 9,3) y USC (11,3 a 12,3) respecto al modelo base, compensada por mejoras notables en dominios espontaneos.

## Requisitos de hardware

- VRAM estimada: el modelo de 220M en precision completa ocupa aproximadamente 0,9 GB en pesos; la version ONNX int8 pesa 235 MB y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para mayor throughput, cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos de gama baja y en navegador.
- Opciones de despliegue: transformers con `trust_remote_code=True` (PyTorch), ONNX Runtime (nativo o WebAssembly), y el pipeline de dos etapas features + CTC.
- Latencia y throughput: 62x tiempo real en Apple M2 Pro con 4 hilos (int8 nativo); 13x tiempo real en Chrome con WebAssembly y 4 hilos.
- Dependencias PyTorch: transformers, torch, torchaudio, hydra-core, omegaconf, sentencepiece, soundfile y ffmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ovoz STT v1 220M | 220M | Uzbek | Apache-2.0 | PyTorch, ONNX | Especializado en uzbek, inferencia en navegador |
| GigaAM Multilingual 220M | 220M | Multilingue | MIT (modelo base) | PyTorch | Modelo base; peor WER en dominios espontaneos uzbekos |
| Ovoz STT v1 600M | 600M | Uzbek | No disponible en la informacion | No disponible | Version mayor y mas precisa del mismo autor |

No se dispone en la informacion proporcionada de datos comparativos con otros sistemas ASR multilingues comerciales o abiertos (por ejemplo, Whisper) para uzbek, por lo que no se incluyen cifras de esos modelos.

## Limitaciones y advertencias

- Solo soporta uzbek; no es un modelo multilingue a pesar de derivar de un base multilingue.
- Entrenado con clips de hasta 30 segundos; el rendimiento puede degradarse con audio mas largo sin segmentar, y la memoria de atencion crece con el cuadrado de la longitud.
- Ligera perdida de precision en Common Voice y USC respecto al modelo base, aunque mejora en dominios espontaneos.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados o vocabulario tecnico poco frecuente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el codigo `modeling_gigaam.py` estan bajo MIT con atribucion a GigaChat Team (2024); conviene conservar los avisos de licencia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar en produccion.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de los benchmarks citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ali10x/ovoz-stt-v1-220m
- Demo en navegador: https://ovozai.uz/en/stt-v1
- Blog sobre como se creo: https://ovozai.uz/en/blog/ovoz-stt-v1
- Modelo mayor (600M): https://huggingface.co/ali10x/ovoz-stt-v1-600m
- Modelo TTS en uzbek: https://huggingface.co/ali10x/ovoz-tts-v1
- OvozAI: https://ovozai.uz/en
- Modelo base GigaAM Multilingual: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Dataset del benchmark: https://huggingface.co/datasets/rustam1221/uzbek-asr-benchmark-spontaneous
