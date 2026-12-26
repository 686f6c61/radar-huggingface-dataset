# mattt/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano Core ML es una conversion a formato Core ML del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs. La conversion la firma el desarrollador mattt (autor de AnySpeechRecognizer y mantenedor del proyecto Fastlane) y esta pensada para ejecutar transcripcion en hardware de Apple Silicon con una API compatible con la de `SpeechTranscriber` de Apple.

El modelo resuelve la transcripcion de voz a texto en 14 idiomas, con deteccion automatica de idioma por segmento y generacion de marcas temporales a nivel de palabra. Su relevancia radica en que permite ejecutar un modelo de reconocimiento del habla de calidad competitiva de forma completamente local en Mac, iPhone o iPad, sin depender de servicios en la nube, y con un rendimiento en GPU Apple comparable al del modelo original en transformers.

El paquete pesa 0,94 GB repartidos en tres componentes Core ML: un codificador de audio, un decodificador de texto con cache KV y un alineador de palabras. La licencia Apache 2.0 se mantiene en la conversion. La salida se produce en formato Core ML stateful, compatible con iOS 18 y macOS 15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio y decodificador de texto tranformer-like con cache KV, mas alineador de palabras; no se especifica la arquitectura interna del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | Segmentos de audio de hasta 35 segundos por resultado; no especificado en tokens |
| Tipos de cuantizacion | Pesos en float16 para codificador y decodificador; no se documentan otras cuantizaciones |
| Idiomas soportados | 14: arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (mlmodelc), tokenizers en JSON y configuracion en JSON |
| Tamano del paquete | 0,94 GB en ficheros; 1,8 GB en el repositorio |
| Libreria | Core ML |
| Plataformas | iOS 18 y macOS 15 (ML programs stateful) |

## Arquitectura y entrenamiento

La conversion divide el modelo original en tres submodelos Core ML: `AudioEncoder.mlmodelc` (735,18 MB), `TextDecoder.mlmodelc` (151,52 MB) con cache KV y `WordAligner.mlmodelc` (53,85 MB), que puntua clases del transcript para obtener marcas temporales de palabra. El codificador y el decodificador almacenan sus pesos en float16. La idea de las ventanas del codificador y la del alineador que puntua solo las clases presentes en el transcript provienen de la conversion de Whisper Notes, aunque esta conversion no incluye su codigo ni sus archivos.

El proceso de conversion se realizo con Python 3.12.12, PyTorch 2.8.0, transformers 5.27.0 y coremltools 9.0 sobre macOS 27.0.1. La verificacion comparo la salida de la conversion con la del modelo original en transformers sobre los 28 clips de prueba del repositorio original (dos por idioma): los 28 transcripts fueron identicos, coincidieron 2049 de 2050 tokens cuando el decodificador leyo el transcript original y, sobre 953 palabras, 951 tuvieron tiempos identicos y las 953 dentro de 20 ms. No se documentan en la informacion disponible los datos de entrenamiento del modelo original (tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida de texto y marcas temporales por palabra.
- Deteccion automatica del idioma por segmento, con posibilidad de fijar el idioma manualmente.
- Transcripcion en 14 idiomas: arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita.
- Procesamiento de ficheros de audio: cada resultado final cubre un segmento de hasta 35 segundos.
- Uso mediante API compatible con `SpeechTranscriber` de Apple a traves de AnySpeechRecognizer, con `attributeOptions: [.audioTimeRange]` para obtener rangos de tiempo.
- Carga local de activos mediante `CohereSpeechModel(variant: .transcribe2Nano, assets: .directory(url))`.
- No proporciona resultados parciales o volatiles.
- No proporciona valores de confianza ni transcripciones alternativas.
- No informa del idioma identificado en la salida (aunque internamente lo detecte).
- No se documentan capacidades de tool calling, agentes o vision.

## Casos de uso

- **Transcripcion de reuniones por lotes en Mac**: el modelo procesa ficheros de audio en segmentos de hasta 35 segundos y puede transcribir grabaciones multi-minuto (se han probado ficheros de 3 a 8 minutos) con una huella fisica pico de 0,48 GB, lo que permite encajar transcripciones locales sin salida a la nube.
- **Aplicaciones nativas de Apple con SpeechTranscriber**: al exponerse con la misma API que `SpeechTranscriber`, se puede usar como backend alternativo para texto con marcas temporales en apps de iOS 18 o macOS 15 mediante AnySpeechRecognizer.
- **Subtitulacion y alineado de texto**: el `WordAligner` puntua las clases del transcript y genera marcas temporales por palabra con precision de 20 ms en la verificacion, util para generar subtitulos SRT o VTT sincronizados.
- **Dictado multicontenido en escritorio**: en un Mac con chip Apple Silicon se pueden dictar notas o documentos cortos en cualquiera de los 14 idiomas, dejando que el modelo identifique el idioma por segmento siempre que los clips superen los 4 segundos (el modelo original lo recomienda).
- **Transcripcion de grabaciones de voz para analisis posterior**: el modelo produce texto en minusculas sin puntuacion normalizada en la evaluacion (segun la metodologia del WER reportado), lo que sirve para indexacion de audio, busqueda o analisis sin recurrir a servicios externos.
- **Prototipado de asistentes de voz offline**: al poder cargar activos locales con `assets: .directory(url)`, se puede empaquetar el modelo dentro de una app distribuida o en un entorno air-gapped.
- **Evaluacion comparativa de ASR en Apple Silicon**: el repositorio incluye las tablas WER/CER para LibriSpeech y FLEURS (primeros 100 ficheros de prueba por idioma), de modo que se puede reproducir y comparar contra transformers en la misma maquina.

## Benchmarks y rendimiento

Resultados de WER/CER publicados en la model card, medidos el 2026-12-14 con `Tools/natural-speech-eval.py` de AnySpeechRecognizer. El WER se calcula tras pasar a minusculas y eliminar puntuacion; el CER tras normalizacion NFKC, minusculas y sin puntuacion, simbolos ni espacios. La columna "Transformers" corresponde al modelo original con decodificacion voraz sobre los mismos ficheros.

| Conjunto de prueba | Metrica | Tasa de error | Transformers (mismos ficheros) |
|---|---|---|---|
| LibriSpeech test-clean (252 ficheros) | WER | 1,94 % | 1,94 % |
| LibriSpeech test-other (281 ficheros) | WER | 3,34 % | 3,36 % |
| LibriSpeech test-clean, ficheros de 3 a 8 min (6 ficheros) | WER | 1,33 % | no ejecutado |
| LibriSpeech test-other, ficheros de 3 a 8 min (6 ficheros) | WER | 2,20 % | no ejecutado |
| FLEURS aleman (100 ficheros) | WER | 3,80 % | 3,84 % |
| FLEURS frances (100 ficheros) | WER | 5,62 % | 5,59 % |
| FLEURS japones (100 ficheros) | CER | 4,42 % | 4,42 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es de ASR y no de generacion de texto general.

## Requisitos de hardware

- Peso total en ficheros: 0,94 GB (735,18 MB `AudioEncoder.mlmodelc`, 151,52 MB `TextDecoder.mlmodelc`, 53,85 MB `WordAligner.mlmodelc`, mas `tokenizers.json` de 1,27 MB y `cohere_transcribe_config.json` de 1 KB).
- Huella fisica pico durante la transcripcion de un fichero de 5 minutos en un Mac: 0,48 GB.
- Memoria residente pico en un Mac: 1,65 GB.
- Pruebas realizadas unicamente en un Mac con M4 Max; no se ha probado en iPhone ni iPad.
- No se especifica una estimacion de VRAM para GPU discretas (NVIDIA, AMD) porque el modelo se ejecuta en Core ML sobre Apple Silicon, no en vLLM ni llama.cpp.
- Compatibilidad con Apple Neural Engine y GPU Apple en funcion de los requisitos de iOS 18 y macOS 15 para ML programs stateful.
- Despliegue en macOS e iOS a traves de Core ML y AnySpeechRecognizer; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Necesita una version de AnySpeechRecognizer que lea el tensor contract 2; versiones anteriores no soportan esta revision y pueden fallar al calcular las marcas temporales de palabra.
- No se documentan latencias ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento maximo | Idiomas | Licencia | Rendimiento ASR | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Core ML (este) | no disponible | 35 s por segmento, ficheros multi-minuto probados | 14 | Apache 2.0 | WER 1,94 % LibriSpeech test-clean; WER 3,34 % test-other | Core ML en HF |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | 14 | Apache 2.0 | Mismo WER que la conversion (1,94 %, 3,34 %) | Hugging Face (transformers) |
| Whisper Notes cohere-transcribe-2-nano-coreml | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible | GitHub |
| SpeechTranscriber de Apple | no disponible | no disponible | no disponible | no disponible | no disponible | Frameworks del sistema |

No hay datos suficientes para comparar parametros, contexto ni rendimiento frente a alternativas como Whisper o Vertex; los datos disponibles solo cubren las dos versiones de Cohere Transcribe 2.0 Nano.

## Limitaciones y advertencias

- Solo transcribe ficheros: no ofrece resultados parciales o volatiles.
- Cada resultado final cubre un segmento de hasta 35 segundos, por lo que la aplicacion debe trocear o encadenar segmentos para audio largo.
- No devuelve valores de confianza ni transcripciones alternativas, y no reporta el idioma que el modelo ha identificado.
- El modelo original desaconseja la identificacion automatica de idioma en clips de menos de 4 segundos.
- Solo se ha probado en un Mac con M4 Max; no hay validacion en iPhone ni iPad.
- Requiere iOS 18 o macOS 15 por usar ML programs stateful.
- Requiere alguna version de AnySpeechRecognizer que soporte el tensor contract 2; versiones anteriores fallaran o calcularan mal las marcas temporales de palabra.
- La conversion no incluye codigo ni modelos de Whisper Notes, pero recoge ideas de su conversion; verificar compatibilidad de licencias en integraciones que combinen ambos proyectos.
- El modelo y la conversion se distribuyen bajo Apache 2.0 con los ficheros `LICENSE` y `NOTICE` incluidos; no hay restricciones conocidas para uso comercial mas alla de las obligaciones de atribucion de Apache 2.0.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma mas alla del listado de 14 lenguas.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/mattt/cohere-transcribe-2.0-nano-coreml
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Libreria AnySpeechRecognizer: https://github.com/mattt/AnySpeechRecognizer
- Conversion de referencia de Whisper Notes: https://github.com/WhisperNotesHQ/cohere-transcribe-2-nano-coreml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revision del modelo base citada en la conversion: `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`
