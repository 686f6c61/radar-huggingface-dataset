# ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF

## Resumen

Cohere-Transcribe-2.0-Nano-GGUF es la conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por ArifiLabs para su uso con el runtime nativo en C++20 llama-voice.cpp. El modelo original es un ASR de arquitectura hibrida Conformer + Transformer desarrollado por Cohere Labs, disenado para transcripcion rapida en 14 idiomas y distribuido en PyTorch/safetensors bajo licencia Apache-2.0.

Esta version GGUF anade cuantizaciones Q4_K, Q5_0 y Q8_0 con pesos verificados y prestaciones orientadas a inferencia local sin Python: decodificacion streaming AlignAtt sin reentrenamiento (hasta un 37 % menos de latencia), alineamiento de palabras CTC disperso (hasta un 84,9 % menos de tiempo de alineamiento y 35,5 MiB menos de RSS) y batching dinamico nativo. Es relevante porque permite ejecutar transcripcion de voz en CPU o iGPU con un consumo de memoria de entre 273 MiB y 467 MiB, con throughput declarado de 78,7x tiempo real en CPU y 177,4x tiempo real en Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + Transformer (ASR) |
| Parametros totales | 455.944.695 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q5_0, Q8_0 y F16 |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base en PyTorch/safetensors) |

## Arquitectura y entrenamiento

El modelo base es un ASR hibrido Conformer + Transformer, una combinacion habitual en reconocimiento de voz que integra bloques convolucionales para capturar patrones locales del espectrograma y capas de atencion para modelar dependencias de largo alcance. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version GGUF incorpora optimizaciones de inferencia sin reentrenamiento: streaming AlignAtt (que reduce la latencia un 37 %), alineamiento de palabras CTC disperso (que reduce el tiempo de alineamiento un 84,9 % y el RSS en 35,5 MiB) y batching dinamico nativo en el runtime llama-voice.cpp. Los pesos se distribuyen en tres archivos verificados con SHA-256: Q4_K (273,4 MiB), Q5_0 (315,2 MiB) y Q8_0 (467,1 MiB).

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Entrada de audio en formatos WAV, FLAC y MP3 a traves de la CLI de llama-voice.cpp.
- Streaming con AlignAtt para transcripcion en tiempo real con menor latencia.
- Alineamiento de palabras CTC disperso para marcas temporales por palabra.
- Batching dinamico nativo para procesar varios audios en paralelo.
- Ejecucion sin Python en C++20 puro, con soporte de CPU y aceleracion Vulkan.
- Seleccion de idioma explicita mediante el parametro `--lang`.

## Casos de uso

- Transcripcion en tiempo real de reuniones y llamadas: el streaming AlignAtt y el throughput de 177,4x tiempo real en Vulkan permiten transcribir audio en directo con latencia reducida en equipos sin GPU dedicada.
- Subtitulado de video y podcast: el alineamiento de palabras CTC disperso proporciona marcas temporales por palabra utiles para generar subtitulos SRT en 14 idiomas.
- Dictado offline en portatiles: con Q4_K (273 MiB) el modelo cabe en cualquier CPU moderna y funciona sin conexion, adecuado para aplicaciones de escritorio que no quieren depender de APIs en la nube.
- Atencion al cliente con transcripcion de grabaciones: el batching dinamico permite procesar lotes de llamadas grabadas en servidores modestos con Q5_0 o Q8_0.
- Pipelines de accesibilidad: integracion en aplicaciones de C++20 sin dependencias de Python para transcribir audio de usuarios con discapacidad auditiva en tiempo real.
- Procesamiento de audio en el borde (edge): el tamano de 273-467 MiB y el soporte Vulkan permiten desplegar ASR en iGPUs y dispositivos embebidos con memoria limitada.
- Archivado y busqueda de contenido hablado: transcripcion masiva de archivos de audio para indexacion y busqueda textual multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (WER, MMLU u otros) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de inferencia:

| Metrica | Valor |
|---|---|
| Throughput CPU (Q4_K, batch) | 78,7x tiempo real |
| Throughput CPU (Q4_K, single) | 39,5x tiempo real |
| Throughput Vulkan (Q5_0, batch) | 177,4x tiempo real |
| Throughput Vulkan (Q5_0, single) | 56,4x tiempo real |
| Reduccion de latencia (AlignAtt streaming) | -37 % |
| Reduccion de tiempo de alineamiento (CTC disperso) | -84,9 % |
| Reduccion de RSS (CTC disperso) | -35,5 MiB |

## Requisitos de hardware

- VRAM/RAM estimada: 273 MiB para Q4_K, 315 MiB para Q5_0, 467 MiB para Q8_0 y 896 MiB para F16.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta pensado para CPU, iGPU y GPU con soporte Vulkan.
- Cabe en cualquier GPU de consumo (incluso integradas) gracias a su tamano inferior a 1 GiB.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20 con soporte CPU y Vulkan). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,7x tiempo real en CPU (Q4_K, batch) y 177,4x tiempo real en Vulkan (Q5_0, batch); 39,5x y 56,4x respectivamente en modo single.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-GGUF | 455,9 M | no disponible | 14 | Apache-2.0 | GGUF |
| Cohere-Transcribe-2.0-GGUF (2B) | no disponible (2B segun model card) | no disponible | no disponible | Apache-2.0 | GGUF |
| Whisper-Large-v3-Turbo-GGUF | no disponible | no disponible | no disponible (soporta idiomas fuera de los 14 de Cohere) | no disponible | GGUF |

La model card recomienda la version Nano para tareas en tiempo real (CPU Q4_K o iGPU Q5_0), la version 2B para maxima precision en dictado offline y reuniones, y Whisper-Large-v3-Turbo como respaldo para idiomas fuera de los 14 soportados por Cohere.

## Limitaciones y advertencias

- Solo cubre 14 idiomas; para el resto se recomienda usar Whisper-Large-v3-Turbo como respaldo.
- No se han publicado datos de precision (WER) en la informacion disponible, por lo que no se puede evaluar su calidad frente a alternativas.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos del modelo.
- La licencia Apache-2.0 permite uso comercial con atribucion.
- El modelo esta orientado a llama-voice.cpp; no se documenta compatibilidad con otros runtimes GGUF como llama.cpp u Ollama.
- La cuantizacion Q4_K puede degradar la precision respecto a F16; para maxima calidad se recomienda Q8_0 o F16.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
