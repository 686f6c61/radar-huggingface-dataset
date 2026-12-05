# AmphionLive/AmphionLive-1.0-9B-MLX-4bit

## Resumen

AmphionLive-1.0-9B-MLX-4bit es una distribucion cuantizada del modelo AmphionLive-1.0-9B, un sistema de audio a audio de tipo full-duplex disenado para conversacion de voz en tiempo real. El paquete lo publica AmphionLive y esta empaquetado especificamente para ejecutarse en Macs con Apple Silicon mediante la libreria MLX, con pesos en formato safetensors cuantizados a 4 bits afines (affine 4-bit) con tamano de grupo 64. El repositorio ocupa 10,7 GB e incluye los dos modelos de lenguaje del sistema (Thinker y Talker, ambos cuantizados), las cabezas duplex sin cuantizar, el codificador de streaming Nemotron de NVIDIA y los componentes acusticos y de condicionamiento de voz Dots.

El modelo base AmphionLive-1.0-9B combina un backbone de lenguaje derivado de Xiaomi MiMo (a su vez derivado de Qwen3.5-9B) con un modulo Talker derivado de Dots TTS SOAR y un encoder de audio Nemotron de 0,6B en modo streaming. La propuesta es un pipeline de audio a audio de baja latencia que permite conversacion bidireccional simultanea (full-duplex), es decir, el sistema puede escuchar y hablar a la vez, algo que los pipelines clasicos de ASR seguido de LLM seguido de TTS no permiten de forma nativa.

La relevancia de esta variante concreta es la ejecucion local en hardware de consumo Apple: al aplicar cuantizacion MLX 4-bit sobre los modulos de lenguaje, el bundle cabe en un Mac con memoria unificada razonable y permite sesiones de voz offline tras la descarga inicial. La licencia es Apache 2.0 para las contribuciones de AmphionLive, con terminos MIT para el backbone MiMo y OpenMDW-1.1 para el encoder Nemotron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema full-duplex multimodal: LLM Thinker + LLM Talker + cabezas duplex + encoder de audio streaming Nemotron + componentes acusticos Dots |
| Parametros totales | 9B en el modelo base (Thinker y Talker cuantizados a 4 bits en este bundle); encoder Nemotron de 0,6B adicional |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit con group size 64 (Thinker y Talker); cabezas duplex sin cuantizar |
| Idiomas soportados | no disponible (el ejemplo de la model card usa `--lang zh`) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); MIT (backbone MiMo); OpenMDW-1.1 (encoder Nemotron) |
| Formato de pesos | safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

El sistema AmphionLive es un pipeline de audio a audio full-duplex compuesto por varios modulos especializados. El nucleo de razonamiento y generacion de lenguaje es el denominado Thinker, un LLM de 9B derivado del backbone Xiaomi MiMo (que a su vez procede de Qwen3.5-9B). El modulo de sintesis y control conversacional es el Talker, derivado de Dots TTS SOAR, encargado de producir la salida acustica. Ambos modulos de lenguaje se distribuyen en este bundle cuantizados a 4 bits con MLX. Las cabezas duplex, que gestionan la interaccion simultanea de escucha y habla, se mantienen sin cuantizar para preservar su comportamiento. El encoder de entrada es el modelo Nemotron streaming de NVIDIA (0,6B), que procesa audio en flujo continuo. Los componentes acusticos y de condicionamiento de voz provienen de Dots.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La model card no incluye estos datos. La innovacion tecnica principal es el diseno full-duplex con modulos separados de Thinker y Talker y cabezas duplex dedicadas, lo que permite conversacion bidireccional simultanea en lugar de un esquema por turnos estricto. La integracion del encoder Nemotron en modo streaming sugiere procesamiento de audio por fragmentos con baja latencia, aunque no se publican cifras concretas de latencia ni throughput.

## Capacidades

- Conversacion de voz full-duplex: el sistema puede escuchar y hablar de forma simultanea, no solo por turnos.
- Audio a audio: entrada de audio en streaming y salida de audio sintetizada, sin necesidad de transcripcion intermedia explicita en el flujo del usuario.
- Razonamiento y generacion de lenguaje a traves del modulo Thinker de 9B.
- Sintesis de voz con condicionamiento de hablante (la model card menciona la opcion `--voice serena`).
- Procesamiento de audio en streaming mediante el encoder Nemotron.
- Ejecucion offline tras la descarga y la instalacion del runtime de Mac.
- Servicio local via WebSocket e inferencia sobre ficheros WAV, segun la guia de Mac referenciada.
- Soporte de seleccion de idioma en tiempo de ejecucion (el ejemplo usa `--lang zh`); el conjunto completo de idiomas no esta documentado.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes de voz conversacionales en local: el sistema permite mantener una conversacion hablada en tiempo real en un Mac con Apple Silicon, sin enviar audio a servicios externos, gracias al pipeline full-duplex y a la ejecucion offline tras la descarga.
- Prototipado de interfaces de voz full-duplex: investigadores pueden evaluar tecnicas de interrupcion y solapamiento de habla usando las cabezas duplex y el encoder streaming, que estan disenados precisamente para ese escenario.
- Demos de atencion al cliente por voz: se puede desplegar un servicio WebSocket local que reciba audio del cliente y responda con voz sintetizada, usando el Thinker para el contenido de la respuesta y el Talker para la sintesis.
- Evaluacion de sintesis de voz condicionada por hablante: la opcion `--voice` permite probar distintas voces y comparar calidad acustica con los componentes Dots.
- Investigacion en procesamiento de audio en streaming: el encoder Nemotron integrado permite experimentar con reconocimiento de voz en flujo continuo dentro de un pipeline completo de audio a audio.
- Pruebas de integracion en pipelines de voz sobre macOS: desarrolladores pueden usar la guia de Mac para servir el modelo por WebSocket e integrarlo en aplicaciones de escritorio o prototipos de agentes de voz.
- Generacion de respuestas habladas sobre ficheros WAV: la inferencia WAV documentada permite procesar grabaciones y producir salida de audio para evaluacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 10,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar el bundle completo, mas overhead del runtime.
- Hardware objetivo: Macs con Apple Silicon (la libreria MLX solo funciona en chips Apple); no se documentan requisitos minimos de chip ni de memoria.
- GPU recomendadas: no aplica GPU discreta; el runtime es MLX sobre Apple Silicon. No se documentan GPUs NVIDIA o AMD compatibles con este bundle.
- Cabe en GPU de consumo: no aplica en el sentido tradicional; cabe en Macs con memoria unificada suficiente, aunque no se especifica el minimo.
- Opciones de despliegue: runtime de Mac propio (`mac/install.sh`, `mac/live.py`), servicio WebSocket local e inferencia WAV segun la guia de Mac. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B-MLX-4bit | 9B (Thinker/Talker 4-bit) + encoder 0,6B | no disponible | Si | Apache 2.0 / MIT / OpenMDW-1.1 | MLX safetensors, Apple Silicon |
| AmphionLive-1.0-9B (base) | 9B | no disponible | Si | Apache 2.0 / MIT / OpenMDW-1.1 | safetensors, multiplataforma |
| Modelos TTS/ASR por turnos (genericos) | variable | variable | No | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit de los modulos Thinker y Talker puede degradar la calidad de las respuestas y de la sintesis respecto al modelo base sin cuantizar; no se documenta el impacto medido.
- El bundle esta atado a MLX y a Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 sin reconversion.
- No se documentan los idiomas soportados; el unico ejemplo de la model card usa chino (`--lang zh`), por lo que el soporte multilingue real es incierto.
- No se publican datos de contexto, entrenamiento, sesgos ni tasas de alucinacion.
- Riesgo de alucinacion inherente al modulo LLM Thinker, no evaluado en la informacion disponible.
- La licencia es mixta: Apache 2.0 para las contribuciones de AmphionLive, MIT para el backbone MiMo y OpenMDW-1.1 para el encoder Nemotron; el uso comercial debe respetar los tres conjuntos de terminos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa.
- No se documentan garantias de latencia ni de calidad para produccion; conviene tratar el bundle como material de evaluacion e investigacion.
- El sistema depende de componentes acusticos y de condicionamiento de voz Dots que deben cargarse junto con los pesos; una carga parcial puede romper el pipeline.

## Enlaces

- Hugging Face (este bundle): https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Thinker y cabezas duplex (revision referenciada): https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/594cf119fa3fe52ad5dad5256ecd353b255255b2
- Talker Dots (revision referenciada): https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/9b3d91e0f596f7812e2c07421f0244efaf21330e
- Encoder NVIDIA Nemotron streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/ea30d66debe3740a08b573244286791d423d6b3e
- Repositorio AmphionLive (guia de Mac): https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md
- Backbone Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- TTS Dots SOAR: https://huggingface.co/dots-studio/dots.tts-soar
