# loscrossos/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz publicado originalmente por OpenAI y distribuido en este repositorio por el usuario loscrossos. Se trata de una version podada y reajustada de Whisper large-v3 en la que el numero de capas del decodificador se reduce de 32 a 4, lo que rebaja drasticamente el coste computacional de la generacion a cambio de una degradacion menor de la calidad. El resultado es un modelo mucho mas rapido y ligero que el large-v3 original.

El modelo mantiene la arquitectura encoder-decoder transformer caracteristica de Whisper y conserva el encoder completo de large-v3 (32 capas), por lo que la representacion acustica sigue siendo la del modelo grande. Con aproximadamente 809 millones de parametros totales segun los pesos en safetensors, se situa en un punto intermedio entre las variantes medium y large de la familia. Esta pensado para transcripcion de audio de duracion arbitraria, deteccion automatica de idioma, marcas de tiempo a nivel de frase y de palabra, y traduccion de voz a texto en ingles.

Su relevancia actual radica en que ofrece una calidad cercana a large-v3 con una latencia y unos requisitos de memoria notablemente inferiores, lo que lo hace viable en GPUs de consumo y en despliegues de alto rendimiento. La licencia MIT facilita su adopcion comercial sin las restricciones habituales de otros modelos de pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador podado a 4 capas |
| Parametros totales | 808.878.080 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; procesamiento de audio de longitud arbitraria mediante segmentacion |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, tipicamente FP32/FP16) |
| Idiomas soportados | 99 idiomas, entre ellos espanol, ingles, chino, aleman, ruso, frances, portugues, japones, arabe, hindi, catalan, gallego, euskera y muchos otros |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,6 GB |
| Libreria | transformers |
| Modelo base | openai/whisper-large-v3 |

## Arquitectura y entrenamiento

Whisper emplea una arquitectura encoder-decoder de tipo transformer. El encoder procesa espectrogramas Mel de 30 segundos y el decodificador genera tokens de texto de forma autorregresiva. En large-v3-turbo el encoder conserva las 32 capas del large-v3, mientras que el decodificador se reduce de 32 a 4 capas. Esta poda del decodificador es la que explica la mayor velocidad de inferencia: la mayor parte del coste de generacion autorregresiva se concentra en el decodificador, por lo que recortarlo multiplica el throughput con una perdida de calidad limitada.

El entrenamiento original de Whisper se realizo sobre mas de 5 millones de horas de audio etiquetado, con una supervision debil a gran escala que le confiere una notable capacidad de generalizacion zero-shot a dominios y datasets no vistos. La variante turbo se obtuvo podando el decodificador de large-v3 y reajustando el modelo resultante. La model card no detalla el volumen exacto de datos de reajuste ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. Entre las capacidades tecnicas destacables estan la deteccion automatica de idioma, la decodificacion con temperature fallback, la condicionalidad sobre tokens previos y la prediccion de marcas de tiempo a nivel de frase y de palabra.

## Capacidades

- Transcripcion de voz a texto en 99 idiomas, con deteccion automatica del idioma de origen.
- Traduccion de voz a texto en ingles (tarea `translate`) desde cualquiera de los idiomas soportados.
- Prediccion de marcas de tiempo a nivel de frase (`return_timestamps=True`) y a nivel de palabra (`return_timestamps="word"`).
- Procesamiento de audio de longitud arbitraria mediante segmentacion interna del pipeline.
- Decodificacion por lotes para transcribir multiples archivos en paralelo (`batch_size`).
- Estrategias de decodificacion heuristicas: temperature fallback, umbral de compresion zlib, umbral de log-probabilidad y umbral de ausencia de habla.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado exclusivamente en audio.
- No dispone de modo de razonamiento explicito ni de capacidades de vision.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo procesa audio de duracion arbitraria y devuelve marcas de tiempo por frase, lo que permite generar actas alineadas con el audio y segmentar hablantes por intervalos temporales.
- Subtitulado automatico de video: con `return_timestamps="word"` se obtienen alineaciones a nivel de palabra adecuadas para generar subtitulos SRT/VTT sincronizados, y la tarea `translate` permite producir subtitulos en ingles desde audio en otros idiomas.
- Atencion al cliente basada en voz: transcripcion en tiempo casi real de llamadas en multiples idiomas gracias a la deteccion automatica de lengua y al bajo coste del decodificador podado, integrable en pipelines de analitica de conversaciones.
- Generacion de notas clinicas o legales dictadas: la ventana de 30 segundos por segmento y la robustez zero-shot permiten transcribir dictados en dominios especializados sin ajuste fino adicional.
- Indexacion y busqueda de archivos de audio: transcripcion masiva por lotes de archivos de audio o podcasts para construir indices de texto buscables, aprovechando el throughput elevado de la variante turbo.
- Accesibilidad: conversion de contenido hablado en texto para personas con discapacidad auditiva, con soporte de decenas de idiomas incluyendo catalan, gallego y euskera.
- Analisis de contenido multimedia a escala: procesamiento por lotes con `batch_size` en GPUs de consumo para clasificar, resumir o moderar grandes volumenes de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de WER (word error rate) ni comparaciones cuantitativas con large-v3 u otras variantes, por lo que no se presentan datos numericos que no esten respaldados por la fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP16 para los pesos; en la practica, entre 2 y 4 GB contando activaciones y buffers del pipeline de audio.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 8 GB o mas; tambien funciona en CPU, aunque con mayor latencia.
- GPUs de datacenter recomendadas para alto throughput: A100, H100, L40S y A10G para despliegues por lotes.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), y por compatibilidad con el ecosistema Whisper, tambien caben integraciones habituales como faster-whisper, whisper.cpp u Ollama, aunque la model card solo documenta el uso via transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que es "mucho mas rapido" que large-v3 gracias a la reduccion del decodificador de 32 a 4 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Decodificador | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3-turbo (este) | ~809 M | 4 capas | 30 s por segmento | MIT | Hugging Face |
| Whisper large-v3 | ~1550 M | 32 capas | 30 s por segmento | MIT | Hugging Face (openai/whisper-large-v3) |
| Whisper medium | ~769 M | 24 capas | 30 s por segmento | MIT | Hugging Face (openai/whisper-medium) |

La comparacion con large-v3 es la mas directa: comparten encoder y dataset de entrenamiento, pero turbo reduce el decodificador a 4 capas, lo que supone una fraccion del coste de generacion con una calidad ligeramente inferior. Frente a Whisper medium, turbo tiene un numero de parametros similar pero conserva el encoder de large-v3 y un decodificador mas pequeno, por lo que la relacion calidad-velocidad es distinta. No se dispone de cifras de WER comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del decodificador introduce una degradacion de calidad respecto a large-v3; en audio con ruido, acentos marcados o jerga tecnica el impacto puede ser mayor.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en silencios o segmentos con musica; el umbral `no_speech_threshold` y el temperature fallback ayudan a mitigarlo.
- Sesgos conocidos: el entrenamiento con supervision debil a gran escala puede reproducir sesgos presentes en los datos, y el rendimiento varia notablemente entre idiomas, siendo el ingles el mejor cubierto.
- La ventana de contexto de audio es de 30 segundos por segmento; audios mas largos requieren segmentacion, lo que puede introducir errores en las fronteras.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor del repositorio (loscrossos) no es OpenAI; conviene verificar la procedencia de los pesos antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una copia o espejo sin validacion comunitaria; para produccion es preferible referenciar el repositorio oficial openai/whisper-large-v3-turbo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loscrossos/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper (Radford et al.): https://huggingface.co/papers/2212.04356
- Discusion sobre la variante turbo: https://github.com/openai/whisper/discussions/2363
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
