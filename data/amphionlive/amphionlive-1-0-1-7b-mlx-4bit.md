# AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit

## Resumen

AmphionLive-1.0-1.7B-MLX-4bit es la variante cuantizada a 4 bits para Apple Silicon de AmphionLive-1.0, un modelo de agente de interaccion por voz en modo full-duplex desarrollado por AmphionLive y derivado del checkpoint base AmphionLive-1.0-1.7B. El modelo combina un Thinker de 1.7B (backbone Qwen3-1.7B) con un Talker de sintesis de voz (derivado de Dots TTS SOAR), un codificador de audio en streaming de NVIDIA (Nemotron) y cabezas de duplex sin cuantizar.

Su caracteristica principal es el modo full-duplex: escucha en tramas de 80 ms mientras habla, lo que permite que el usuario interrumpa a mitad de respuesta. El paquete MLX usa cuantizacion afin de 4 bits con grupo de 64 para los modelos de lenguaje Thinker y Dots Talker, y se presenta como el de menor uso de memoria medido de los tres bundles para Apple Silicon (1.7B, 4B y 9B).

Es relevante porque ofrece una pila de voz conversacional completa de codigo abierto (licencia Apache 2.0) ejecutable localmente en un Mac con Apple Silicon y al menos 16 GB de memoria unificada, sin depender de APIs de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker (backbone Qwen3-1.7B) + Dots Talker (TTS derivado de Dots TTS SOAR) + codificador Nemotron en streaming + cabezas duplex; modo full-duplex por tramas de 80 ms |
| Parametros totales | 1.7B (checkpoint base AmphionLive-1.0-1.7B); desglose exacto de Thinker y Talker no disponible |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit afin, group size 64 (Thinker y Dots Talker); cabezas duplex, codificador y componentes acusticos sin cuantizar |
| Idiomas soportados | no disponibles (la model card se describe como multilingue y el ejemplo de ejecucion usa `--lang en`) |
| Licencia | Apache 2.0 (base Qwen3-1.7B Apache 2.0; plantilla de chat Xiaomi MiMo MIT; Talker Apache 2.0; codificador NVIDIA Nemotron OpenMDW-1.1) |
| Formato de pesos | MLX safetensors (mlx-4bit), libreria `mlx`; repo de 6.5 GB |

## Arquitectura y entrenamiento

AmphionLive-1.0 estructura la interaccion por voz en varios componentes: un Thinker (modelo de lenguaje Qwen3-1.7B) que razona y decide la respuesta, un Talker (Dots TTS SOAR) que sintetiza el habla, un codificador de voz en streaming (NVIDIA Nemotron 3.5 ASR streaming 0.6B) y cabezas de duplex que gestionan la alternancia de turnos. El funcionamiento full-duplex se basa en escuchar en tramas de 80 ms mientras se emite audio, habilitando interrupciones a mitad de respuesta. En esta variante MLX solo el Thinker y el Dots Talker estan cuantizados a 4 bits; el codificador, las cabezas y los componentes acusticos se mantienen en su precision original.

El checkpoint base pertenece a la familia AmphionLive-1.0, publicada junto con el paper "AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent" (arXiv:2612.13684) y el dataset EmiliaDuplex. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card incluye una opcion de backend `mlx-audio` que descarga pesos Qwen3-TTS en el primer uso, o bien el backend `dots` totalmente offline una vez configurado.

## Capacidades

- Interaccion de voz full-duplex: escucha en tramas de 80 ms durante la emision, permitiendo interrupciones del usuario.
- Audio-to-audio en streaming: entrada de audio, salida de audio sintetizado (pipeline `audio-to-audio`).
- Sintesis de voz mediante el Talker Dots, con condicionamiento por voz (ejemplo: `--voice serena`).
- Reconocimiento de voz en streaming mediante el codificador NVIDIA Nemotron.
- Interaccion multilingue (la model card la describe como multilingue; idiomas concretos no disponibles).
- Razonamiento y decision de respuesta en el Thinker con backbone Qwen3-1.7B.
- Servido mediante WebSocket e inferencia sobre WAV ademas del modo microfono en vivo (segun la guia del repositorio).
- Uso offline completo con el backend `dots` tras la configuracion inicial.

## Casos de uso

- Asistentes de voz locales en macOS: conversacion en tiempo real con microfono y altavoces en un Mac con Apple Silicon, sin enviar audio a la nube, usando el modo full-duplex para permitir interrupciones naturales.
- Agente de atencion al cliente por voz: gestion de turnos conversacionales con la capacidad de cortar la respuesta del modelo cuando el usuario interrumpe, sobre WebSocket para integrarlo en un backend.
- Prototipado e investigacion en interaccion full-duplex: evaluacion de alternancia de turnos e interrupciones usando el Thinker Qwen3-1.7B y el dataset EmiliaDuplex como referencia.
- Transcripcion y respuesta en streaming: el codificador Nemotron procesa audio en streaming y el Talker responde, adecuado para sistemas de apuntes o asistencia en directo.
- Narrativa y lectura interactiva: generacion de voz con voces condicionadas (por ejemplo, `--voice serena`) para contenido hablado que el usuario puede interrumpir para preguntar o cambiar de tema.
- Evaluacion de modelos de voz en hardware de consumo: banco de pruebas para medir memoria y latencia de una pila de voz 1.7B cuantizada a 4 bits en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el bundle 1.7B tiene el menor uso de memoria medido de los tres lanzamientos para Apple Silicon (1.7B, 4B y 9B), sin cifras concretas.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (libreria `mlx`), con macOS 14 o posterior.
- Memoria unificada minima: 16 GB.
- VRAM/uso de memoria: el bundle 1.7B-4bit es el de menor uso de memoria medido de los tres bundles Apple Silicon; la cifra exacta no esta disponible.
- GPU: no se ha verificado en GPUs NVIDIA o AMD; no hay backend CUDA ni GGUF en esta ficha.
- Despliegue: runtime Mac del repositorio (`mac/install.sh`, `mac/live.py`), backend `mlx-audio` (descarga Qwen3-TTS en el primer uso) o backend `dots` (offline), ademas de servido por WebSocket e inferencia sobre WAV.
- Latencia y throughput: no disponibles. La model card recomienda `mlx-audio` para llamadas en vivo en chips mas lentos o usar el Talker incluido sobre audio grabado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-1.7B-MLX-4bit | 1.7B | no disponible | Full-duplex, audio-to-audio | Apache 2.0 (componentes con MIT y OpenMDW-1.1) | MLX, Apple Silicon |
| AmphionLive-1.0-1.7B (BF16) | 1.7B | no disponible | Full-duplex, audio-to-audio | Apache 2.0 | Checkpoint base, demo en Hugging Face Spaces |
| AmphionLive-1.0-4B-MLX-4bit | 4B | no disponible | Full-duplex, audio-to-audio | Apache 2.0 | MLX, Apple Silicon |
| AmphionLive-1.0-9B-MLX-4bit | 9B | no disponible | Full-duplex, audio-to-audio | Apache 2.0 | MLX, Apple Silicon |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Disponibilidad limitada: el formato MLX solo funciona en Apple Silicon con macOS 14 o posterior; no hay pesos GGUF ni safetensors estandar para CUDA.
- Requiere al menos 16 GB de memoria unificada; el uso real de memoria de este bundle no esta cuantificado mas alla de ser el menor de la familia.
- Con el backend `mlx-audio`, el primer uso descarga pesos Qwen3-TTS externos; solo el backend `dots` es totalmente offline tras la configuracion.
- La model card advierte que en chips mas lentos conviene usar `mlx-audio` para llamadas en vivo o el Talker sobre audio grabado, lo que implica latencia limitada en hardware de gama baja.
- Idiomas concretos soportados y calidad por idioma no estan documentados; la plantilla de chat procede de Xiaomi MiMo y el backbone de Qwen3-1.7B, con posibles sesgos de esos modelos.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados en la informacion disponible.
- Licencias heterogeneas: el paquete combina Apache 2.0 (AmphionLive, Qwen3, Talker), MIT (plantilla de chat) y OpenMDW-1.1 (codificador NVIDIA Nemotron); conviene revisar las condiciones de OpenMDW-1.1 antes de uso comercial.
- El modelo tiene 0 descargas y 4 likes en el momento de redactar la ficha; es un lanzamiento reciente (creado el 2026-12-04) sin validacion comunitaria significativa.
- Componentes de duplex y voces condicionadas no cuantizados pueden dominar el uso de memoria; no se detalla el reparto exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Checkpoint base BF16: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Guia de configuracion Mac: https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md
- Demo en vivo: https://amphionlive.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Demo de inferencia en Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/amphionlive-1-0-1-7b
- Variante 4B MLX-4bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Variante 9B MLX-4bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Thinker original: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B/tree/758b50346da987db1e91b4134fbcebd45f41abc9
- Dots Talker: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/9b3d91e0f596f7812e2c07421f0244efaf21330e
- Codificador NVIDIA Nemotron: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/ea30d66debe3740a08b573244286791d423d6b3e
- Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
