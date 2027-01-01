# ArifiLabs/Sidechat-GGUF

## Resumen

Sidechat-GGUF es una cuantización en formato GGUF del clasificador `pipecat-ai/sidechat` (`side-r9tt-ettin-32m-s1`), desarrollada por ArifiLabs. El modelo resuelve un problema concreto en asistentes de voz: distinguir si una frase captada por el micrófono va dirigida al asistente (un comando o una petición real) o si forma parte de una conversación lateral, un diálogo de televisión o ruido de fondo. Es, por tanto, una puerta de control (*chatter gate*) que decide si el sistema debe activar el reconocimiento de voz y el LLM posterior.

Se trata de un clasificador de texto compacto basado en una columna vertebral Ettin de 32 millones de parámetros (32 789 895 pesos según los metadatos del Hub), con licencia BSD-2-Clause y soporte únicamente para inglés. El artefacto GGUF pesa 37,3 MiB en cuantización Q8_0 y está pensado para ejecutarse en CPU con una latencia declarada de 12 a 15 ms y 0 MiB de VRAM, lo que lo hace apto para dispositivos de sala de estar o entornos embebidos sin GPU.

Su relevancia actual radica en que permite habilitar seguimiento sin palabra de activación (*zero-wake follow-ups*) y coordinación de activación en dos etapas, manteniendo historial multi-turno, sin añadir carga al LLM principal. El proyecto está marcado como legado: ArifiLabs ha anunciado que sustituirá `llama-voice.cpp` por un motor de audio Vulkan llamado Sada, aunque el repositorio permanecerá en línea como archivo histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de texto basado en Ettin (encoder); arquitectura interna detallada no disponible |
| Parametros totales | 32 789 895 (aproximadamente 32M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única variante publicada, 37,3 MiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | BSD-2-Clause (pesos); runtime y scripts de conversión de Arifi Labs: MITNC-1.0 |
| Formato de pesos | GGUF (archivo `sidechat.gguf`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto derivado de `pipecat-ai/sidechat`, identificado en la model card como `side-r9tt-ettin-32m-s1`, con una columna vertebral Ettin (encoder) de 32M parámetros bajo licencia MIT en el backbone y BSD-2-Clause en el modelo. La tarea de la pipeline es `text-classification`: recibe texto (presumiblemente transcripciones de STT) y emite una decisión sobre si la intervención está dirigida al asistente o es charla lateral o audio de televisión.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas de entrenamiento. El repositorio de ArifiLabs es una conversión a GGUF (relación `base_model_relation: quantized`) para el runtime nativo C++20 `llama-voice.cpp v0.7.3`, sin reentrenamiento declarado. El runtime admite historial multi-turno para seguimientos sin palabra de activación y coordinación de activación en dos etapas.

## Capacidades

- Clasificación binaria/multiclase de texto para decidir si una frase va dirigida al asistente de voz o es conversación lateral.
- Filtrado de diálogo de televisión, YouTube y voces de fondo en entornos domésticos.
- Soporte de historial multi-turno para seguimientos sin palabra de activación (*zero-wake follow-ups*).
- Coordinación de activación en dos etapas (*Stage-2 clean-owner wake coordination*).
- Integración como *chatter gate* previo a un motor STT (el ejemplo de la model card lo combina con `cohere-transcribe-2.0-nano-q5_0.gguf`).
- Ejecución en CPU con latencia baja (12,6 a 15,5 ms) y 0 MiB de VRAM.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es exclusivamente un clasificador.

## Casos de uso

- Asistentes de voz en salones con televisión: el modelo actúa como puerta previa al STT y descarta el audio de TV o de conversaciones entre otras personas antes de invocar al LLM, reduciendo activaciones falsas.
- Seguimiento sin palabra de activación: tras una primera interacción legítima, el modelo usa el historial multi-turno para aceptar peticiones de seguimiento del mismo usuario sin exigir de nuevo la palabra clave.
- Coordinación de activación en dos etapas: en un sistema con detección de palabra clave, el clasificador valida en segunda etapa que la frase posterior pertenece realmente al propietario antes de despertar el pipeline completo.
- Integración en pipelines de voz embebidos: al ejecutarse en CPU con 12-15 ms y 0 MiB de VRAM, puede desplegarse en dispositivos sin GPU (Raspberry Pi, mini-PC, altavoces inteligentes) como filtro previo al reconocimiento de voz.
- Filtrado de ruido conversacional en oficinas o espacios compartidos: descarta charla entre compañeros antes de enviar audio a un STT en la nube, reduciendo coste y consumo de ancho de banda.
- Combinación con bloqueo de hablante: la model card recomienda emparejarlo con WeSpeaker en ventanas de seguimiento para que voces de fondo no propietarias no engañen a un clasificador puramente textual.
- Evaluación comparativa de motores de voz: el repositorio forma parte de una colección de 26 GGUFs de voz de ArifiLabs con comparador de audio en vivo, útil para seleccionar modelos de gating en un pipeline concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (exactitud, F1, AUC) en la información disponible. Los únicos datos de rendimiento declarados son de latencia y huella:

| Metrica | Valor |
|---|---|
| Latencia en CPU (llama-voice.cpp v0.7.3) | 12,6 a 15,5 ms (frente a 17 a 58 ms de referencia) |
| VRAM en GPU | 0 MiB |
| Tamano del artefacto | 37,3 MiB (Q8_0) |
| Pruebas del runtime | 48/48 tests superados en v0.7.3 |

## Requisitos de hardware

- VRAM para inferencia: 0 MiB; el modelo corre íntegramente en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) porque no son necesarios.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (mini-PC, Raspberry Pi, altavoces inteligentes) dado su tamaño de 37,3 MiB.
- Opciones de despliegue: runtime nativo `llama-voice.cpp v0.7.3` mediante `llama-voice-cli` y `llama-voice-server`; el formato GGUF es compatible en principio con otros runtimes GGUF, aunque la model card solo verifica `llama-voice.cpp`.
- Latencia y throughput estimados: 12,6 a 15,5 ms por inferencia en CPU según el autor; throughput no disponible.
- Integración típica: `llama-voice-server --chatter-gate-model models/sidechat.gguf --stt models/cohere-transcribe-2.0-nano-q5_0.gguf`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La colección de ArifiLabs incluye otros 25 GGUFs de voz (26 en total), pero no se detallan sus nombres, tamaños ni métricas, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ArifiLabs/Sidechat-GGUF | 32,8M | No disponible | BSD-2-Clause | GGUF, 352 descargas |
| pipecat-ai/sidechat (base) | No disponible | No disponible | BSD-2-Clause | Hugging Face (modelo original) |
| Otros GGUFs de voz de ArifiLabs | No disponible | No disponible | No disponible | Colección Local Voice AI (GGUF) |

## Limitaciones y advertencias

- El modelo solo procesa texto: no analiza el audio directamente, por lo que depende de la calidad de la transcripción STT previa.
- Soporte exclusivo de inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Un clasificador puramente textual puede ser engañado por voces de fondo no propietarias; la model card recomienda emparejarlo con bloqueo de hablante (WeSpeaker) en ventanas de seguimiento.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos/negativos en la decisión de activación; no se publican métricas de precisión o recall.
- Proyecto marcado como legado: `llama-voice.cpp` será sustituido por el motor Sada (Vulkan); el repositorio quedará como archivo histórico, lo que puede afectar al mantenimiento y a la compatibilidad futura.
- Longitud de contexto no documentada, lo que limita saber cuánto historial multi-turno admite realmente.
- Licencia BSD-2-Clause permisiva para uso comercial en los pesos; el runtime y los scripts de conversión de Arifi Labs usan MITNC-1.0, cuya compatibilidad comercial debe revisarse antes de producción.
- Solo se publica una cuantización (Q8_0); no hay variantes más pequeñas ni de mayor precisión en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Sidechat-GGUF
- Modelo original: https://huggingface.co/pipecat-ai/sidechat
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Showcase interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
