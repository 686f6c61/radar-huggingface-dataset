# ArifiLabs/openWakeWord-GGUF

## Resumen

openWakeWord-GGUF es un paquete de detección de palabras de activación (wake word) empaquetado en un único fichero GGUF de 4,71 MiB que integra las tres etapas del pipeline original de openWakeWord: espectrograma mel, embeddings de voz de Google y cinco clasificadores de wake word. Lo publica ArifiLabs a partir del proyecto upstream de David Scripka (openWakeWord, licencia Apache-2.0), que originalmente se ejecuta en Python con ONNX Runtime, y lo adapta para su uso en el runtime nativo en C++20 llama-voice.cpp.

El modelo resuelve un problema muy concreto: la detección continua 24/7 de palabras de activación en local, con un consumo de aproximadamente el 3-5 % de un núcleo de CPU y 0 MiB de VRAM, sin dependencias de Python. Incluye los cinco wake words integrados del proyecto original: hey_jarvis, alexa, hey_mycroft, hey_rhasspy y timer. Se complementa con verificación fonética de etapa 2 y VAD-SPOTTER para reducir falsos positivos en entornos ruidosos.

Su relevancia actual radica en que permite montar asistentes de voz locales (por ejemplo, un servidor Wyoming para Home Assistant) con un único binario C++ y sin GPU, lo que encaja en despliegues de domótica, dispositivos embebidos y entornos de baja potencia donde Python y ONNX Runtime resultan demasiado pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de clasificación de audio: espectrograma mel + embeddings de voz de Google + 5 clasificadores de wake word, empaquetado en GGUF |
| Parametros totales | 1.234.214 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de audio, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuye un único GGUF de 4,71 MiB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos upstream); runtime y conversores bajo MITNC-1.0 |
| Formato de pesos | GGUF (fichero openwakeword.gguf, 4,71 MiB) |

## Arquitectura y entrenamiento

El modelo no es un transformer generativo, sino un pipeline de clasificación de audio en tres etapas heredado de openWakeWord: (1) extracción de características mediante espectrograma mel, (2) extracción de embeddings de voz con el modelo de Google, y (3) cinco clasificadores de wake word independientes, uno por cada palabra de activación. ArifiLabs convierte las tres etapas y los cinco clasificadores en un único GGUF que ejecuta el runtime llama-voice.cpp en C++20 con backend ggml.

El autor no documenta en la model card el número de tokens, la composición del dataset ni si hubo ajuste fino adicional sobre el modelo original. Sí indica que el paquete añade verificación fonética de etapa 2 y VAD-SPOTTER como capa complementaria para entornos ruidosos, y que puede combinarse con --wake-verify, WeSpeaker y DPDFNet para reducir falsos disparos provocados por televisión o pódcast. Se incluye un checksum SHA-256 del fichero GGUF en el repositorio.

## Capacidades

- Detección de cinco palabras de activación integradas: hey_jarvis, alexa, hey_mycroft, hey_rhasspy y timer.
- Clasificación de audio en tiempo real con consumo de aproximadamente el 3-5 % de un núcleo de CPU y 0 MiB de VRAM.
- Ejecución 24/7 en C++20 puro, sin Python ni ONNX Runtime.
- Integración con el servidor Wyoming de llama-voice-server para Home Assistant, combinable con VAD (Silero VAD v5) y STT (por ejemplo, cohere-transcribe-2.0-nano-q5_0).
- Verificación fonética de etapa 2 y VAD-SPOTTER para reducir falsos positivos.
- Soporte de emparejamiento con --wake-verify, WeSpeaker y DPDFNet en entornos ruidosos.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multimodales más allá de la clasificación de audio.

## Casos de uso

- Asistente de voz local para Home Assistant: el modelo se carga en llama-voice-server como detector de wake word junto a un VAD y un modelo STT, de modo que el sistema escucha de forma continua sin enviar audio a la nube y con consumo mínimo de CPU.
- Dispositivos embebidos de baja potencia: al requerir 0 MiB de VRAM y solo un 3-5 % de un núcleo, es adecuado para Raspberry Pi, mini-PC o hardware con CPU limitada que debe permanecer siempre activo.
- Detección de activación en entornos con ruido de fondo: la combinación con verificación fonética de etapa 2 y VAD-SPOTTER permite filtrar falsos disparos causados por televisión, pódcast o conversaciones de fondo.
- Automatización de domótica por voz: los wake words timer y hey_jarvis permiten disparar temporizadores o rutinas del hogar con una latencia baja y sin dependencias de Python.
- Sustitución de pipelines Python/ONNX en producción: equipos que ya usan openWakeWord pueden migrar a un único binario C++ con el mismo comportamiento de detección y menos superficie de ataque y dependencias.
- Prototipado de asistentes de voz en local: sirve como primera etapa de un stack completo de voz (wake word + VAD + STT + TTS) todo en GGUF, útil para pruebas de concepto sin GPU.
- Integración en aplicaciones de escritorio o servidores C++: al ser un GGUF consumible por llama-voice.cpp, se puede incrustar en servicios nativos que necesiten activación por voz sin añadir un intérprete de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de eficiencia operativa: aproximadamente el 3-5 % de un núcleo de CPU y 0 MiB de VRAM para la ejecución 24/7, sin cifras de precisión, recall ni tasa de falsos positivos.

## Requisitos de hardware

- VRAM: 0 MiB; el modelo se ejecuta íntegramente en CPU.
- CPU: aproximadamente el 3-5 % de un núcleo para la detección continua 24/7.
- GPU: no requiere GPU; funciona en cualquier CPU que soporte el runtime C++20/ggml de llama-voice.cpp.
- Cabe en cualquier dispositivo consumer, incluidos Raspberry Pi y mini-PC de bajo consumo.
- Despliegue: llama-voice-cli para descarga y llama-voice-server como servidor Wyoming; el fichero GGUF puede cargarse directamente en el runtime llama-voice.cpp.
- Latencia y throughput: no disponibles de forma explícita; la model card solo indica el consumo de CPU mencionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openWakeWord-GGUF (ArifiLabs) | 1.234.214 | No aplica (clasificación de audio) | ~3-5 % de 1 núcleo, 0 MiB VRAM | Apache-2.0 (pesos) / MITNC-1.0 (runtime) | GGUF en Hugging Face |
| openWakeWord original (dscripka) | No disponible | No aplica | Requiere Python + ONNX Runtime | Apache-2.0 | Repositorio GitHub |
| Alternativas de keyword spotting (por ejemplo, Porcupine, Snowboy) | No disponible | No aplica | No disponible | Propietarias o no disponibles | No disponible en la información proporcionada |

La comparación se limita al proyecto upstream, ya que no se han proporcionado datos de otros modelos de keyword spotting en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés y únicamente las cinco palabras de activación integradas; no permite añadir wake words personalizadas sin reentrenar o convertir nuevos clasificadores.
- No es un modelo generativo: no genera texto, no razona y no admite tool calling ni agentes.
- La tasa de falsos positivos en entornos ruidosos no está cuantificada en la model card; el autor recomienda combinar con --wake-verify, WeSpeaker y DPDFNet para reducirla.
- La licencia de los pesos es Apache-2.0, pero el runtime, los conversores y la documentación de ArifiLabs usan MITNC-1.0, que excluye a Anthropic/Claude del uso, el scraping y el entrenamiento; los equipos con escáneres de cumplimiento que marquen LicenseRef-MITNC-1.0 deben solicitar confirmación por correo.
- El repositorio tiene un tamaño declarado de 0.0 GB en los metadatos del Hub, aunque el fichero GGUF pesa 4,71 MiB; conviene verificar la descarga con el checksum SHA-256 incluido.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos del Hub, con solo 199 descargas y 1 like, por lo que la validación comunitaria es muy limitada.
- No se documentan sesgos, datos de entrenamiento ni evaluación de robustez acústica más allá de las menciones cualitativas a VAD-SPOTTER y la verificación fonética.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Upstream openWakeWord (David Scripka): https://github.com/dscripka/openWakeWord
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
