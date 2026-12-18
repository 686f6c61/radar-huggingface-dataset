# AmphionLive/AmphionLive-1.0-4B-MLX-4bit

## Resumen

AmphionLive-1.0-4B-MLX-4bit es la variante cuantizada en 4 bits para Apple Silicon (formato MLX) de AmphionLive-1.0-4B, un agente de interaccion por voz full-duplex de codigo abierto desarrollado por AmphionLive y el Amphion Team. El modelo escucha en tramas de 80 ms mientras habla, lo que permite que el usuario interrumpa a mitad de respuesta, una capacidad que lo diferencia de los pipelines clasicos de ASR + LLM + TTS en cascada. La arquitectura combina un "Thinker" basado en Qwen3-4B, un "Dots Talker" derivado de Dots TTS SOAR y un encoder de audio en streaming de NVIDIA Nemotron (0.6B), todo empaquetado en un unico bundle de 7,8 GB.

Esta variante aplica cuantizacion afina de 4 bits (group size 64) a los modelos de lenguaje Thinker y Dots Talker, manteniendo sin cuantizar las cabezas duplex, el encoder Nemotron y los componentes acusticos y de condicionamiento de voz. El objetivo es ejecutar el sistema completo en un Mac con Apple Silicon y 16 GB de memoria unificada, lo que abre la interaccion por voz full-duplex a hardware de consumo en lugar de requerir GPUs de centro de datos.

La relevancia actual radica en que el modelo es multilingue, de licencia Apache 2.0 (con componentes de terceros bajo licencias permisivas) y publica junto a la documentacion un paper en arXiv, el dataset EmiliaDuplex y checkpoints alternativos de 1.7B y 9B, lo que facilita tanto la investigacion reproducible como el despliegue local en aplicaciones de voz en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker (Qwen3-4B) + Dots Talker (derivado de Dots TTS SOAR) + encoder de audio streaming NVIDIA Nemotron 0.6B + cabezas duplex |
| Parametros totales | 4B (backbone Thinker); tamano completo del bundle no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (cuantizacion afina, group size 64) para Thinker y Dots Talker; cabezas duplex, encoder y componentes acusticos sin cuantizar |
| Idiomas soportados | multilingue (idiomas concretos no disponibles; el ejemplo de ejecucion usa `--lang en`) |
| Licencia | Apache 2.0 (Qwen3-4B Apache 2.0; plantilla de chat Xiaomi MiMo MIT; Dots TTS SOAR Apache 2.0; encoder Nemotron OpenMDW-1.1) |
| Formato de pesos | MLX safetensors (repo de 7,8 GB) |

## Arquitectura y entrenamiento

AmphionLive-1.0 es un sistema de interaccion por voz full-duplex en el que el modelo recibe audio de entrada en tramas de 80 ms de forma continua, incluso mientras genera audio de salida. El componente Thinker (backbone Qwen3-4B) procesa el flujo de entrada y decide la respuesta; el Dots Talker, derivado de Dots TTS SOAR, sintetiza la voz de salida; y un encoder de audio en streaming de NVIDIA Nemotron (0.6B) convierte el audio en representaciones para el modelo. Las cabezas duplex gestionan el solapamiento entre escucha y habla, habilitando la interrupcion a mitad de respuesta.

En esta variante MLX-4bit, los dos modelos de lenguaje (Thinker y Dots Talker) se cuantizan a 4 bits con group size 64, mientras que las cabezas duplex, el encoder Nemotron y los componentes acusticos y de condicionamiento de voz se mantienen en su precision original. El modelo base es AmphionLive-1.0-4B en BF16. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset (mas alla de la existencia de EmiliaDuplex y EmiliaDuplex-Compact), ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Interaccion por voz full-duplex: escucha en tramas de 80 ms mientras habla, permitiendo interrupciones del usuario a mitad de respuesta.
- Audio-to-audio: entrada de audio y salida de audio sintetizado, con backend de Talker configurable (`mlx-audio` o `dots`).
- Multilingue: soporta multiples idiomas (concretos no disponibles; el ejemplo de ejecucion usa ingles).
- Streaming en tiempo real: disenado para sesiones de microfono en vivo, no solo inferencia sobre audio grabado.
- Condicionamiento de voz: incluye componentes de condicionamiento de voz y seleccion de voz (ejemplo: `--voice serena`).
- Despliegue local en Apple Silicon: runtime MLX para macOS 14 o posterior.
- Servicio WebSocket y inferencia sobre WAV: la documentacion menciona opciones de serving por WebSocket e inferencia sobre audio grabado.
- No se indica en la informacion disponible soporte de tool calling, function calling ni razonamiento multi-paso explicito mas alla del backbone Qwen3-4B.

## Casos de uso

- Asistente de voz local en Mac: ejecutar un asistente conversacional full-duplex en un Mac con 16 GB de memoria unificada, usando el bundle MLX-4bit y el runtime de macOS, sin depender de la nube.
- Atencion al cliente con interrupciones: el modelo permite que el usuario interrumpa a mitad de respuesta gracias a la escucha continua en tramas de 80 ms, lo que mejora la naturalidad en conversaciones multi-turno.
- Prototipado de agentes de voz en investigacion: usar el checkpoint cuantizado para experimentar con interaccion full-duplex en un portatil Apple Silicon antes de escalar a los checkpoints de 1.7B o 9B.
- Transcripcion y respuesta en streaming: combinar el encoder Nemotron en streaming con el Thinker para procesar audio de microfono en vivo y generar respuestas habladas con baja latencia percibida.
- Evaluacion de datasets de voz duplex: utilizar el modelo junto con EmiliaDuplex o EmiliaDuplex-Compact para reproducir experimentos del paper y comparar variantes de cuantizacion.
- Demos interactivas y experiencias en vivo: el proyecto publica una pagina de demo y una experiencia en vivo (`amphionlive.github.io`), y el bundle permite ejecutar sesiones de microfono locales para demostraciones.
- Inferencia offline sobre grabaciones: con `--talker-backend dots` se puede ejecutar el Talker incluido completamente offline tras la configuracion inicial, util para procesar audio grabado en entornos sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: al menos 16 GB en Apple Silicon (requisito indicado por el autor para el bundle de 4B).
- Sistema operativo: macOS 14 o posterior.
- Tamano del repo: 7,8 GB (bundle MLX-4bit).
- GPU recomendadas: Apple Silicon con 16 GB o mas de memoria unificada; no se indican GPUs NVIDIA/AMD para esta variante MLX.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con 16 GB de memoria unificada; el autor lo describe como el punto de partida recomendado para un Mac de 16 GB.
- Opciones de despliegue: runtime MLX (`mac/install.sh`, `mac/live.py`), backend `mlx-audio` (descarga pesos Qwen3-TTS en el primer uso) o backend `dots` (Talker incluido, totalmente offline tras la configuracion); serving por WebSocket e inferencia sobre WAV segun la documentacion.
- Latencia y throughput: no disponibles; el autor recomienda `mlx-audio` para llamadas en vivo en chips mas lentos o ejecutar el Talker incluido sobre audio grabado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-4B-MLX-4bit | 4B (Thinker) | no disponible | Si (tramas de 80 ms) | Apache 2.0 (con componentes de terceros) | Hugging Face, MLX |
| AmphionLive-1.0-1.7B-MLX-4bit | 1,7B (Thinker) | no disponible | Si | Apache 2.0 | Hugging Face, MLX |
| AmphionLive-1.0-9B-MLX-4bit | 9B (Thinker) | no disponible | Si | Apache 2.0 | Hugging Face, MLX |
| AmphionLive-1.0-4B (BF16) | 4B (Thinker) | no disponible | Si | Apache 2.0 | Hugging Face, BF16 |

No se dispone en la informacion proporcionada de comparativas con modelos externos de la misma categoria (por ejemplo, otros sistemas de voz full-duplex); los unicos modelos comparables documentados son las otras variantes de AmphionLive.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al ser un sistema de voz generativa, existe riesgo de respuestas incorrectas o inventadas, pero no hay datos especificos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y los idiomas concretos soportados no se detallan; el ejemplo de ejecucion usa ingles.
- Restricciones de licencia: los pesos de AmphionLive son Apache 2.0, pero el bundle incluye componentes con licencias propias: Qwen3-4B (Apache 2.0), plantilla de chat Xiaomi MiMo (MIT), Dots TTS SOAR (Apache 2.0) y encoder NVIDIA Nemotron (OpenMDW-1.1). Es necesario revisar y cumplir cada una en uso comercial.
- Dependencia de hardware: esta variante MLX-4bit esta pensada para Apple Silicon y macOS 14+; no es directamente desplegable en GPUs NVIDIA/AMD.
- Dependencia de backend: el backend `mlx-audio` descarga pesos Qwen3-TTS en el primer uso, lo que requiere red; solo el backend `dots` es completamente offline tras la configuracion.
- Rendimiento en chips lentos: el autor advierte que en chips mas lentos conviene usar `mlx-audio` para llamadas en vivo o ejecutar el Talker incluido sobre audio grabado, lo que sugiere limitaciones de latencia en hardware modesto.
- Repo reciente y con pocas interacciones: 0 descargas y 1 like en el momento de la consulta; la madurez de la comunidad y el soporte aun no estan contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Modelo base (BF16 Thinker): https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Paper en arXiv: https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Guia de configuracion en Mac: https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Pagina de demo de EmiliaDuplex: https://emiliaduplex.github.io/
- Experiencia en vivo: https://amphionlive.github.io/
- Variante 1.7B MLX-4bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Variante 9B MLX-4bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Checkpoint del Talker: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Encoder NVIDIA Nemotron: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
