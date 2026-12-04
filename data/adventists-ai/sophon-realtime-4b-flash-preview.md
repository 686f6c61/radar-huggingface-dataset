# adventists-ai/Sophon-Realtime-4B-Flash-Preview

## Resumen

Sophon-Realtime-4B-Flash-Preview es un modelo de voz a voz (speech-to-speech) de 4.000 millones de parámetros desarrollado por adventists-ai, diseñado para conversación en tiempo real con full duplex nativo. A diferencia de los pipelines convencionales que dependen de un detector de actividad de voz (VAD) para decidir cuándo habla el asistente, este modelo evalúa cada 200 ms si el usuario ha terminado su turno y, mientras habla, distingue una interrupción real (barge-in) de un simple ruido de fondo o un eco. El modelo es quien decide cuándo empezar y cuándo callar.

Se trata de una preview independiente del modelo Sophon-Realtime-4B-Flash, pensada para pruebas de integración con el modo nativo full duplex de SGLang-Omni. Solo difiere del 4B-Flash en el submódulo `thinker/`; `talker/`, `voices/` y el resto del layout son idénticos, por lo que funciona como reemplazo directo. Está publicado bajo licencia Apache-2.0, soporta chino e inglés y se distribuye en safetensors con un repositorio de 13 GB.

La relevancia de esta versión radica en su métrica de turn-taking: sobre 34 conversaciones multiturno grabadas (158 turnos de usuario) transmitidas en tiempo real por `/v1/realtime` en una H100, responde 129 de 158 turnos con una latencia p50 de 0,40 s y p90 de 1,48 s, frente a 32 de 158 y p90 de 2,97 s del 4B-Flash en modo nativo. El AUC de detección de barge-in sube a 0,89-0,91 desde 0,46-0,62.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo speech-to-speech con submódulos `thinker/`, `talker/` y vocoder; pipeline audio-to-audio) |
| Parametros totales | 4B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 (ver `NOTICE` para los pesos contenidos) |
| Formato de pesos | safetensors |
| Libreria de inferencia | SGLang (SGLang-Omni) |
| Tamano del repositorio | 13,0 GB |
| Modo de interaccion | full duplex nativo (`interaction: native`) |
| Cadencia de decision de turno | cada 200 ms |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la estructura de módulos: un `thinker/` (el único componente que cambia respecto al 4B-Flash), un `talker/`, un conjunto de `voices/` y un vocoder. El pipeline declarado es audio-to-audio y la librería de referencia es SGLang, concretamente la rama `sophon-native-duplex` de SGLang-Omni. El modelo se sirve mediante `sgl-omni serve --enable-realtime`, exponiendo un endpoint WebSocket compatible con OpenAI Realtime en `/v1/realtime`.

La innovación principal es el control de turnos nativo: no hay puerta VAD. Cada 200 ms el modelo juzga si el usuario ha terminado de hablar y, durante su propia locución, clasifica si la señal entrante es una interrupción real, un back-channel o eco. El parámetro `--duplex.evidence_bound 1.5` permite exigir más evidencia antes de responder (menos respuestas prematuras, mayor latencia), y `--duplex.barge_in energy` cambia la política de parada al onset de la voz del usuario. No se han publicado datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Conversación de voz a voz en tiempo real con full duplex nativo: el modelo decide cuándo hablar y cuándo parar sin VAD externo.
- Detección de barge-in: distingue una interrupción real de un back-channel o de eco (AUC 0,89-0,91; 0 % de paradas falsas en silencio).
- Gestión de turnos multiturno con contexto conversacional (34 conversaciones grabadas, 158 turnos de usuario en la evaluación).
- Generación de etiquetas de sonido (sound tags) con una tasa de 0,32, similar al 4B-Flash (0,33).
- Multilingüe limitado a chino e inglés.
- Selección de voz mediante `--duplex.voice` (por ejemplo, `brand`).
- Sin soporte de tool calling ni function calling.
- Reconocimiento de emociones en la voz debilitado en esta versión (72,6 % frente a 82,1 % del 4B-Flash); las preguntas de género y estado de turno se mantienen similares.
- Compatible con el servidor vLLM-Omni de sophon-realtime y con la cascada de SGLang-Omni como reemplazo del 4B-Flash.

## Casos de uso

- Asistentes de voz conversacionales de baja latencia: con p50 de 0,40 s desde el final del turno del usuario hasta el primer audio, el modelo es adecuado para atención al cliente telefónica o por VoIP donde la naturalidad del turn-taking importa más que la profundidad de conocimiento.
- Agentes de voz con interrupciones: en escenarios donde el usuario corta al asistente a mitad de frase (soporte técnico, ventas), la detección de barge-in con AUC 0,89-0,91 evita que el modelo siga hablando o se detenga ante ruidos de fondo.
- Integración en pipelines SGLang-Omni existentes: al ser drop-in replacement del 4B-Flash (mismos `talker/`, `voices/` y layout), permite probar el modo nativo full duplex sin reescribir la infraestructura de serving.
- Pruebas de integración y validación de protocolos Realtime: el endpoint `/v1/realtime` compatible con OpenAI Realtime facilita conectar clientes existentes y verificar el comportamiento `interaction: native`.
- Kioscos o interfaces de voz embebidas: el tamaño de 4B y el despliegue con fracciones de memoria GPU configurables (`--thinker.gpu_memory_fraction`, `--tts_engine.gpu_memory_fraction`, `--vocoder.gpu_memory_fraction`) permiten repartir el modelo entre componentes en una sola GPU.
- Investigación en turn-taking y diálogo full duplex: la cadencia de decisión de 200 ms y los parámetros `evidence_bound` y `barge_in` ofrecen variables controlables para estudiar el equilibrio entre respuesta temprana y falsos positivos.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre 34 conversaciones multiturno grabadas (158 turnos de usuario) transmitidas en tiempo real por `/v1/realtime` en una H100. La latencia se mide desde el final del turno del usuario hasta el primer audio.

| Metrica | Esta preview (nativo) | 4B-Flash (nativo) | 4B-Flash + VAD gate (referencia) |
|---|---|---|---|
| Turnos respondidos | 129 / 158 | 32 / 158 | 137 / 158 |
| Latencia p50 | 0,40 s | 1,41 s | 0,35 s |
| Latencia p90 | 1,48 s | 2,97 s | 2,27 s |
| Respuestas no solicitadas | 18 | 16 | 34 |
| Turnos respondidos (ruta VAD-gated) | 144 / 158 | 137 / 158 | no disponible |
| AUC barge-in | 0,89-0,91 | 0,46-0,62 | no disponible |
| Paradas falsas en silencio | 0 % | no disponible | no disponible |
| Tasa de sound tags | 0,32 | 0,33 | 0,36 |
| Reconocimiento de emociones | 72,6 % | 82,1 % | no disponible |

VoiceBench, Big Bench Audio y Full-Duplex-Bench no se han vuelto a ejecutar en esta versión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 13 GB en safetensors y el serving reparte memoria por componentes con fracciones configurables (por ejemplo, `thinker` 0,18, `tts_engine` 0,14, `vocoder` 0,06).
- GPU de referencia en la evaluación: NVIDIA H100.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de 4B y el reparto por fracciones sugieren que podría caber en GPUs con suficiente VRAM, pero no se aportan cifras verificadas.
- Despliegue: SGLang-Omni en la rama `sophon-native-duplex` (`sgl-omni serve --enable-realtime`), servidor vLLM-Omni de sophon-realtime y cascada de SGLang-Omni.
- Endpoint: WebSocket `ws://127.0.0.1:8000/v1/realtime`, compatible con OpenAI Realtime.
- Throughput y latencia: p50 de 0,40 s y p90 de 1,48 s en H100 para el conjunto de evaluación descrito; no se publican cifras de throughput (tokens o audio por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Turn-taking | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-Preview | 4B | no disponible | Full duplex nativo, AUC barge-in 0,89-0,91 | Apache-2.0 | Hugging Face, SGLang-Omni (rama) |
| Sophon-Realtime-4B-Flash | 4B | no disponible | Full duplex nativo, AUC barge-in 0,46-0,62 | Apache-2.0 | Hugging Face |
| Sophon-Realtime-4B-Flash + VAD gate | 4B | no disponible | Dependiente de VAD externo, 137/158 respondidos | Apache-2.0 | Hugging Face |
| Sophon 32B (referencia de conocimiento) | 32B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos speech-to-speech de terceros en la información proporcionada.

## Limitaciones y advertencias

- Versión preview: VoiceBench, Big Bench Audio y Full-Duplex-Bench no se han vuelto a ejecutar; los resultados pueden no ser representativos de la versión estable.
- Regresión conocida en reconocimiento de emociones desde la voz: 72,6 % frente a 82,1 % del 4B-Flash sobre el mismo test de 800 elementos; se anuncia corrección en la próxima versión.
- Eco acústico: con altavoces, el modelo se detiene por su propio eco en más del 40 % de los casos; se recomienda usar auriculares o cancelación de eco en el cliente.
- Sin tool calling ni function calling: no apto para agentes que requieran invocar herramientas.
- Conocimiento limitado: mucho menor que los modelos de 32B, por lo que no es adecuado para tareas que dependan de conocimiento factual extenso.
- Idiomas restringidos a chino e inglés; no se declara soporte de castellano.
- Licencia Apache-2.0, pero el archivo `NOTICE` detalla los pesos contenidos; revisarlo antes de uso comercial.
- Clonación de voz: solo se deben clonar voces propias o para las que se tenga autorización explícita.
- El modo nativo full duplex depende de una rama no fusionada de SGLang-Omni (`sophon-native-duplex`); la estabilidad de la API no está garantizada hasta su integración upstream.
- Riesgo de alucinación en respuestas de voz no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-Preview
- Modelo base Sophon-Realtime-4B-Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Versión en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash-Preview
- Repositorio SGLang-Omni (rama `sophon-native-duplex`): https://github.com/adventists-ai/sglang-omni/tree/sophon-native-duplex
- Servidor sophon-realtime (vLLM-Omni): https://github.com/adventists-ai/sophon-realtime
