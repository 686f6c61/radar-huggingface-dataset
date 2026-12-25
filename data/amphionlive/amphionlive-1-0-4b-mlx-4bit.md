# AmphionLive/AmphionLive-1.0-4B-MLX-4bit

## Resumen

AmphionLive-1.0-4B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo AmphionLive-1.0-4B, un sistema de interaccion por voz en modo full-duplex desarrollado por AmphionLive. Su proposito es mantener una conversacion hablada continua: escucha en tramas de 80 ms mientras habla, lo que permite interrupciones a mitad de respuesta, algo que los pipelines clasicos de ASR + LLM + TTS no ofrecen de forma nativa.

El modelo combina un Thinker basado en Qwen3-4B (con cabezas duplex sin cuantizar), un Talker Dots derivado de Dots TTS SOAR y un encoder de audio en streaming de NVIDIA Nemotron (0,6B). La cuantizacion afina de 4 bits con group size 64 se aplica unicamente a los modelos de lenguaje Thinker y Dots Talker; el resto de componentes se mantiene en su precision original.

Es relevante ahora porque permite ejecutar un agente de voz full-duplex completo en un Mac con Apple Silicon y 16 GB de memoria unificada, sin depender de servicios en la nube, con licencia Apache 2.0 en las contribuciones propias y con un paper asociado (arXiv:2612.13684).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker basado en Qwen3-4B + cabezas duplex + Talker Dots (derivado de Dots TTS SOAR) + encoder de audio en streaming NVIDIA Nemotron 0,6B |
| Parametros totales | 4B (Thinker y Talker cuantizados a 4 bits; encoder Nemotron 0,6B adicional) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit afin (group size 64) en Thinker y Dots Talker; cabezas duplex, encoder y componentes acusticos sin cuantizar |
| Idiomas soportados | multilingue (lista concreta no disponible; la demo usa `--lang en`) |
| Licencia | Apache 2.0 (contribuciones propias; Qwen3-4B Apache 2.0; plantilla de chat Xiaomi MiMo MIT; Talker Apache 2.0; encoder Nemotron OpenMDW-1.1) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El sistema es un pipeline de voz full-duplex compuesto por varios modulos. El Thinker es el modelo de lenguaje principal, basado en Qwen3-4B, con cabezas duplex adicionales que gestionan el estado de escucha y habla simultaneos. El Talker es un modulo de sintesis acustica Dots derivado de Dots TTS SOAR, que produce la voz a partir de la salida del Thinker. El encoder de audio es el modelo en streaming NVIDIA Nemotron 3.5 ASR 0,6B, que procesa la entrada de microfono en tramas de 80 ms. La cuantizacion MLX 4-bit con group size 64 se aplica a Thinker y Talker, mientras que cabezas duplex, encoder y componentes acusticos quedan sin cuantizar.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Se menciona el dataset EmiliaDuplex (publicado en Hugging Face) como recurso asociado, pero sin especificar su contenido en la informacion disponible. La innovacion tecnica principal es el modo full-duplex con tramas de 80 ms que permite interrupciones mid-reply, junto con la opcion de usar el Talker incluido (modo `dots`, totalmente offline) o un backend `mlx-audio` que descarga pesos Qwen3-TTS en el primer uso.

## Capacidades

- Interaccion de voz full-duplex: escucha en tramas de 80 ms mientras habla, permitiendo interrupciones a mitad de respuesta.
- Generacion de voz a partir de la salida del Thinker mediante el Talker Dots o el backend `mlx-audio` (Qwen3-TTS).
- Procesamiento de audio de entrada en streaming mediante el encoder NVIDIA Nemotron 0,6B.
- Conversacion multilingue (idiomas concretos no listados en la informacion disponible).
- Modo offline completo con el Talker incluido (`--talker-backend dots`) tras la configuracion inicial.
- Soporte de sesiones de microfono en vivo y de inferencia sobre audio grabado (WAV).
- Servicio via WebSocket segun la documentacion del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni modo thinking.

## Casos de uso

- Asistente de voz en vivo en macOS: el modelo se ejecuta en un Mac con Apple Silicon y 16 GB de memoria unificada, gestionando conversaciones habladas con interrupciones naturales; es adecuado porque el modo full-duplex con tramas de 80 ms evita la latencia de los pipelines ASR + LLM + TTS encadenados.
- Atencion al cliente telefónica o por voz: el sistema puede mantener conversaciones multi-turno donde el usuario interrumpe; el Thinker Qwen3-4B aporta comprension del lenguaje y el Talker sintetiza respuestas en streaming.
- Pruebas de experiencia de usuario en productos de voz: permite iterar sobre interrupciones, tiempos de respuesta y naturalidad en local, sin coste de API, gracias al modo offline con el Talker incluido.
- Investigacion en interaccion hablada full-duplex: el paper arXiv:2612.13684 y el dataset EmiliaDuplex facilitan reproducir y comparar experimentos; el bundle MLX permite ejecutar el modelo en hardware de consumo Apple.
- Transcripcion y respuesta sobre audio grabado: con la inferencia WAV documentada, se puede procesar un archivo de audio y generar una respuesta hablada, util para prototipos de resumen o respuesta a mensajes de voz.
- Integracion en aplicaciones de escritorio o servidores locales via WebSocket: el repositorio documenta un servicio WebSocket, lo que permite conectar clientes ligeros a un Mac o servidor con el modelo cargado.
- Demo y evaluacion rapida en Hugging Face Spaces: existe un Space con la version BF16 para probar el modelo sin instalacion local, util para validar casos de uso antes de desplegar el bundle MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: al menos 16 GB de memoria unificada en Apple Silicon (requisito explicito de la model card); el repo ocupa 7,8 GB.
- Plataforma: macOS 14 o posterior con Apple Silicon; el runtime es MLX, por lo que no esta pensado para GPU NVIDIA en este bundle.
- GPU consumer: cabe en Mac con 16 GB de memoria unificada; no se documentan requisitos para RTX 4090, A100 ni H100 en esta informacion.
- Despliegue: runtime MLX para Mac (`mac/install.sh`, `mac/live.py`), backend `mlx-audio` (descarga Qwen3-TTS en el primer uso) o backend `dots` (Talker incluido, offline); servicio WebSocket documentado; inferencia WAV para audio grabado.
- Latencia y throughput: no disponibles; la model card recomienda `mlx-audio` para llamadas en vivo en chips mas lentos y el Talker incluido para audio grabado.
- Alternativas de tamano: existen bundles MLX 4-bit de 1,7B y 9B del mismo modelo para distinta capacidad de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-4B-MLX-4bit | 4B (Thinker) + 0,6B (encoder) | no disponible | Voz full-duplex, audio-to-audio, MLX 4-bit | Apache 2.0 (con componentes MIT y OpenMDW-1.1) | Hugging Face, repo GitHub, Space BF16 |
| AmphionLive-1.0-4B (BF16) | 4B | no disponible | Misma arquitectura, sin cuantizar | Apache 2.0 | Hugging Face, Space |
| AmphionLive-1.0-9B-MLX-4bit | 9B | no disponible | Version mayor del mismo sistema | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B-MLX-4bit | 1,7B | no disponible | Version menor del mismo sistema | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de voz full-duplex de otros autores (por ejemplo, sistemas propietarios o pipelines ASR + LLM + TTS), por lo que no se incluyen datos de rendimiento comparado.

## Limitaciones y advertencias

- La informacion disponible no incluye datos sobre sesgos; se recomienda evaluar el modelo en el dominio objetivo antes de produccion.
- Riesgo de alucinacion propio de un modelo de lenguaje de 4B; el Thinker puede generar respuestas incorrectas en conversaciones abiertas.
- La lista concreta de idiomas soportados no esta disponible; la demo documentada usa `--lang en`, por lo que la cobertura multilingue debe verificarse empiricamente.
- Restricciones de licencia: las contribuciones propias son Apache 2.0, pero el bundle incluye componentes con otras licencias (plantilla de chat Xiaomi MiMo MIT, encoder NVIDIA Nemotron OpenMDW-1.1) que deben respetarse en redistribucion.
- El bundle esta orientado a Apple Silicon con MLX; no es directamente desplegable en GPU NVIDIA con vLLM o TGI.
- Requiere macOS 14 o posterior y al menos 16 GB de memoria unificada; en chips mas lentos se recomienda `mlx-audio` para llamadas en vivo o el Talker incluido solo para audio grabado.
- El backend `mlx-audio` descarga pesos Qwen3-TTS en el primer uso, lo que implica una dependencia de red inicial; el modo `dots` evita esa dependencia pero puede ser mas lento en chips modestos.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso ni vision, por lo que no deben asumirse en produccion.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que sugiere un ecosistema de usuarios aun pequeno y poca validacion comunitaria.

## Enlaces

- Hugging Face (bundle MLX 4-bit): https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Modelo base BF16: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Paper arXiv: https://arxiv.org/abs/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Demo en vivo (AmphionLive-9B): https://amphionlive.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Space de inferencia (BF16): https://huggingface.co/spaces/hugging-apps/amphionlive-full-duplex-voice
- Bundle 1,7B MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Bundle 9B MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Guia de configuracion en Mac: https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md
- Encoder NVIDIA Nemotron: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Talker Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
