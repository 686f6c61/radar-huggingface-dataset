# mattt/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere y Cohere Labs. La conversión la mantiene el desarrollador mattt y su objetivo es ejecutar el modelo de forma nativa en hardware de Apple (Apple silicon) a través de la librería AnySpeechRecognizer, que expone la misma API que el `SpeechTranscriber` de Apple.

El modelo resuelve la transcripción de audio a texto con marcas de tiempo a nivel de palabra (word timestamps) en 14 idiomas, incluyendo español, inglés, alemán, francés, japonés, chino, árabe o coreano, entre otros. La conversión divide el modelo original en tres componentes Core ML: un codificador de audio (`AudioEncoder.mlmodelc`, 1.998 GB), un decodificador de texto con caché KV (`TextDecoder.mlmodelc`, 152 MB) y un alineador de palabras (`WordAligner.mlmodelc`, 85 MB), con pesos en float16 y cuantización int8 en las capas grandes del codificador y el decodificador.

Es relevante para desarrolladores que necesitan transcripción local, sin conexión y con baja latencia en macOS o iOS, manteniendo la licencia permisiva Apache 2.0 del modelo original. El repositorio ocupa 2,24 GB y la conversión se ha verificado contra el modelo original en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de ASR; la conversión Core ML se divide en audio encoder, text decoder con KV cache y word aligner) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Segmentos de audio de hasta 35 segundos por resultado final |
| Tipos de cuantizacion | Pesos en float16; capas grandes del encoder y decoder cuantizadas a int8 |
| Idiomas soportados | Arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), configuracion JSON y tokenizers JSON |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0 (tipo de transformer, número de parámetros, composición del dataset o si se aplicó RLHF/DPO). Lo que sí se documenta es la estructura de la conversión Core ML: el modelo se divide en un codificador de audio, un decodificador de texto con caché KV y un alineador de palabras, lo que permite ejecutar la inferencia como programas ML con estado (stateful ML programs) en iOS 18 y macOS 15 o superiores.

La conversión se realizó con Python 3.12.12, PyTorch 2.8.0, transformers 5.27.0 y coremltools 9.0 sobre macOS 27.0.1, partiendo de la revisión `48365bd792a8542f8a833ee468c261106a9dc80d` del modelo original. La verificación comparó la conversión con el modelo original en transformers sobre 28 clips de prueba (dos por idioma): 26 transcripciones fueron idénticas, coincidieron 2.055 de 2.056 tokens al leer el transcript del modelo original, y de 942 palabras, 915 tuvieron tiempos idénticos y 929 quedaron dentro de 20 ms.

## Capacidades

- Transcripción de audio a texto en 14 idiomas, con detección automática del idioma por segmento o selección manual por parte del llamador.
- Generación de marcas de tiempo a nivel de palabra (word timestamps) mediante el componente `WordAligner`.
- Procesamiento de archivos de audio completos, con resultados finales por segmento de hasta 35 segundos.
- Ejecución local en Apple silicon a través de AnySpeechRecognizer, con la misma API que `SpeechTranscriber` de Apple.
- Atributos de rango temporal de audio (`attributeOptions: [.audioTimeRange]`) para alinear la transcripción con la línea de tiempo del audio.
- No proporciona resultados volátiles (parciales): cada resultado es final y cubre un segmento completo.
- No devuelve valores de confianza ni transcripciones alternativas, y no informa del idioma identificado en la salida.

## Casos de uso

- Transcripción de reuniones y notas de voz en macOS: el modelo procesa archivos de audio y devuelve texto con marcas de tiempo por palabra, lo que permite generar actas navegables y sincronizadas con el audio sin enviar datos a la nube.
- Subtitulado automático de vídeo: los word timestamps permiten generar subtítulos con sincronización precisa, útiles en editores de vídeo o pipelines de postproducción que corren en equipos Apple.
- Dictado por voz en aplicaciones iOS y macOS: al exponer la misma API que `SpeechTranscriber`, se puede integrar como motor de dictado local en apps nativas, con soporte para 14 idiomas.
- Indexación y búsqueda de archivos de audio: transcribir grandes volúmenes de grabaciones (podcasts, llamadas, entrevistas) para construir índices de texto buscables, aprovechando el procesamiento por segmentos de hasta 35 segundos.
- Accesibilidad: generación de transcripciones en tiempo de ejecución para personas con discapacidad auditiva en aplicaciones de escritorio, manteniendo el audio en el dispositivo.
- Investigación lingüística y evaluación de ASR: al estar disponible en Core ML y con licencia Apache 2.0, sirve para comparar el rendimiento del runtime de Apple frente al modelo original en transformers sobre corpus multilingües como FLEURS.
- Procesamiento por lotes en servidores Mac: transcripción offline de archivos de audio en infraestructura Apple silicon, con un footprint físico máximo de 9,26 GB al transcribir un archivo de 5 minutos.

## Benchmarks y rendimiento

Los datos de evaluación corresponden al runtime de AnySpeechRecognizer con esta conversión, medidos el 2026-12-08 con `Tools/natural-speech-eval.py`. Los conjuntos FLEURS son los primeros 100 archivos de test de cada idioma. El WER cuenta palabras tras pasar a minúsculas y eliminar puntuación; el CER cuenta caracteres tras normalización NFKC y minúsculas, sin puntuación, símbolos ni espacios. El modelo original no se ejecutó sobre estos archivos.

| Conjunto de test | Medida | Tasa de error |
|---|---|---|
| LibriSpeech test-clean, archivos de 3 a 8 minutos (6 archivos) | WER | 1,31% |
| LibriSpeech test-other, archivos de 3 a 8 minutos (6 archivos) | WER | 1,88% |
| FLEURS aleman (100 archivos) | WER | 2,87% |
| FLEURS frances (100 archivos) | WER | 3,62% |
| FLEURS japones (100 archivos) | CER | 2,75% |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base Cohere Transcribe 2.0 (MMLU, HumanEval, GSM8K u otros), ya que se trata de un modelo de ASR y no de un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 2,24 GB en disco. En un Mac, el footprint físico máximo al transcribir un archivo de 5 minutos es de 9,26 GB y el pico de memoria residente es de 4,25 GB.
- GPU recomendadas: Apple silicon; la conversión se probó únicamente en un Mac con M4 Max. No se ha probado en iPhone ni iPad.
- Cabe en hardware de consumo: sí, en equipos Apple silicon con memoria unificada suficiente (el pico residente registrado es de 4,25 GB); no aplica a GPU NVIDIA o AMD, ya que el formato es Core ML.
- Opciones de despliegue: Core ML con iOS 18 y macOS 15 o superiores (programas ML con estado), a través de AnySpeechRecognizer (`CohereSpeechModel(variant: .transcribe2)`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La conversión se generó con `uv run python convert.py --variant 2.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML (esta ficha) | No disponible | Hasta 35 s por segmento | 14 | Apache 2.0 | Core ML, Apple silicon |
| Cohere Transcribe 2.0 (original) | No disponible | No disponible | 14 | Apache 2.0 | Transformers (PyTorch) |
| Whisper (OpenAI) | No disponible en la informacion | No disponible | Multilingue | MIT (segun conocimiento general) | Multiples formatos |
| `SpeechTranscriber` de Apple | No disponible | No disponible | No disponible | Propietaria | API del sistema Apple |

La informacion proporcionada no incluye datos comparativos de rendimiento frente a estos u otros modelos de ASR, por lo que la comparativa se limita a aspectos de licencia, formato y disponibilidad.

## Limitaciones y advertencias

- El modelo transcribe archivos, no proporciona resultados volátiles (parciales); cada resultado final cubre un segmento de hasta 35 segundos de audio.
- No devuelve valores de confianza ni transcripciones alternativas, y el idioma identificado no se reporta en la salida.
- La model card original desaconseja la identificación automática de idioma en clips de menos de 4 segundos.
- La conversión solo se ha probado en un Mac con M4 Max; no se ha validado en iPhone ni iPad.
- Requiere iOS 18 y macOS 15 o superiores por el uso de programas ML con estado.
- Al ser un modelo de ASR, puede producir errores en audio con ruido, acentos no cubiertos o vocabulario técnico; las tasas de error publicadas son sobre conjuntos de evaluación específicos y no garantizan el mismo rendimiento en dominios distintos.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los archivos `LICENSE` y `NOTICE` de la conversión.
- No se dispone de información sobre sesgos del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/mattt/cohere-transcribe-2.0-coreml
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- AnySpeechRecognizer (repositorio de mattt): https://github.com/mattt/AnySpeechRecognizer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Cohere Labs: https://huggingface.co/CohereLabs
