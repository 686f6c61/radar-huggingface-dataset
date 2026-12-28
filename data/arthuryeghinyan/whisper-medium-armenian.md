# ArthurYeghinyan/whisper-medium-armenian

## Resumen

Whisper Medium — Armenian ASR es un ajuste fino (fine-tune) de `openai/whisper-medium` desarrollado por ArthurYeghinyan para reconocimiento automático de voz en armenio (código de idioma `hy`). El modelo parte de los 763.857.920 parámetros del Whisper Medium original y se ha especializado en transcripción de audio en armenio mediante entrenamiento supervisado sobre varios conjuntos de datos, tanto grabaciones reales como audio sintético.

El problema que resuelve es la baja cobertura del armenio en los modelos ASR multilingües genéricos: aunque Whisper soporta armenio de forma nominal, su rendimiento en este idioma es limitado por la escasez de datos. Este fine-tune reduce el WER hasta aproximadamente un 17 % sobre un subconjunto fijo de evaluación de Common Voice 25 en armenio, lo que lo hace relevante para desarrolladores que necesitan transcripción en armenio en entornos con pocos recursos o en pipelines de investigación lingüística.

Es un modelo experimental, con solo 38 descargas y 0 likes en el Hub, publicado bajo licencia Apache-2.0. No incluye capacidades de traducción ni de reconocimiento multilingüe más allá del armenio en la práctica, y el autor ofrece soporte comercial y licenciamiento de datos a través de un correo de contacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 763.857.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Medium procesa ventanas de audio de 30 segundos por segmento) |
| Tipos de cuantizacion | No disponible en la información proporcionada (safetensors en el Hub; compatible con cuantización a 8 y 4 bits vía herramientas externas no documentadas en la model card) |
| Idiomas soportados | Armenio (`hy`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Whisper Medium: un transformer encoder-decoder con 763,8 millones de parámetros entrenado originalmente por OpenAI para ASR multilingüe. El fine-tune mantiene la arquitectura intacta y ajusta los pesos sobre armenio en tarea de transcripción (`transcribe`), con tokenizador y vocabulario heredados de Whisper.

El entrenamiento utilizó tres conjuntos de datos: el split de entrenamiento en armenio de Mozilla Common Voice 25, `aburnazy/hy_asr_grqaser` y el split generado de `ErikMkrtchyan/Hy-Generated-audio-data-with-cv20.0`. La configuración fue batch size de 8, learning rate de 1e-5, entrenamiento con audio empaquetado (packed audio training) y un total de 4000 pasos. No se documenta el número total de tokens de audio procesados, la composición exacta por fuente ni si hubo técnicas de regularización o decodificación especulativa.

La evaluación se realizó durante el entrenamiento sobre un subconjunto fijo de 256 muestras del split de desarrollo de Common Voice 25 en armenio. El mejor WER observado fue de aproximadamente 17 % en ese subconjunto, métrica que debe interpretarse con cautela dado el tamaño reducido de la muestra.

## Capacidades

- Transcripción de voz a texto en armenio (`hy`) para audio de hasta 30 segundos por segmento, con procesamiento de audio más largo mediante segmentación.
- Detección de idioma y tarea configurable mediante `generate_kwargs` (`language`, `task`), heredada de Whisper, aunque el modelo está especializado en armenio.
- Generación de transcripciones con puntuación y mayúsculas según el formato aprendido de los datos de entrenamiento.
- Compatible con la librería `transformers` y el pipeline `automatic-speech-recognition`, así como con endpoints compatibles del Hub.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio más allá de ASR ni capacidades multilingües efectivas fuera del armenio.

## Casos de uso

- Transcripción de archivos de audio en armenio en investigación lingüística: el modelo convierte grabaciones de campo o entrevistas en texto transcribible, aprovechando el fine-tune específico sobre datos de Common Voice y otros corpus en armenio.
- Subtitulado automático de vídeo en armenio: integrado en un pipeline de segmentación de audio (VAD) y transcripción por segmentos, permite generar subtítulos para contenido en armenio con mayor precisión que el Whisper Medium genérico.
- Digitalización de archivos de audio históricos en armenio: aplicable a grabaciones de radio, televisión o documentales, gracias a la adaptación a las características acústicas y léxicas del armenio incluidas en los datos de entrenamiento.
- Preprocesado de corpus orales para entrenamiento de TTS: las transcripciones generadas sirven como texto alineado para modelos de síntesis de voz en armenio, como el `speecht5-tts-armenian` o `f5-tts-armenian-preview` del mismo autor.
- Accesibilidad para personas sordas o con discapacidad auditiva en armenio: transcripción en tiempo cuasi real (por segmentos de 30 s) de reuniones, clases o conferencias en armenio.
- Análisis de contenido audiovisual en armenio: búsqueda y indexación de contenido hablado en armenio en bases de datos de medios, extrayendo texto a partir de audio para motores de búsqueda internos.
- Evaluación comparativa de ASR en armenio: sirve como referencia open source para investigaciones sobre reconocimiento de voz en lenguas con pocos recursos, compitiendo con otros modelos del mismo autor (`w2v-bert-2.0-armenian`, `fastconformer-armenian`).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| WER | ~17 % | Subconjunto fijo de 256 muestras del split dev de Mozilla Common Voice 25 en armenio |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo ASR sin capacidades de generación de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en precisión FP32 (763,8 M parámetros × 4 bytes), unos 1,6 GB en FP16/BF16 y alrededor de 0,8 GB en cuantización a 8 bits. En la práctica, Whisper necesita además memoria para el buffer de audio y activaciones, por lo que el consumo típico en FP16 ronda los 2-3 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para FP16; A100, H100, RTX 3090, RTX 4090, RTX 4070 o RTX 3060 (12 GB) ofrecen margen sobrado. En GPUs de 2-4 GB (GTX 1650, RTX 3050 4 GB) es viable con cuantización.
- Cabe en GPU de consumo: sí, incluso en GPUs de gama media y baja con cuantización; en CPU funciona con latencia mayor.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), llama.cpp (soporte Whisper en GGUF), whisper.cpp, Faster-Whisper (si se convierte el modelo), Ollama (soportado a través de whisper.cpp), y endpoints compatibles de Hugging Face Inference.
- Latencia y throughput estimados: no disponible en la información proporcionada; el rendimiento dependerá del hardware y de la duración del audio (Whisper procesa ventanas de 30 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad | Rendimiento ASR |
|---|---|---|---|---|---|---|
| ArthurYeghinyan/whisper-medium-armenian | 763,8 M | 30 s por segmento | Armenio | Apache-2.0 | Hugging Face | ~17 % WER en subconjunto dev Common Voice 25 (256 muestras) |
| openai/whisper-medium | 763,8 M | 30 s por segmento | 99 idiomas | Apache-2.0 | Hugging Face | No disponible en la información proporcionada; rendimiento inferior documentado en armenio por falta de especialización |
| ArthurYeghinyan/whisper-small-armenian | No disponible | 30 s por segmento | Armenio | Apache-2.0 | Hugging Face | No disponible |
| ArthurYeghinyan/w2v-bert-2.0-armenian | No disponible | No disponible | Armenio | No disponible | Hugging Face | No disponible |

No hay datos públicos de benchmarks detallados que permitan comparar de forma rigurosa este modelo con alternativas de la misma tarea; los modelos del mismo autor (`whisper-small-armenian`, `w2v-bert-2.0-armenian`, `fastconformer-armenian`) carecen de métricas publicadas en la información disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor describe explícitamente este fine-tune como "experimental Armenian Whisper fine-tune", sin garantías de robustez en producción.
- Evaluación limitada: el WER de ~17 % se midió sobre solo 256 muestras del split de desarrollo de Common Voice 25 en armenio; puede no generalizar a otros dominios (ruido, acento, jerga, audio telefónico).
- Datos de entrenamiento con licencia parcial desconocida: `aburnazy/hy_asr_grqaser` no declara licencia, por lo que se debe verificar antes de cualquier uso comercial. Common Voice y `ErikMkrtchyan/Hy-Generated-audio-data-with-cv20.0` son CC0.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto no presente en el audio cuando hay silencios prolongados, ruido o baja calidad de grabación.
- Sesgos potenciales derivados de la composición de Common Voice (hablantes voluntarios, sesgo geográfico y demográfico) y de los corpus sintéticos utilizados.
- Soporte limitado a armenio: aunque técnicamente Whisper puede procesar otros idiomas, el fine-tune degrada el rendimiento multilingüe fuera del armenio.
- No se documenta soporte de cuantización oficial ni de despliegue con vLLM/TGI (vLLM y TGI no cubren ASR de forma nativa en la información disponible).
- Escasa tracción en el Hub: 38 descargas y 0 likes, sin validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthurYeghinyan/whisper-medium-armenian
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset Common Voice 25: https://huggingface.co/datasets/mozilla-foundation/common_voice_25_0
- Dataset `aburnazy/hy_asr_grqaser`: https://huggingface.co/datasets/aburnazy/hy_asr_grqaser
- Dataset `ErikMkrtchyan/Hy-Generated-audio-data-with-cv20.0`: https://huggingface.co/datasets/ErikMkrtchyan/Hy-Generated-audio-data-with-cv20.0
- Datasets relacionados del autor: https://huggingface.co/datasets/ArthurYeghinyan/armenian-speech-unlabeled · https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-transcribed · https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-news · https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-tv · https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-comedy · https://huggingface.co/datasets/ArthurYeghinyan/armenian-legal-corpus
- Modelos relacionados del autor: https://huggingface.co/ArthurYeghinyan/whisper-small-armenian · https://huggingface.co/ArthurYeghinyan/w2v-bert-2.0-armenian · https://huggingface.co/ArthurYeghinyan/fastconformer-armenian · https://huggingface.co/ArthurYeghinyan/speecht5-tts-armenian · https://huggingface.co/ArthurYeghinyan/f5-tts-armenian-preview
