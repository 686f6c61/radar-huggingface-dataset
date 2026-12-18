# AmphionLive/AmphionLive-1.0-9B-MLX-4bit

## Resumen

AmphionLive-1.0-9B-MLX-4bit es la version cuantizada a 4 bits para Apple Silicon del modelo AmphionLive-1.0-9B, un sistema de interaccion por voz full-duplex desarrollado por el equipo AmphionLive. Resuelve el problema de la conversacion hablada bidireccional: el modelo escucha en tramas de 80 ms mientras habla, lo que permite que el usuario interrumpa a mitad de respuesta sin necesidad de turnos estrictos de pregunta-respuesta.

El bundle integra un "Thinker" basado en el backbone Xiaomi MiMo (derivado de Qwen3.5-9B) para el razonamiento linguistico, un "Dots Talker" para la sintesis acustica, cabezas duplex sin cuantizar y el encoder de streaming NVIDIA Nemotron. La cuantizacion affine de 4 bits (group size 64) se aplica solo a los modelos de lenguaje Thinker y Talker, manteniendo los componentes acusticos y de voz en su precision original.

Es relevante ahora porque ofrece una alternativa open source (Apache 2.0 en las contribuciones propias) para construir agentes de voz interactivos que corren localmente en un Mac con 24-36 GB de memoria unificada, sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex audio-to-audio; Thinker (LLM MiMo/Qwen3.5) + Dots Talker + cabezas duplex + encoder Nemotron streaming |
| Parametros totales | 9B (bundle Thinker + Talker; parametros exactos del Talker no disponibles) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 (Thinker y Talker); cabezas duplex, encoder y componentes acusticos sin cuantizar |
| Idiomas soportados | Multilingue (idiomas concretos no disponibles; el ejemplo de uso usa `--lang en`) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); backbone MiMo bajo MIT; encoder Nemotron bajo OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 10.7 GB |
| Pipeline | audio-to-audio |
| Libreria | mlx |
| Modelo base | AmphionLive/AmphionLive-1.0-9B (BF16) |

## Arquitectura y entrenamiento

El sistema es un pipeline full-duplex de audio a audio compuesto por modulos especializados. El Thinker es un LLM basado en Xiaomi MiMo, a su vez derivado de Qwen3.5-9B, que gestiona el razonamiento linguistico y la comprension del contexto conversacional. El Dots Talker, derivado de Dots TTS SOAR, se encarga de la generacion acustica y la condicion de voz. Las cabezas duplex permiten la operacion simultanea de escucha y habla, y el encoder NVIDIA Nemotron (variante streaming de 0.6B) procesa el audio de entrada en tramas de 80 ms. La cuantizacion MLX 4-bit se aplica a Thinker y Talker con group size 64, mientras que las cabezas duplex, el encoder y los componentes acusticos permanecen sin cuantizar.

El modelo se entrena sobre el dataset EmiliaDuplex (disponible en ediciones Full Stereo y Compact), orientado a interaccion de voz full-duplex. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion detallada del dataset ni de si se emplearon tecnicas como RLHF o DPO. La innovacion tecnica principal es el diseno full-duplex con deteccion de interrupciones a 80 ms, que permite al usuario cortar la respuesta del asistente en cualquier momento, algo que los sistemas turn-based clasicos no soportan.

## Capacidades

- Interaccion de voz full-duplex: escucha y habla de forma simultanea con tramas de 80 ms.
- Deteccion de interrupciones (barge-in): el usuario puede interrumpir a mitad de respuesta.
- Razonamiento linguistico y comprension conversacional mediante el Thinker (backbone Qwen3.5-9B).
- Sintesis acustica con condicion de voz seleccionable (ejemplo: `--voice serena`).
- Soporte multilingue (idiomas concretos no disponibles; se documenta `--lang en`).
- Encoder de audio streaming (NVIDIA Nemotron) integrado.
- Dos backends de Talker: `mlx-audio` (descarga pesos Qwen3-TTS al primer uso) y `dots` (Talker incluido, totalmente offline).
- Servicio WebSocket y inferencia sobre ficheros WAV segun la documentacion del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz locales en Mac: el modelo corre en un Apple Silicon con 24-36 GB de memoria unificada y permite conversaciones habladas sin enviar audio a la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Atencion al cliente con interrupciones: gracias a la deteccion de barge-in a 80 ms, el usuario puede corregir o interrumpir al asistente en mitad de una respuesta, algo clave en soporte telefonico o chat de voz.
- Agentes de voz para accesibilidad: personas con movilidad reducida pueden interactuar por voz de forma natural, con turnos no rigidos y capacidad de interrumpir.
- Transcripcion y respuesta en tiempo real: el encoder Nemotron streaming procesa audio en tramas de 80 ms, adecuado para aplicaciones de dictado o asistencia en directo.
- Prototipado de investigacion en interaccion full-duplex: el modelo y su dataset EmiliaDuplex permiten reproducir experimentos de voz bidireccional en local sin infraestructura de GPU.
- Integracion en aplicaciones de escritorio macOS: mediante el runtime MLX y el servidor WebSocket documentado, se puede conectar el modelo a una app nativa para asistencia por voz.
- Evaluacion offline sobre grabaciones: con el backend `dots` y la inferencia WAV se puede procesar audio pregrabado en chips mas lentos, util para analisis por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en Apple Silicon (macOS 14 o posterior).
- Memoria recomendada: 24-36 GB de memoria unificada para el bundle de 9B.
- Tamano del repo: 10.7 GB (pesos MLX 4-bit en safetensors).
- GPU compatibles: Apple Silicon (M-series) con MLX; no se documenta soporte para GPU NVIDIA/AMD en esta version.
- Cabe en GPU consumer: si, en Macs Apple Silicon con 16 GB o mas; no aplica a GPUs discretas por el formato MLX.
- Opciones de despliegue: runtime MLX (`mac/install.sh`, `mac/live.py`), backend `mlx-audio` o `dots`, servidor WebSocket y modo WAV segun la documentacion.
- Latencia y throughput: no disponibles; la model card indica que en chips mas lentos conviene usar `mlx-audio` para llamadas en vivo o el Talker incluido sobre audio grabado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B-MLX-4bit | 9B (Thinker+Talker) | No disponible | Full-duplex audio-to-audio en Apple Silicon | Apache 2.0 (MiMo MIT, Nemotron OpenMDW-1.1) | Hugging Face, MLX |
| AmphionLive-1.0-4B-MLX-4bit | 4B | No disponible | Full-duplex audio-to-audio en Apple Silicon | Apache 2.0 | Hugging Face, MLX |
| AmphionLive-1.0-1.7B-MLX-4bit | 1.7B | No disponible | Full-duplex audio-to-audio en Apple Silicon | Apache 2.0 | Hugging Face, MLX |
| AmphionLive-1.0-9B (BF16) | 9B | No disponible | Full-duplex audio-to-audio en BF16 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otras familias (por ejemplo, sistemas de voz full-duplex de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser un sistema de voz, conviene validar las respuestas en dominios sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible y los idiomas concretos no se detallan; el ejemplo de uso solo cubre `--lang en`.
- Restricciones de licencia: las contribuciones de AmphionLive son Apache 2.0, pero el backbone MiMo retiene MIT, el Talker deriva de Dots TTS SOAR (Apache 2.0) y el encoder Nemotron retiene OpenMDW-1.1; es necesario revisar cada licencia para uso comercial.
- Dependencia de Apple Silicon: el formato MLX no es portable a GPU NVIDIA/AMD sin conversion.
- El backend `mlx-audio` descarga pesos Qwen3-TTS en el primer uso; para operacion totalmente offline hay que usar `--talker-backend dots`.
- En chips mas lentos puede ser necesario usar `mlx-audio` para llamadas en vivo o procesar audio grabado con el Talker incluido.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Modelo base BF16: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Guia de instalacion en Mac: https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md#quick-start
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Demo page: https://emiliaduplex.github.io/
- Experiencia en vivo: https://amphionlive.github.io/
- Bundle 1.7B MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Bundle 4B MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Thinker y cabezas duplex: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/594cf119fa3fe52ad5dad5256ecd353b255255b2
- Dots Talker: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/9b3d91e0f596f7812e2c07421f0244efaf21330e
- Encoder NVIDIA Nemotron: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/ea30d66debe3740a08b573244286791d423d6b3e
- Backbone Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
