# ArifiLabs/Cohere-Transcribe-2.0-GGUF

## Resumen
Cohere Transcribe 2.0 (GGUF) es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicada por Arifi Labs para su propio runtime nativo en C++20, llama-voice.cpp. El modelo original lo desarrolla Cohere Labs y esta orientado a transcripcion de voz (ASR/STT) con soporte de diarizacion de hablantes y marcas de tiempo a nivel de palabra. Esta version GGUF elimina la dependencia de Python y PyTorch, lo que permite ejecutar el modelo en CPU, GPU Vulkan, Metal o CUDA con un unico binario.

El modelo cuenta con aproximadamente 2.147 millones de parametros (unos 2,1 mil millones) y se distribuye en una unica cuantizacion Q5_0 de 1,40 GiB. Soporta 14 idiomas (entre ellos espanol, ingles, frances, aleman, italiano, portugues, chino, japones, coreano y arabe) y esta pensado para transcripcion local de reuniones, dictado y generacion de subtitulos con coste cero de API.

Su relevancia actual radica en que ofrece una alternativa de inferencia local y privada a los servicios en la nube de ASR, con un rendimiento declarado de 57,7x tiempo real en Vulkan y 37,3x tiempo real con diarizacion, ademas de una tasa de error de palabra (WER) del 6,5% en uso de voz y del 3,4% en nombres personalizados. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (modelo base Cohere Transcribe 2.0), cuantizado a GGUF para llama-voice.cpp |
| Parametros totales | 2.147.056.119 (aprox. 2,1 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa audio en fragmentos, con troceado automatico para grabaciones de mas de 35 segundos |
| Tipos de cuantizacion | Q5_0 (unica incluida en este repo); existe una variante Nano Q4_K en otro repositorio |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero cohere-transcribe-2.0-q5_0.gguf, 1,40 GiB) |

## Arquitectura y entrenamiento
El modelo base es Cohere Transcribe 2.0, un sistema de reconocimiento del habla basado en arquitectura Conformer (combinacion de convoluciones y atencion). Esta version es una conversion a GGUF mediante la libreria ggml para el runtime llama-voice.cpp de Arifi Labs, que implementa el modelo en C++20 nativo sin Python ni PyTorch. El runtime incorpora un modo de batching 4D con relleno (padded Conformer batching) y decodificacion dinamica con reduccion del lote activo, lo que permite procesar lotes de audio con paridad exacta respecto a la inferencia con tamano de lote 1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original dentro de la informacion proporcionada. La model card del GGUF destaca innovaciones del runtime mas que del entrenamiento: troceado automatico de audio largo (mas de 35 segundos), marcas de tiempo a nivel de palabra de 10 ms, refuerzo de terminos clave (keyterm boosting) con ajuste fonetico, y auto-correccion en vivo ("amber frontier auto-correction") introducida en la version 0.6.0.

## Capacidades
- Transcripcion automatica del habla (ASR/STT) en 14 idiomas, incluido el espanol.
- Diarizacion de multiples hablantes, integrada de forma nativa con ArifiLabs/WeSpeaker-ResNet34-LM-GGUF.
- Marcas de tiempo a nivel de palabra con precision de 10 ms.
- Exportacion de transcripciones a formatos .SRT, .VTT y .JSON con etiquetas de hablante.
- Refuerzo de terminos clave y ajuste fonetico para nombres propios, jerga tecnica y dispositivos de domotica (3,4% de error en nombres).
- Troceado automatico de grabaciones largas (mas de 35 segundos) con batching de audio largo.
- Procesamiento por lotes (batched STT) mediante el endpoint POST /v1/batches/transcriptions con JSON y SSE.
- Servidor local compatible con la API de OpenAI en /v1/audio/transcriptions, con consola de voz web integrada.
- Ejecucion en Vulkan, Metal, CUDA y CPU con AVX2/AVX-512, sin dependencias de Python.

## Casos de uso
- Transcripcion de reuniones y generacion de actas: el modelo combina ASR con diarizacion para etiquetar a cada hablante y exportar un .SRT o .JSON con marcas de tiempo de 10 ms, adecuado para actas automaticas en entornos corporativos.
- Generacion de subtitulos para video: la exportacion nativa a .SRT y .VTT y el troceado automatico de audio largo permiten subtitular grabaciones de varios minutos sin intervencion manual.
- Dictado por voz local y privado: al ejecutarse en un unico binario sin nube ni coste de API, encaja en flujos de dictado en los que la confidencialidad del audio es critica.
- Asistentes de domotica 24/7: el refuerzo de terminos clave y el ajuste fonetico reducen errores en nombres de dispositivos y comandos, lo que mejora la fiabilidad de un asistente de voz local.
- Transcripcion de atencion al cliente: el procesamiento por lotes (POST /v1/batches/transcriptions) permite transcribir grandes volumenes de llamadas grabadas en servidores propios con la API compatible de OpenAI.
- Accesibilidad y documentacion de audio: la transcripcion multilingue (14 idiomas) con marcas de tiempo facilita la generacion de transcripciones accesibles de podcasts, clases y entrevistas.
- Investigacion en procesamiento de voz: al ser un runtime C++ nativo con paridad exacta frente a la inferencia por lotes, sirve para experimentar con cuantizacion y despliegue en hardware modesto.

## Benchmarks y rendimiento
Los datos disponibles son los declarados por el autor en la model card; no se han verificado de forma independiente.

| Metrica | Valor declarado |
|---|---|
| WER en uso de voz | 6,5% |
| Error en nombres personalizados | 3,4% |
| Precision de marcas de tiempo | 10 ms por palabra |
| Rendimiento (Vulkan, 2B) | 57,7x tiempo real |
| Rendimiento con batching de audio largo (>35 s) | 49,3x tiempo real |
| Rendimiento con diarizacion | 37,3x tiempo real |
| Paridad de batching | 100% exacta frente a B=1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, LibriSpeech u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el fichero Q5_0 ocupa 1,40 GiB; con overhead del runtime se puede estimar un uso de memoria en torno a 2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU compatible con Vulkan, Metal o CUDA; el autor cita ejecucion en GPU AMD/NVIDIA y en iGPU Vulkan.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 2,1 mil millones de parametros en Q5_0 de 1,40 GiB; tambien funciona en CPU con AVX2/AVX-512.
- Opciones de despliegue: llama-voice.cpp (CLI llama-voice-cli y servidor llama-voice-server), con endpoint compatible con OpenAI; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 57,7x tiempo real en Vulkan para el modelo de 2B y 49,3x tiempo real con batching de audio largo; la variante Nano alcanza 38,9x en CPU y 56,4x en iGPU Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 GGUF (este) | 2,1 mil millones | no disponible (troceado >35 s) | 14 | Apache-2.0 | GGUF |
| Cohere Transcribe 2.0 Nano GGUF (Arifi Labs) | no disponible | no disponible | no disponible | Apache-2.0 | GGUF (Q4_K, 273 MiB) |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,1 mil millones | no disponible | 14 | Apache-2.0 | safetensors (presumiblemente) |

No se dispone de datos de benchmarks comparativos con otros sistemas ASR (Whisper, etc.) en la informacion proporcionada.

## Limitaciones y advertencias
- No se han publicado datos sobre sesgos del modelo en la informacion disponible.
- Riesgo de alucinacion en audio de baja calidad, ruido de fondo o solapamiento de hablantes; no se cuantifica en la model card.
- El rendimiento en idiomas distintos del ingles puede variar; la WER del 6,5% no especifica el idioma de evaluacion.
- La longitud de contexto no esta documentada; el modelo depende del troceado automatico para audio de mas de 35 segundos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0.
- Los benchmarks de rendimiento y WER son declaraciones del autor y no se han verificado de forma independiente.
- Requiere el runtime propietario llama-voice.cpp; no se menciona compatibilidad con llama.cpp, vLLM u otros motores estandar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Variante Nano: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Modelo de diarizacion WeSpeaker: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Bundle integral de voz: https://huggingface.co/ArifiLabs/llama-voice-gguf
- Perfil del autor: https://huggingface.co/ArifiLabs
