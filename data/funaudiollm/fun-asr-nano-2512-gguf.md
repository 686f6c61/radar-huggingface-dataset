# FunAudioLLM/Fun-ASR-Nano-2512-GGUF

## Resumen
Fun-ASR-Nano-2512-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla Fun-ASR-Nano-2512, desarrollado por FunAudioLLM (proyecto FunASR). Se trata de un modelo de ASR multilingue offline pensado para transcribir grabaciones WAV sin conexion, distribuidas como archivos GGUF independientes para el runtime audio.cpp. Resuelve el problema de ejecutar transcripcion de voz local en CPU o GPU sin depender de servicios en la nube, manteniendo pesos ligeros (unos 1 GB en Q8_0).

La publicacion en GGUF facilita su despliegue en equipos de consumo y en plataformas variadas mediante audio.cpp, un runtime portatil con backend CPU y CUDA. El modelo se ofrece en dos cuantizaciones (Q8_0 y F16) y se deriva del checkpoint fuente FunAudioLLM/Fun-ASR-Nano-2512-hf. Su relevancia actual radica en la demanda creciente de ASR local multilingue con huella de memoria reducida y sin flujos de streaming, orientado a casos de uso offline.

El modelo tiene 12 likes y 68.303 descargas en Hugging Face, y la licencia es FunASR Model Open Source License Agreement v1.1, que debe revisarse antes de uso comercial o redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de ASR multimodal (codificador de audio + adaptador + decodificador) segun el checkpoint base; detalles internos no disponibles |
| Parametros totales | No disponibles (tamano del repo 2,7 GB; Q8_0 ocupa 1.045.334.432 bytes y F16 1.675.708.832 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | Multilingue (la model card menciona chino mandarin e ingles; no se detalla lista completa) |
| Licencia | FunASR Model Open Source License Agreement v1.1 (funasr-model-license-1.1) |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento
Fun-ASR-Nano-2512 se deriva del checkpoint FunAudioLLM/Fun-ASR-Nano-2512-hf, que combina un codificador de audio, un adaptador y un decodificador, segun se deduce de la model card al describir el proceso de inferencia y la carga de pesos del decodificador en BF16 en CUDA. Los archivos GGUF embeben configuracion del modelo, configuracion del procesador, tokenizador, plantilla de chat y la especificacion del paquete de modelo de audio.cpp.

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas del entrenamiento. El conversor audiocpp_gguf se uso para generar los pesos, verificados con audio.cpp --inspect y pruebas de transcripcion completa en CPU y en NVIDIA H100 CUDA.

## Capacidades
- Transcripcion automatica del habla (ASR) offline de archivos WAV.
- Soporte multilingue (chino mandarin e ingles demostrados en la model card).
- Inferencia en CPU y GPU (CUDA) mediante audio.cpp.
- Carga de pesos en Q8_0 y F16, con opcion de mantener decodificador en BF16 en CUDA para logits estables.
- No expone salida en streaming ni marcas de tiempo (timestamps).
- No se documentan capacidades de tool calling, vision, audio general ni agentes.

## Casos de uso
- Transcripcion local de notas de voz y grabaciones: el modelo permite convertir WAV a texto en un portatil con audio.cpp en CPU, util para entornos sin conexion o con requisitos de privacidad, dado su tamano Q8_0 de ~1 GB.
- Subtitulado y transcripcion en contexto multilingue: para grabaciones en chino mandarin o ingles, el modelo ofrece transcripcion directa sin red; aunque no genera marcas de tiempo, la guia enlaza a una variante con runtime FunASR para SRT.
- Automatizacion de pipelines de transcripcion en CI: la invocacion por linea de comandos de audiocpp_cli con --task asr y --family fun_asr_nano permite integrar transcripciones en workflows reproducibles.
- Investigacion de ASR en CPU/GPU: el repo proporciona pesos GGUF y un conversor reproducible, adecuado para experimentos academicos de evaluacion de ASR con presupuesto limitado.
- Procesamiento por lotes en servidores sin GPU: el backend CPU y el tamano reducido permiten ejecutar transcripciones en paralelo en nodos de CPU.
- Demo interactiva y verificacion: los Spaces de Hugging Face enlazados permiten comparar la transcripcion de muestras en mandarin e ingles contra la ejecucion local Q8_0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: Q8_0 ~1,05 GB de pesos; F16 ~1,68 GB de pesos. En CUDA, audio.cpp carga el decodificador en BF16 por defecto, lo que aumenta el uso de memoria respecto al solo Q8_0.
- GPU recomendadas: NVIDIA H100 usada en verificacion de CUDA; otras no especificadas.
- Cabe en GPU de consumo: si, al tratarse de pesos de ~1-2 GB, aunque no se proporcionan modelos concretos de consumer GPU validados.
- Opciones de despliegue: audio.cpp (audiocpp_cli) con backends CPU y CUDA; runtime alternativo llama-funasr-cli con encoder y decodificador separados (repo Fun-ASR-Nano-GGUF).
- Latencia y throughput: no disponibles; la model card solo documenta transcripciones de una muestra de 6 segundos en Apple silicon con backend CPU.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables con datos de parametros, contexto y rendimiento.

## Limitaciones y advertencias
- Modelo solo de ASR offline; no ofrece streaming ni timestamps.
- Idiomas documentados limitados a mandarin e ingles en ejemplos; la lista completa no esta disponible.
- La licencia FunASR Model Open Source License Agreement v1.1 debe revisarse antes de uso comercial o redistribucion.
- Los pesos en CUDA mantienen el decodificador en BF16 por defecto, lo que puede afectar el uso de memoria.
- Riesgo de alucinacion en transcripciones no cuantificado; no hay benchmarks publicados.
- Los archivos GGUF dependen del runtime audio.cpp; no son directamente compatibles con otros motores sin conversion adicional.
- El checkpoint fuente esta fijado a una revision concreta; cambios en la fuente requeririan regenerar los GGUF.

## Enlaces
- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-GGUF
- Checkpoint fuente: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-hf
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Releases de audio.cpp: https://github.com/0xShug0/audio.cpp/releases
- Guia de despliegue audio.cpp: https://www.funasr.com/en/deploy/audio-cpp.html
- Guia en chino: https://www.funasr.com/deploy/audio-cpp.html
- Guia de audio.cpp para Nano: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/fun_asr_nano.md
- Space demo (mandarin): https://funaudiollm-fun-asr-nano.hf.space/?demo=nano-zh
- Space demo (ingles): https://funaudiollm-fun-asr-nano.hf.space/?demo=nano-en
- Repo Fun-ASR-Nano-GGUF (encoder/decoder separados): https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
