# ArifiLabs/Whisper-Large-v3-Turbo-GGUF

## Resumen

Whisper-Large-v3-Turbo-GGUF es una conversion a formato GGUF (cuantizacion Q5_0) del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por ArifiLabs. El modelo original es un transformer encoder-decoder de OpenAI disenado para transcripcion multilingue, y esta version lo empaqueta para su uso con el runtime nativo en C++20 llama-voice.cpp, basado en ggml y con soporte de Vulkan.

El objetivo de esta conversion es ofrecer un motor de transcripcion multilingue de alta precision que pueda ejecutarse sin Python, con un unico fichero de 581,8 MiB y capacidad de actuar como fallback perezoso (0 MiB en reposo) junto a otros modelos de transcripcion como Cohere Transcribe 2.0. Segun la model card, cubre 99 idiomas y genera marcas de tiempo a nivel de palabra y de segmento en formatos SRT y VTT.

Su relevancia radica en que permite desplegar ASR multilingue en entornos con recursos limitados (CPU con AVX-512 o GPU via Vulkan) y en pipelines nativos, manteniendo la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.903.808 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_0 (unica variante publicada en este repo) |
| Idiomas soportados | 99 idiomas (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es openai/whisper-large-v3-turbo, un transformer encoder-decoder para reconocimiento automatico del habla. La version turbo de Whisper large-v3 reduce el numero de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo la calidad de transcripcion. El repositorio de ArifiLabs contiene exclusivamente la conversion a GGUF con cuantizacion Q5_0, orientada al runtime llama-voice.cpp (C++20 sobre ggml con backend Vulkan).

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens utilizados, ni sobre si hubo fases de ajuste fino con RLHF o DPO. La model card no documenta innovaciones tecnicas adicionales mas alla de la propia conversion GGUF y su integracion con llama-voice.cpp.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 99 idiomas, segun la model card.
- Generacion de marcas de tiempo a nivel de palabra y de segmento.
- Exportacion de transcripciones en formatos SRT y VTT.
- Funcionamiento como motor ASR independiente o como fallback perezoso multilingue en llama-voice-server.
- Ejecucion nativa en C++20 sin dependencias de Python.
- Aceleracion por GPU mediante ggml-Vulkan y por CPU con AVX-512.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el modelo genera transcripciones con marcas de tiempo SRT/VTT, lo que facilita la generacion de subtitulos y actas indexables por minuto y segundo.
- Subtitulado automatico de video: la salida directa en SRT y VTT permite integrar el modelo en pipelines de postproduccion sin conversiones intermedias.
- Atencion al cliente con grabaciones: al cubrir 99 idiomas, puede transcribir llamadas en idiomas minoritarios (rumano, bosnio, croata, serbio, ucraniano, arabe, etc.) que otros motores no cubren.
- Fallback multilingue en servidores ASR: en llama-voice-server puede cargarse de forma perezosa (0 MiB en reposo) y activarse solo cuando el modelo principal no soporta el idioma detectado.
- Despliegue en entornos sin Python: al ser un GGUF ejecutable con llama-voice-cli, encaja en sistemas embebidos, contenedores minimos o estaciones de trabajo con CPU AVX-512.
- Procesado por lotes de archivos de audio: la CLI acepta ficheros WAV y produce transcripciones con marcas de tiempo, adecuada para tareas offline de archivado y busqueda.
- Investigacion en ASR comparativo: al ser una cuantizacion Q5_0 de un modelo conocido, sirve para medir el impacto de la cuantizacion en calidad y velocidad frente al modelo original en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que la variante Q5_0 ofrece "Fast Vulkan0 & AVX-512 CPU" y "High-accuracy 99-language ASR", sin cifras de WER, MMLU ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q5_0 ocupa 581,8 MiB, por lo que la huella en memoria es de aproximadamente 0,6 GB mas el overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona aceleracion via ggml-Vulkan, compatible con GPUs con soporte Vulkan.
- CPU: soporte AVX-512 documentado para ejecucion en CPU.
- Cabe en GPU de consumo: si, con 0,6 GB de pesos es viable en cualquier GPU consumer con Vulkan.
- Opciones de despliegue: llama-voice.cpp (llama-voice-cli y llama-voice-server), con backend ggml-Vulkan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper-Large-v3-Turbo-GGUF (este) | 808.903.808 | No disponible | 99 | MIT | GGUF (Q5_0) |
| openai/whisper-large-v3-turbo | No disponible | No disponible | No disponible | MIT | Safetensors (original) |
| Cohere Transcribe 2.0 | No disponible | No disponible | No disponible | No disponible | GGUF (mencionado en la model card) |

La model card menciona Cohere Transcribe 2.0 como modelo complementario en llama-voice-server, pero no aporta datos de parametros, contexto ni licencia de ese modelo. No se dispone de comparativas de rendimiento (WER) entre alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no se documenta en la informacion disponible; los modelos Whisper son conocidos por generar texto plausible en segmentos de silencio o ruido, pero este dato no aparece en la model card proporcionada.
- La cuantizacion Q5_0 puede introducir perdida de precision frente al modelo original en safetensors; no se publican metricas comparativas.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base openai/whisper-large-v3-turbo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria publica.
- La unica cuantizacion disponible es Q5_0; no se ofrecen variantes Q4, Q8 ni f16 en este repositorio.
- La model card no especifica la longitud de contexto ni el numero de tokens de audio que procesa por ventana.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Large-v3-Turbo-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Product hub: https://arifilabs.com/llama-voice-cpp/
