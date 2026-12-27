# FunAudioLLM/SenseVoiceSmall-GGUF

## Resumen

SenseVoiceSmall-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla SenseVoiceSmall, desarrollado por FunAudioLLM (equipo de FunASR en Alibaba Group). El modelo resuelve la transcripcion de voz a texto en CPU, sin necesidad de Python, mediante un runtime C++ basado en llama.cpp que tambien permite generar subtitulos con marcas de tiempo (formato SRT) y deteccion de actividad de voz (VAD).

El checkpoint original tiene aproximadamente 234 millones de parametros y esta pensado para transcripcion en chino y en ingles. Esta publicacion aporta los pesos convertidos a GGUF en tres precisiones (Q8, F16 y FP32), lo que facilita el despliegue en entornos sin GPU, incluidos equipos de sobremesa, portatiles y servidores de bajo coste.

Su relevancia actual radica en que democratiza el ASR de calidad en hardware modesto: los pesos Q8 ocupan 254 MB, funcionan con el ejecutable `llama-funasr-sensevoice` y permiten transcripcion offline, subtitulado y transcripcion en directo mediante un servidor WebSocket, todo bajo licencia Apache 2.0 con uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo ASR de SenseVoice; runtime llama.cpp/GGUF) |
| Parametros totales | 233.999.728 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (254 MB), F16 (470 MB), FP32/full precision (936 MB) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original SenseVoiceSmall: no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los tags de la publicacion indican que se trata de un modelo de reconocimiento automatico del habla (ASR) asociado al ecosistema FunASR, convertido a GGUF para su ejecucion con llama.cpp.

La innovacion tecnica relevante de esta publicacion es la conversion de los pesos a GGUF y la integracion con el runtime C++ de SenseVoice en llama.cpp, que permite inferencia en CPU sin dependencias de Python. El modelo admite etiquetas especiales de salida (idioma, emocion y tipo de evento acustico) y se combina con un detector de actividad de voz externo (fsmn-vad-GGUF) para segmentar el audio y generar subtitulos sincronizados.

## Capacidades

- Transcripcion de voz a texto en chino e ingles.
- Generacion de subtitulos con marcas de tiempo en formato SRT.
- Deteccion de segmentos de habla mediante VAD externo (fsmn-vad.gguf).
- Etiquetado opcional de idioma, emocion y eventos acusticos (mediante `--keep-tags`; la salida incluye etiquetas think de idioma, emocion y tipo de evento).
- Ejecucion en CPU sin Python, mediante ejecutables precompilados de FunASR/llama.cpp.
- Transcripcion en directo mediante servidor WebSocket y demo de navegador local.
- Soporte de multiples precisiones de pesos para ajustar consumo de memoria y calidad.

## Casos de uso

- Subtitulado automatico de videos y podcasts: el modelo puede procesar un WAV y generar un fichero SRT con marcas de inicio y fin de cada segmento, gracias a la integracion con el VAD.
- Transcripcion offline en entornos sin GPU: al ejecutarse en CPU con pesos Q8 de 254 MB, es adecuado para portatiles, estaciones de trabajo modestas y servidores sin acelerador.
- Transcripcion en directo de reuniones o clases: el servidor WebSocket incluido permite enviar audio en streaming desde un microfono o navegador y obtener transcripcion en tiempo real.
- Analisis de emocion y eventos en llamadas: las etiquetas de emocion y tipo de evento permiten clasificar llamadas de atencion al cliente por estado de animo o ruido de fondo.
- Archivado y busqueda de audio: transcripcion masiva de grabaciones en chino o ingles para indexar contenido y hacerlo buscable por texto.
- Integracion en aplicaciones de escritorio: el binario `llama-funasr-sensevoice` puede invocarse desde cualquier lenguaje mediante procesos, facilitando su inclusion en apps nativas sin Python.
- Prototipado rapido en investigacion: los tres formatos de peso permiten comparar precision y consumo de memoria en el mismo flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un benchmark de CPU sobre 184 clips en mandarin en el repositorio GitHub del runtime, pero no incluye los numeros en esta publicacion.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo esta disenado para inferencia en CPU. El consumo en RAM depende de la precision: aproximadamente 254 MB (Q8), 470 MB (F16) y 936 MB (full precision), mas el VAD y los buffers de audio.
- GPU recomendadas: no disponibles; el objetivo principal es CPU.
- Cabe en GPU consumer: no hay datos publicados sobre despliegue en GPU consumer, al estar orientado a CPU.
- Opciones de despliegue: ejecutables FunASR/llama.cpp (`llama-funasr-sensevoice`), servidor WebSocket de SenseVoice para transcripcion en directo, y runtime llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; el ejemplo documentado sobre Apple Silicon con v0.2.6 transcribe un clip de seis segundos correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| SenseVoiceSmall-GGUF | ~234 M | zh, en | No disponible | Apache 2.0 | GGUF |
| SenseVoiceSmall (original) | ~234 M | zh, en | No disponible | Apache 2.0 | Checkpoint FunASR (Python) |
| Whisper (variantes pequenas) | No disponible en esta busqueda | Multilingue | No disponible | MIT | GGUF en otras publicaciones |
| fsmn-vad-GGUF (VAD complementario) | No disponible | No aplica | No disponible | No disponible | GGUF |

El original SenseVoiceSmall ofrece el mismo modelo en formato de checkpoint para Python; la version GGUF anade ejecucion sin Python y cuantizacion. No se dispone de datos comparativos de rendimiento frente a Whisper u otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre chino e ingles; no se garantiza el rendimiento en otros idiomas.
- No se han publicado datos de sesgos, tasas de alucinacion ni errores medidos en esta publicacion.
- La precision y calidad de la transcripcion dependen de la precision del GGUF elegido (Q8 frente a F16 o FP32).
- La licencia Apache 2.0 del modelo original permite uso comercial, pero el runtime y el modelo VAD externo tienen sus propias condiciones que deben revisarse.
- El etiquetado de emocion y eventos puede no ser fiable en audio con ruido o hablantes no nativos.
- La informacion sobre arquitectura interna, longitud de contexto y benchmarks es limitada en esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF
- Modelo original SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Detector de voz (VAD) GGUF: https://huggingface.co/FunAudioLLM/fsmn-vad-GGUF
- Repositorio SenseVoice en GitHub: https://github.com/QwenAudio/SenseVoice
- Runtime llama.cpp de SenseVoice: https://github.com/QwenAudio/SenseVoice/tree/main/runtime/llama.cpp
- Guia de CPU: https://www.funasr.com/en/llama-cpp.html#sensevoice-cpu
- Documentacion de licencia y uso comercial: https://github.com/QwenAudio/SenseVoice/blob/995f3f014d60436dd3f0272b1cad4daa6a46d35c/MODEL_LICENSE.md
- Benchmarks de CPU: https://github.com/QwenAudio/SenseVoice/blob/main/runtime/llama.cpp/BENCHMARKS.md
