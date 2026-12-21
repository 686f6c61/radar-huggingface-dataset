# FunAudioLLM/SenseVoiceSmall

## Resumen

SenseVoiceSmall es un modelo de reconocimiento automático del habla (ASR) desarrollado por FunAudioLLM, el equipo detrás de la familia de modelos de audio de Alibaba (Qwen-Audio, FunASR). A diferencia de los modelos ASR autorregresivos como Whisper, SenseVoiceSmall emplea una arquitectura no autorregresiva basada en un encoder tipo transformer, lo que le permite transcribir audio con una latencia muy baja y un coste computacional reducido, hasta el punto de ejecutarse en CPU para clips cortos.

El modelo no se limita a la transcripción: en una sola pasada detecta el idioma del audio, etiqueta la emoción del hablante y reconoce eventos sonoros (música, risas, aplausos, etc.). Soporta cinco idiomas (chino mandarín, inglés, cantonés, japonés y coreano) y se distribuye bajo la librería FunASR con un tamaño de repositorio de aproximadamente 0,9 GB.

Su relevancia actual radica en que ofrece una alternativa ligera y de código abierto a Whisper para pipelines de voz en tiempo real, con la ventaja añadida de las etiquetas de emoción y eventos de audio, capacidades que normalmente requieren modelos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo (encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 30 segundos (con VAD para grabaciones más largas) |
| Tipos de cuantizacion | no disponible (existe versión GGUF para CPU) |
| Idiomas soportados | Chino mandarín (zh), inglés (en), cantonés (yue), japonés (ja), coreano (ko) |
| Licencia | model-license (licencia propia de ModelScope/FunASR) |
| Formato de pesos | Pesos FunASR/PyTorch; versión GGUF disponible en SenseVoiceSmall-GGUF |

## Arquitectura y entrenamiento

SenseVoiceSmall utiliza una arquitectura no autorregresiva: un encoder transformer procesa el audio y produce directamente la secuencia de tokens de transcripción sin un decoder autoregresivo. Esta decisión de diseño reduce drásticamente la latencia frente a modelos como Whisper, que generan tokens de forma secuencial. El modelo integra en la misma salida etiquetas especiales para el idioma detectado, la emoción y los eventos sonoros, de modo que una única inferencia devuelve transcripción y metadatos.

El modelo está diseñado para funcionar con el ecosistema FunASR, que incluye modelos auxiliares como FSMN-VAD para segmentar grabaciones largas en fragmentos de hasta 30 segundos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. Sí se documenta la existencia de un modo de postprocesado (`rich_transcription_postprocess`) que convierte las etiquetas crudas en texto legible, y soporte de ITN (inverse text normalization) para formatear números y fechas.

## Capacidades

- Transcripción automática del habla (ASR) en chino mandarín, inglés, cantonés, japonés y coreano, con detección automática del idioma (`language="auto"`).
- Reconocimiento de emociones del hablante integrado en la salida.
- Detección de eventos sonoros (música, risas, aplausos y otros sonidos no verbales).
- Generación de marcas de tiempo (`output_timestamp=True`) para exportar subtítulos SRT y WebVTT.
- Normalización de texto inversa (ITN) para formatear números, fechas y unidades.
- Procesamiento por lotes y de grabaciones largas mediante VAD (FSMN-VAD) con segmentos de hasta 30 segundos.
- Keyword spotting sin entrenamiento (training-free KWS) usando el encoder en CPU para localizar frases en grabaciones de otros hablantes.
- Ejecución en CPU para clips cortos, con binario independiente vía GGUF y servidor de subtítulos en vivo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado exclusivamente en audio.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera marcas de tiempo que se exportan a SRT y WebVTT, lo que permite integrarlo en pipelines de postproducción para crear subtítulos en cinco idiomas con detección automática del idioma.
- Atención al cliente con análisis de sentimiento: al etiquetar la emoción del hablante en la misma pasada que la transcripción, permite enrutar llamadas enfadadas a agentes humanos o priorizar incidencias sin un modelo de sentimiento adicional.
- Transcripción en tiempo real en el navegador o en local: su arquitectura no autorregresiva y la versión GGUF permiten ejecutar un servidor de subtítulos en vivo sobre CPU, adecuado para aplicaciones de accesibilidad o reuniones.
- Moderación de contenido audiovisual: la detección de eventos sonoros (risas, música, aplausos) combinada con la transcripción facilita clasificar clips de audio para revisión humana.
- Búsqueda por frase en archivos de audio: el keyword spotting sin entrenamiento permite localizar una frase pronunciada por un hablante en grabaciones de otros hablantes, útil en archivística y análisis forense de audio.
- Procesamiento de grabaciones largas en lote: con FSMN-VAD se segmentan reuniones o podcasts de más de 30 segundos en fragmentos y se transcriben por lotes en CPU o GPU.
- Integración en asistentes de voz: la baja latencia y el soporte multilingüe lo hacen adecuado como capa ASR en pipelines de voz que alimentan a un LLM posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa unos 0,9 GB, por lo que la inferencia en GPU requiere aproximadamente 1-2 GB de VRAM según el lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo está pensado para ejecutarse también en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque su diseño no autorregresivo hace que la CPU sea una opción viable para clips cortos.
- Opciones de despliegue: FunASR (`AutoModel`), servidor HTTP local con FastAPI, binario independiente GGUF para CPU, servidor de subtítulos en vivo vía llama.cpp, y despliegue con FSMN-VAD para grabaciones largas.
- Latencia y throughput: no disponibles de forma numérica; la model card destaca la baja latencia derivada de la arquitectura no autorregresiva frente a alternativas como Whisper.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SenseVoiceSmall | no disponible (~0,9 GB repo) | Segmentos de hasta 30 s con VAD | zh, en, yue, ja, ko | model-license | No autorregresivo, emoción y eventos sonoros integrados |
| Whisper (OpenAI) | 39M a 1,55B según variante | 30 s por ventana | ~99 idiomas | MIT | Autorregresivo, mayor latencia; sin emoción ni eventos |
| FunASR Paraformer | no disponible | Segmentos con VAD | Principalmente chino | Licencia FunASR | Especializado en chino, sin etiquetas de emoción |
| Qwen-Audio | no disponible | no disponible | Multilingüe | Licencia Qwen | Modelo de audio más grande y generalista, mayor coste |

## Limitaciones y advertencias

- La licencia es `model-license` (licencia propia de ModelScope/FunASR), no una licencia permisiva estándar; es necesario revisar los términos en el enlace de licencia antes de uso comercial.
- El soporte multilingüe se limita a cinco idiomas (zh, en, yue, ja, ko); el español no está entre los idiomas soportados.
- Las grabaciones de más de 30 segundos requieren VAD externo (FSMN-VAD) para segmentar el audio; no procesa audio largo de forma nativa.
- Al ser un modelo ASR especializado, no tiene capacidades de razonamiento, generación de texto ni tool calling.
- La model card no documenta sesgos conocidos ni tasas de alucinación; como todo modelo ASR, puede producir transcripciones erróneas en audio con ruido, acentos marcados o solapamiento de hablantes.
- La detección de emoción y eventos sonoros es aproximada y no debe usarse como única fuente en aplicaciones sensibles (por ejemplo, diagnóstico clínico).
- Los datos de parámetros totales, cuantizaciones disponibles y benchmarks no están publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Versión GGUF: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF
- Demo en el navegador: https://huggingface.co/spaces/FunAudioLLM/SenseVoice
- Repositorio GitHub: https://github.com/QwenAudio/SenseVoice
- Licencia: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Librería FunASR: https://github.com/modelscope/FunASR
- Guía de despliegue en llama.cpp: https://www.funasr.com/en/deploy/llama-cpp.html
- Documentación de keyword spotting: https://www.funasr.com/en/docs/keyword-spotting.html
