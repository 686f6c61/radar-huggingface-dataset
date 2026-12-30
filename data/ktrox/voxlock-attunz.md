# KTrox/VoxLock-Attunz

## Resumen

VoxLock Attunz (KTrox/VoxLock-Attunz) es una familia de modelos de extraccion de hablante objetivo (voiceprint-lock) en streaming, con 5,3 millones de parametros y un paso causal de 16 ms, posentrenada y empaquetada por Attunz para aislar en tiempo real al hablante principal en conversaciones bilingues ingles-mandarin. Deriva de YamiSukkehirho/voxlock-distill (variante x7-longcall-fd64x4-h256, a su vez destilada de arbazsiddiqui/voxlock, licencia Apache-2.0).

El problema que resuelve es el bloqueo de arranque en frio (cold-start deadlock) de los LSTM causales: cuando un interlocutor de fondo habla antes que el usuario inscrito, el modelo base filtraba voz ajena. Segun la model card, sobre 5 benchmarks publicos (N = 761 grabaciones) reduce la fuga media de voz ajena en arranque en frio del 57,06 % (VoxLock v2 oficial, 27M) y 56,33 % (VoxLock-Distill) al 39,41 % (A35) y 35,80 % (A50), con 70,5 MiB de RAM activa en ONNX (-52,0 % frente a v2 oficial).

Se distribuye con dos pesos interpolados distintos, A35 (equilibrado) y A50 (mayor supresion de voz ajena), en formato ONNX y CoreML, con soporte de Apple Silicon y Neural Engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal de separacion por subbandas (Band-Split RNN) con LSTM causal y extractor de huella de voz ECAPA-TDNN congelado; inferencia en streaming con paso de 16 ms |
| Parametros totales | 5,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; ventana causal de 16 ms por paso) |
| Tipos de cuantizacion | no disponible (pesos ONNX y CoreML; el detalle de precision no se indica en la informacion disponible) |
| Idiomas soportados | Ingles (en), mandarin (zh) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y CoreML |

## Arquitectura y entrenamiento

La model card describe una red de separacion por subbandas (Band-Split RNN) causal con LSTM y un extractor de huella de voz ECAPA-TDNN preentrenado. El modelo se deriva de YamiSukkehirho/voxlock-distill (configuracion x7-longcall-fd64x4-h256), destilado de arbazsiddiqui/voxlock. La innovacion principal es el ajuste fino con anclas congeladas y deriva cero: se congelan el ECAPA-TDNN y los 29 bufferes de BatchNorm de las subbandas y del masker para evitar que el ajuste fino con lotes pequenos desplace las estadisticas de normalizacion y provoque el colapso del espacio de hablantes con voces no vistas.

Se ofrecen dos juegos de pesos interpolados: VoxLock Attunz A35 (equilibrado, 5,3 M) y VoxLock Attunz A50 (mayor supresion de voz ajena). No se detallan en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. En la demo del escenario A (hablante de fondo primero, solapamiento posterior), A35 reduce la fuga de 8 palabras (-49,8 dB) a 0 palabras (-61,8 dB, 12,0 dB mas de profundidad y 5x menos CPU a un nucleo) frente a VoxLock v2 oficial. En el clip upstream bystander_000 (14,0 s), A35 suprime la voz final de fondo a -84,0 dB frente a -76,2 dB de v2 oficial (7,8 dB mas profundo).

## Capacidades

- Extraccion de hablante objetivo en streaming con bloqueo por huella de voz (voiceprint-lock) y paso causal de 16 ms.
- Aislamiento de voz del hablante inscrito en presencia de otros hablantes, incluido el caso de voz ajena previa al usuario (arranque en frio) y solapamiento.
- Supresion profunda de voz de fondo (hasta -84,0 dB en el clip de demo) con dos perfiles ajustables (A35 y A50).
- Audio a audio en tiempo real, orientado a dictado y ASR en streaming.
- Bilingue ingles y mandarin, con etiqueta multilingue.
- Ejecucion en Apple Silicon con backend CoreML y Neural Engine (8,06 MiB, 1,64 ms por paso de 32 ms).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni funcionamiento como agente.

## Casos de uso

- Dictado en tiempo real: el modelo aislar la voz del usuario antes de la transcripcion, de modo que un ASR en streaming recibe audio limpio y comete menos errores cuando hay conversacion de fondo en una oficina abierta.
- Reuniones con varios hablantes: con la huella de voz del ponente inscrita, el sistema entrega solo su pista de audio, lo que simplifica la transcripcion por hablante y el resumen posterior.
- Llamadas de voz en espacios compartidos: la supresion de hasta -84 dB en la cola de fondo evita que la voz de colegas se cuele en grabaciones de llamadas o en la transcripcion de voz de un asistente.
- Preprocesado de ASR en produccion: el modelo consume 70,5 MiB de RAM activa en ONNX (-52,0 % frente a v2 oficial), lo que permite ejecutarlo en el mismo dispositivo que el ASR en movil o portatil con CPU reducida (6,0x a 6,8x menos carga de un nucleo en Apple M5 Max).
- Aplicaciones de Apple Silicon: con 8,06 MiB y 1,64 ms por paso de 32 ms en Neural Engine, encaja en apps de escritorio o movil que necesiten dictado o aislamiento de voz en tiempo real sin GPU dedicada.
- Captura de entrevistas y periodismo: grabar con varios interlocutores en sala y extraer despues la pista del entrevistado inscrito, incluidos los tramos donde otra persona habla primero.
- Dispositivos de conferencia y auriculares: integrar el modelo en el pipeline de captura para entregar al usuario o al servicio remoto solo su propia voz y reducir el ancho de banda enviado.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fuga de voz ajena y coste de inferencia, no benchmarks estandar de ASR (no hay MMLU, HumanEval ni similares).

| Metrica | VoxLock v2 oficial (27M) | VoxLock-Distill | VoxLock Attunz A35 (5,3M) | VoxLock Attunz A50 |
|---|---|---|---|---|
| Fuga media en arranque en frio (5 benchmarks, N = 761) | 57,06 % | 56,33 % | 39,41 % | 35,80 % |
| Escenario A: palabras de fondo filtradas | 8 palabras (-49,8 dB) | no disponible | 0 palabras (-61,8 dB) | no disponible |
| Escenario A: carga de CPU a 1 nucleo | 106 % | no disponible | 21 % | no disponible |
| Clip upstream bystander_000: residuo de fondo | -76,2 dB | no disponible | -84,0 dB | no disponible |
| RAM activa en ONNX | ~147 MiB (implícito; -52,0 % en A35) | no disponible | 70,5 MiB | no disponible |
| CoreML en Neural Engine | no disponible | no disponible | 8,06 MiB, 1,64 ms / 32 ms | no disponible |

## Requisitos de hardware

- No requiere GPU: el modelo esta empaquetado para ejecucion en CPU (ONNX) y Apple Silicon (CoreML, Neural Engine).
- Memoria: 70,5 MiB de RAM activa en ONNX para A35; 8,06 MiB en CoreML en Neural Engine.
- Latencia: 1,64 ms por paso de 32 ms en Neural Engine (Apple M5 Max, segun la model card).
- Carga de CPU: 21 % de un nucleo en Apple M5 Max para A35, frente al 106 % de VoxLock v2 oficial en el escenario A; en conjunto, 6,0x a 6,8x menos carga a un nucleo que la version oficial.
- Cabe en cualquier GPU de consumo e incluso en CPU o movil; no se publican requisitos de VRAM para GPU dedicada.
- Opciones de despliegue: runtime ONNX y CoreML; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- No hay datos de throughput agregado ni requisitos de VRAM en GPU dedicada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Fuga en arranque en frio | RAM activa ONNX | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxLock Attunz A35 | 5,3 M | Extraccion de hablante objetivo en streaming | 39,41 % | 70,5 MiB | Apache-2.0 | Hugging Face (KTrox/VoxLock-Attunz) |
| VoxLock Attunz A50 | 5,3 M | Extraccion de hablante objetivo en streaming | 35,80 % | no disponible | Apache-2.0 | Hugging Face (KTrox/VoxLock-Attunz) |
| VoxLock v2 oficial (arbazsiddiqui/voxlock) | 27 M | Extraccion de hablante objetivo en streaming | 57,06 % | ~147 MiB (implícito) | Apache-2.0 | Hugging Face |
| VoxLock-Distill (YamiSukkehirho/voxlock-distill) | no disponible | Extraccion de hablante objetivo en streaming | 56,33 % | no disponible | Apache-2.0 | Hugging Face |

No se dispone de comparativa frente a otros modelos de separacion de voz (como SpeakerBeam o personalizados) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo por genero, edad, acento o variante dialectal; el modelo solo declara soporte para ingles y mandarin, con etiqueta multilingue sin detalle.
- Alucinacion: en audio, el riesgo se traduce en artefactos de separacion o fuga de voz ajena residual; en el peor escenario medido (arranque en frio) la fuga media sigue siendo del 35,8 %-39,4 %.
- Dependencia de la huella de voz: el bloqueo requiere una inscripcion previa del hablante; su calidad no se cuantifica en la informacion disponible.
- Contexto e idioma: ventana causal de 16 ms por paso; el comportamiento en idiomas distintos de ingles y mandarin no esta validado segun la model card.
- Licencia Apache-2.0: permite uso comercial; no obstante, al derivar de modelos de terceros (arbazsiddiqui/voxlock, YamiSukkehirho/voxlock-distill) conviene verificar el cumplimiento de sus condiciones.
- Riesgo en produccion: el escenario de voz ajena previa al usuario sigue generando fuga apreciable (39,41 % en A35), por lo que no conviene usar el modelo como unica barrera de privacidad en grabaciones sensibles.
- No se detallan precision de cuantizacion, requisitos de GPU dedicada ni latencia en hardware distinto de Apple Silicon.
- El repositorio es reciente (creado el 2026-12-27) y tiene 0 descargas y 2 likes, por lo que la validacion externa es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/VoxLock-Attunz
- Modelo base (destilado): https://huggingface.co/YamiSukkehirho/voxlock-distill
- Modelo base original: https://huggingface.co/arbazsiddiqui/voxlock
- Web oficial de Attunz: https://attunz.com/
- Demo comparativa (video): https://huggingface.co/KTrox/VoxLock-Attunz/resolve/main/assets/demo_compare.mp4
- Poster de la demo: https://huggingface.co/KTrox/VoxLock-Attunz/resolve/main/assets/demo_poster.png
- Grafico de frontera de Pareto: https://huggingface.co/KTrox/VoxLock-Attunz/resolve/main/assets/pareto_frontier.png
