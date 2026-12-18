# AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit

## Resumen

AmphionLive-1.0-1.7B-MLX-4bit es la variante cuantizada a 4 bits en formato MLX del modelo AmphionLive-1.0-1.7B, un agente de interaccion por voz full-duplex desarrollado por el equipo AmphionLive. Su proposito es mantener una conversacion hablada en tiempo real: escucha en tramas de 80 ms mientras genera respuesta, lo que permite interrupciones a mitad de turno, algo que los asistentes de voz por turnos tradicionales no ofrecen.

El modelo combina un backbone Qwen3-1.7B (componente Thinker), unas cabezas duplex sin cuantizar, un codificador de audio en streaming de NVIDIA Nemotron y un Talker acustico derivado de Dots TTS SOAR. La cuantizacion afina de 4 bits (group size 64) se aplica al Thinker y al Talker para reducir el uso de memoria en Apple Silicon.

Esta version esta pensada para ejecutarse en Macs con chip Apple Silicon (macOS 14 o superior, al menos 16 GB de memoria unificada) mediante la libreria MLX. Es relevante porque demuestra que un sistema de voz full-duplex con deteccion de interrupciones puede desplegarse localmente en hardware de consumo, sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3-1.7B (Thinker) con cabezas duplex, codificador de audio en streaming Nemotron y Talker acustico Dots TTS SOAR |
| Parametros totales | 1.7B en el backbone Thinker (parametros totales del bundle completo no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit afina, group size 64 (Thinker y Talker); cabezas duplex, codificador y componentes acusticos sin cuantizar |
| Idiomas soportados | no disponible (el modelo se describe como multilingue) |
| Licencia | Apache 2.0 (con componentes bajo licencias MIT y OpenMDW-1.1) |
| Formato de pesos | MLX safetensors (repo de 6.5 GB) |

## Arquitectura y entrenamiento

El sistema se organiza en tres piezas: un Thinker basado en Qwen3-1.7B que procesa el contexto de la conversacion, un conjunto de cabezas duplex que gestionan el flujo bidireccional de audio, y un Talker (derivado de Dots TTS SOAR) que sintetiza la respuesta hablada. La entrada de audio se procesa con el codificador en streaming de NVIDIA Nemotron (nemotron-3.5-asr-streaming-0.6b), que trabaja en tramas de 80 ms.

La cuantizacion 4-bit afina con group size 64 se aplica al Thinker y al Talker, mientras que las cabezas duplex y los componentes acusticos se mantienen sin cuantizar, probablemente para preservar la precision temporal necesaria en la deteccion de interrupciones. El chat template proviene de Xiaomi MiMo (licencia MIT). No se dispone de datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Interaccion de voz full-duplex: escucha en tramas de 80 ms mientras habla, permitiendo interrupciones a mitad de respuesta.
- Audio-a-audio: pipeline `audio-to-audio`, con entrada de microfono y salida de voz sintetizada.
- Multilingue: el modelo se presenta como multilingue; la lista concreta de idiomas no esta disponible.
- Backend de Talker configurable: `mlx-audio` (descarga pesos Qwen3-TTS en el primer uso) o `dots` (Talker incluido, totalmente offline).
- Servicio WebSocket e inferencia sobre ficheros WAV, segun la documentacion del repositorio.
- Seleccion de voz mediante parametro (`--voice serena` en el ejemplo de la model card).
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento extendido.

## Casos de uso

- Asistentes de voz locales en Mac: un usuario puede mantener una conversacion hablada con interrupciones naturales ejecutando el modelo en un Mac con Apple Silicon, sin enviar audio a servicios externos, gracias a la cuantizacion 4-bit que reduce el uso de memoria.
- Atencion al cliente por voz en tiempo real: el modelo puede gestionar conversaciones multi-turno y aceptar correcciones del usuario a mitad de respuesta, lo que mejora la experiencia frente a asistentes por turnos.
- Pruebas de accesibilidad: integracion en herramientas de lectura o control por voz donde la latencia baja y la capacidad de interrumpir son criticas para usuarios con discapacidad motriz.
- Prototipado de agentes conversacionales: investigadores pueden evaluar estrategias de interaccion full-duplex (barge-in, turn-taking) de forma reproducible y offline usando el Talker incluido.
- Transcripcion y respuesta sobre audio grabado: el modo de inferencia con WAV permite procesar grabaciones para generar respuestas habladas, util en analisis de llamadas o generacion de contenido.
- Servicio de voz embebido en red local: el soporte de WebSocket permite exponer el modelo como servicio en una LAN para integrarlo en aplicaciones de escritorio o domotica.
- Educacion e investigacion en procesamiento de habla: el codigo fuente y los checkpoints abiertos permiten estudiar el diseno duplex y comparar variantes de 1.7B, 4B y 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: al menos 16 GB de memoria unificada en Apple Silicon (requisito indicado en la model card); el repo ocupa 6.5 GB.
- Plataforma: macOS 14 o superior con chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon.
- Despliegue: runtime MLX del repositorio AmphionLive (`mac/install.sh`), servidor WebSocket, inferencia WAV y backend `mlx-audio` o `dots`.
- Latencia y throughput: no disponibles; la model card indica que en chips mas lentos conviene usar `mlx-audio` para llamadas en vivo o el Talker incluido sobre audio grabado, lo que sugiere que el Talker `dots` es mas costoso en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Plataforma |
|---|---|---|---|---|---|
| AmphionLive-1.0-1.7B-MLX-4bit | 1.7B (Thinker) | no disponible | Si (tramas de 80 ms) | Apache 2.0 | Apple Silicon (MLX) |
| AmphionLive-1.0-4B-MLX-4bit | 4B (Thinker) | no disponible | Si | Apache 2.0 | Apple Silicon (MLX) |
| AmphionLive-1.0-9B-MLX-4bit | 9B (Thinker) | no disponible | Si | Apache 2.0 | Apple Silicon (MLX) |
| AmphionLive-1.0-1.7B (BF16) | 1.7B (Thinker) | no disponible | Si | Apache 2.0 | Multiplataforma (BF16) |

Dentro de la misma familia, la variante 1.7B 4-bit es la de menor consumo de memoria de las tres releases para Apple Silicon, segun la model card. No hay datos de benchmarks que permitan comparar calidad frente a las variantes 4B y 9B ni frente a otros sistemas de voz full-duplex.

## Limitaciones y advertencias

- La lista de idiomas soportados no esta disponible; la model card solo indica que es multilingue.
- No hay benchmarks publicados que permitan estimar calidad de reconocimiento, sintesis o gestion de turnos.
- El backend `mlx-audio` descarga pesos Qwen3-TTS en el primer uso, lo que requiere conexion a red; solo el backend `dots` funciona totalmente offline.
- En chips Apple Silicon mas lentos, el Talker incluido puede no alcanzar tiempo real; la documentacion recomienda alternativas.
- Requiere macOS 14 o superior y al menos 16 GB de memoria unificada; no es ejecutable en GPUs NVIDIA ni en Linux con el runtime descrito.
- Las licencias son mixtas: Apache 2.0 para las contribuciones de AmphionLive y Qwen3-1.7B, MIT para el chat template de Xiaomi MiMo y OpenMDW-1.1 para el codificador Nemotron; conviene revisar cada termino antes de uso comercial.
- El modelo base incluye avisos propios del checkpoint fuente que acompanan al bundle.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Modelo base (BF16): https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Paper: https://arxiv.org/abs/2612.13684
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Guia de configuracion en Mac: https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md#quick-start
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Pagina de demo: https://emiliaduplex.github.io/
- Demo en vivo: https://amphionlive.github.io/
- Talker Dots: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Codificador NVIDIA Nemotron: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
- Variante 4B MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Variante 9B MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
