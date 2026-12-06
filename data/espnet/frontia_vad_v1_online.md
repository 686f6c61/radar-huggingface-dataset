# espnet/frontia_vad_v1_online

## Resumen

`espnet/frontia_vad_v1_online` es un detector de actividad de voz (VAD) causal desarrollado por el equipo de ESPnet, pensado para funcionar en flujo continuo sin leer audio por delante. Forma parte de un par de detectores entrenados conjuntamente (uno online y otro offline) bajo la receta `egs2/frontia_vad_v1/diar1` del repositorio ESPnet. El modelo se entrenó como diarizacion de un solo hablante (`diar1`, `num_spk 1`): todas las voces de una grabacion se fusionan en una unica etiqueta "habla", por lo que su salida es una probabilidad de voz por trama, no una separacion de interlocutores.

Cada trama de 8 ms (audio a 16 kHz, STFT de 512 puntos sin centrado, hop de 128 muestras) recibe una probabilidad de que alguien este hablando. La decision se toma con un umbral de 0,7 seguido de un filtro de mediana de 11 tramas, ajuste que minimiza el error de deteccion sobre AMI MH dev. La innovacion principal es su caracter estrictamente causal: la probabilidad de la trama i esta lista 32 ms despues de su inicio y la decision final se estabiliza 40 ms despues, sin look-ahead alguno.

Es relevante para desarrolladores que necesitan VAD de baja latencia en produccion (microfono en vivo, streaming, agentes conversacionales) con un modelo pequeno, de licencia abierta CC BY-SA 4.0 y entrenado sobre corpus de reuniones reales (AMI, CHiME-6, NOTSOFAR-1, ICSI) con aumentacion de ruido. Su repo ocupa 0,0 GB y se distribuye a traves de la libreria ESPnet, no como pesos sueltos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN causal (red convolucional temporal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por tramas de 8 ms, sin ventana global) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (deteccion de voz independiente del idioma) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | checkpoint ESPnet (cargado via `espnet2.bin.diar_inference.VoiceActivityDetector`); no se indica safetensors ni GGUF |
| Frecuencia de muestreo | 16 kHz |
| Tamano de trama | 8 ms (128 muestras de hop, STFT de 512 puntos sin centrado) |
| Look-ahead | 0 (causal) |
| Latencia de decision | 32 ms hasta la probabilidad de trama; 40 ms adicionales con filtro de mediana de 11 |
| Umbral de decision | 0,7 con filtro de mediana de 11 tramas |
| Checkpoint | epoca 11 de la receta `egs2/frontia_vad_v1/diar1` |

## Arquitectura y entrenamiento

El modelo es una TCN causal que opera sobre representaciones STFT de 512 puntos sin centrado y hop de 128 muestras (8 ms por trama a 16 kHz). Al ser causal, cada trama se decide unicamente con el audio hasta ese instante, lo que lo hace apto para microfono en vivo y streams. Se entreno como diarizacion de un solo hablante (`num_spk 1`), fusionando todos los hablantes en una etiqueta "habla"; la salida es una probabilidad por trama y la secuencia 0/1 se filtra con mediana de 11 tramas usando umbral 0,7 (mejor ajuste sobre AMI MH dev).

Los datos de entrenamiento incluyen AMI (todos los microfonos, CC BY 4.0), CHiME-6 / OpenSLR SLR150 (todos los arrays y canales binaurales, CC BY-SA 4.0 con la clausula ShareAlike pendiente de retirar), NOTSOFAR-1 240825.1 (CC BY 4.0) e ICSI (CC BY 4.0). Como aumentacion se anadio ruido grabado de MUSAN `noise/` y `music/` y fondo de CHiME-3; ese audio de ruido no se distribuye con el modelo y la siguiente version restringira la musica a pistas MUSAN sin voces con licencia CC0, CC BY o dominio publico. El resto de conjuntos de la tabla de resultados se usan solo para evaluacion. No se documenta en la informacion disponible el numero de tokens ni el uso de RLHF/DPO (no aplica a una tarea de VAD).

## Capacidades

- Deteccion de actividad de voz por trama con probabilidad calibrada y umbral configurable.
- Modo online estricto: cero look-ahead, apto para microfono y streaming en tiempo real.
- Inferencia sobre ficheros WAV mediante `VoiceActivityDetector.for_mode("online", ...)` y `detect_file`.
- Uso desde terminal con `espnet detect --live` (modelo online, desde microfono) y `espnet detect recording.wav` (modelo offline).
- Integracion como herramienta MCP `detect` de `espnet-mcp` para agentes.
- Carga como modelo de diarizacion `num_spk=1` mediante `DiarizeSpeech.from_pretrained`.
- Independiente del idioma por diseno (detecta habla, no transcribe).
- No soporta tool calling, function calling, vision, audio generation ni razonamiento multi-paso: es un componente acustico especializado.

## Casos de uso

- **Puerta de voz en asistentes conversacionales**: el modelo decide en 32-40 ms si hay habla, lo que permite activar la captura y el ASR solo cuando el usuario habla, reduciendo coste y falsos positivos en pipelines de voz.
- **Deteccion de turnos en reuniones en vivo**: al ser causal y entrenado con AMI, CHiME-6, ICSI y NOTSOFAR-1, sirve para segmentar intervenciones en tiempo real en herramientas de transcripcion de reunion.
- **Segmentacion previa a diarizacion**: cargandolo como `DiarizeSpeech` con `num_spk=1`, genera segmentos de habla limpios que alimentan un diarizador multi-hablante posterior.
- **Grabacion activada por voz**: en dispositivos de captura continua, el VAD evita almacenar silencio y reduce el consumo energetico al no procesar tramas no vocalizadas.
- **Filtrado de ruido en pipelines de audio**: combinado con la aumentacion de ruido con la que se entreno (MUSAN, CHiME-3), discrimina habla frente a musica y ruido de fondo en entornos reales.
- **Agentes y automatizacion via MCP**: la herramienta `detect` de `espnet-mcp` permite que un agente compruebe si un clip contiene voz antes de invocar un modelo de reconocimiento o un servicio de transcripcion.
- **Telefonia y atencion al cliente**: el bajo coste computacional y la latencia de 40 ms lo hacen adecuado para insertarlo en pasarelas VoIP y sistemas de IVR que necesitan detectar cuando el cliente habla.

## Benchmarks y rendimiento

Deteccion de error (%) = (habla omitida + falsa alarma) / habla de referencia, md-eval con UEM sobre cada grabacion completa, collar 0, con la regla umbral 0,7 y mediana 11. Las dos ultimas columnas son el mejor ajuste propio de cada conjunto, como referencia.

| Conjunto | Horas de habla | DetER (ajustado) | FA | Miss | DetER (mejor propio) | Umbral, mediana |
|---|---|---|---|---|---|---|
| aishell4_eval | 11,5 | 8,29 | 3,86 | 4,43 | 8,00 | 0,6, 11 |
| alimeeting_dev | 3,9 | 7,52 | 5,23 | 2,29 | 7,49 | 0,6, 11 |
| alimeeting_eval | 9,9 | 7,21 | 4,85 | 2,36 | 7,21 | 0,7, 11 |
| ami_dev | 75,1 | 10,17 | 4,78 | 5,39 | 9,79 | 0,6, 11 |
| ami_eval | 90,1 | 10,12 | 2,95 | 7,18 | 8,77 | 0,5, 11 |
| ami_mh_dev | 7,6 | 11,08 | 7,72 | 3,36 | 11,08 | 0,7, 11 |
| ami_mh_eval | 7,3 | 11,44 | 6,38 | 5,07 | 11,44 | 0,7, 11 |
| ava_speech_eval | 19,9 | 50,29 | 44,27 | 6,02 | 33,03 | 0,9, 11 |
| chime6_dev | 117,9 | 9,64 | 1,94 | 7,71 | 4,65 | 0,3, 11 |
| chime6_eval | 122,7 | 14,78 | 5,41 | 9,37 | 14,76 | 0,6, 11 |
| dev | 329,2 | 7,93 | 2,72 | 5,21 | 6,58 | 0,4, 11 |
| dipco_dev | 98,1 | 10,51 | 4,16 | 6,35 | 8,52 | 0,4, 11 |
| dipco_eval | 92,0 | 10,06 | 5,38 | 4,69 | 9,41 | 0,6, 11 |
| earnings21_eval | 32,8 | 14,87 | 10,51 | 4,36 | 14,87 | 0,7, 11 |
| icsi_dev | 12,5 | 11,96 | 5,42 | 6,55 | 11,96 | 0,7, 11 |
| icsi_eval | 11,9 | 14,71 | 3,92 | 10,79 | 13,60 | 0,5, 11 |
| notsofar_dev | 123,7 | 4,52 | 1,94 | 2,59 | 4,37 | 0,6, 11 |
| notsofar_eval | 398,5 | 4,48 | 2,87 | 1,62 | 4,48 | 0,7, 11 |
| ten_vad_eval | 0,1 | 22,97 | 21,46 | 1,51 | 16,92 | 0,9, 11 |
| voxconverse_dev | 18,9 | 4,94 | 3,89 | 1,05 | 4,94 | 0,7, 11 |
| voxconverse_eval | 39,0 | 8,26 | 7,32 | 0,94 | 8,08 | 0,8, 11 |

Agregados: DetER ponderado por horas 8,71; media macro sobre los 21 conjuntos 12,18. No se han publicado comparaciones con otros modelos VAD en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por tratarse de una TCN pequena sobre tramas de 8 ms, la huella de memoria es muy reducida y cabe en cualquier GPU consumer, aunque no se publica cifra concreta.
- GPU recomendadas: no disponibles. Por tamano del repo (0,0 GB) no requiere aceleradores de gama alta; una GPU integrada o incluso CPU es suficiente para inferencia en tiempo real.
- Cabe en GPU consumer: si, previsiblemente cualquier GPU moderna (RTX 3060 o superior) e incluso CPU, aunque no se documenta oficialmente.
- Opciones de despliegue: libreria ESPnet (`espnet2.bin.diar_inference.VoiceActivityDetector`), CLI `espnet detect`, servidor MCP `espnet-mcp`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 32 ms desde el inicio de la trama hasta tener la probabilidad; 40 ms adicionales para que el filtro de mediana de 11 tramas estabilice la decision. Con mediana 1 la decision es inmediata.
- Throughput: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones directas con otros VAD (por ejemplo Silero VAD, WebRTC VAD o pyannote). Se indica a continuacion lo que si se conoce del modelo y lo que falta:

| Modelo | Parametros | Contexto / look-ahead | DetER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/frontia_vad_v1_online | no disponible | 0 (causal) | 8,71 ponderado por horas; 12,18 macro | CC BY-SA 4.0 | Hugging Face (ESPnet) |
| Alternativas (Silero VAD, WebRTC VAD, pyannote) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado como diarizacion de un solo hablante: no separa interlocutores, solo indica presencia de voz.
- Rendimiento muy desigual: DetER de 4,48 en notsofar_eval frente a 50,29 en ava_speech_eval o 22,97 en ten_vad_eval; el dominio de entrenamiento (reuniones) condiciona fuertemente el resultado.
- El umbral 0,7 y la mediana 11 estan ajustados sobre AMI MH dev; en otros dominios el mejor ajuste propio difiere (por ejemplo, 0,3 en chime6_dev o 0,9 en ava_speech_eval), por lo que conviene recalibrar.
- Riesgo de falsas alarmas en audio con musica o ruido: en ava_speech_eval la tasa de falsa alarma es del 44,27 %.
- Licencia CC BY-SA 4.0: impone atribucion y compartir igual; los datos de entrenamiento incluyen material CC BY-SA (CHiME-6 y algunas pistas MUSAN `music/`), lo que condiciona el uso comercial y la redistribucion de derivados.
- El audio de ruido de aumentacion no se distribuye con el modelo; la siguiente version restringira la musica a pistas sin voces con licencia CC0, CC BY o dominio publico.
- No disponible informacion sobre sesgos por idioma, acento o genero; al ser deteccion de voz, el riesgo principal es de calibracion por dominio acustico, no linguistico.
- No se documentan cuantizaciones ni formatos alternativos de pesos; el uso esta ligado al ecosistema ESPnet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/frontia_vad_v1_online
- Repositorio ESPnet (receta `egs2/frontia_vad_v1/diar1`): https://github.com/espnet/espnet
- OpenSLR SLR150 (CHiME-6): no disponible como enlace directo en la informacion proporcionada
- MUSAN: no disponible como enlace directo en la informacion proporcionada
- Resultados de busqueda web: no relevantes para este modelo (resultados sobre Air New Zealand, sin relacion con el contenido tecnico)
