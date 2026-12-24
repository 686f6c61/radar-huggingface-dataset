# FunAudioLLM/SenseVoiceSmall

## Resumen
SenseVoiceSmall es un modelo de reconocimiento automatico del habla (ASR) desarrollado por FunAudioLLM (equipo vinculado a Alibaba/ModelScope) y publicado en julio de 2024. A diferencia de los ASR autoregresivos como Whisper, emplea una arquitectura no autoregresiva que transcribe audio de forma mucho mas rapida manteniendo una precision competitiva.

Su propuesta diferencial es que, ademas de transcribir, realiza simultaneamente deteccion de emociones (etiquetas de emocion como felicidad, tristeza o enfado) y deteccion de eventos sonoros (musica, aplausos, risas, llanto, etc.), todo integrado en la misma pasada de inferencia y con soporte para cinco idiomas: chino mandarin, ingles, cantonés, japones y coreano, con deteccion automatica de idioma.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en CPU (peso del repo en torno a 0,9 GB) para pipelines de voz en tiempo real, transcripcion con marcas de tiempo y exportacion de subtitulos SRT/WebVTT, sin necesidad de GPU ni de licencias propietarias restrictivas mas alla de la licencia personalizada de ModelScope/FunASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autoregresiva (encoder de reconocimiento de habla de FunASR; no disponible el detalle exacto de capas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de CPU process clips de hasta 30 s; soporta audio corto a medio) |
| Tipos de cuantizacion | No disponible en la model card; existe checkpoint GGUF (SenseVoiceSmall-GGUF) |
| Idiomas soportados | Chino mandarin (zh), ingles (en), cantonés (yue), japones (ja), coreano (ko); deteccion automatica de idioma |
| Licencia | Otra (model-license de ModelScope/FunASR; no replicada integramente en la model card) |
| Formato de pesos | Pesos FunASR (repo 0,9 GB); existe version GGUF para llama.cpp |

## Arquitectura y entrenamiento
El modelo es un ASR no autoregresivo: en lugar de generar la transcripcion token a token de forma secuencial (como hacen Whisper u otros modelos encoder-decoder), predice la salida de forma paralela, lo que reduce la latencia y el coste computacional. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Junto con la transcripcion, el modelo emite etiquetas especiales para idioma (`<|en|>`, etc.), emocion y eventos sonoros, y devuelve la transcripcion enriquecida que posteriormente se procesa con `rich_transcription_postprocess` de FunASR. La model card menciona que el token de emocion desconocida (`<|EMO_UNKNOWN|>`) puede suprimirse con `ban_emo_unk=True`, aunque ello no mejora la fiabilidad de otras etiquetas. La libreria de inferencia es FunASR y se recomienda PyTorch/TorchAudio; existe ademas runtime en llama.cpp para ejecucion en CPU.

## Capacidades
- Reconocimiento automatico del habla en zh, en, yue, ja y ko con deteccion automatica de idioma.
- Reconocimiento de emociones (emotion-recognition).
- Deteccion de eventos sonoros (audio-event-detection): musica, aplausos, risas, llanto, etc.
- Transcripcion con marcas de tiempo (`output_timestamp=True`) para generar SRT/WebVTT.
- Soporte de normalizacion ITN (`use_itn=True`).
- Inferencia en CPU con latencia baja gracias a la arquitectura no autoregresiva.
- Acepta ficheros de audio, arrays NumPy de waveform float32 normalizado, y una variante GGUF ejecutable en llama.cpp.
- No se menciona soporte de tool calling ni de agentes (no aplica en un ASR).

## Casos de uso
- Subtitulado automatico de video: usar `output_timestamp=True` y el script `review_transcript.py` para exportar SRT y WebVTT a partir de una transcripcion enriquecida, sin pesos adicionales.
- Atencion al cliente y analitica de llamadas: transcribir conversaciones y extraer etiquetas de emocion para priorizar tickets enfadados o detectar satisfaccion.
- Transcripcion en tiempo real en CPU: el runtime llama.cpp incluye un servidor de subtitulos en directo que funciona con entrada de microfono o fichero, ideal para demos y despliegues sin GPU.
- Moderacion y analitica de contenido multimedia: detectar risas, aplausos, llanto o musica como etiquetas de evento sobre audio de streaming o podcasts.
- Pipelines de busqueda por voz: indexar grabaciones transcritas y, mediante la tecnica de ejemplo de FunASR (`training_free_kws`), localizar una frase de referencia en grabaciones de otro hablante en CPU sin fine-tuning.
- Documentacion de reuniones multipllingue: transcribir audio en chino, ingles o cantonés con deteccion automatica de idioma para actas y resumenes posteriores.
- Integracion en aplicaciones on-premise: desplegar la API FastAPI del repo (o el binario GGUF) en entornos sin GPU para transcripcion corta (<30 s) en dispositivos de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamaño del repo de pesos: 0,9 GB; el primer arranque de FunASR descarga aproximadamente 940 MB desde Hugging Face.
- Inferencia en CPU: soportada oficialmente; la demo de Hugging Face procesa clips de hasta 30 segundos en CPU sin cuota de GPU.
- GPU recomendadas: no disponible en la informacion proporcionada; dado el tamaño (0,9 GB) cabe sobradamente en GPUs de consumo como RTX 3060/4090, aunque la model card solo ejemplifica CPU.
- Opciones de despliegue: FunASR (libreria Python), servidor HTTP local con FastAPI (según el repo), llama.cpp con el checkpoint GGUF (SenseVoiceSmall-GGUF), y binarios de plataforma documentados en funasr.com.
- Latencia y throughput estimados: no disponibles en la model card; la arquitectura no autoregresiva implica menor latencia que ASR autoregresivos equivalentes, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SenseVoiceSmall | No disponible (repo ~0,9 GB) | No disponible | zh, en, yue, ja, ko | model-license (FunASR) | No autoregresivo, incluye emocion y eventos sonoros |
| Whisper (OpenAI) | No disponible en la model card | No disponible | Multilingue (amplio) | MIT (version open) | Entregable autoregresivo; sin etiquetas de emocion/eventos |
| Otros ASR FunASR | No disponible | No disponible | No disponible | model-license | Misma libreria y ecosistema |

La comparativa con Whisper se fundamenta en que la model card se autodefine como "whisper-alternative"; no se aportan cifras comparativas de calidad ni de latencia en la informacion disponible.

## Limitaciones y advertencias
- La licencia es una licencia personalizada ("model-license") enlazada al repositorio de FunASR; conviene revisar `MODEL_LICENSE` antes de uso comercial.
- El modelo esta orientado a cinco idiomas (zh, en, yue, ja, ko); no cubre el castellano ni europeos occidentales, por lo que no sirve para ASR en espanol.
- La precision de las etiquetas de emocion y de eventos sonoros no esta cuantificada; la propia model card advierte que `<|EMO_UNKNOWN|>` indica ausencia de etiqueta fiable y que suprimirlo no mejora el resto.
- La deteccion de emociones puede ser sesgada según el hablante, el idioma o la calidad del audio; no se describen sesgos conocidos en la informacion disponible.
- Los ejemplos de CPU estan pensados para clips de hasta 30 segundos; para audio largo se requiere troceado y gestión de marcas de tiempo.
- El ejemplo de CPU del espacio de Hugging Face procesa el audio subido en servidores del autor; para grabaciones privadas se recomienda ejecucion local.
- El despliegue con llama.cpp/GGUF esta documentado como alternativa, pero no se detallan limitaciones respecto al modelo original en FunASR.

## Enlaces
- Página oficial en Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Checkpoint GGUF: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF
- Repositorio GitHub SenseVoice: https://github.com/QwenAudio/SenseVoice
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Licencia del modelo: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Demo CPU en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/SenseVoice
- Servidor HTTP FastAPI: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#deployment-with-fastapi
- Fine-tuning: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#finetune
- Servidor de subtitulos en directo (llama.cpp): https://github.com/QwenAudio/SenseVoice/tree/main/runtime/llama.cpp/sensevoice-server#try-live-captions-on-cpu
- Descargas de binarios por plataforma: https://www.funasr.com/en/deploy/llama-cpp.html
- Ejemplo de busqueda de frases (kws): https://github.com/modelscope/FunASR/tree/a0378f999d46222892f57a36878db50d7c5cfee4/examples/training_free_kws
- Script de revision y exportacion de subtitulos: https://github.com/QwenAudio/Qwen-Audio-Jev/blob/003daa857f837f81ad7a2bc460f5dd3f0c6c5bbb/examples/review_transcript.py
- Documentacion de revision de transcripciones: https://github.com/QwenAudio/Qwen-Audio-Jev/blob/main/docs/transcript-review.md#from-sensevoice-to-subtitles
