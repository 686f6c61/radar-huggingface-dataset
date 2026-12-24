# mattt/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 Core ML es la conversion a Core ML de Cohere Transcribe 2.0, el modelo de reconocimiento automatico del habla desarrollado por Cohere y Cohere Labs. La conversion la firma mattt y esta pensada para ejecutar transcripcion en Apple silicon mediante el paquete AnySpeechRecognizer, con la misma API que SpeechTranscriber de Apple. Es relevante porque permite usar un ASR multilingue de calidad en macOS e iOS sin salir del ecosistema de Apple y sin servidores externos.

El modelo cubre 14 idiomas (arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita) y produce marcas de tiempo a nivel de palabra. El repositorio pesa 2,24 GB y la inferencia usa una huella fisica maxima de 9,25 GB y 4,22 GB de memoria residente al transcribir un archivo de 5 minutos en un Mac.

Es una conversion de un modelo base de Cohere, por lo que las capacidades y limitaciones heredan del original; sus resultados declarados en LibriSpeech test-clean son 1,75 % de WER y en test-other 2,86 % de WER, medidos con el runtime de AnySpeechRecognizer el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conversion en tres submodelos Core ML: audio encoder, text decoder con cache KV y word aligner; stateful ML programs) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (segmentos de audio de hasta 35 segundos por resultado final) |
| Tipos de cuantizacion | float16 con capas grandes de encoder y decoder cuantizadas a int8 |
| Idiomas soportados | 14: arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita |
| Licencia | Apache License, Version 2.0 |
| Formato de pesos | Core ML (`AudioEncoder.mlmodelc`, `TextDecoder.mlmodelc`, `WordAligner.mlmodelc`) |

Otros datos de interes: la especificacion Core ML requerida es iOS 18 y macOS 15 (stateful ML programs); el repositorio ocupa 2,24 GB; `conversion.json` lista tamanos y SHA-256 de cada archivo; la revision del modelo base es `48365bd792a8542f8a833ee468c261106a9dc80d`.

## Arquitectura y entrenamiento

El repositorio publica el modelo dividido en tres piezas: un encoder de audio (`AudioEncoder.mlmodelc`, 1.998,18 MB), un decoder de texto con cache KV (`TextDecoder.mlmodelc`, 151,94 MB) y un word aligner (`WordAligner.mlmodelc`, 85,03 MB). Los pesos se almacenan en float16 y las capas grandes de encoder y decoder se cuantizan a int8. La cabecera de marcas de tiempo de palabras, que puntua solo las clases de una transcripcion, sigue las ideas de la conversion Core ML de Whisper Notes.

La conversion se genero con Python 3.12.12, PyTorch 2.8.0, transformers 5.27.0 y coremltools 9.0 sobre macOS 27.0.1, mediante `uv run python convert.py --variant 2.0`. La verificacion con `Tools/CohereConversion/verify.py` comparo la conversion con el modelo original en transformers sobre los 28 clips de prueba del repositorio original (dos por idioma): 26 transcripciones fueron identicas, coincidieron 2.055 de 2.056 tokens cuando el decoder leia la transcripcion original, y de 942 palabras los tiempos de 915 fueron identicos y los de 929 estuvieron dentro de 20 ms.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con identificacion del idioma de cada segmento o idioma fijado por el llamador.
- Marcas de tiempo a nivel de palabra (`WordAligner.mlmodelc` y la opcion `.audioTimeRange`).
- Procesamiento por segmentos de hasta 35 segundos de audio por resultado final.
- Integracion nativa con Apple silicon mediante AnySpeechRecognizer, con la misma API que SpeechTranscriber.
- Carga de copias locales de los activos via `CohereSpeechModel(variant: .transcribe2, assets: .directory(url))`.
- No ofrece resultados volatiles o parciales.
- No devuelve valores de confianza, alternativas de transcripcion ni el idioma identificado.

## Casos de uso

- Transcripcion de reuniones y notas de voz en macOS: la app puede invocar AnySpeechRecognizer con `.transcribe2` y procesar archivos por segmentos de hasta 35 segundos, obteniendo texto e intervalos por palabra para indexar o navegar la grabacion.
- Subtitulado de video con tiempos por palabra: el word aligner permite generar subtitulos ajustados al habla, util para contenido en los 14 idiomas soportados sin depender de servicios en la nube.
- Procesamiento de audio sensible en local: al ejecutarse integramente en Apple silicon, con Apache 2.0, es adecuado para grabaciones clinicas, legales o de recursos humanos que no deben salir del dispositivo.
- Asistentes de voz en aplicaciones Apple: la compatibilidad con la API de SpeechTranscriber facilita sustituir el reconocedor del sistema por un modelo multilingue con marcas de tiempo, minimizando cambios en el codigo.
- Indexacion y busqueda de archivos de audio: con marcas de tiempo por palabra se pueden construir indices alineados con el audio para busqueda por fragmentos en archivos de minutos de duracion (validado en archivos de 3 a 8 minutos en LibriSpeech).
- Pipelines de investigacion multilingue en Mac: transcripcion de corpus en espanol, frances, aleman o japones con tasas de error documentadas (2,87 % WER en FLEURS aleman, 3,62 % WER en FLEURS frances, 2,75 % CER en FLEURS japones) para evaluacion o etiquetado.

## Benchmarks y rendimiento

Resultados medidos el 15 de diciembre de 2026 con `Tools/natural-speech-eval.py` de AnySpeechRecognizer sobre esta conversion. WER tras pasar a minusculas y eliminar puntuacion; CER tras normalizacion NFKC y minusculas, sin puntuacion, simbolos ni espacios. El modelo original no se ejecuto sobre estos archivos.

| Conjunto de prueba | Medida | Tasa de error |
|---|---|---|
| LibriSpeech test-clean (252 archivos) | WER | 1,75 % |
| LibriSpeech test-other (281 archivos) | WER | 2,86 % |
| LibriSpeech test-clean, archivos de 3 a 8 minutos (6 archivos) | WER | 1,31 % |
| LibriSpeech test-other, archivos de 3 a 8 minutos (6 archivos) | WER | 1,88 % |
| FLEURS aleman (100 archivos) | WER | 2,87 % |
| FLEURS frances (100 archivos) | WER | 3,62 % |
| FLEURS japones (100 archivos) | CER | 2,75 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- Huella fisica maxima al transcribir un archivo de 5 minutos en Mac: 9,25 GB.
- Memoria residente maxima en Mac: 4,22 GB.
- Tamano en disco de los archivos del modelo: 2,24 GB (`AudioEncoder.mlmodelc` 1.998,18 MB, `TextDecoder.mlmodelc` 151,94 MB, `WordAligner.mlmodelc` 85,03 MB).
- Plataforma probada: Mac con Apple M4 Max exclusivamente; no se ha probado en iPhone ni iPad.
- Requisitos de sistema: iOS 18 y macOS 15 (stateful ML programs).
- Despliegue: paquete Swift AnySpeechRecognizer; los activos se descargan y verifican con `AssetInventory`. Se requiere una version del paquete que lea el contrato de tensores 2.
- Latencia y throughput: no disponibles.
- No compatible con despliegues en GPU NVIDIA (vLLM, llama.cpp, Ollama, TGI); es un formato Core ML especifico de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML (esta conversion) | no disponible | segmentos de hasta 35 s | 1,75 % WER LibriSpeech test-clean; 2,86 % WER test-other; FLEURS de 2,75 % a 3,62 % | Apache 2.0 | Hugging Face (Core ML), AnySpeechRecognizer |
| Cohere Transcribe 2.0 original | no disponible | no disponible | no ejecutado en los archivos de la evaluacion de esta conversion | Apache 2.0 | Hugging Face (formato original, transformers) |
| Cohere Transcribe 2 Nano Core ML (Whisper Notes) | no disponible | no disponible | no disponible | no disponible en la informacion | Core ML; inspira la cabecera de word timestamps de esta conversion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo transcribe archivos completos: no emite resultados parciales o volatiles, y cada resultado final cubre un segmento de hasta 35 segundos.
- No devuelve valores de confianza ni transcripciones alternativas, y no informa del idioma que identifica cuando se usa la deteccion automatica.
- La model card del modelo original desaconseja la identificacion automatica de idioma en clips de menos de 4 segundos.
- Probado unicamente en un Mac con M4 Max; sin validacion en iPhone ni iPad.
- El requisito de memoria puede ser alto para dispositivos con poca RAM: 9,25 GB de huella fisica maxima y 4,22 GB residentes.
- Requiere una version reciente de AnySpeechRecognizer que lea el contrato de tensores 2; versiones anteriores no soportan esta revision y pueden fallar al calcular tiempos de palabra.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de NOTICE y LICENSE.
- Riesgo de alucinacion no caracterizado en la informacion disponible; no hay evaluacion de sesgos publicada.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/mattt/cohere-transcribe-2.0-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- AnySpeechRecognizer: https://github.com/mattt/AnySpeechRecognizer
- Conversion Core ML de Whisper Notes: https://github.com/WhisperNotesHQ/cohere-transcribe-2-nano-coreml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
