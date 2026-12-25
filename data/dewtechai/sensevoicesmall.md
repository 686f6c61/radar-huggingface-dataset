# DewTechAI/SenseVoiceSmall

## Resumen

SenseVoiceSmall es un modelo de reconocimiento automático del habla (ASR) no autorregresivo con capacidades adicionales de detección de emociones y eventos de audio. El checkpoint, publicado en el repositorio DewTechAI/SenseVoiceSmall (que referencia el modelo original SenseVoiceSmall de FunAudioLLM), está diseñado para transcripción multilingüe en cinco idiomas: chino mandarín, inglés, japonés, coreano y cantonés.

La principal característica que lo distingue es su arquitectura no autorregresiva, que permite inferencia en tiempo real con latencia reducida en comparación con modelos autorregresivos como Whisper, pudiendo ejecutarse en CPU sin GPU dedicada. Además de transcribir texto, el modelo etiqueta emociones y eventos sonoros en la misma pasada, lo que reduce la necesidad de pipelines separados.

Su relevancia actual radica en la combinación de un tamaño compacto (el repositorio ocupa unos 0.9 GB, con descarga de pesos de aproximadamente 940 MB), licencia que permite uso comercial con condiciones y soporte para ejecución local en CPU, lo que lo posiciona como una alternativa práctica a Whisper para despliegues en dispositivos o servidores sin aceleración GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva (non-autoregressive); detalles especificos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Disponible version GGUF (rama SenseVoiceSmall-GGUF referenciada); cuantizaciones disponibles no detalladas |
| Idiomas soportados | Chino mandarin (zh), ingles (en), japones (ja), coreano (ko), cantones (yue), multilingue |
| Licencia | FunASR Model License v1.1 (uso comercial permitido con condiciones) |
| Formato de pesos | No disponible (libreria funasr; version GGUF referenciada aparte) |

## Arquitectura y entrenamiento

SenseVoiceSmall emplea una arquitectura no autorregresiva, lo que evita el bucle de decodificacion token a token caracteristico de los modelos ASR autorregresivos. La libreria asociada es FunASR, y el modelo se distribuye a traves de ella. El modelo produce directamente transcripciones y etiquetas de emociones y eventos de audio, eliminando la necesidad de una segunda pasada o de modelos auxiliares para estas tareas.

No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. Si se menciona que el modelo retorna etiquetas internas con formato especial (por ejemplo, etiquetas de idioma y etiquetas de emocion) que deben procesarse con la funcion `rich_transcription_postprocess` para obtener texto limpio.

## Capacidades

- Reconocimiento automatico del habla multilingue en zh, en, ja, ko y yue, con deteccion automatica de idioma (`language="auto"`).
- Deteccion de emociones en la senal de audio, integrada en la salida del modelo (etiquetas de emocion).
- Deteccion de eventos de audio (audio-event-detection) en la misma pasada de inferencia.
- Modo no autorregresivo que permite inferencia en tiempo real con baja latencia.
- Soporte de ejecucion en CPU sin requerir GPU.
- Exportacion de transcripciones con marcas de tiempo para generar subtitulos en formato SRT y WebVTT (via `output_timestamp=True` y herramientas auxiliares).
- Soporte de entrada de audio como archivo o como array NumPy de forma de onda normalizada float32.
- Integracion con la libreria FunASR y soporte de despliegue mediante servidor HTTP local (FastAPI) y binario independiente via GGUF/llama.cpp.
- Opcion de suprimir las etiquetas de emocion desconocida (`ban_emo_unk=True`) para limpiar la salida.

## Casos de uso

- Transcripcion en tiempo real de reuniones: el modelo procesa audio en CPU con latencia reducida gracias a su arquitectura no autorregresiva, y la salida con marcas de tiempo permite generar actas o subtitulos mientras transcurre la reunion.
- Generacion de subtitulos para video multilingue: con el soporte de exportacion a SRT y WebVTT y la deteccion automatica de idioma, puede integrarse en pipelines de postproduccion para videos en chino, ingles, japones, coreano o cantonés.
- Atencion al cliente se analitica: la deteccion de emociones integrada permite clasificar llamadas por tono emocional, habilitando analisis de satisfaccion del cliente a partir de las grabaciones sin modelos adicionales.
- Monitoreo de eventos de audio en entornos industriales o domésticos: la capacidad de audio-event-detection permite detectar sonidos relevantes (alarmas, roturas, anomalias) junto con la transcripcion de voz en el mismo modelo, reduciendo el numero de componentes del sistema.
- Asistentes de voz en dispositivos sin GPU: al poder ejecutarse en CPU, es adecuado para dispositivos edge (Raspberry Pi, mini-PCs) en los que se necesita transcripcion de comandos de voz multilingues.
- Sistemas de transcripcion local con privacidad: al poder ejecutarse localmente con el servidor HTTP de FastAPI o con llama.cpp/GGUF, permite procesar audio confidencial sin enviarlo a servicios externos.
- Analisis de contenido de llamadas o podcasts: la combinacion de transcripcion, emociones y timestamps facilita la indexacion y busqueda de contenido audio en plataformas de medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Descarga de pesos de aproximadamente 940 MB; repositorio de 0.9 GB.
- Ejecucion en CPU verificada: el ejemplo de la model card funciona en CPU sin cuota de GPU para clips de hasta 30 segundos.
- GPU recomendadas: no especificadas en la informacion disponible; al ser un modelo orientado a inferencia en CPU y tiempo real, no requiere GPU dedicada.
- Cab en consumer GPU: si, el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer o incluso en CPU; no se detallan modelos concretos como RTX 4090 o A100 porque no son requisito.
- Opciones de despliegue: FunASR (Python), servidor HTTP con FastAPI, binario independiente via GGUF/llama.cpp, servidor de subtitulos en vivo basado en llama.cpp/sensevoice-server.
- Latencia y throughput: no se proporcionan cifras concretas; se indica que es apto para tiempo real y procesamiento de clips de hasta 30 segundos en CPU.
- Requisito de entorno: Python 3.12 (o 3.10-3.12 para la herramienta de exportacion de subtitulos), PyTorch y TorchAudio compatibles con el dispositivo, libreria funasr.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall (este) | No disponible | No disponible | zh, en, ja, ko, yue | FunASR Model License v1.1 (uso comercial permitido con condiciones) | Hugging Face + FunASR + GGUF |
| Whisper (OpenAI) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Multilingue amplio | MIT | Hugging Face + OpenAI |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se ha podido identificar Whisper como alternativa de la misma categoria (ASR multilingue) a partir de la etiqueta "whisper-alternative" y la comparativa mencionada en la documentacion; los datos concretos de parametros y contexto de los modelos comparables no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo soporta cinco idiomas (zh, en, ja, ko, yue); no cubre el castellano ni otros idiomas europeos.
- La salida cruda contiene etiquetas internas (idioma, emocion, eventos) que deben postprocesarse con `rich_transcription_postprocess` para obtener texto limpio; no consumir la salida sin procesar en produccion.
- Cuando el modelo no puede asignar una emocion concreta devuelve la etiqueta `<|EMO_UNKNOWN|>` (etiqueta de emocion desconocida); suprimirla con `ban_emo_unk=True` no mejora la fiabilidad de las etiquetas restantes.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero al ser un modelo ASR no autorregresivo conviene validar su salida en dominios ruidosos o acentos no representados en el entrenamiento.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: la FunASR Model License v1.1 permite uso comercial, ejecucion en dispositivos o servidores, redistribucion de pesos originales o convertidos y mantener privados los pesos afinados, pero exige dar credito al origen y autores y conservar el nombre SenseVoiceSmall.
- Limites de contexto: no se especifica una duracion maxima; los ejemplos de la documentacion usan clips de hasta 30 segundos en CPU, y para audio mas largo se recomienda segmentar.
- El repositorio DewTechAI/SenseVoiceSmall es una copia/redistribucion del modelo original FunAudioLLM/SenseVoiceSmall; conviene verificar la procedencia y la integridad de los pesos antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre este checkpoint concreto.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/DewTechAI/SenseVoiceSmall
- Hugging Face (modelo original): https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Spaces demo: https://huggingface.co/spaces/FunAudioLLM/SenseVoice
- Repositorio GitHub SenseVoice: https://github.com/QwenAudio/SenseVoice
- Licencia: https://github.com/QwenAudio/SenseVoice/blob/995f3f014d60436dd3f0272b1cad4daa6a46d35c/MODEL_LICENSE.md
- Servidor HTTP local (FastAPI): https://github.com/QwenAudio/SenseVoice/blob/main/README.md#deployment-with-fastapi
- Fine-tuning: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#finetune
- FunASR: https://github.com/modelscope/FunASR
- Version GGUF: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF
- Servidor de subtitulos en vivo (llama.cpp): https://github.com/QwenAudio/SenseVoice/tree/main/runtime/llama.cpp/sensevoice-server#try-live-captions-on-cpu
- Descargas de plataforma llama.cpp: https://www.funasr.com/en/deploy/llama-cpp.html
- Script de exportacion de subtitulos: https://github.com/QwenAudio/Qwen-Audio-Jev/blob/003daa857f837f81ad7a2bc460f5dd3f0c6c5bbb/examples/review_transcript.py
- Documentacion de revision de transcripciones: https://github.com/QwenAudio/Qwen-Audio-Jev/blob/main/docs/transcript-review.md
