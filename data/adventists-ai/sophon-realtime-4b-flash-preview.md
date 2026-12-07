# adventists-ai/Sophon-Realtime-4B-Flash-Preview

## Resumen

Sophon-Realtime-4B-Flash-Preview es un modelo de voz a voz (speech-to-speech) en modo full-duplex nativo, publicado por adventists-ai como vista previa de su modelo Sophon-Realtime-4B-Flash. Su particularidad es que el propio modelo decide cuándo hablar y cuándo callar: cada 200 ms evalúa si el usuario ha terminado su turno y, mientras habla, distingue si el usuario le está interrumpiendo de verdad o solo emitiendo retroalimentación conversacional o eco. No depende de un detector de actividad de voz (VAD) externo.

La arquitectura se organiza en componentes separados: un módulo `thinker/` (el único que cambia respecto a 4B-Flash), un `talker/` para la síntesis y un conjunto de voces (`voices/`). El repositorio ocupa 13 GB en formato safetensors y se sirve mediante SGLang-Omni con una API compatible con OpenAI Realtime. Solo soporta chino e inglés.

Es relevante porque aborda uno de los problemas prácticos más difíciles de los asistentes de voz: la gestión natural de turnos (turn-taking) y la interrupción (barge-in) sin latencias artificiales. Frente a la versión estable con compuerta VAD, esta vista previa mejora notablemente la tasa de respuesta y reduce las respuestas no solicitadas, a costa de una regresión conocida en reconocimiento de emociones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech con componentes thinker/talker/vocoder (SGLang-Omni) |
| Parametros totales | 4B (denominacion del modelo; desglose por componente no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | audio-to-audio |
| Libreria | sglang |
| Tamano del repositorio | 13.0 GB |
| Modalidad de interaccion | full-duplex nativo (`interaction: native`) |
| Granularidad de decision de turno | cada 200 ms |

## Arquitectura y entrenamiento

El modelo es un sistema de voz a voz compuesto por varios modulos coordinados: un `thinker/` que procesa la entrada y decide el comportamiento conversacional, un `talker/` que genera la respuesta hablada y un vocoder para la sintesis final, junto con un directorio de voces predefinidas. La innovacion central de esta vista previa reside en el `thinker/`: sustituye la compuerta VAD por un juicio propio cada 200 ms sobre si el usuario ha terminado de hablar y, durante la locucion del modelo, sobre si una interrupcion es real o solo retroalimentacion o eco. El resto de componentes (`talker/`, `voices/` y la estructura) es identico a Sophon-Realtime-4B-Flash, por lo que funciona como reemplazo directo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que la version estable 4B-Flash se mantiene sin cambios y que esta vista previa solo modifica el modulo `thinker/`. El despliegue se realiza mediante la rama `sophon-native-duplex` de SGLang-Omni, pendiente de fusion upstream (PR #4985), y tambien es compatible con el servidor vLLM-Omni de sophon-realtime.

## Capacidades

- Conversacion de voz a voz en tiempo real con modo full-duplex nativo.
- Decision autonoma de turno: detecta el final del turno del usuario cada 200 ms sin VAD externo.
- Gestion de barge-in: distingue una interrupcion real de retroalimentacion conversacional o eco (AUC 0.89-0.91).
- Supresion de respuestas no solicitadas: 18 respuestas no pedidas frente a 34 de la referencia con VAD.
- Capacidad de retencion ante retroalimentacion: se contiene en el 70.9% de los casos.
- Seleccion de voz e idioma mediante parametros (`--duplex.language`, `--duplex.voice`).
- API compatible con OpenAI Realtime (`/v1/realtime`).
- Soporte multilingue limitado a chino e ingles.
- Sin soporte de tool calling ni function calling.

## Casos de uso

- Asistentes de voz interactivos de baja latencia: con una latencia p50 de 0.40 s desde el final del turno del usuario hasta el primer audio, es adecuado para interfaces conversacionales donde la naturalidad del turno importa mas que la riqueza de conocimiento.
- Atencion al cliente telefonica automatizada: la gestion nativa de interrupciones permite que el usuario corte al agente sin que este se detenga por ruidos o asentimientos, reduciendo fricciones en conversaciones multi-turno.
- Sistemas de compania o acompanamiento conversacional: la capacidad de ignorar retroalimentacion ("ya", "si", "mmm") evita respuestas fuera de lugar en dialogos largos y pausados.
- Pruebas de integracion de pipelines de voz en produccion: al ser un reemplazo directo de 4B-Flash, sirve para validar el comportamiento full-duplex en SGLang-Omni antes de adoptar la version estable.
- Prototipos de agentes de voz para entornos controlados: con auriculares o cancelacion de eco en el cliente, permite experimentar con interaccion bidireccional sin compuerta VAD.
- Investigacion en interaccion humano-maquina: los datos de barge-in y retencion de retroalimentacion (AUC 0.89-0.91, 0% de paradas falsas en silencio) lo hacen util para estudiar turn-taking en sistemas hablados.
- Demos de voz en chino e ingles: cubre los dos idiomas soportados para prototipos de asistentes bilingues en esos mercados.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 34 conversaciones multi-turno grabadas (158 turnos de usuario), transmitidas en tiempo real por `/v1/realtime` en una H100. La latencia se mide desde el final del turno del usuario hasta el primer audio.

| Metrica | Esta preview (nativo) | 4B-Flash (nativo) | 4B-Flash + VAD (referencia) |
|---|---|---|---|
| Turnos respondidos | 129 / 158 | 32 / 158 | 137 / 158 |
| Latencia p50 | 0.40 s | 1.41 s | 0.35 s |
| Latencia p90 | 1.48 s | 2.97 s | 2.27 s |
| Respuestas no solicitadas | 18 | 16 | 34 |

Otras metricas reportadas:

| Metrica | Valor |
|---|---|
| AUC de barge-in (corte real vs retroalimentacion/silencio) | 0.89-0.91 (4B-Flash: 0.46-0.62) |
| Paradas falsas en silencio | 0% |
| Turnos respondidos en ruta con VAD | 144 / 158 (4B-Flash: 137) |
| Tasa de etiquetas de sonido | 0.32 (4B-Flash: 0.33; referencia: 0.36) |
| Full-Duplex-Bench v1.0 (media de 4 tareas) | 97.0 (4B-Flash con VAD: 96.3) |
| Retencion en retroalimentacion | 70.9% (referencia: 94.5%) |
| Reconocimiento de emociones (test de 800 items) | 72.6% (4B-Flash: 82.1%) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; la configuracion de referencia reparte memoria por componente con fracciones de GPU (`--thinker.gpu_memory_fraction 0.18`, `--tts_engine.gpu_memory_fraction 0.14`, `--vocoder.gpu_memory_fraction 0.06`).
- GPU recomendada en la model card: NVIDIA H100 para las pruebas de latencia reportadas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el repositorio de 13 GB y la orquestacion multi-componente sugieren requisitos superiores a una unica GPU de consumo.
- Despliegue: SGLang-Omni (rama `sophon-native-duplex`, pendiente de fusion en PR #4985), vLLM-Omni mediante sophon-realtime, y cascada SGLang-Omni en sustitucion de 4B-Flash.
- API: endpoint `/v1/realtime` compatible con OpenAI Realtime sobre WebSocket.
- Latencia reportada: p50 de 0.40 s y p90 de 1.48 s desde el final del turno hasta el primer audio en H100.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex nativo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-Preview | 4B | no disponible | Si | zh, en | Apache-2.0 | Hugging Face (preview) |
| Sophon-Realtime-4B-Flash | 4B | no disponible | No (requiere VAD) | zh, en | Apache-2.0 | Hugging Face (estable) |
| Sophon-Realtime-32B (mencionado) | 32B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara de forma directa con 4B-Flash y su variante con compuerta VAD. No se dispone de datos de otros modelos de voz a voz de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Es una vista previa: la model card recomienda usar 4B-Flash para despliegues estables.
- Regresion conocida en reconocimiento de emociones a partir de la voz: 72.6% frente a 82.1% de 4B-Flash en el mismo test de 800 items; se anuncia correccion en la proxima version.
- Habla con mas frecuencia ante retroalimentacion conversacional que la variante con compuerta VAD (retencion del 70.9% frente al 94.5%).
- Requiere auriculares o cancelacion de eco en el cliente: con altavoces, el modelo se detiene por su propio eco en mas del 40% de los casos.
- Sin soporte de tool calling ni function calling.
- Conocimiento factual muy inferior al de los modelos de 32B.
- Solo chino e ingles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0; el archivo `NOTICE` detalla los pesos de terceros incluidos. Solo se debe clonar la propia voz o voces para las que se tenga autorizacion explicita.
- El modo nativo depende de una rama no fusionada de SGLang-Omni (PR #4985), lo que implica riesgo de cambios en la API hasta su integracion upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash-Preview
- Version estable 4B-Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Version en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-4B-Flash-Preview
- Repositorio SGLang-Omni (rama native duplex): https://github.com/adventists-ai/sglang-omni/tree/sophon-native-duplex
- Pull request upstream: https://github.com/sgl-project/sglang-omni/pull/4985
- Servidor sophon-realtime (vLLM-Omni): https://github.com/adventists-ai/sophon-realtime
