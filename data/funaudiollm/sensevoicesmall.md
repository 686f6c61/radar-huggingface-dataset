# FunAudioLLM/SenseVoiceSmall

## Resumen

SenseVoiceSmall es un modelo de reconocimiento automático del habla (ASR) desarrollado por FunAudioLLM, orientado a transcripción multilingüe con detección simultánea de emoción y de eventos sonoros. A diferencia de los modelos autorregresivos tipo Whisper, emplea una arquitectura no autorregresiva, lo que le permite transcribir audio en tiempo real con una latencia muy inferior y sin generar tokens de forma secuencial.

El checkpoint soporta cinco idiomas (chino mandarín, inglés, japonés, coreano y cantonés) y expone etiquetas de idioma, emoción y eventos acústicos en la propia salida, lo que lo convierte en una alternativa completa para pipelines de voz. Su licencia FunASR Model License v1.1 permite uso comercial, redistribución de pesos y fine-tuning privado con atribución.

Con 92.317 descargas y 527 likes en Hugging Face, y un repositorio de 0,9 GB, se ha consolidado como una opción práctica para despliegues en CPU y GPU de gama media. El modelo se distribuye a través de la librería FunASR y cuenta con variantes GGUF para ejecución autónoma en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no autorregresiva (no disponible el detalle interno) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe variante GGUF de terceros) |
| Idiomas soportados | zh, en, ja, ko, yue, multilingüe |
| Licencia | FunASR Model License v1.1 (uso comercial permitido con atribución) |
| Formato de pesos | no disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

SenseVoiceSmall es un modelo de arquitectura no autorregresiva, una decisión de diseño que lo diferencia de los modelos ASR secuenciales como Whisper. Al no generar la transcripción token a token, evita la latencia acumulada de la decodificación autorregresiva y habilita escenarios de transcripción en tiempo real. La model card no detalla la composición exacta de las capas, el número de parámetros ni el volumen de tokens de entrenamiento.

El modelo integra en una sola pasada tres tareas: reconocimiento del habla, clasificación de emoción y detección de eventos sonoros. Esta multitarea se refleja en la salida, que incluye etiquetas como `<|en|>` al inicio de la transcripción y etiquetas adicionales de emoción y eventos. El postprocesado se realiza mediante `rich_transcription_postprocess` de FunASR. No se ha proporcionado información sobre el dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Reconocimiento automático del habla en cinco idiomas: chino mandarín, inglés, japonés, coreano y cantonés.
- Detección de idioma automática mediante `language="auto"`.
- Reconocimiento de emociones en el audio (etiquetas de emoción en la salida).
- Detección de eventos sonoros acústicos.
- Reconocimiento en tiempo real gracias a la arquitectura no autorregresiva.
- Soporte de inversión de texto normalizado (ITN) mediante `use_itn=True`.
- Ejecución en CPU y GPU.
- Segmentación de audio largo mediante integración con FSMN-VAD (modelo externo de detección de actividad de voz).
- Exportación de transcripciones a TXT, SRT y WebVTT mediante las herramientas de demostración.
- Capacidad de funcionamiento completamente offline tras descargar los pesos.

## Casos de uso

- Subtitulado de vídeo y audio: el modelo genera transcripciones con marcas de tiempo que pueden exportarse a SRT o WebVTT, adecuado para creación de subtítulos en varios idiomas con un solo modelo.
- Atención al cliente con análisis de sentimiento: la detección simultánea de emoción permite enrutar llamadas según el estado emocional del cliente sin un modelo adicional.
- Transcripción en tiempo real de reuniones y llamadas: la arquitectura no autorregresiva reduce la latencia lo suficiente para generar subtítulos en vivo en CPU o GPU de gama media.
- Procesamiento de audio largo: combinado con FSMN-VAD, el modelo segmenta grabaciones de más de 30 segundos y transcribe cada fragmento, útil para podcasts y grabaciones de clase.
- Monitorización de entornos con detección de eventos sonoros: las etiquetas de eventos acústicos permiten identificar sonidos relevantes en grabaciones de vigilancia o domótica.
- Análisis de contenido multilingüe: la detección automática de idioma y el soporte de cinco lenguas facilitan el procesamiento de archivos de audio sin conocer de antemano el idioma.
- Integración en flujos de automatización: la guía de n8n permite conectar un servidor FunASR local con nodos HTTP para descargar transcripciones en flujos internos autoalojados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 0,9 GB.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en CPU y GPU de gama media según la model card.
- Cabe en GPU de consumo: sí, según la model card se ejecuta en CPU y en «CPU» para clips de hasta 30 segundos sin cuota de GPU; no se especifican modelos concretos de GPU.
- Opciones de despliegue: FunASR (`AutoModel`), servidor HTTP con FastAPI, runtime llama.cpp con variante GGUF (SenseVoiceSmall-GGUF), y flujos con n8n.
- Latencia y throughput estimados: no disponible; la arquitectura no autorregresiva está orientada a tiempo real.
- Funcionamiento offline: posible tras descargar los pesos (~940 MB la primera vez) con `hf download FunAudioLLM/SenseVoiceSmall --local-dir`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall | no disponible | no disponible | zh, en, ja, ko, yue | FunASR Model License v1.1 (uso comercial permitido) | Hugging Face, ModelScope, GitHub |
| Whisper (OpenAI) | no disponible en esta ficha | no disponible | multilingüe | MIT (según conocimiento general, no verificada aquí) | Hugging Face, OpenAI |
| FSMN-VAD | no disponible | no disponible | no disponible | no disponible | ModelScope / FunASR |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks ni de parámetros, por lo que no es posible cuantificar su precisión frente a alternativas.
- La licencia FunASR Model License v1.1 exige atribución al autor y conservar el nombre SenseVoiceSmall; el uso comercial está permitido pero con condiciones.
- Las emociones detectadas deben tratarse como estimaciones; no se documenta su fiabilidad por idioma.
- La model card no especifica sesgos conocidos, risk de alucinación ni limitaciones de contexto, pero al ser un modelo ASR no autorregresivo, la salida está restringida a la transcripción del audio.
- Para audio de más de 30 segundos es necesario segmentar con FSMN-VAD u otro detector de actividad de voz.
- No se ha documentado el comportamiento en idiomas distintos de los cinco soportados; se recomienda validar antes de usar en producción con otras lenguas.
- La cuantización disponible en el repositorio oficial no está documentada; la variante GGUF proviene de un repositorio aparte (SenseVoiceSmall-GGUF).

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Variante GGUF: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF
- GitHub del proyecto: https://github.com/QwenAudio/SenseVoice
- Licencia: https://github.com/QwenAudio/SenseVoice/blob/995f3f014d60436dd3f0272b1cad4daa6a46d35c/MODEL_LICENSE.md
- Demo en CPU: https://huggingface.co/spaces/FunAudioLLM/SenseVoice
- Demo web: https://funaudiollm-sensevoice-web.static.hf.space/
- Demo de subtítulos: https://funaudiollm-sensevoice-web.static.hf.space/?demo=video
- Demo estéreo: https://funaudiollm-sensevoice-web.static.hf.space/?demo=stereo
- Demo de emoción: https://huggingface.co/spaces/FunAudioLLM/SenseVoice?demo=emotion
- Vídeo demo offline: https://www.funasr.com/downloads/sensevoice/1a8d6c268544/transcribe-and-save.mp4
- ZIP demo offline: https://www.funasr.com/en/docs/sensevoice-offline.html
- Guía de autoalojamiento web: https://github.com/QwenAudio/SenseVoice/blob/main/web/README.md
- Despliegue con FastAPI: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#deployment-with-fastapi
- Fine-tuning: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#finetune
- Guía llama.cpp: https://www.funasr.com/en/deploy/llama-cpp.html
- Servidor de subtítulos en vivo: https://github.com/QwenAudio/SenseVoice/tree/main/runtime/llama.cpp/sensevoice-server#try-live-captions-on-cpu
- Guía n8n: https://modelscope.github.io/FunASR/workflows.html#n8n-http-request-node
- FunASR: https://github.com/modelscope/FunASR
- Ejemplos de audio: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/blob/main/example/en.mp3
