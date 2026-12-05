# abdullah090809/whisper-small-urdu-fyp-v3

## Resumen

whisper-small-urdu-fyp-v3 es un ajuste fino del modelo openai/whisper-small (241,7 millones de parametros) especializado en transcripcion automatica de voz en urdu. Lo desarrolla el usuario abdullah090809 como proyecto de fin de grado (FYP) y se distribuye bajo licencia Apache-2.0. El modelo parte del checkpoint original de Whisper Small y se reentrena con una mezcla de corpus de voz en urdu, persiguiendo una mejora sustancial sobre el rendimiento cero-disparo del modelo base en ese idioma.

El problema que aborda es concreto: Whisper Small, sin ajuste, obtiene un WER normalizado de en torno al 43,7 % de media en los conjuntos de evaluacion en urdu, lo que lo hace poco util para produccion. Este ajuste reduce ese error a aproximadamente el 21,9 % de media, es decir, practicamente la mitad, manteniendo el tamano compacto del modelo base.

La relevancia actual radica en que demuestra que un modelo de 241 millones de parametros, desplegable en hardware modesto, puede alcanzar cotas de precision razonables en un idioma de bajos recursos como el urdu cuando se combinan corpus diversos (Common Voice, FLEURS, IndicVoices y Kathbath) con regularizacion adecuada. Es un caso practico de receta de ajuste fino reproducible para lenguas infrarrepresentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, speech-to-text) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos (maximo de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, compatibles con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache-2.0 (sujeta ademas a las condiciones de los datasets de entrenamiento) |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-small |
| Tamano del repositorio | 1,0 GB |
| Frecuencia de muestreo de audio | 16 kHz mono |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura original de Whisper Small: un transformer encoder-decoder con atencion completa, entrenado para mapear espectrogramas de audio de 16 kHz a secuencias de tokens de texto. El ajuste fino se realizo en una sola etapa seleccionada (V3b Stage 1), partiendo del checkpoint openai/whisper-small, con un ritmo de aprendizaje de 1e-05, calentamiento de 400 pasos, optimizador AdamW, scheduler lineal, precision bf16 y semilla 42. Se entrenaron 4500 de 5000 pasos planificados, con batch efectivo de 32 (8 por dispositivo x 4 de acumulacion), y se libero el checkpoint con mejor WER macro normalizado en validacion (checkpoint-3000).

La mezcla de datos combina cuatro fuentes: Common Voice 19.0 (7100 clips, 8,13 h, peso 16 %), el split de desarrollo de Common Voice reasignado a entrenamiento por hablantes completos (3395 clips, 4,23 h, peso 10 %), FLEURS (2103 clips, 6,98 h, peso 6 %), IndicVoices (39990 clips, 86,93 h, peso 50 %) y Kathbath (14997 clips, 22,57 h, peso 18 %). Se aplico SpecAugment (mask_time_prob=0,05, mask_time_length=10) como regularizacion, se excluyeron clips de mas de 30 segundos (sin truncar) y se establecieron filtros de cordura de transcripcion y duracion, ademas de controles de fuga por hash de audio y transcripcion. La validacion se hizo con hablantes disjuntos (1554 clips, 24 hablantes) y los hablantes de test son distintos de todos los usados en entrenamiento o validacion.

## Capacidades

- Transcripcion de voz a texto en urdu con escritura nativa, invocando `language=ur` y `task=transcribe`.
- Decodificacion greedy con resultados estables en habla leida y de laboratorio.
- Manejo de audio de hasta 30 segundos por segmento, con la frecuencia nativa de Whisper (16 kHz mono).
- Capacidad multilingue limitada al urdu: no se documenta soporte funcional para otros idiomas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No se documenta capacidad de vision, audio generativo ni modo de razonamiento explicito.
- Alineado con el ecosistema transformers de Hugging Face (pipeline `automatic-speech-recognition`).

## Casos de uso

- Subtitulado automatico de contenido audiovisual en urdu: el modelo transcribe segmentos de hasta 30 segundos, adecuado para generar subtitulos de videos, clases grabadas o entrevistas, con un WER normalizado en torno al 22 % en habla leida.
- Transcripcion de reuniones y actas: para audio de calidad media en urdu estandar, permite generar borradores de actas que un revisor humano corrige, reduciendo el coste de transcripcion manual.
- Accesibilidad para personas con discapacidad auditiva: conversion de discursos, ponencias o contenido educativo en urdu a texto en tiempo casi real con hardware modesto.
- Archivado y busqueda de fondos de audio: transcripcion masiva de archivos de radio, podcasts o registros historicos en urdu para indexacion y busqueda por texto.
- Asistentes de voz y dictado: integracion como motor ASR en aplicaciones de dictado o asistentes conversacionales en urdu, dado su tamano compacto (241 M de parametros) y su despliegue en GPU de consumo.
- Investigacion en lenguas de bajos recursos: punto de partida reproducible para experimentos de ajuste fino en otros idiomas o variedades, con receta de mezcla de datos y regularizacion documentada.
- Preprocesamiento para pipelines de NLP en urdu: conversion de audio a texto como paso previo a analisis de sentimiento, resumen o traduccion automatica.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (decodificacion greedy, `language=ur`, WER y CER micro-promediados; norm = normalizado, raw = solo espacios):

| Modelo | CV WER norm % | CV WER raw % | CV CER norm % | FLEURS WER norm % | FLEURS WER raw % | FLEURS CER norm % | WER norm medio % |
|---|---:|---:|---:|---:|---:|---:|---:|
| OpenAI Whisper Small (cero-disparo) | 43,8 | 48,4 | 19,6 | 43,5 | 49,3 | 18,8 | 43,7 |
| whisper-small-ur-v2 (modelo previo) | 195,7 † | 197,8 † | 157,2 † | 41,0 | 46,7 | 17,8 | n/a |
| v3b Stage 1 (este modelo) | 22,3 | 26,7 | 7,9 | 21,6 | 27,1 | 7,9 | 21,9 |
| v3b Stage 2 (pulido) | 22,7 | 27,2 | 8,6 | 21,3 | 27,5 | 8,0 | 22,0 |
| whisper-small-urdu (baseline extra) | 26,7 | 31,2 | 10,3 | 24,9 | 31,4 | 9,1 | 25,8 |

† Salida degenerada (WER superior al 100 %, con repeticion de tokens de control); no es una puntuacion valida y se muestra solo por transparencia. El WER entre conjuntos de test distintos no es directamente comparable. Los clips de Jalandhary son un hold-out del mismo corpus (in-domain), no un benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision fp32, los 241,7 M de parametros ocupan aproximadamente 1 GB de pesos; con activaciones y buffers de audio, el consumo realista ronda 1,5-2,5 GB. En fp16/bf16 baja a unos 0,5 GB de pesos y 1-1,5 GB de uso total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente para inferencia en fp16. Para lotes grandes o mayor throughput, RTX 4090, A100 o H100 ofrecen margen sobrado.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de escritorio o portatil con 4 GB o mas; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: transformers con pipeline `automatic-speech-recognition`, vLLM (soporte ASR limitado, verificar), llama.cpp (soporte Whisper via whisper.cpp con conversion a GGML), faster-whisper (CTranslate2) para inferencia optimizada, y TGI en funcion de la version.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia cualitativa, un modelo de 241 M de parametros procesa segmentos de 30 segundos en decenas o centenas de milisegundos en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER norm medio (urdu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-urdu-fyp-v3 (este) | 241,7 M | 30 s | 21,9 % | Apache-2.0 | Hugging Face, publico |
| openai/whisper-small (cero-disparo) | 241,7 M | 30 s | 43,7 % | Apache-2.0 | Hugging Face, publico |
| abdullah090809/whisper-small-urdu | 241,7 M (base Whisper Small) | 30 s | 25,8 % | Apache-2.0 (segun modelo base) | Hugging Face, publico |
| whisper-small-ur-v2 | 241,7 M (base Whisper Small) | 30 s | no valido (salida degenerada en CV, 41,0 % en FLEURS) | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de otros modelos ASR en urdu en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son mayoritariamente habla leida (Common Voice, FLEURS); el rendimiento en habla conversacional, con ruido o con cambio de codigo (code-switching) puede degradarse notablemente. No se evaluo ningun benchmark conversacional independiente.
- Los hablantes de Common Voice son voluntarios y el equilibrio de acentos y genero no esta controlado; FLEURS aporta solo unos 2000 clips de entrenamiento.
- IndicVoices y Kathbath son urdu con acento indio (mayoritariamente Uttar Pradesh, Bihar, Delhi), mientras que los conjuntos de test son urdu pakistani (Common Voice, FLEURS); puede haber sesgo de variedad dialectal.
- El corpus Jalandhary no tiene metadatos de hablante ni procedencia verificada, y sus transcripciones solo se filtraron heuristicamente.
- Riesgo de alucinacion y de salida degenerada: el modelo previo v2 mostro repeticion de tokens de control; aunque este checkpoint no lo hace en los tests reportados, conviene monitorizar salidas anomalas en produccion.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datasets de entrenamiento imponen condiciones adicionales (IndicVoices y Kathbath son CC-BY-4.0 con atribucion a AI4Bharat y acceso condicionado; FLEURS es CC-BY-4.0; Common Voice es CC0-1.0). El uso y la redistribucion deben respetar esas atribuciones y terminos.
- Solo soporta urdu; no debe emplearse para otros idiomas sin un ajuste adicional.
- No se han publicado datos de cuantizacion ni de latencia medidos, lo que limita la planificacion de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp-v3
- Modelo base: https://huggingface.co/openai/whisper-small
- Baseline adicional del mismo autor: https://huggingface.co/abdullah090809/whisper-small-urdu
- Dataset Common Voice 19.0: https://huggingface.co/datasets/fsicoli/common_voice_19_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
