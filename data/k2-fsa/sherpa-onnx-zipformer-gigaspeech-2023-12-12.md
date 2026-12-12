# k2-fsa/sherpa-onnx-zipformer-gigaspeech-2023-12-12

## Resumen

sherpa-onnx-zipformer-gigaspeech-2023-12-12 es un modelo de reconocimiento automatico del habla (ASR) de tipo Zipformer, exportado al formato ONNX y empaquetado por el proyecto k2-fsa para su uso con la libreria sherpa-onnx. No es un modelo de lenguaje generativo: es un sistema de transcripcion de voz a texto entrenado sobre el corpus GigaSpeech, orientado a inferencia eficiente en CPU y dispositivos de borde sin necesidad de GPU.

El modelo se distribuye como un paquete ONNX listo para desplegar con sherpa-onnx, lo que permite integrarlo en aplicaciones de escritorio, moviles, servidores y sistemas embebidos mediante APIs en C++, C, Python, Java, Kotlin, Go, Rust, C#, JavaScript y Swift. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) frente a soluciones ASR propietarias o dependientes de la nube.

La informacion publica disponible en la model card es minima (unicamente la licencia); los detalles tecnicos que se recogen a continuacion se derivan del identificador del modelo, del ecosistema sherpa-onnx y del corpus GigaSpeech, y se marcan como "no disponible" cuando no pueden confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer/RNN-T con encoder Zipformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por segmento, no definida en la card) |
| Tipos de cuantizacion | no disponible (el paquete sherpa-onnx suele incluir variantes int8, pero no se confirma en la card) |
| Idiomas soportados | no disponible (GigaSpeech es predominantemente ingles; no confirmado en la card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 12,2 GB) |

## Arquitectura y entrenamiento

Zipformer es una arquitectura de encoder para reconocimiento de voz desarrollada por el equipo k2-fsa (Xiaomi y colaboradores), que sustituye el encoder Conformer tradicional por un stack de bloques con resoluciones temporales decrecientes y atencion multi-cabeza con pooling por etapas. El modelo sigue el esquema transducer (RNN-T), con encoder, predictor y joiner, lo que permite decodificacion en streaming y offline. La variante aqui publicada esta exportada a ONNX para su ejecucion con sherpa-onnx.

El entrenamiento se realizo sobre GigaSpeech, un corpus ASR a gran escala en ingles que combina audios de audiolibros, podcasts, YouTube y otros dominios, con transcripciones automaticas y humanas. No se dispone en la card del numero exacto de horas, tokens ni de si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se documentan innovaciones adicionales mas alla de las propias del encoder Zipformer.

## Capacidades

- Transcripcion de voz a texto (ASR) offline y en streaming mediante sherpa-onnx.
- Decodificacion en tiempo real con latencia baja en CPU.
- Ejecucion en multiples plataformas: Linux, macOS, Windows, Android, iOS y WebAssembly.
- Integracion mediante APIs en C++, C, Python, Java, Kotlin, Go, Rust, C#, JavaScript y Swift.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un LLM).
- No dispone de capacidades multimodales mas alla del audio de entrada.
- Capacidades multilingues: no confirmadas; el corpus de entrenamiento es predominantemente en ingles.

## Casos de uso

- Subtitulado automatico de video en local: el modelo puede transcribir pistas de audio en un pipeline de escritorio sin enviar datos a la nube, gracias al formato ONNX y a la ejecucion en CPU.
- Asistentes de voz embebidos: integracion en aplicaciones moviles Android/iOS mediante las APIs de sherpa-onnx para dictado y comandos de voz.
- Transcripcion de reuniones y notas de voz: procesamiento por segmentos con el decoder transducer, adecuado para audio de dominio abierto similar a podcasts (parte de GigaSpeech).
- Sistemas de atencion al cliente con transcripcion previa: conversion de llamadas grabadas a texto para su posterior analisis, sin dependencia de servicios externos.
- Investigacion en ASR: linea base reproducible y de licencia Apache 2.0 para comparar con otros modelos Zipformer o Conformer.
- Despliegue en dispositivos de borde: altavoces inteligentes, Raspberry Pi o equipos industriales donde no hay GPU disponible.
- Prototipado rapido: su formato ONNX y las herramientas de sherpa-onnx permiten montar una demo funcional en pocas lineas de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU mediante ONNX Runtime.
- GPU recomendadas: no requeridas. Cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML) puede acelerar la inferencia, pero no es un requisito.
- CPU: cualquier procesador moderno x86-64 o ARM; el rendimiento depende del numero de hilos y de la variante ONNX utilizada.
- Cabe en GPU de consumo: si, aunque el uso previsto es CPU.
- Opciones de despliegue: sherpa-onnx (C++, Python, Java, Kotlin, Go, Rust, C#, JavaScript, Swift), ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano del repo (12,2 GB) sugiere que incluye multiples variantes y artefactos, no un unico modelo de ese tamano.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-zipformer-gigaspeech-2023-12-12 | Zipformer transducer (ONNX) | no disponible | no disponible | Apache 2.0 | Hugging Face (k2-fsa) |
| Whisper (OpenAI) | Transformer encoder-decoder | 39M a 1550M segun variante | 30 s de audio | MIT | Abierto, multiple formato |
| wav2vec 2.0 (Meta) | CNN + Transformer | 95M a 317M | no disponible | MIT / CC-BY-NC segun variante | Abierto |
| Conformer (varias implementaciones) | Conformer transducer/CTC | variable | no disponible | variable | Abierto |

La comparacion es orientativa: Whisper y wav2vec 2.0 son modelos de referencia en ASR, pero sus caracteristicas exactas y licencias varian por variante. No se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- La model card no documenta sesgos, dominios de entrenamiento ni evaluacion; se desconoce su comportamiento fuera de GigaSpeech.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos no representados o vocabulario tecnico.
- Idiomas: no confirmado; el corpus GigaSpeech es principalmente en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus GigaSpeech si se redistribuye el modelo.
- El repo de 12,2 GB puede contener artefactos auxiliares; verificar el contenido antes de desplegar.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, razonamiento ni tareas de NLP.
- No hay garantias de mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/k2-fsa/sherpa-onnx-zipformer-gigaspeech-2023-12-12
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Documentacion sherpa-onnx: https://k2-fsa.github.io/sherpa/onnx/
- Repositorio icefall (entrenamiento Zipformer): https://github.com/k2-fsa/icefall
- Paper Zipformer: https://arxiv.org/abs/2310.11230
- Corpus GigaSpeech: https://github.com/SpeechColab/GigaSpeech
