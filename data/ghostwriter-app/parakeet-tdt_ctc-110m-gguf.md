# ghostwriter-app/parakeet-tdt_ctc-110m-gguf

## Resumen

Parakeet TDT-CTC 110M es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por NVIDIA NeMo en colaboracion con Suno.ai, disenado para transcribir audio en ingles con puntuacion y mayusculas. Esta ficha cubre la conversion a formato GGUF realizada por ghostwriter-app para su uso con la libreria transcribe.cpp, que permite ejecutar el modelo de forma local y eficiente fuera del ecosistema NeMo.

El modelo emplea una arquitectura FastConformer con atencion completa y un decodificador transducer TDT/RNNT, con aproximadamente 114 millones de parametros (110M nominales). Al usar atencion completa, puede transcribir hasta 20 minutos de audio en una sola pasada sin necesidad de segmentacion, lo que lo hace adecuado para tareas de transcripcion offline.

Su relevancia actual radica en la combinacion de un tamano reducido (desde 90 MB en cuantizacion Q4_K_M), una tasa de error muy baja (2,43% WER en LibriSpeech test-clean) y un rendimiento extremadamente alto en terminos de RTFx. La conversion a GGUF y la integracion con transcribe.cpp lo ponen al alcance de equipos consumer sin GPU dedicada, manteniendo una fidelidad numerica practicamente identica al modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT/RNNT transducer decoder; cabeza CTC auxiliar descartada en la conversion |
| Parametros totales | 114.113.670 (110M nominales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 20 minutos de audio en una sola pasada (atencion completa) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |
| Libreria de inferencia | transcribe.cpp |
| Entrada de audio | WAV mono a 16 kHz |
| Streaming | no |
| Traduccion | no |
| Deteccion de idioma | no |
| Marcas de tiempo | a nivel de token |

## Arquitectura y entrenamiento

El modelo original es un FastConformer con atencion completa y un decodificador transducer TDT (Token-and-Duration Transducer) combinado con RNNT. El checkpoint upstream es hibrido TDT-CTC, pero en la conversion a GGUF se descarta la cabeza CTC auxiliar, quedando un decoder TDT/RNNT puro con decodificacion greedy y sin modelo de lenguaje externo. La arquitectura FastConformer reduce el coste computacional del encoder mediante subsampling, mientras que la atencion completa permite procesar ventanas de audio largas (hasta 20 minutos) en una sola pasada.

Los detalles concretos del dataset de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El modelo fue desarrollado conjuntamente por NVIDIA NeMo y Suno.ai, y la model card original remite a la documentacion de NeMo para los detalles completos de arquitectura. La conversion GGUF se realizo desde el commit upstream 431a349 (fijado el 2026-05-10) y se valido numericamente contra la referencia NeMo en el commit 42528dd de transcribe.cpp.

## Capacidades

- Transcripcion de voz a texto offline en ingles con puntuacion y mayusculas automaticas.
- Procesamiento de audio largo en una sola pasada (hasta 20 minutos) gracias a la atencion completa del encoder FastConformer.
- Generacion de marcas de tiempo a nivel de token.
- Decodificacion greedy TDT/RNNT sin modelo de lenguaje externo.
- Inferencia en CPU y en aceleradores (Metal en Apple Silicon, Vulkan en GPUs integradas y discretas).
- No soporta streaming, traduccion ni deteccion de idioma.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).

## Casos de uso

- Transcripcion de reuniones y conferencias: el modelo puede procesar grabaciones de hasta 20 minutos en una sola pasada, generando transcripciones con puntuacion y mayusculas listas para actas o resumenes.
- Subtitulado offline de contenido audiovisual: las marcas de tiempo a nivel de token permiten alinear el texto con el audio para generar subtitulos sincronizados en ingles.
- Notas de voz en aplicaciones moviles o de escritorio: con cuantizaciones de 90-135 MB y soporte Metal/Vulkan, puede ejecutarse localmente en portatiles y equipos sin GPU dedicada, preservando la privacidad del audio.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de podcasts o archivos de audio para construir indices de texto buscables, aprovechando el alto RTFx (hasta 457,5 en Metal sobre M4 Max).
- Accesibilidad: generacion de transcripciones en tiempo no real para personas con discapacidad auditiva en entornos donde no se dispone de servicios en la nube.
- Preprocesamiento para pipelines de NLP: conversion de audio a texto como paso previo a analisis de sentimiento, extraccion de entidades o resumen automatico en herramientas internas.
- Prototipado e investigacion en ASR: el modelo sirve como baseline ligero y reproducible en transcribe.cpp para experimentos de reconocimiento de voz en ingles.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean (F32) | WER | 2,43% |
| LibriSpeech test-clean (F16) | WER | 2,43% |
| LibriSpeech test-clean (Q8_0) | WER | 2,43% |
| LibriSpeech test-clean (Q6_K) | WER | 2,44% |
| LibriSpeech test-clean (Q5_K_M) | WER | 2,47% |
| LibriSpeech test-clean (Q4_K_M) | WER | 2,53% |
| FLEURS en (Q8_0) | WER | 6,11% |
| LibriSpeech test-clean (referencia NVIDIA) | WER | 2,40% |

Rendimiento (RTFx, mayor es mejor):

| Plataforma | Acelerador | RTFx |
|---|---|---|
| Apple M4 Max | CPU | 148,56 |
| Apple M4 Max | Metal | 457,5 |
| AMD Ryzen 7 4750U | CPU | 50,03 |
| AMD Ryzen 7 4750U | Vulkan | 76,46 |

La model card original de NVIDIA reporta un RTFx medio de aproximadamente 5300 en los conjuntos de evaluacion del leaderboard de Hugging Face sobre A100. Las cifras de WER en LibriSpeech test-clean se calcularon sobre las 2.620 utterances completas con batch size 1 y sin marcas de tiempo.

## Requisitos de hardware

- VRAM/RAM estimada: desde 90 MB (Q4_K_M) hasta 457 MB (F32); F16 ocupa 229 MB, Q8_0 135 MB, Q6_K 112 MB y Q5_K_M 101 MB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- GPU recomendadas: no requiere GPU dedicada; se beneficia de Metal en Apple Silicon (M-series) y de Vulkan en GPUs integradas o discretas.
- Despliegue: transcribe.cpp (CLI `transcribe-cli`); requiere compilacion desde fuente con CMake. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 457,5 con Metal en M4 Max y 76,46 con Vulkan en Ryzen 7 4750U; en CPU pura, 148,56 (M4 Max) y 50,03 (Ryzen 7 4750U). El audio de entrada debe convertirse previamente a WAV mono de 16 kHz (por ejemplo, con ffmpeg).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-tdt_ctc-110m (GGUF) | 114M | hasta 20 min | 2,43% (F32) | CC-BY-4.0 | GGUF |
| nvidia/parakeet-tdt_ctc-110m (original) | 114M | hasta 20 min | 2,40% (reportado) | CC-BY-4.0 | NeMo (.nemo) |
| Whisper small (referencia) | 244M | 30 s por ventana | no disponible en la informacion | MIT | safetensors, GGUF |
| Whisper base (referencia) | 74M | 30 s por ventana | no disponible en la informacion | MIT | safetensors, GGUF |

La comparacion con Whisper se incluye por categoria (ASR ligero en ingles), pero no se dispone de cifras de WER de esos modelos en la informacion proporcionada, por lo que no se establece una comparacion cuantitativa directa. La ventaja principal de Parakeet frente a modelos con ventana fija de 30 segundos es la capacidad de procesar hasta 20 minutos en una sola pasada.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe otros idiomas ni traduce.
- No es un modelo de streaming: requiere el audio completo (o segmentos) para transcribir, no admite procesamiento en tiempo real continuo.
- No realiza deteccion de idioma; asume entrada en ingles.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o vocabulario tecnico fuera del dominio de entrenamiento; el WER sube de 2,43% en LibriSpeech a 6,11% en FLEURS en.
- Los sesgos concretos del modelo no estan documentados en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario conservar el aviso de licencia y el NOTICE del repositorio.
- La cabeza CTC del checkpoint original se descarta en la conversion, por lo que no se dispone de decodificacion CTC en esta version GGUF.
- Requiere audio en WAV mono a 16 kHz; no acepta directamente MP3 u otros formatos sin conversion previa.
- La libreria transcribe.cpp debe compilarse desde fuente; no hay paquetes precompilados mencionados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/parakeet-tdt_ctc-110m-gguf
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Commit upstream del modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m/commit/431a349
- Libreria transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-tdt_ctc-110m.md
- Licencia en el repositorio GGUF: https://huggingface.co/handy-computer/parakeet-tdt_ctc-110m-gguf/blob/main/LICENSE
- NOTICE en el repositorio GGUF: https://huggingface.co/handy-computer/parakeet-tdt_ctc-110m-gguf/blob/main/NOTICE
- Paper FastConformer (arxiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper TDT (arxiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper Conformer (arxiv:2104.02821): https://arxiv.org/abs/2104.02821
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentacion NeMo ASR: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Suno.ai: https://www.suno.ai/
