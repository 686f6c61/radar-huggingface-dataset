# ArifiLabs/Sidechat-GGUF

## Resumen

Sidechat-GGUF es la conversión a formato GGUF del modelo `pipecat-ai/sidechat` (variante `side-r9tt-ettin-32m-s1`), un clasificador de texto compacto de unos 32,8 millones de parámetros construido sobre el backbone Ettin-32M. Lo publica ArifiLabs como pieza de su runtime nativo en C++20 `llama-voice.cpp`, orientado a asistentes de voz locales.

El modelo resuelve un problema muy concreto en asistentes de voz siempre activos: distinguir si una frase va dirigida al asistente o si forma parte de una conversación lateral, del diálogo de una televisión o de ruido de fondo. Se usa como "chatter gate" (puerta de conversación) antes de activar el reconocimiento de voz y el modelo de lenguaje, de modo que el asistente no se dispare con cualquier voz que oiga en el salón.

Su relevancia práctica está en el coste: un único fichero GGUF de 37,3 MiB que se ejecuta en CPU en torno a 12-15 ms por inferencia y sin VRAM de GPU, lo que permite integrar el filtrado semántico en dispositivos de bajo consumo y en pipelines de voz en tiempo real. Admite historial de conversación multi-turno para seguimientos sin palabra de activación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone Ettin-32M, clasificador de texto) |
| Parametros totales | 32.789.895 (aproximadamente 32,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye un único GGUF de 37,3 MiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | BSD-2-Clause (backbone Ettin bajo MIT) |
| Formato de pesos | GGUF (`sidechat.gguf`) |

## Arquitectura y entrenamiento

El modelo base `pipecat-ai/sidechat` es un clasificador de texto compacto de la familia Ettin, un backbone encoder de 32 millones de parámetros. La tarea para la que fue entrenado es la clasificación binaria o de relevancia: determinar si un enunciado está dirigido a un asistente de voz frente a conversación lateral, diálogo de televisión u otras fuentes de habla ambiental. El autor del modelo original es Daily / Pipecat.

La versión publicada por ArifiLabs es una cuantización a GGUF del modelo original, pensada para ejecutarse con el runtime `llama-voice.cpp` (C++20 sobre ggml). El repositorio incluye los scripts de conversión (`tools/convert_sidechat_to_gguf.py`), la implementación del modelo (`src/models/sidechat.cpp`) y la integración en el pipeline de STT (`src/models/stt_pipeline.cpp`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

Una innovación destacable del uso práctico es la coordinación de activación en dos etapas: el clasificador actúa como puerta semántica y el autor recomienda combinarlo con un bloqueo de hablante (WeSpeaker) en las ventanas de seguimiento para evitar que voces de fondo que no son del propietario engañen a una puntuación puramente textual.

## Capacidades

- Clasificación de texto para distinguir comandos dirigidos al asistente de conversación lateral o audio de fondo (chatter gating).
- Soporte de historial de conversación multi-turno para seguimientos sin palabra de activación (zero-wake follow-ups).
- Coordinación de activación en dos etapas (Stage-2 clean-owner wake coordination).
- Integración en pipelines de voz en tiempo real junto a modelos de reconocimiento de voz (STT).
- Ejecución en CPU con latencia muy baja (12-15 ms) y sin consumo de VRAM.
- No dispone de capacidades generativas, de razonamiento general, de código ni de visión: es exclusivamente un clasificador.

## Casos de uso

- Asistentes de voz siempre activos en salones con televisión: el modelo filtra el diálogo de la TV y las conversaciones entre personas antes de activar el STT y el LLM, reduciendo falsos positivos de activación.
- Seguimiento conversacional sin palabra de activación: gracias al historial multi-turno, el asistente puede responder a réplicas de seguimiento del usuario dentro de una ventana temporal, manteniendo la puerta de clasificación activa para descartar voces ajenas.
- Dispositivos de bajo consumo (Raspberry Pi, mini-PC, altavoces inteligentes): al ejecutarse en CPU en 12-15 ms y ocupar 37,3 MiB, cabe en hardware sin GPU y deja recursos libres para el resto del pipeline de voz.
- Integración en pipelines de voz con `llama-voice.cpp`: el servidor de voz (`llama-voice-server`) acepta el GGUF como `--chatter-gate-model` junto a un modelo STT, formando un flujo de detección de habla más filtrado semántico.
- Sistemas de atención al cliente por voz en entornos ruidosos: el clasificador descarta conversaciones de fondo de la oficina o de otros clientes antes de procesar la petición del usuario.
- Investigación en detección de palabra de activación semántica: sirve como componente ligero y reproducible (licencia BSD-2-Clause) para experimentar con gating basado en texto en lugar de únicamente en energía o VAD acústico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es la latencia de inferencia en CPU: aproximadamente 12-15 ms por ejecución, con 0 MiB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecución en CPU).
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo está optimizado para CPU.
- Opciones de despliegue: runtime nativo `llama-voice.cpp` (CLI `llama-voice-cli` y servidor `llama-voice-server`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 12-15 ms por inferencia en CPU según el autor; throughput no disponible.
- Tamaño en disco: 37,3 MiB para el único fichero GGUF (`sidechat.gguf`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `pipecat-ai/sidechat` es la alternativa directa (mismos pesos en formato original, no GGUF), y el ecosistema de detectores de palabra de activación (VAD acústicos como Silero VAD) resuelve un problema adyacente pero con una señal distinta (acústica frente a semántica). No se han encontrado comparativas cuantitativas publicadas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Sidechat-GGUF (este) | 32,8 M | No disponible | BSD-2-Clause | GGUF |
| pipecat-ai/sidechat | 32,8 M | No disponible | BSD-2-Clause | Pesos originales |
| VAD acústicos (p. ej. Silero VAD) | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Es un clasificador de texto: no genera respuestas ni razona; su utilidad depende por completo de que el STT previo transcriba correctamente el audio.
- El propio autor advierte de que la puntuación es solo textual y puede ser engañada por voces de fondo; recomienda combinarlo con bloqueo de hablante (WeSpeaker) en ventanas de seguimiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos y falsos negativos) en entornos con mucho ruido o habla solapada.
- La licencia del modelo es BSD-2-Clause, permisiva para uso comercial; sin embargo, el runtime, los conversores y la documentación de ArifiLabs se distribuyen bajo MITNC-1.0, una variante de MIT con una exclusión que impide a Anthropic/Claude usar, entrenar con o raspar el trabajo de Arifi Labs. Equipos con escáneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben contactar con el autor para confirmación por escrito.
- No se dispone de información sobre la longitud de contexto soportada ni sobre el número de turnos máximos en el historial de conversación.
- El repositorio tiene un tamaño declarado de 0.0 GB en los metadatos del Hub, aunque el fichero GGUF pesa 37,3 MiB; conviene verificar la descarga con el checksum SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Sidechat-GGUF
- Modelo base: https://huggingface.co/pipecat-ai/sidechat
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección de 26 Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
- Contacto de licencias: angelo.arifi@arifilabs.com
