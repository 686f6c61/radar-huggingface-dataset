# AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit

## Resumen

AmphionLive-1.0-1.7B es un modelo de audio a audio (audio-to-audio) de tipo full-duplex desarrollado por AmphionLive, diseñado para mantener conversaciones de voz bidireccionales en tiempo real. El modelo combina un componente de razonamiento lingüístico (denominado Thinker) con un componente de síntesis de voz (denominado Talker), junto con un codificador de audio en streaming de NVIDIA (Nemotron) y cabezas duplex que permiten el procesamiento simultáneo de entrada y salida de audio.

Esta ficha concreta corresponde a la variante MLX de 4 bits, un bundle optimizado para ejecutarse en Macs con Apple Silicon. El paquete incluye los modelos de lenguaje Thinker y Talker cuantizados en 4 bits afines (tamaño de grupo 64), las cabezas duplex sin cuantizar, el codificador Nemotron en streaming y los componentes acústicos y de condicionamiento de voz de Dots. El modelo base subyacente es AmphionLive-1.0-1.7B, con un backbone Qwen3-1.7B según los avisos de licencia incluidos.

La relevancia de este lanzamiento radica en su enfoque full-duplex para conversación por voz, una capacidad poco común en modelos open source, y en su empaquetado específico para inferencia local en hardware Apple mediante MLX, lo que permite ejecutar sesiones de voz offline sin depender de servicios en la nube. La licencia es Apache 2.0 para las contribuciones de AmphionLive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (componentes: Thinker y Talker basados en transformer, cabezas duplex, codificador Nemotron en streaming) |
| Parametros totales | 1.7B (modelo base); desglose por componente no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit afín (group size 64) para Thinker y Talker; cabezas duplex sin cuantizar |
| Idiomas soportados | No disponible (el ejemplo de la model card usa `--lang zh`) |
| Licencia | Apache 2.0 (contribuciones de AmphionLive); backbone Qwen3-1.7B Apache 2.0; plantilla MiMo MIT; Talker derivado de Dots TTS SOAR Apache 2.0; codificador Nemotron OpenMDW-1.1 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de conversación de voz full-duplex compuesta por varios módulos. El Thinker es un modelo de lenguaje encargado del razonamiento y la comprensión del diálogo, con backbone Qwen3-1.7B según los avisos de licencia. El Talker es un modelo de lenguaje de síntesis de voz derivado de Dots TTS SOAR, responsable de generar el audio de salida. Ambos se cuantizan a 4 bits afines con tamaño de grupo 64 en esta variante MLX. Las cabezas duplex, que gestionan la simultaneidad de entrada y salida, se mantienen sin cuantizar para preservar precisión.

La entrada de audio se procesa mediante el codificador NVIDIA Nemotron 3.5 ASR streaming de 0.6B, que permite transcripción en streaming. El bundle incluye además los componentes acústicos de Dots y el condicionamiento de voz (con voces predefinidas como "serena" en el ejemplo). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el diseño full-duplex con codificación de audio en streaming y cabezas dedicadas, que habilita interacción de voz bidireccional en tiempo real.

## Capacidades

- Conversación de voz full-duplex: procesamiento simultáneo de entrada y salida de audio para diálogo natural.
- Audio a audio: recibe audio y genera audio como salida principal (pipeline audio-to-audio).
- Razonamiento lingüístico mediante el componente Thinker basado en Qwen3-1.7B.
- Síntesis de voz mediante el Talker derivado de Dots TTS SOAR, con condicionamiento de voz.
- Transcripción en streaming mediante el codificador NVIDIA Nemotron 3.5 ASR streaming.
- Ejecución offline tras la descarga e instalación (el Talker `dots` funciona sin conexión).
- Servicio local vía WebSocket e inferencia a WAV según la guía para Mac.
- Soporte multilingüe: no confirmado; el ejemplo de la model card emplea `--lang zh`.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz locales en Mac: el bundle MLX 4-bit permite ejecutar sesiones de conversación por voz completamente offline en Apple Silicon, útil para prototipos de asistentes personales sin enviar audio a la nube.
- Atención al cliente por voz: el diseño full-duplex permite gestionar diálogos hablados con interrupciones y respuestas simultáneas, adecuado para sistemas de soporte telefónico o de voz interactiva.
- Pruebas de investigación en interacción humano-máquina: el codificador en streaming y las cabezas duplex facilitan experimentos sobre latencia y naturalidad en conversación bidireccional.
- Desarrollo de interfaces de voz para aplicaciones: integración mediante WebSocket local para conectar el modelo a front-ends de voz en prototipos de producto.
- Generación de audio a WAV para pipelines de contenido: la inferencia a WAV permite producir clips de voz sintética con condicionamiento de voz para demos o pruebas.
- Evaluación de modelos de voz en hardware de consumo: al estar cuantizado a 4 bits y empaquetado para MLX, sirve para medir viabilidad de despliegue de voz full-duplex en equipos locales.
- Transcripción y diálogo combinados: el uso del codificador Nemotron en streaming permite escenarios donde se requiere transcripción y respuesta hablada en la misma sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Macs con Apple Silicon (requisito del runtime MLX y del script `mac/install.sh`).
- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio ocupa 6.5 GB, lo que da una referencia del espacio en disco necesario.
- GPU recomendadas: no disponible; el bundle está orientado a Apple Silicon, no a GPU NVIDIA.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; esta variante es específica de MLX.
- Opciones de despliegue: runtime MLX con el script `mac/live.py`, servidor WebSocket local e inferencia a WAV según la guía de Mac.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (audio-to-audio full-duplex) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información muy limitada: la model card está mayormente comentada y no detalla datos de entrenamiento, contexto ni evaluación.
- Idiomas: no se confirma el conjunto de idiomas soportados; el ejemplo usa chino (`--lang zh`), lo que sugiere que el soporte multilingüe puede ser parcial.
- Dependencia de hardware: esta variante MLX está pensada para Apple Silicon; no es directamente portable a GPU NVIDIA sin reconversión.
- Cuantización: el uso de 4 bits en Thinker y Talker puede degradar la calidad frente al modelo base sin cuantizar.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable a los componentes de lenguaje.
- Licencias compuestas: aunque las contribuciones son Apache 2.0, el bundle incluye componentes con licencias distintas (MIT para la plantilla MiMo, OpenMDW-1.1 para el codificador Nemotron), que deben respetarse en uso comercial.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene validar estabilidad antes de producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento para respaldar decisiones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Thinker y cabezas duplex (árbol): https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B/tree/758b50346da987db1e91b4134fbcebd45f41abc9
- Talker Dots: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/9b3d91e0f596f7812e2c07421f0244efaf21330e
- Codificador NVIDIA Nemotron streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/ea30d66debe3740a08b573244286791d423d6b3e
- Guía para Mac: https://github.com/AmphionTeam/AmphionLive/blob/main/mac/README.md
- Repositorio AmphionLive: https://github.com/AmphionTeam/AmphionLive
- Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
