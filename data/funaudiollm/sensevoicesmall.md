# FunAudioLLM/SenseVoiceSmall

## Resumen

SenseVoiceSmall es un modelo de reconocimiento automático del habla (ASR) desarrollado por FunAudioLLM, el equipo detrás de la familia SenseVoice y FunASR. A diferencia de los modelos ASR autorregresivos como Whisper, SenseVoiceSmall emplea una arquitectura no autorregresiva que permite transcripciones mucho más rápidas en CPU y GPU, lo que lo hace adecuado para aplicaciones en tiempo real y despliegues en dispositivos con recursos limitados.

El modelo no solo transcribe voz: también detecta el idioma hablado, reconoce emociones (felicidad, tristeza, enfado, etc.) y clasifica eventos de audio (risas, aplausos, música, llanto) en una sola pasada. Soporta cinco idiomas principales —chino mandarín, inglés, cantonés, japonés y coreano— con detección automática de idioma. El repositorio ocupa unos 0,9 GB, lo que facilita su distribución y ejecución local.

Su relevancia actual radica en que ofrece una alternativa práctica a Whisper para pipelines de voz en producción donde la latencia importa: la inferencia no autorregresiva evita la generación token a token, reduciendo drásticamente el tiempo de procesamiento. La licencia FunASR Model License v1.1 permite uso comercial con atribución, lo que amplía su aplicabilidad frente a opciones con restricciones más estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva (familia SenseVoice, encoder no autoregresivo con predicción directa de tokens) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (segmentación mediante VAD para audios largos; demo web admite clips de hasta 5 minutos) |
| Tipos de cuantizacion | No disponible explícitamente (pesos ejecutables en CPU; el demo web descarga ~256 MB) |
| Idiomas soportados | Chino mandarín (zh), inglés (en), cantonés (yue), japonés (ja), coreano (ko) y multilingüe con detección automática |
| Licencia | FunASR Model License v1.1 (uso comercial permitido con atribución) |
| Formato de pesos | Pesos FunASR/PyTorch (repositorio de ~0,9 GB); conversiones y redistribución permitidas según licencia |

## Arquitectura y entrenamiento

SenseVoiceSmall es un modelo de reconocimiento del habla no autorregresivo. Frente a los decodificadores autorregresivos de Whisper, que generan cada token de forma secuencial, esta arquitectura predice la secuencia de salida de forma directa, lo que reduce la latencia de inferencia de manera significativa. Esto explica su etiqueta de "whisper-alternative" y su idoneidad para escenarios en tiempo real.

El modelo integra en una única pasada varias tareas: transcripción (ASR), identificación del idioma, reconocimiento de emoción y detección de eventos de audio. El entrenamiento se realizó sobre datos multilingües de habla, aunque el número exacto de tokens, la composición del dataset y el uso de técnicas como RLHF o DPO no están disponibles en la información proporcionada. Tampoco se detallan innovaciones internas específicas (linear attention, decodificación especulativa, etc.) más allá de la arquitectura no autorregresiva.

## Capacidades

- Transcripción automática del habla (ASR) en chino mandarín, inglés, cantonés, japonés y coreano.
- Detección automática del idioma cuando se configura `language="auto"`.
- Reconocimiento de emociones del hablante (felicidad, tristeza, enfado u otras etiquetas de emoción).
- Detección de eventos de audio (risas, aplausos, música, llanto u otros eventos).
- Normalización de texto opcional mediante `use_itn=True` (inverse text normalization).
- Postprocesado de transcripción con etiquetas enriquecidas (`rich_transcription_postprocess`).
- Procesamiento de audios largos mediante segmentación con VAD (modelo FSMN-VAD de FunASR).
- Inferencia en CPU y GPU; el demo web funciona en CPU para clips de hasta 30 segundos sin cuota de GPU.
- Integración con la librería FunASR (`AutoModel`) y despliegue mediante servidor HTTP local (FastAPI).
- Ajuste fino (fine-tuning) soportado según la documentación del repositorio.

## Casos de uso

- Subtitulado y transcripción de vídeo: el modelo genera texto con marcas de idioma y eventos que pueden convertirse a SRT o WebVTT; el demo web permite corregir y exportar subtítulos, lo que lo hace adecuado para pipelines de postproducción.
- Atención al cliente con análisis de sentimiento: al detectar emoción junto con la transcripción, permite enrutar llamadas enfadadas o priorizar incidencias sin un modelo adicional de clasificación.
- Transcripción en tiempo real en dispositivos: su arquitectura no autorregresiva y la ejecución en CPU permiten desplegarlo en equipos sin GPU o en el navegador (demo offline en Chrome), útil para aplicaciones de voz locales y privadas.
- Análisis de reuniones y llamadas multilingües: con detección automática de idioma y soporte de cinco lenguas, se puede transcribir una reunión mixta en chino e inglés sin configurar el idioma manualmente.
- Indexación y búsqueda de archivos de audio: la transcripción enriquecida con etiquetas de emoción y eventos facilita la indexación semántica de grabaciones para búsqueda posterior.
- Moderación de contenido en audio: la detección de eventos como llanto o gritos y las etiquetas emocionales ayudan a filtrar o revisar material audiovisual de forma automática.
- Integración en pipelines CI/CD de voz: al soportar fine-tuning y despliegue con FastAPI, puede integrarse en flujos de evaluación automática de calidad de grabaciones o generación de transcripciones en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa ~0,9 GB y el demo web descarga ~256 MB, lo que sugiere un consumo reducido.
- GPU recomendadas: no disponible; la documentación menciona ejecución tanto en CPU como en GPU sin especificar modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí; el modelo está diseñado para ejecutarse en CPU, por lo que cualquier GPU de consumo es más que suficiente.
- Opciones de despliegue: librería FunASR (`AutoModel`), servidor HTTP local con FastAPI, demo web offline en Chrome, ejecución en Hugging Face Spaces y notebooks de Colab.
- Latencia y throughput estimados: no disponibles en cifras; la arquitectura no autorregresiva está orientada a baja latencia y tiempo real.
- Requisitos de software: Python 3.12 con PyTorch y TorchAudio compatibles; la primera ejecución descarga ~940 MB desde Hugging Face.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tareas en una pasada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall | No autorregresiva | zh, en, ja, ko, yue | ASR, idioma, emoción, eventos | FunASR Model License v1.1 (uso comercial permitido) | Hugging Face y GitHub |
| Whisper (OpenAI) | Encoder-decoder autorregresiva | Multilingüe amplio | ASR y traducción | MIT (según versión) | Hugging Face |
| FunASR (otros modelos) | Diversas (paraformer, etc.) | Principalmente chino | ASR y tareas relacionadas | Licencias FunASR | Hugging Face y ModelScope |

No se dispone de datos comparativos de rendimiento entre SenseVoiceSmall y estas alternativas en la información proporcionada; la comparación se limita a características arquitectónicas y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el rendimiento puede variar según el acento y la calidad del audio.
- Riesgo de alucinación: presente en modelos ASR, especialmente en audio ruidoso o con habla solapada; se recomienda VAD para segmentar y validar resultados.
- Limitaciones de contexto o idioma: solo cinco idiomas principales; audios superiores a 30 segundos requieren segmentación con VAD (el demo web admite hasta 5 minutos y 32 MB).
- Restricciones de licencia: la FunASR Model License v1.1 permite uso comercial, pero exige atribución al origen y a los autores, conservar el nombre SenseVoiceSmall y redistribuir con la licencia; los pesos ajustados pueden mantenerse privados.
- Caveats para producción: la detección de emoción y eventos es aproximada y no debe usarse como única fuente en decisiones sensibles; conviene validar el postprocesado de etiquetas antes de mostrar resultados al usuario final.
- El demo web procesa audio en sus servidores; para grabaciones privadas se recomienda la ejecución local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Repositorio GitHub (SenseVoice): https://github.com/QwenAudio/SenseVoice
- Licencia (MODEL_LICENSE.md): https://github.com/QwenAudio/SenseVoice/blob/995f3f014d60436dd3f0272b1cad4daa6a46d35c/MODEL_LICENSE.md
- Librería FunASR: https://github.com/modelscope/FunASR
- Demo web (transcripción en navegador): https://www.funasr.com/tools/sensevoice/
- Espejo en Hugging Face Space: https://funaudiollm-sensevoice-web.static.hf.space/
- Demo CPU en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/SenseVoice
- Notebook de ejemplo en Colab: https://colab.research.google.com/github/QwenAudio/SenseVoice/blob/main/examples/first_transcript.ipynb
- Documentación de self-hosting web: https://github.com/QwenAudio/SenseVoice/blob/main/web/README.md
- Demo offline (ZIP): https://www.funasr.com/en/docs/sensevoice-offline.html
- Blog de ejemplo (nombre de lugar en mandarín): https://www.funasr.com/en/blog/speech-30-days/day-01.html
- Despliegue con FastAPI: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#deployment-with-fastapi
- Fine-tuning: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#finetune
