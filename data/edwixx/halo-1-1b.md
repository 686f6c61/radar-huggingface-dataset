# edwixx/halo-1.1b

## Resumen

Halo Voice 1.1B es un modelo audio-lenguaje compacto de código abierto desarrollado por Anurag Kanade (publicado bajo el usuario edwixx en Hugging Face) que integra reconocimiento de voz, detección de turno de ocho vías y un modelo de lenguaje conversacional en un único checkpoint de 1,11B parámetros. El modelo acepta audio de entrada y produce texto, con la particularidad de incluir detección de fin de turno, solapamiento de hablante (barge-in) y voces de terceros cada 320 ms, lo que lo hace adecuado para asistentes de voz en tiempo real sin dependencia de la nube.

La arquitectura combina un backbone de lenguaje híbrido Qwen3.5-0.8B (752,4M parámetros) con una torre de audio FastConformer de 362,3M parámetros derivada de CohereLabs/cohere-transcribe-2.0-nano, más una cabeza causal de 0,82M parámetros para la detección de turno. El modelo declara un WER del 2,68 % en LibriSpeech test-clean y soporta dos modos de respuesta: Normal (sin razonamiento) y Fast Think (razonamiento breve con etiquetas think). Está orientado a despliegue local en GPU única, Apple Silicon (8 GB de RAM) o hardware de clase móvil (~605 MB en cuantización de 4 bits).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Audio-language model: backbone de lenguaje híbrido Qwen3.5 (752,4M) + torre de audio FastConformer (362,3M) + cabeza causal de detección de turno (0,82M) |
| Parámetros totales | 1,11B (752,4M backbone de lenguaje + 362,3M torre de audio) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (safetensors), MLX 8-bit, MLX 4-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), MLX (8-bit y 4-bit) |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques: un backbone de lenguaje híbrido Qwen3.5-0.8B sin visión (`Qwen3_5ForCausalLM`, 752,4M parámetros), una torre de audio unificada de 362,3M parámetros que integra un encoder FastConformer (357,8M), un proyector (3,67M) y una cabeza causal de detección de turno de 0,82M parámetros. El front-end de audio procesa audio de longitud variable a ~12,5–13 tokens/s sin padding fijo de 30 segundos, lo que reduce el coste computacional en flujos de voz continuos.

La cabeza de detección de turno opera cada 320 ms y clasifica ocho estados, incluyendo habla, silencio, voces de terceros, backchannels, interrupciones (barge-in) y fin de turno. El modelo soporta dos modos de inferencia: Normal, con respuestas de voz instantáneas sin razonamiento, y Fast Think, con razonamiento breve (etiquetas think con menos de 25 palabras) antes de responder. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de voz (ASR) con WER declarado del 2,68 % en LibriSpeech test-clean.
- Detección de turno de ocho vías cada 320 ms: habla, silencio, voces de terceros, backchannels, interrupciones (barge-in) y fin de turno.
- Generación de texto conversacional en inglés a partir de audio de entrada.
- Dos modos de respuesta: Normal (sin razonamiento) y Fast Think (razonamiento breve con etiquetas think).
- Streaming por cláusulas mediante API de streaming y CLI incluidos en el repositorio de código.
- Interfaz de voz en tiempo real lista para ejecutar (`python -m halo --serve --port 8000`).
- Soporte de audio-text-to-text como pipeline de Hugging Face.
- No se declara soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistentes de voz locales en portátiles, sobremesas y Apple Silicon: el modelo se ejecuta en una sola GPU o en 8 GB de RAM en Apple Silicon, sin dependencia de la nube, y gestiona la conversación completa (ASR + detección de turno + respuesta) en un único checkpoint.
- Diálogo hablado en tiempo real con detección de fin de turno: la cabeza de 0,82M parámetros clasifica el estado del turno cada 320 ms, lo que permite cortar la respuesta cuando el usuario termina de hablar o cuando interviene un tercero.
- Gestión de interrupciones (barge-in) en interfaces de voz: el modelo detecta interrupciones del usuario mientras el asistente está hablando (`playing=True` en `detect_turn`) y puede abortar o ajustar la respuesta.
- Front-end de speech-to-text para agentes de voz: el modelo actúa como ASR y se empareja con cualquier motor TTS externo, de modo que el desarrollador puede elegir la voz de salida sin cambiar el front-end.
- Despliegue en hardware de clase móvil o edge: la variante MLX 4-bit ocupa ~605–659 MB y la MLX 8-bit ~1,14 GB, lo que permite ejecución en dispositivos con memoria limitada.
- Prototipado de asistentes conversacionales con razonamiento breve: el modo Fast Think permite responder preguntas que requieren un cálculo o razonamiento corto (por ejemplo, aritmética) antes de emitir la respuesta hablada.
- Evaluación de pipelines de voz en investigación: el código de inferencia, la API de streaming por cláusulas y la CLI facilitan la reproducibilidad de experimentos de diálogo hablado.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Métrica | Valor |
|---|---|---|---|---|
| Halo Voice 1.1B | Speech Recognition | LibriSpeech test-clean | WER | 2,68 % |

Los datos anteriores son los declarados por el autor del modelo en el model-index de la model card (no verificados). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,31 GB en BF16 safetensors; 1,14 GB en MLX 8-bit; 659 MB en MLX 4-bit (el autor indica ~605 MB en 4-bit para hardware de clase móvil).
- GPU recomendadas: el autor indica que se ejecuta en una sola GPU; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, por el tamaño de los pesos (2,31 GB en BF16 y 659 MB en 4-bit); no se detallan modelos concretos de GPU de consumo.
- Apple Silicon: sí, con 8 GB de RAM según el autor.
- Opciones de despliegue: Transformers (librería declarada), motor de inferencia propio del repositorio `halo-voice` (API de streaming por cláusulas, CLI y UI de voz en tiempo real), y variantes MLX para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (el modelo procesa el front-end de audio a ~12,5–13 tokens/s y la detección de turno cada 320 ms, pero no se publican cifras de latencia extremo a extremo ni throughput).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Voice 1.1B | 1,11B (752,4M lenguaje + 362,3M audio) | No disponible | WER 2,68 % en LibriSpeech test-clean (declarado) | Apache 2.0 | Hugging Face (BF16, MLX 8-bit, MLX 4-bit) |
| Qwen3.5-0.8B (modelo base) | ~0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Cohere Transcribe 2.0 Nano (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar Halo Voice 1.1B con alternativas de la misma categoría (modelos audio-lenguaje compactos con detección de turno) en parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; el modelo es un audio-language model de 1,11B parámetros y el autor declara que está fuera de alcance el razonamiento profundo o tareas de código e investigación.
- Limitaciones de contexto o idioma: solo inglés; el autor declara explícitamente fuera de alcance el habla en idiomas distintos del inglés. La longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial con atribución y sin restricciones de copyleft; no obstante, el autor prohíbe presentar el habla generada por IA como humana sin divulgación.
- Caveats para producción: el WER de 2,68 % está declarado por el autor y marcado como no verificado; el modelo está orientado a voz en tiempo real y no a tareas de código o investigación; el despliegue en producción requiere emparejarlo con un motor TTS externo; no se documentan cifras de latencia extremo a extremo ni de throughput; el número de descargas (40) y likes (1) indica un modelo reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/edwixx/halo-1.1b
- Variante MLX 8-bit: https://huggingface.co/edwixx/halo-1.1b-mlx-8bit
- Variante MLX 4-bit: https://huggingface.co/edwixx/halo-1.1b-mlx-4bit
- Repositorio de código: https://github.com/anurag12-webster/halo-voice
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base de audio: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
