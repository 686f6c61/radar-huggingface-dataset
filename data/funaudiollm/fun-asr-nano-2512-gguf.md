# FunAudioLLM/Fun-ASR-Nano-2512-GGUF

## Resumen

Fun-ASR-Nano-2512-GGUF es la distribucion en formato GGUF del modelo de reconocimiento automatico del habla Fun-ASR-Nano-2512, desarrollado por FunAudioLLM (el equipo de audio de Qwen/Alibaba). El modelo original vive en `FunAudioLLM/Fun-ASR-Nano-2512-hf` y esta version esta empaquetada para el runtime `audio.cpp`, una alternativa ligera a llama.cpp orientada a modelos de audio que permite ejecutar transcripcion offline en CPU y GPU.

El modelo resuelve transcripcion de voz offline multilingue a partir de ficheros WAV, sin necesidad de servicios en la nube. Su relevancia practica esta en el tamano: el fichero Q8_0 ocupa 1,045,334,432 bytes (aproximadamente 1,05 GB) y el F16 1,675,708,832 bytes (aproximadamente 1,68 GB), lo que lo hace viable en portatiles y equipos de sobremesa sin GPU dedicada. Cada GGUF embebe configuracion del modelo, configuracion del procesador, tokenizer, chat template y la especificacion del paquete de modelo de audio.cpp.

El repositorio acumula 66.879 descargas y 12 likes, con un tamano total de 2,7 GB. La licencia es la FunASR Model Open Source License Agreement v1.1, que debe revisarse antes de uso comercial o redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de ASR con encoder, adaptador y decoder; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible (no se indica el numero de parametros; el peso F16 es de 1,68 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | multilingue (la model card no enumera los idiomas concretos) |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1) |
| Formato de pesos | GGUF (generado con `audiocpp_gguf`), con checkpoint original en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un sistema de ASR compuesto por encoder, adaptador y decoder: en CUDA, audio.cpp mantiene los pesos del encoder y del adaptador en Q8_0 nativo y carga los pesos del decoder en BF16 por defecto para obtener logits estables, con la opcion de sesion `fun_asr_nano.decoder_weight_type` para sobrescribir ese comportamiento. No se publican detalles sobre el tipo de backbone (transformer, convolucional o hibrido), el numero de capas ni las dimensiones internas.

Tampoco se documentan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card se centra en el proceso de conversion y despliegue: los GGUF se generaron con el conversor `audiocpp_gguf` a partir del checkpoint `model.safetensors` fijado a la revision `854d88f94205cd17d2afdb24332130d86fbe654a`, y ambos formatos se validaron con `audiocpp_gguf --inspect` y con transcripcion completa de audio de referencia en CPU y en NVIDIA H100 con CUDA.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline sobre ficheros WAV, con la tarea `--task asr` y la familia `--family fun_asr_nano`.
- Soporte multilingue declarado en las etiquetas del repositorio; la model card incluye ejemplos en mandarin.
- Salida de texto plano a fichero mediante `--text-out`.
- Ejecucion en backend CPU y backend CUDA.
- Inferencia en Apple silicon con audio.cpp v0.9.9 y backend CPU (ejemplo verificado en la model card).
- No expone salida en streaming ni marcas de tiempo (timestamps) segun la model card.
- No se documentan capacidades de traduccion, diarizacion de hablantes, deteccion de emociones ni tool calling.

## Casos de uso

- Transcripcion de reuniones en equipos sin GPU: con el fichero Q8_0 de 1,05 GB y `audiocpp_cli --backend cpu`, un portatil puede transcribir grabaciones WAV sin conexion a internet ni coste por API.
- Subtitulado offline de material audiovisual: el flujo recomendado es convertir el audio con FFmpeg a 16 kHz mono (`ffmpeg -i zh.mp3 -ar 16000 -ac 1 zh.wav`) y transcribir con `audiocpp_cli`; para SRT se indica la ruta alternativa `llama-funasr-cli` con encoder y decoder separados del repositorio `Fun-ASR-Nano-GGUF`.
- Procesamiento por lotes en servidores con GPU: en CUDA el modelo mantiene encoder y adaptador en Q8_0 y el decoder en BF16, lo que permite encadenar transcripciones de muchos ficheros en un H100 sin degradar la estabilidad de los logits.
- Aplicaciones de escritorio y edge con audio.cpp: al ser un unico fichero GGUF autocontenido (configuracion, processor, tokenizer y chat template embebidos), se integra en binarios nativos distribuibles sin dependencias de Python.
- Archivado y busqueda de grabaciones historicas: transcripcion local de un fondo de audio para indexar contenido, evitando enviar material sensible a servicios externos.
- Validacion de pipelines de ASR en CI: los SHA256 publicados de ambos ficheros permiten fijar artefactos reproducibles y comprobar que la transcripcion de un WAV de referencia coincide con la salida esperada.
- Demos y prototipado rapido: el Space `FunAudioLLM/Fun-ASR-Nano` permite probar el checkpoint original en el navegador antes de descargar 1,05 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comparaciones cualitativas de transcripcion sobre dos clips concretos:

| Ruta de inferencia | Transcripcion del clip `zh.mp3` |
|---|---|
| Q8_0 en Apple silicon, audio.cpp v0.9.9 | 开饭时间早上九点至下午五点。 |
| Space de Fun-ASR-Nano, chino seleccionado | 开饭时间：早上九点至下午五点。 |

Como referencia adicional, sobre el clip `sample.wav` de SenseVoice en Apple silicon con backend CPU y audio.cpp v0.9.9, la salida guardada fue: 我想问我在滨海新区有房.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,05 GB para Q8_0 y aproximadamente 1,68 GB para F16, segun el tamano de los ficheros publicados; en CUDA el decoder se carga en BF16, por lo que el consumo real sera algo superior al del fichero Q8_0.
- GPU recomendadas: la model card cita validacion en NVIDIA H100 con CUDA; no se especifican otros modelos de GPU.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo, aunque el tamano del fichero Q8_0 (1,05 GB) queda muy por debajo de la VRAM de cualquier GPU de consumo moderna.
- CPU: ejecucion verificada en Apple silicon con backend CPU; no se detallan requisitos minimos de CPU ni de memoria del sistema.
- Opciones de despliegue: `audiocpp_cli` (audio.cpp) con backend CPU o CUDA, y `llama-funasr-cli` con el runtime FunASR usando encoder y decoder separados. Existen binarios precompilados en las releases de audio.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512-GGUF | no disponible | no disponible | funasr-model-license-1.1 | GGUF (Q8_0, F16) | ASR offline multilingue, runtime audio.cpp |
| Fun-ASR-Nano-2512-hf | no disponible | no disponible | funasr-model-license-1.1 | safetensors | Checkpoint original del que derivan estos GGUF |
| Fun-ASR-Nano-GGUF (encoder/decoder separados) | no disponible | no disponible | no disponible | GGUF | Variante para `llama-funasr-cli`, con soporte de subtitulos SRT |

## Limitaciones y advertencias

- La model card indica explicitamente que Fun-ASR-Nano solo ofrece ASR offline multilingue: no expone salida en streaming ni timestamps.
- La entrada se documenta para ficheros WAV; en el ejemplo se recomienda remuestrear a 16 kHz mono con FFmpeg, pero no se detallan otros formatos admitidos.
- No se enumeran los idiomas soportados; las etiquetas indican "multilingual" pero los ejemplos publicados son en mandarin, por lo que el rendimiento en castellano no esta verificado en la informacion disponible.
- No hay datos publicados de sesgos, tasa de alucinacion ni calidad por dominio (ruido, acentos, solapamiento de hablantes).
- La licencia FunASR Model Open Source License Agreement v1.1 es una licencia propia con condiciones adicionales; debe revisarse antes de uso comercial o redistribucion de los pesos.
- En CUDA, el decoder se carga en BF16 por defecto para estabilidad de logits, lo que incrementa el consumo respecto al tamano del fichero Q8_0; cambiar `fun_asr_nano.decoder_weight_type` puede afectar a la calidad de la salida.
- El repositorio depende de la version de audio.cpp: el ejemplo verificado usa v0.9.9; versiones distintas pueden cambiar el comportamiento.
- El repositorio ocupa 2,7 GB, aunque solo es necesario descargar uno de los dos ficheros GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-GGUF
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-hf
- Space de demostracion: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Releases de audio.cpp: https://github.com/0xShug0/audio.cpp/releases
- Guia de audio.cpp para Fun-ASR-Nano: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/fun_asr_nano.md
- Guia de despliegue en CPU y GPU: https://www.funasr.com/en/deploy/audio-cpp.html
- Guia de despliegue en chino: https://www.funasr.com/deploy/audio-cpp.html
- Variante encoder/decoder separados: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- Fichero Q8_0: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-GGUF/resolve/ce72677f84900f0dc57f498ace253bfb3c9155b6/fun-asr-nano-2512-q8_0.gguf
- Audio de ejemplo en mandarin: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512/resolve/ed5c98c5b042d340472622e03ae56e40ff752bb2/example/zh.mp3
- Audio de ejemplo de SenseVoice: https://raw.githubusercontent.com/QwenAudio/SenseVoice/253be9f4d23d33b515931baf7b6ea57540577c55/runtime/llama.cpp/tests/sample.wav
