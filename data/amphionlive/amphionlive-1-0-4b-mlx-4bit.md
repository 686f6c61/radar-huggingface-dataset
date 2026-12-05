# AmphionLive/AmphionLive-1.0-4B-MLX-4bit

## Resumen

AmphionLive-1.0-4B-MLX-4bit es una distribución cuantizada en formato MLX del modelo AmphionLive-1.0-4B, un sistema de audio a audio (audio-to-audio) de tipo full-duplex desarrollado por AmphionLive. El paquete está pensado para ejecutar conversaciones de voz en tiempo real sobre Apple Silicon, combinando un modelo de lenguaje "Thinker" de 4B parámetros derivado de Qwen3-4B con un modelo "Talker" basado en Dots TTS SOAR y un codificador de audio en streaming de NVIDIA (Nemotron 3.5 ASR streaming 0.6B).

La relevancia de esta ficha radica en que se trata de un bundle de inferencia local: cuantiza a 4 bits afín (group size 64) los modelos de lenguaje Thinker y Talker, mantiene las cabezas dúplex sin cuantizar y empaqueta los componentes acústicos y de condicionamiento de voz. El resultado ocupa 7,8 GB en el repositorio y se ejecuta mediante la librería MLX, lo que permite sesiones de voz offline en Macs con chip de Apple.

La licencia es Apache 2.0 para las contribuciones de AmphionLive, con componentes heredados bajo Apache 2.0 (Qwen3-4B, Dots TTS SOAR), MIT (plantilla de chat de Xiaomi MiMo) y OpenMDW-1.1 (codificador Nemotron). No se han publicado datos sobre idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema full-duplex compuesto: Thinker (LLM basado en Qwen3-4B) + Talker (Dots TTS SOAR) + cabezas dúplex + codificador de audio Nemotron streaming |
| Parámetros totales | 4B en el modelo base AmphionLive-1.0-4B (el bundle añade Talker y codificador; el tamaño exacto agregado no está disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine 4-bit con group size 64 (Thinker y Talker); cabezas dúplex sin cuantizar |
| Idiomas soportados | no disponible (el ejemplo de la model card usa `--lang zh`) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); componentes: Apache 2.0 (Qwen3-4B, Dots TTS SOAR), MIT (plantilla MiMo), OpenMDW-1.1 (codificador Nemotron) |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El sistema se organiza en varios módulos acoplados. El componente de razonamiento y diálogo es el "Thinker", un LLM de 4B parámetros cuyo backbone es Qwen3-4B, cuantizado a 4 bits afín con group size 64. El componente de síntesis de voz es el "Talker", derivado de Dots TTS SOAR y también cuantizado a 4 bits, con un backend de ejecución `dots` que permite funcionar offline tras la instalación. A ello se suman cabezas dúplex que se mantienen sin cuantizar para preservar el comportamiento full-duplex, un codificador de audio en streaming de NVIDIA (Nemotron 3.5 ASR streaming 0.6B) y los componentes acústicos y de condicionamiento de voz de Dots.

El diseño full-duplex implica que el sistema puede procesar entrada de audio y generar salida de audio de forma concurrente, lo que habilita interacción conversacional de baja latencia. La plantilla de chat proviene de Xiaomi MiMo (bajo términos MIT). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta distribución.

## Capacidades

- Conversión de audio a audio en tiempo real con comportamiento full-duplex: entrada y salida de voz simultáneas.
- Razonamiento y generación de lenguaje a través del Thinker de 4B parámetros (base Qwen3-4B).
- Síntesis de voz mediante el Talker derivado de Dots TTS SOAR, con condicionamiento de voz (por ejemplo, la voz `serena` en el ejemplo de la model card).
- Reconocimiento de voz en streaming mediante el codificador NVIDIA Nemotron 3.5 ASR streaming 0.6B.
- Ejecución offline tras la instalación y descarga del bundle.
- Servicio local por WebSocket e inferencia a WAV según la guía para Mac.
- Capacidades multilingües: no disponibles en la información proporcionada (el ejemplo usa chino, `--lang zh`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz locales en Mac: el bundle permite levantar una sesión de voz con `python mac/live.py` sobre Apple Silicon, sin conexión a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Atención al cliente por voz en tiempo real: el modo full-duplex permite interrupciones y respuestas solapadas, mejorando la naturalidad de conversaciones multi-turno frente a sistemas por turnos.
- Transcripción y respuesta hablada en streaming: el codificador Nemotron procesa audio en streaming y el Talker sintetiza la respuesta, útil para subtitulado o asistencia en vivo.
- Prototipado de interfaces conversacionales: el servidor WebSocket local facilita integrar el modelo en aplicaciones de escritorio o web para pruebas de UX de voz.
- Investigación en interacción full-duplex: el bundle expone por separado Thinker, Talker, cabezas dúplex y codificador, lo que permite estudiar el comportamiento de cada módulo.
- Generación de audio a partir de audio para pipelines de contenido: la inferencia a WAV permite producir clips de voz condicionados por una voz de referencia para demos o material de formación.
- Desarrollo y evaluación en hardware de consumo Apple: al estar cuantizado a 4 bits y ocupar 7,8 GB, permite experimentar con un sistema de voz completo en un Mac sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 7,8 GB; se requiere al menos ese espacio en disco, más margen para la ejecución.
- Plataforma: Apple Silicon (Mac) con la librería MLX; el runtime se instala con `bash mac/install.sh`.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el bundle está orientado a MLX y Apple Silicon, no a CUDA.
- Cabe en GPU de consumo: no se indica compatibilidad con GPU NVIDIA; el objetivo es Mac con chip de Apple. La memoria unificada necesaria no está especificada.
- Opciones de despliegue: MLX mediante el runtime de AmphionLive (`mac/live.py`), servidor WebSocket local y salida a WAV según la guía para Mac. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-4B-MLX-4bit | 4B (Thinker) + Talker + codificador | no disponible | Sí | Apache 2.0 (con componentes MIT y OpenMDW-1.1) | Hugging Face, MLX |
| AmphionLive-1.0-4B (base) | 4B | no disponible | Sí | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4B | no disponible | No | Apache 2.0 | Hugging Face |
| Dots TTS SOAR | no disponible | no disponible | No | Apache 2.0 | Hugging Face |

La comparación con alternativas de audio a audio full-duplex de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha validado el flujo de ejecución en Apple Silicon con MLX; no hay indicios de soporte para CUDA u otras plataformas en esta distribución.
- La cuantización a 4 bits del Thinker y del Talker puede degradar la calidad frente al modelo base sin cuantizar; no se han publicado métricas que cuantifiquen esa pérdida.
- No se especifican los idiomas soportados; el ejemplo de la model card usa `--lang zh`, por lo que el rendimiento en castellano no está garantizado.
- No hay datos sobre sesgos, tasa de alucinación ni robustez en dominios específicos.
- La licencia Apache 2.0 aplica a las contribuciones de AmphionLive, pero el bundle incorpora componentes con licencias distintas (MIT para la plantilla MiMo, OpenMDW-1.1 para el codificador Nemotron); es necesario revisar cada licencia antes de uso comercial.
- El Talker requiere el backend `dots` y funciona offline solo tras la instalación y descarga completas.
- El tamaño del repositorio (7,8 GB) y la dependencia de un entorno Python dedicado pueden complicar el despliegue en producción.
- No se dispone de información sobre límites de longitud de contexto, lo que impide planificar conversaciones largas con garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Repositorio del Thinker y cabezas dúplex: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B/tree/4c17c7b05e2203c59dd33eb7e40723a414b78c6c
- Talker Dots: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/9b3d91e0f596f7812e2c07421f0244efaf21330e
- Codificador NVIDIA Nemotron streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/ea30d66debe3740a08b573244286791d423d6b3e
- Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
- Guía para Mac: https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md
