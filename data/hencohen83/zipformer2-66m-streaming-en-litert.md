# hencohen83/zipformer2-66m-streaming-en-litert

## Resumen

Zipformer2 66M streaming English es un modelo de reconocimiento automatico del habla (ASR) en ingles, de tipo transducer y disenado para inferencia en streaming, que hencohen83 ha convertido al formato LiteRT (TFLite) para su ejecucion en CPU. El modelo original fue desarrollado por Zengwei Yao y el equipo k2-fsa mediante el toolkit icefall, y esta entrenado sobre el corpus LibriSpeech. Esta version no reentrena ni modifica los pesos: solo cambia el formato de exportacion, partiendo del checkpoint `exp/pretrained.pt` del repositorio original.

Se trata de un modelo compacto de aproximadamente 66 millones de parametros con arquitectura Zipformer2 causal, configurada con chunk de 64 frames y 256 frames de contexto izquierdo, lo que permite transcripcion incremental con baja latencia. El encoder se ha cuantizado a int8 (dynamic range, con activaciones en float) mientras que decoder y joiner permanecen en float32, reduciendo el peso del repositorio a unos 0,1 GB.

Su relevancia actual reside en que ofrece una alternativa ligera y desplegable en CPU mediante LiteRT para transcripcion en tiempo real en ingles, con licencia Apache-2.0 y sin dependencia de GPU. Es adecuado para entornos embebidos, aplicaciones de escritorio o servicios donde el coste de inferencia en GPU no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 streaming (transducer: encoder + decoder + joiner), causal |
| Parametros totales | 66 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | chunk de 64 frames, 256 frames de contexto izquierdo (streaming) |
| Tipos de cuantizacion | Encoder int8 (dynamic range, activaciones float); decoder y joiner float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (grafo con firma `serving_default`) |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer2 causal con seis etapas de encoder de dimensiones variables (`--num-encoder-layers 2,2,3,4,3,2`, `--feedforward-dim 512,768,1024,1536,1024,768`, `--encoder-dim 192,256,384,512,384,256`, `--encoder-unmasked-dim 192,192,256,256,256,192`). La configuracion streaming usa `--causal 1`, `--chunk-size 64` y `--left-context-frames 256`, lo que limita la ventana de atencion al pasado y habilita la transcripcion por bloques.

El entrenamiento se realizo con icefall (commit `9c96676`) sobre LibriSpeech (CC-BY-4.0), un corpus de habla leida en ingles. No se dispone de informacion sobre el numero exacto de tokens de audio, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR). La conversion a LiteRT se realizo con `litert-torch` 0.10 a partir de los wrappers de `export-onnx-streaming.py`. El autor verifico los grafos float32 contra la exportacion ONNX de icefall (diferencia en `encoder_out` de 6,4e-6) y comprobo que la cuantizacion int8 del encoder alteraba 1 palabra de 135 en seis clips cortos.

## Capacidades

- Reconocimiento automatico del habla en ingles en modo streaming, con procesamiento por chunks de 128 frames.
- Transcripcion incremental con estado persistente entre chunks (98 entradas de estado en el encoder, incluida `processed_lens`).
- Entrada de caracteristicas Kaldi fbank de 80 bandas (16 kHz, ventanas de 25 ms cada 10 ms, sin dither, `snip_edges` off, `high_freq -400`).
- Salida de texto en mayusculas y sin puntuacion.
- Decodificacion transducer con vocabulario de 500 tokens (blank = 0).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento.
- Capacidad multilingue limitada exclusivamente al ingles.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones de escritorio: el modelo procesa audio por chunks de 128 frames con estado persistente, lo que permite mostrar subtitulos conforme se habla sin esperar al final de la frase.
- Subtitulado de reuniones y videollamadas: su naturaleza causal y su bajo coste en CPU permiten integrarlo en clientes sin GPU, generando texto en ingles con latencia de chunk.
- Asistentes de voz embebidos: al ocupar unos 0,1 GB en formato LiteRT y ejecutarse en CPU, puede desplegarse en dispositivos con recursos limitados para comandos y dictado en ingles.
- Indexacion y busqueda de audio: transcripcion por lotes de grabaciones en ingles para generar transcripciones buscables, aprovechando que no requiere GPU.
- Prototipado de pipelines ASR: sirve como referencia ligera para validar arquitecturas transducer y flujos de streaming antes de escalar a modelos mayores.
- Educacion y aprendizaje de ingles: transcripcion de pronunciacion o lectura en voz alta para comparar con texto de referencia, dado que la salida es texto plano en mayusculas.
- Sistemas de accesibilidad: conversion de voz a texto en tiempo real en entornos de escritorio o navegador mediante LiteRT, sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta comprobaciones de fidelidad de la conversion: coincidencia con la exportacion ONNX de icefall en entradas aleatorias (diferencia de 6,4e-6 en `encoder_out`) y una variacion de 1 palabra de 135 con el encoder int8 en seis clips cortos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa; el modelo esta pensado para CPU. El repositorio ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponibles ni necesarias; el formato LiteRT esta orientado a CPU.
- Cabe en GPU consumer: no aplica; el despliegue objetivo es CPU.
- Opciones de despliegue: LiteRT / TFLite (libreria `litert`), con los tres grafos (encoder, decoder, joiner) y la firma `serving_default`.
- Latencia y throughput estimados: no disponibles. La latencia depende del chunk de 64 frames y del coste de los tres grafos por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Zipformer2 66M streaming (este) | ~66 M | Streaming, chunk 64, contexto izquierdo 256 | en | Apache-2.0 | LiteRT / TFLite |
| Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17 | no disponible | Streaming | en | Apache-2.0 | PyTorch / ONNX |
| Whisper (variantes pequenas) | no disponible en la informacion | No streaming nativo | multilingue | MIT (segun version) | PyTorch / otros |

La comparacion con Whisper se incluye como referencia de categoria, pero no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce ingles; no soporta otros idiomas.
- La salida es texto en mayusculas y sin puntuacion, lo que limita su uso directo en productos que requieran formato natural.
- Al estar entrenado sobre LibriSpeech (habla leida), el rendimiento puede degradarse con acentos marcados, ruido de fondo o habla espontanea.
- La cuantizacion int8 del encoder introduce pequenas diferencias en la transcripcion (1 palabra de 135 en las pruebas del autor); en produccion conviene validar con el dominio objetivo.
- Riesgo de alucinacion o sustitucion de palabras en audio ambiguo, inherente a los modelos transducer.
- No dispone de deteccion de fin de frase ni de puntuacion; requiere postprocesado externo.
- Licencia Apache-2.0 permite uso comercial, pero se debe atribuir al modelo original de Zengwei Yao y el equipo k2-fsa.
- El modelo no incluye componentes de diarizacion, deteccion de idioma ni traduccion.

## Enlaces

- Hugging Face: https://huggingface.co/hencohen83/zipformer2-66m-streaming-en-litert
- Modelo base: https://huggingface.co/Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17
- icefall (toolkit de entrenamiento): https://github.com/k2-fsa/icefall
- LibriSpeech (dataset): https://www.openslr.org/12
