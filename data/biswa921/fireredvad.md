# biswa921/FireRedVAD

## Resumen

FireRedVAD es un sistema de deteccion de actividad de voz (VAD) y deteccion de eventos de audio (AED) de grado industrial, presentado como parte del informe tecnico FireRedASR2S (arXiv 2603.10420). El modelo lo desarrolla el equipo FireRedTeam y se distribuye bajo licencia Apache 2.0. Resuelve la segmentacion fiable de voz frente a silencio y frente a otros eventos sonoros (canto y musica), tanto en modo no streaming como en streaming.

La pieza publicada en el repositorio `biswa921/FireRedVAD` esta etiquetada como pipeline `voice-activity-detection` y declara soporte para ingles y chino, con deteccion de voz, canto y musica en mas de 100 idiomas segun la model card. Su relevancia actual reside en el margen frente a soluciones de referencia: obtiene 97,57 % de F1 en el benchmark multilingue FLEURS-VAD-102, frente al 95,95 % de Silero-VAD y el 95,19 % de TEN-VAD.

El modelo esta orientado a audio de 16 kHz, 16 bits, mono PCM, y se integra en pipelines de reconocimiento automatico del habla (ASR) como etapa previa de segmentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFSMN (Deep Feedforward Sequential Memory Network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas; `chunk_max_frame` configurable, por defecto 30000 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles y chino declarados; deteccion de voz, canto y musica en mas de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo de Hugging Face aparece con tamano de 0.0 GB) |

## Arquitectura y entrenamiento

FireRedVAD se basa en una arquitectura DFSMN (Deep Feedforward Sequential Memory Network) adaptada a la deteccion de actividad de voz y de eventos de audio, con variantes para inferencia no streaming (VAD), streaming (Stream-VAD) y deteccion de eventos (AED). El diseno permite procesar audio en flujo continuo con parametros de segmentacion configurables: `smooth_window_size`, `speech_threshold`, `min_speech_frame`, `min_silence_frame`, `merge_silence_frame`, `extend_speech_frame` y `chunk_max_frame`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realiza sobre FLEURS-VAD-102, un conjunto de 9.443 ficheros de audio anotados manualmente con etiquetas binarias de VAD (voz = 1, silencio = 0), seleccionando aproximadamente 100 audios por idioma del conjunto de test de FLEURS. Los pesos y el codigo de inferencia se publicaron el 3 de marzo de 2026.

## Capacidades

- Deteccion de actividad de voz en modo no streaming con puntuaciones de probabilidad por frame.
- Deteccion de actividad de voz en modo streaming, con latencia controlada por frame y parametros de padding y silencio.
- Deteccion de eventos de audio (AED) en modo no streaming, con umbrales independientes para voz, canto y musica.
- Segmentacion con marcas temporales (`timestamps`) y exportacion a formato TextGrid.
- Separacion de voz, canto y musica en audio de 16 kHz mono.
- Soporte multilingue declarado: ingles y chino en la ficha; deteccion de voz, canto y musica en mas de 100 idiomas segun la model card.
- Interfaz de linea de comandos (`vad.py`, `stream_vad.py`, `aed.py`) y API de Python (`FireRedVad`, `FireRedStreamVad`).
- No dispone de generacion de texto, razonamiento, vision, tool calling ni capacidades de agente.

## Casos de uso

- Segmentacion previa a ASR en pipelines de transcripcion: el detector marca los tramos de voz con marcas temporales, de modo que el motor ASR solo procesa audio con habla y se reduce el coste de computo en silencios largos.
- Atencion al cliente automatizada en tiempo real: la variante streaming permite cortar la captura cuando el usuario deja de hablar, con parametros de `min_silence_frame` y `pad_start_frame` ajustables para dialogos de varios turnos.
- Moderacion de audio en plataformas UGC: la AED con umbrales separados para voz, canto y musica permite clasificar clips y enrutar cada categoria a una politica distinta.
- Transcripcion de reuniones y grabaciones largas: el modo no streaming procesa ficheros extensos por bloques de hasta 30000 frames y exporta TextGrid para revision manual de los segmentos.
- Deteccion de silencios en sistemas de telefonia y VoIP: con 2,69 % de tasa de falsos positivos en FLEURS-VAD-102, el detector se puede usar para colgar llamadas inactivas o activar la grabacion solo cuando hay voz.
- Etiquetado y curacion de datasets de audio multilingues: el modelo sirve para filtrar silencios y segmentar audios de 100 o mas idiomas antes de entrenar otros modelos de habla.
- Distribucion de audio en documentos multimedia: la exportacion a TextGrid permite generar subtitulos y capitulos alineados con los tramos detectados.

## Benchmarks y rendimiento

Evaluacion sobre FLEURS-VAD-102 (9.443 audios, 102 idiomas, etiquetas binarias manuales):

| Metrica | FireRedVAD | Silero-VAD | TEN-VAD | FunASR-VAD | WebRTC-VAD |
|---|---|---|---|---|---|
| AUC-ROC (mayor es mejor) | **99,60** | 97,99 | 97,81 | no disponible | no disponible |
| F1 score (mayor es mejor) | **97,57** | 95,95 | 95,19 | 90,91 | 52,30 |
| False Alarm Rate (menor es mejor) | **2,69** | 9,41 | 15,47 | 44,03 | 2,83 |
| Miss Rate (menor es mejor) | 3,62 | 3,95 | 2,95 | 0,42 | 64,15 |

La model card senala que FunASR-VAD obtiene una tasa de omision muy baja (0,42 %) a costa de una tasa de falsos positivos del 44,03 %, lo que indica sobreprediccion de segmentos de voz. FireRedVAD es la unica solucion con F1 por encima del 97 % en esta comparativa. No hay resultados publicados para otras tareas (por ejemplo, benchmarks de AED o de streaming) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no indica numero de parametros ni consumo de memoria; los ejemplos de uso se ejecutan con `--use_gpu 0` (CPU) sin advertencia de requisito de GPU.
- GPU recomendadas: no disponible. Existen banderas `--use_gpu` en `vad.py`, `stream_vad.py` y `aed.py`, pero no se documenta que modelos de GPU se han probado.
- GPU de consumo: no se puede confirmar; al tratarse de una arquitectura DFSMN orientada a inferencia sobre audio, no hay datos de referencia publicados.
- Opciones de despliegue: paquete de Python `fireredvad` con API `FireRedVad` y `FireRedStreamVad`, scripts `vad.py`, `stream_vad.py` y `aed.py`, entorno conda con Python 3.10, dependencias en `requirements.txt` y ffmpeg para conversion a 16 kHz 16 bits mono PCM. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo streaming existe pero no se publican mediciones de latencia por chunk ni de tiempo real factor (RTF).
- Descarga de pesos: por Hugging Face (`FireRedTeam/FireRedVAD`) o ModelScope (`xukaituo/FireRedVAD`).

## Comparativa con modelos similares

| Aspecto | FireRedVAD | Silero-VAD | TEN-VAD | WebRTC-VAD |
|---|---|---|---|---|
| Tarea | VAD no streaming/streaming y AED | VAD | VAD | VAD |
| Idiomas | en, zh declarados; mas de 100 en deteccion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| F1 en FLEURS-VAD-102 | 97,57 | 95,95 | 95,19 | 52,30 |
| AUC-ROC | 99,60 | 97,99 | 97,81 | no disponible |
| False Alarm Rate | 2,69 | 9,41 | 15,47 | 2,83 |
| Licencia | Apache 2.0 | Apache 2.0 (no confirmada en la informacion) | no disponible | BSD (no confirmada en la informacion) |
| Deteccion de canto y musica | si | no disponible | no disponible | no |
| Disponibilidad | Hugging Face, ModelScope, GitHub | GitHub, PyPI | GitHub | GitHub, PyPI |

## Limitaciones y advertencias

- El repositorio `biswa921/FireRedVAD` aparece con 0 descargas, 0 likes y un tamano de 0.0 GB; el codigo y los pesos oficiales se distribuyen en `FireRedTeam/FireRedVAD` y `xukaituo/FireRedVAD`, no en esta copia. Conviene verificar el enlace oficial antes de usarlo en produccion.
- La model card no documenta numero de parametros, datos de entrenamiento, sesgos ni rendimiento fuera del dominio FLEURS-VAD-102.
- Las tasas de omision y falsos positivos dependen de los umbrales (`speech_threshold`, `min_speech_frame`, `min_silence_frame`); con umbrales por defecto el Miss Rate es 3,62 %, superior al de TEN-VAD y al de FunASR-VAD, y puede afectar a pipelines ASR que necesiten recuperar todo el habla.
- El formato de entrada es fijo: 16 kHz, 16 bits, mono PCM; hay que remuestrear el audio con ffmpeg antes de la inferencia.
- El benchmark publicado es exclusivamente de VAD no streaming; no hay cifras de calidad para la variante streaming ni para la deteccion de eventos de audio.
- La licencia Apache 2.0 permite uso comercial con atribucion y conservacion de avisos de licencia; no se recogen condiciones adicionales en la model card.
- No se publica informacion sobre alucinacion de segmentos ni sobre comportamiento con audio no vocal (ruido de fondo intenso, musica superpuesta a voz): el AED con umbrales separados es la unica herramienta documentada para ese caso.
- El conjunto de evaluacion FLEURS-VAD-102 todavia no esta publicado ("coming soon" en la model card), por lo que la comparativa no es reproducible de momento.

## Enlaces

- Hugging Face (copia del autor): https://huggingface.co/biswa921/FireRedVAD
- Hugging Face (repositorio oficial): https://huggingface.co/FireRedTeam/FireRedVAD
- Paper: https://huggingface.co/papers/2603.10420
- arXiv: https://arxiv.org/abs/2603.10420
- Codigo: https://github.com/FireRedTeam/FireRedVAD
- FireRedASR2S: https://github.com/FireRedTeam/FireRedASR2S
- ModelScope: https://www.modelscope.cn/models/xukaituo/FireRedVAD
- Silero-VAD: https://github.com/snakers4/silero-vad
- TEN-VAD: https://github.com/TEN-framework/ten-vad
- FunASR-VAD: https://modelscope.cn/models/iic/speech_fsmn_vad_zh-cn-16k-common-pytorch
- WebRTC-VAD: https://github.com/wiseman/py-webrtcvad
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
