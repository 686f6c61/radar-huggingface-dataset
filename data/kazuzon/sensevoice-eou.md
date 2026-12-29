# Kazuzon/sensevoice-eou

## Resumen

Kazuzon/sensevoice-eou es un modelo auxiliar de deteccion de fin de turno (end-of-utterance, EOU) que se acopla al encoder de SenseVoice-Small para decidir si el hablante ha terminado de hablar o si va a continuar. Lo desarrolla el usuario Kazuzon sobre FunAudioLLM/SenseVoiceSmall (Alibaba). Resuelve un problema clasico de los asistentes de voz: los temporizadores de silencio confunden pausas de pensamiento con pausas de fin de turno, lo que provoca que el asistente corte al usuario a media frase. La clave es que la decision se toma reutilizando el mismo forward pass del ASR, sin cargar un segundo modelo y con una latencia adicional practicamente nula.

Tecnicamente, el modelo no es un ASR completo: es una cabeza lineal (2048 a 1) de unos 9 KB sobre el embedding de 512 dimensiones expuesto del encoder de SenseVoice-Small. El resultado es un valor sigmoide P(end of turn). El repo distribuido incluye unicamente la cabeza de turno (`models/turn_head.npz`) y el codigo, pero no los pesos de SenseVoice, que se descargan aparte bajo su propia licencia.

Es relevante porque demuestra una alternativa de bajo coste a detectores de turno generalistas (Pipecat Smart Turn v3, LiveKit Turn Detector): renuncia a generalidad y propone entrenar una cabeza diminuta sobre la propia voz y el vocabulario de comandos del usuario, ejecutable en Raspberry Pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (2048 a 1) sobre el embedding de 512 dim del encoder conservation de SenseVoice-Small; pooling de frames especiales y cola de frames de habla |
| Parametros totales | ~9 KB la cabeza de turno; 234 M el modelo base SenseVoice-Small completo |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible (depende de la ventana del encoder de SenseVoice-Small) |
| Tipos de cuantizacion | El modelo base SenseVoice se distribuye en ONNX fp32 e int8; la cabeza es un npz |
| Idiomas soportados | Ja (japones), segun la model card |
| Licencia | MIT |
| Formato de pesos | Formatos de pesos: la cabeza en npz; el modelo base en ONNX (ej. model.int8.onnx) y el modelo de sherpa-onnx |

## Arquitectura y entrenamiento

El detector de turno no es un modelo independiente: es una cabeza de una sola capa lineal (2048 a 1) que consume el tensor de `tp_norm` del encoder de SenseVoice-Small (N, T, 512), y que se expone mediante "graph surgery" del ONNX de SenseVoice (añadiendo la entrada de la proyeccion CTC como segunda salida). El pool de caracteristicas combina los 4 frames especiales (LID/SER/AED/ITN) con la media de todos los frames de habla y con la cola de frames, para no diluir la informacion de prosodia del final del enunciado. La salida pasa por una sigmoide que da P(end of turn).

El entrenamiento de la cabeza es especifico del usuario: se recogen grabaciones en la propia voz, se construye un dataset de pares de enunciados terminados y continuados, y se entrena en CPU (sin GPU). La cabeza distribuida es una demo entrenada sobre un unico hablante japones, suficiente para validar el cableado pero no para produccion. SenseVoice-Small subyacente es un encoder SAN-M de 50 bloques (encoders0: 1, encoders: 49) con fbank de 80 dimensiones, LFR window 7 / shift 6, CMVN, 4 frames de consulta prepended ([LID][SER][AED][ITN]), hidden 512, FFN 2048 y kernel FSMN 11. No se documenta composicion de dataset, uso de RLHF/DPO ni innovaciones de decodificacion especulativa en la informacion disponible.

## Capacidades

- Deteccion de fin de turno (end-of-utterance) a partir del mismo forward pass de SenseVoice ASR.
- Transcribir simultaneamente (el transcript sale del mismo forward pass del ASR).
- Utilizar prosodia y semantica: distingue silencios de "pensando" de silencios de "terminado".
- Soporte de function calling / agentes: no disponible.
- Multi-step reasoning: no disponible.
- Capacidades multilingues: limitadas al japones en la version distribuida.
- Modo thinking, vision, audio: no disponible como capacidades de la cabeza; el audio es la entrada del ASR base.

## Casos de uso

- Asistente de voz en Raspberry Pi: ejecutar el detector de turno en CPU junto al ASR en el mismo ONNX, sin GPU ni API, para evitar cortes a media frase en dispositivos de bajo recursos.
- Control por voz de domotica en japones: el ejemplo de la model card ("電気消したいんだけど。") muestra que la cabeza aprende a distinguir un tono descendente (commit) de uno plano (keep listening) en comandos cortos.
- Integracion en pipelines de voice assistant tipo Pipecat/LiveKit sin añadir un segundo modelo: al reutilizar el encoder del ASR, la latencia extra es practicamente nula.
- Entrenamiento y adaptacion a un vocabulario concreto: grabar en navegador, construir dataset y entrenar en CPU para adaptar la cabeza al dialecto y comandos del usuario.
- Prototipado de interfaz de voz en investigacion: bajo coste de experimentacion (3 comandos CPU) para medir el efecto de la prosodia en la deteccion de turno.
- Sistemas de atencion al cliente en japones con turnos cortos: permite no interrumpir al cliente en pausas de pensamiento mientras se usa el mismo ASR para la transcripcion.
- Evaluacion y comparacion de tecnicas de endpointing: sirve como baseline reproducible de bajo coste frente a detectores generalistas (Smart Turn, LiveKit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye unicamente ejemplos cualitativos de inferencia (p=1.000 "電気消したいんだけど。" tono descendente; p=0.007 mismo texto con tono plano, 204-215 ms en CPU) y una tabla comparativa de coste arquitectonico frente a Pipecat Smart Turn v3 (8 MB / 8 M params) y LiveKit Turn Detector (66 MB / 135 M params), que el propio autor aclara que no es de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU (diseno CPU-only); el modelo base SenseVoice int8 ocupa ~1 GB en disco.
- GPU recomendadas: no necesarias; el ejemplo de la card corre en CPU y esta orientado a Raspberry Pi.
- Compatibilidad con GPU de consumo: si, pero irrelevante para el caso de uso (funciona en CPU y en Raspberry Pi).
- Opciones de despliegue: ONNX Runtime, sherpa-onnx, modulos `sensevoice_eou.expose`, `infer`, `collect`, `build`, `train`, `eval` del repo.
- Latencia y throughput: latencias de ejemplo de 204-215 ms en CPU en los ejemplos de la card; no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Modelo extra | Parametros | Latencia extra | Senales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sensevoice-eou (este) | Ninguno (comparte ASR) | Cabeza ~9 KB sobre 234 M base | ~0 | Semantica + prosodia | MIT | Hugging Face / GitHub |
| Pipecat Smart Turn v3 | 8 MB / 8 M params | 8 M | Inferencia separada | Prosodia (solo audio) | No disponible | No disponible |
| LiveKit Turn Detector | 66 MB / 135 M params | 135 M | Inferencia separada | Semantica + prosodia | No disponible | No disponible |

Los dos detectores generalistas son sistemas multi-hablante y multi-idioma; este modelo sacrifica generalidad a cambio de entrenar una cabeza diminuta sobre la propia voz y vocabulario.

## Limitaciones y advertencias

- La cabeza distribuida esta entrenada sobre un unico hablante japones; no es apta para produccion sin entrenar la propia.
- El repo no incluye los pesos de SenseVoice-Small; deben descargarse aparte y respetar su licencia.
- Sesgos conocidos: dependencia de la voz y prosodia del hablante de entrenamiento; probable degradacion con otras voces o acentos.
- Riesgo de alucinacion: no aplica a la cabeza, pero el transcript depende del ASR base; la deteccion de turno puede fallar en entornos ruidosos.
- Limitacion de idioma: solo japones en la version distribuida.
- Restricciones de licencia: MIT en el modelo; revisar la licencia de SenseVoice-Small y del modelo sherpa-onnx descargado.
- Caveat para produccion: el pool de frames y la "cola" de frames deben replicarse fielmente; no se documentan umbrales de decision recomendados.
- La comparativa con Pipecat y LiveKit es de coste, no de calidad; no hay benchmark publico.

## Enlaces

- Hugging Face: https://huggingface.co/Kazuzon/sensevoice-eou
- Codigo: https://github.com/Kazu418/sensevoice-eou
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Modelo sherpa-onnx SenseVoice: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17.tar.bz2
