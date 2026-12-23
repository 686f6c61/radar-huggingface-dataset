# mlboydaisuke/Kanaria-v1.0-LiteRT

## Resumen

Kanaria v1.0 LiteRT es una conversion no oficial a formato LiteRT/TFLite del modelo de reconocimiento automatico del habla (ASR) Kanaria v1.0, desarrollado por Parakeet Inc. La conversion la firma el usuario mlboydaisuke y transforma los ficheros ONNX en float32 del modelo original (unos 262 millones de parametros) en once ficheros LiteRT, dividiendo el encoder en nueve partes.

Resuelve la transcripcion de una unica locucion en japones de hasta 60 segundos a texto, con un enfoque pensado para inferencia en dispositivo (on-device). Su relevancia radica en que permite ejecutar un modelo ASR de arquitectura RNNT en moviles y portatiles sin depender de servicios en la nube, aunque la propia model card advierte de que el rendimiento aun se esta ajustando y de que la implementacion solo usa busqueda voraz (greedy search).

La arquitectura subyacente es RNNT (Recurrent Neural Network Transducer), con encoder, decoder y joiner; el encoder se apoya parcialmente en ModernBERT-Ja-70M y el modelo original fue afinado a partir de ReazonSpeech k2 v2. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (encoder + decoder + joiner); encoder dividido en 9 ficheros LiteRT |
| Parametros totales | ~262 millones (segun la model card, correspondientes a los ONNX float32 originales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; admite locuciones de hasta 60 segundos de audio (entrada de audio, no contexto textual) |
| Tipos de cuantizacion | float32 (los ficheros LiteRT derivan del encoder float32, no del encoder de 8 bits por defecto del original) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (11 ficheros: `front.tflite`, `stack0.tflite` a `stack5.tflite`, `lm.tflite`, `project.tflite`, `decoder.tflite`, `joiner.tflite`), mas `processor.npz`, `tokens.txt` y `kanaria_litert.py` |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo RNNT: un encoder procesa la señal de audio y produce representaciones, un decoder (predictor) modela el historial de tokens y un joiner combina ambos para emitir tokens de texto. En esta conversion, el encoder original se ha troceado en nueve ficheros LiteRT (`front`, `stack0` a `stack5`, `lm` y `project`), mientras que el decoder y el joiner son dos modelos pequenos independientes. El preprocesado de audio y los pasos intermedios entre ficheros se ejecutan en NumPy, y la seleccion de texto usa busqueda voraz (greedy search) replicando el ejemplo Python del autor original.

El modelo original Kanaria v1.0 fue afinado a partir de ReazonSpeech k2 v2 (licencia Apache 2.0) y parte de su encoder se inicializo desde ModernBERT-Ja-70M (licencia MIT). La conversion se realizo desde la revision `3aa46a13` de `Parakeet-Inc/kanaria`. Los cambios respecto al original son: conversion de ONNX a LiteRT, division del encoder en partes, anadido de una fila de ceros a la tabla de tokens en `decoder.tflite` y adaptacion del script Python. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Transcripcion de voz a texto en japones para una unica locucion de hasta 60 segundos.
- Procesamiento de audio WAV con muestras enteras o flotantes; se recomienda 16 kHz mono, aunque otras frecuencias y estereo se convierten automaticamente.
- Devuelve una linea vacia ante audio de silencio digital puro.
- Ejecucion en dispositivo (on-device) con LiteRT, incluida CPU de movil (probado en Pixel 11 Pro con LiteRT 1.4.2).
- No dispone de busqueda por haz (beam search): solo busqueda voraz.
- No soporta tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.
- Multilingue: no; unicamente japones.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el modelo procesa locuciones de hasta 60 segundos en CPU de telefono, lo que permite transcribir notas de voz sin enviar audio a servidores externos y sin costes de API.
- Subtitulado de clips cortos en japones: para fragmentos de audio de menos de un minuto (entrevistas breves, mensajes, anuncios) se puede generar texto en local en un portatil x86-64 Linux con Python 3.12.
- Archivado y busqueda de grabaciones: transcripcion por lotes de ficheros WAV de una sola locucion para indexar contenido en japones y hacerlo buscable, aprovechando que el modelo no requiere GPU.
- Prototipado de asistentes de voz en japones: integracion del pipeline LiteRT en un prototipo de aplicacion de escritorio o Android para validar la cadena audio-texto antes de invertir en un modelo mayor.
- Evaluacion de despliegue on-device: util para equipos que quieran medir el coste real (memoria y latencia) de un ASR RNNT en CPU de movil antes de adoptar la version ONNX original.
- Pruebas de conformidad con el modelo original: al reproducir caracter por caracter la salida del ejemplo Python original en ocho grabaciones de FLEURS, sirve como referencia para validar conversiones o portar el pipeline a otras plataformas.
- Procesamiento de audio en entornos sin conexion: escenarios con requisitos de privacidad o conectividad limitada donde no se puede usar un servicio ASR en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las tasas de error del modelo original no son resultados de estos ficheros y que no se midieron tasas de error para la conversion.

Datos de rendimiento medidos por el autor (no son benchmarks de calidad, sino de velocidad y memoria):

| Medicion | Resultado |
|---|---|
| Latencia (8 grabaciones FLEURS, 6,4 a 22,6 s) | 3,3 a 7,3 s cada una en primera ejecucion; 1,8 a 2,6 s en segunda, con carga de modelo incluida |
| Hardware de la medicion | Intel Core Ultra 9 386H, 4 hilos |
| Memoria pico | ~2,3 GB para las 8 grabaciones; ~2,7 GB para 57 s de audio |
| Concordancia con el original | Texto identico caracter por caracter en las 8 grabaciones FLEURS |
| Prueba en movil | Pixel 11 Pro, CPU, LiteRT 1.4.2: los 15 tokens coincidieron con el original |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Memoria RAM pico medida de ~2,3 GB para locuciones cortas y ~2,7 GB para 57 segundos de audio.
- GPU recomendadas: no disponibles; el autor recomienda usar CPU. En la GPU del Pixel 11 Pro, `decoder.tflite` no cargo y la mayor parte del encoder no se ejecuto en GPU (solo 43 de 418 a 1030 operaciones por fichero `stack` y en `lm.tflite`).
- Cabe en hardware consumer: si, en CPU de portatil x86-64 (medido en Intel Core Ultra 9 386H) y en CPU de movil (Pixel 11 Pro). No se ha probado en Mac, Windows, iPhone, NPUs ni otros telefonos.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0` en Linux x86-64 con Python 3.12) mediante el script `kanaria_litert.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,8 a 2,6 s por locucion de 6,4 a 22,6 s en segunda ejecucion con 4 hilos; el autor indica que la velocidad aun se esta ajustando.
- Tamano en disco: 1,05 GB para los once ficheros del modelo (repositorio de 1,1 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kanaria v1.0 LiteRT (esta ficha) | ~262 M | audio de hasta 60 s | ja | Apache 2.0 | LiteRT/TFLite |
| Kanaria v1.0 original (Parakeet-Inc) | ~262 M | audio de hasta 60 s | ja | Apache 2.0 | ONNX (float32 y 8 bits) |
| ReazonSpeech k2 v2 | no disponible | no disponible | ja | Apache 2.0 | no disponible |
| ModernBERT-Ja-70M | ~70 M | no disponible | ja | MIT | no disponible |

Notas: el original Kanaria v1.0 usa por defecto su encoder de 8 bits y soporta busqueda por haz, mientras que esta conversion usa el encoder float32 y solo busqueda voraz. ReazonSpeech k2 v2 es el modelo base del que se afino Kanaria, y ModernBERT-Ja-70M es el origen de parte del encoder. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Usar CPU: en GPU el decoder no carga y la mayor parte del encoder no se ejecuta; no hay aceleracion por GPU validada.
- Solo busqueda voraz; no implementa la busqueda por haz del original, lo que puede afectar a la calidad en casos dificiles.
- No es el encoder por defecto del original: los ficheros derivan del encoder float32, no del de 8 bits.
- No se midieron tasas de error (WER/CER) de esta conversion; los numeros de la model card original no son aplicables.
- No incluye codigo de aplicacion Android: hay que portar el preprocesado, los pasos intermedios y la busqueda voraz desde `kanaria_litert.py`.
- No probado en audio en directo, Mac, Windows, iPhone, NPUs ni telefonos distintos del Pixel 11 Pro.
- Solo japones y solo una locucion por fichero de hasta 60 segundos; el audio mas largo debe trocearse previamente.
- En una grabacion de 57 segundos (union de cuatro) algunos caracteres difieren de la transcripcion de sus cuatro partes, y no se comparo con el original.
- Algunas transcripciones de las grabaciones de prueba contienen errores, los mismos en el original y en la conversion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los ficheros `LICENSE`, `NOTICE` y `LICENSE-MIT-ModernBERT-Ja-70M.txt` por las dependencias de ReazonSpeech k2 v2 y ModernBERT-Ja-70M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Kanaria-v1.0-LiteRT
- Modelo original: https://huggingface.co/Parakeet-Inc/kanaria
- Revision usada en la conversion: https://huggingface.co/Parakeet-Inc/kanaria/tree/3aa46a13011f357e7acb029e1ab0b4fa0986036a
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Modelo base ReazonSpeech k2 v2: https://huggingface.co/reazon-research/reazonspeech-k2-v2
- ModernBERT-Ja-70M: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Licencia Apache 2.0 del repositorio: https://huggingface.co/mlboydaisuke/Kanaria-v1.0-LiteRT/blob/main/LICENSE
- Aviso de licencias: https://huggingface.co/mlboydaisuke/Kanaria-v1.0-LiteRT/blob/main/NOTICE
- Licencia MIT de ModernBERT-Ja-70M: https://huggingface.co/mlboydaisuke/Kanaria-v1.0-LiteRT/blob/main/LICENSE-MIT-ModernBERT-Ja-70M.txt
