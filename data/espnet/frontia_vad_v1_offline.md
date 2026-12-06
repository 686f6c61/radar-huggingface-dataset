# espnet/frontia_vad_v1_offline

## Resumen

Frontia VAD v1 offline es un detector de actividad de voz (VAD) desarrollado por el equipo de ESPnet, pensado para procesar grabaciones completas en lugar de flujos en tiempo real. Forma parte de una pareja de modelos entrenados conjuntamente: este modelo offline utiliza la totalidad de su look-ahead (hasta 124 tramas, equivalentes a 0,99 s de audio futuro) para decidir si cada trama de 8 ms contiene habla. El modelo se entrenó como un sistema de diarización de un solo hablante (`diar1`, `num_spk 1`), fusionando todas las voces de una grabación en una única etiqueta de "habla".

La arquitectura es una TCN de modo dual que opera sobre tramas de 8 ms obtenidas con una STFT de 512 puntos a 16 kHz sin centrado y salto de 128 muestras. La salida es una probabilidad de habla por trama, que se binariza con un umbral de 0,8 y se filtra posteriormente con una mediana de 11 tramas. Es relevante para pipelines de limpieza de corpus, segmentación previa a ASR y diarización, donde la precisión importa más que la latencia.

El modelo se distribuye bajo licencia CC BY-SA 4.0, con un tamaño de repositorio reducido (0,0 GB reportados en Hugging Face) y 75 descargas en el momento de la consulta. Su integración con el ecosistema ESPnet permite usarlo desde Python, línea de comandos, un servidor MCP o como cargador de diarización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN de modo dual (red convolucional temporal) sobre tramas de 8 ms |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 124 tramas de look-ahead (0,99 s de audio futuro); procesa grabaciones completas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el VAD es independiente del idioma en la practica) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (repositorio ESPnet; pesos promediados de dos checkpoints) |

## Arquitectura y entrenamiento

El modelo es una TCN de modo dual que se ejecuta con su look-ahead máximo de 124 tramas. Cada trama de 8 ms se obtiene mediante una STFT de 512 puntos a 16 kHz sin centrado y un salto de 128 muestras, y recibe una probabilidad de habla. La decisión final aplica un umbral de 0,8 seguido de un filtro de mediana de 11 tramas; esta configuración es la que minimiza el error de detección en AMI MH dev. La latencia efectiva es de 124 tramas de audio futuro más 5 tramas adicionales del filtro de mediana (40 ms), lo que lo inhabilita para streaming en vivo.

El entrenamiento se realizó con la receta `egs2/frontia_vad_v1/diar1` de ESPnet. Los pesos publicados son la media de los dos checkpoints con mejor accuracy de validación (épocas 11 y 17). Los datos de entrenamiento incluyen AMI (todos los micrófonos), CHiME-6 (OpenSLR SLR150, todos los arrays y canales binaurales), NOTSOFAR-1 240825.1 e ICSI, todos ellos con licencias permisivas (CC BY 4.0 o CC BY-SA 4.0). Se aplicó aumento de datos añadiendo ruido grabado de MUSAN (`noise/` y `music/`) y ruido de fondo de CHiME-3. El modelo se entrenó como diarización de un solo hablante, por lo que no distingue entre voces individuales.

## Capacidades

- Detección de actividad de voz a nivel de trama de 8 ms sobre grabaciones completas.
- Segmentación de audio en intervalos de habla y no habla con marcas de inicio y fin.
- Integración como modelo de diarización con `num_spk=1` mediante `DiarizeSpeech.from_pretrained`.
- Uso desde Python (`VoiceActivityDetector.for_mode("offline", ...)`), desde terminal (`espnet detect recording.wav`) y desde agentes vía la herramienta MCP `detect` de `espnet-mcp`.
- Procesamiento por lotes de corpus completos, adecuado para limpieza y preparación de datasets.
- Independiente del idioma en la práctica (no se documentan idiomas específicos).
- No soporta tool calling, agentes multi-paso ni generación de texto: es un modelo puramente acústico de clasificación binaria por trama.

## Casos de uso

- Limpieza de corpus de audio: el modelo procesa grabaciones completas con look-ahead de 0,99 s y permite eliminar silencios y ruido no vocal antes de entrenar modelos ASR o TTS, reduciendo horas de audio a etiquetar.
- Segmentación previa a ASR: al generar intervalos de habla con precisión de trama, se puede alimentar un reconocedor con segmentos limpios y evitar decodificar regiones sin voz, lo que reduce coste computacional.
- Diarización de un solo hablante: cargado como `DiarizeSpeech` con `num_spk=1`, sirve para separar la voz del interlocutor en entrevistas o monólogos antes de aplicar un diarizador multi-hablante.
- Preparación de datasets para investigación: con DetER por debajo del 10 % en la mayoría de conjuntos de reuniones (AMI, ICSI, CHiME-6), es adecuado para filtrar audio de reuniones y entrevistas en pipelines de investigación.
- Transcripción de reuniones y conferencias: su buen rendimiento en AMI (8,48 % en dev, 8,63 % en eval) y NOTSOFAR (3,39 % en dev, 3,24 % en eval) lo hace útil para preprocesar grabaciones de reuniones antes de la transcripción.
- Análisis de llamadas y atención al cliente: permite medir tiempos de habla, silencios y turnos aproximados en grabaciones de call center, útil para métricas operativas y control de calidad.
- Filtrado de audio para archivística y medios: al trabajar offline sobre archivos completos, se puede aplicar a fondos documentales para indexar únicamente fragmentos con voz.

## Benchmarks y rendimiento

Detección de error (%) = (habla perdida + falsa alarma) / habla de referencia, con md-eval, UEM por grabación completa, collar 0 y la regla de decisión descrita (umbral 0,8, mediana 11). La columna "mejor propio" corresponde al mejor ajuste de cada conjunto, como referencia.

| Conjunto | Horas de habla | DetER (ajustado) | FA | Miss | DetER (mejor propio) | Umbral, mediana |
|---|---|---|---|---|---|---|
| aishell4_eval | 11,5 | 7,51 | 2,11 | 5,40 | 5,70 | 0,5, 11 |
| alimeeting_dev | 3,9 | 6,26 | 4,00 | 2,26 | 6,21 | 0,7, 11 |
| alimeeting_eval | 9,9 | 5,77 | 3,37 | 2,40 | 5,77 | 0,8, 11 |
| ami_dev | 75,1 | 8,48 | 3,39 | 5,09 | 7,75 | 0,6, 11 |
| ami_eval | 90,1 | 8,63 | 1,70 | 6,93 | 6,73 | 0,6, 11 |
| ami_mh_dev | 7,6 | 8,89 | 5,38 | 3,51 | 8,89 | 0,8, 11 |
| ami_mh_eval | 7,3 | 9,75 | 4,10 | 5,65 | 9,33 | 0,7, 11 |
| ava_speech_eval | 19,9 | 32,39 | 22,59 | 9,80 | 28,47 | 0,9, 11 |
| chime6_dev | 117,9 | 9,75 | 1,58 | 8,18 | 4,25 | 0,3, 11 |
| chime6_eval | 122,7 | 13,92 | 3,57 | 10,35 | 12,54 | 0,6, 11 |
| dev | 329,2 | 7,12 | 1,77 | 5,35 | 5,27 | 0,5, 11 |
| dipco_dev | 98,1 | 11,67 | 2,64 | 9,04 | 7,67 | 0,5, 11 |
| dipco_eval | 92,0 | 9,96 | 3,56 | 6,41 | 8,53 | 0,6, 11 |
| earnings21_eval | 32,8 | 9,50 | 6,94 | 2,56 | 9,50 | 0,8, 11 |
| icsi_dev | 12,5 | 11,03 | 2,83 | 8,20 | 10,35 | 0,7, 11 |
| icsi_eval | 11,9 | 15,16 | 2,25 | 12,91 | 12,67 | 0,5, 11 |
| notsofar_dev | 123,7 | 3,39 | 0,87 | 2,52 | 2,89 | 0,7, 11 |
| notsofar_eval | 398,5 | 3,24 | 1,58 | 1,65 | 3,15 | 0,7, 11 |
| ten_vad_eval | 0,1 | 19,52 | 17,53 | 1,98 | 16,97 | 0,9, 11 |
| voxconverse_dev | 18,9 | 4,54 | 2,58 | 1,96 | 4,48 | 0,7, 11 |
| voxconverse_eval | 39,0 | 7,42 | 5,72 | 1,70 | 7,42 | 0,8, 11 |

DetER ponderado por horas: 7,61. Media macro sobre los 21 conjuntos: 10,19.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0,0 GB, lo que sugiere un modelo muy ligero, pero no se publica el número de parámetros.
- GPU recomendadas: no disponible; por el tamaño del repositorio, cabe previsiblemente en GPUs de consumo, pero no se confirma en la información disponible.
- Cabe en GPU de consumo: probablemente sí, aunque no se especifica en la model card.
- Opciones de despliegue: ESPnet (`espnet2.bin.diar_inference.VoiceActivityDetector`), CLI `espnet detect`, servidor MCP `espnet-mcp` y `DiarizeSpeech.from_pretrained`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un VAD).
- Latencia y throughput: latencia de decisión de 124 tramas de audio futuro (0,99 s) más 5 tramas del filtro de mediana (40 ms); no se publican cifras de throughput.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros VAD (por ejemplo, Silero VAD, WebRTC VAD o pyannote VAD) en términos de parámetros, contexto o licencia. Los benchmarks publicados solo comparan el modelo consigo mismo en distintos conjuntos de evaluación.

| Modelo | Parámetros | Contexto | DetER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frontia_vad_v1_offline | no disponible | 124 tramas de look-ahead | 7,61 (ponderado por horas) | CC BY-SA 4.0 | Hugging Face / ESPnet |
| Alternativas (Silero VAD, WebRTC VAD, pyannote VAD) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No apto para streaming en vivo: requiere 0,99 s de audio futuro más 40 ms del filtro de mediana; para micrófono en directo debe usarse el modelo online de la misma familia.
- Entrenado como diarización de un solo hablante: no distingue voces individuales, solo habla frente a no habla.
- Rendimiento muy variable según el dominio: DetER del 3,24 % en NOTSOFAR frente al 32,39 % en AVA Speech, con una tasa de falsa alarma del 22,59 % en este último.
- Riesgo de falsos positivos en audio con música o ruido vocal: el entrenamiento incluyó ruido de MUSAN y CHiME-3, pero el conjunto AVA Speech muestra una FA elevada.
- Licencia CC BY-SA 4.0: impone compartir bajo la misma licencia las obras derivadas; los datos de entrenamiento incluyen CHiME-6 y algunas pistas de MUSAN `music/` bajo CC BY-SA. El autor anuncia que la condición ShareAlike de CHiME-6 se eliminará próximamente.
- El ruido de entrenamiento no se distribuye con el modelo; solo se usó como aumento aditivo.
- No se documentan idiomas soportados ni sesgos específicos; al ser un clasificador acústico binario, el riesgo de alucinación de contenido no aplica, pero sí el de errores de segmentación en acentos, canales o condiciones acústicas no representadas.
- No se publican parámetros totales ni formatos de pesos alternativos (GGUF, etc.), lo que limita la estimación de recursos y el despliegue fuera de ESPnet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/frontia_vad_v1_offline
- Repositorio ESPnet: https://github.com/espnet/espnet
- Receta de entrenamiento: `egs2/frontia_vad_v1/diar1` en el repositorio de ESPnet
- Dataset CHiME-6 (OpenSLR SLR150): https://www.openslr.org/150/
- Dataset AMI: no disponible en la información proporcionada
- Dataset NOTSOFAR-1: no disponible en la información proporcionada
- Dataset ICSI: no disponible en la información proporcionada
- MUSAN: no disponible en la información proporcionada
