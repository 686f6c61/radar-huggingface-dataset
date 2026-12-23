# mortenfc/rumble-2-flash-farfield

## Resumen

Rumble-2-Flash Far-Field es un ajuste fino de Reson8/Rumble-2-Flash, un modelo de reconocimiento automatico del habla (ASR) multimodal de tipo Qwen3-ASR con unos 508,6 millones de parametros. Lo publica el usuario mortenfc y esta orientado especificamente a conversaciones lejanas al microfono en entornos ruidosos con multiples hablantes, un escenario tipico de grabaciones con movil en salas con eco, ruido de fondo y voces cruzadas.

El modelo mantiene la misma arquitectura, tokenizador, opciones de prompt y cabeza CTC de tiempos que el modelo base, por lo que funciona como sustituto directo. Solo se reentrenaron el codificador de audio, el proyector y la cabeza CTC; el decodificador de texto y los embeddings quedan congelados respecto al base. Se distribuye bajo licencia Apache 2.0 y cubre 45 idiomas, con enfasis declarado en danes, sueco y noruego.

Su relevancia actual radica en que compite en la categoria de modelos ASR pequenos (0,5 B) para despliegue en movil y CPU, donde la mayoria de alternativas con buen rendimiento en idiomas nordicos son cuatro veces mas grandes o mas lentas. En el leaderboard FFASR de Treble Technologies ocupa el puesto 16 de 68 con un WER medio de 15,78.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer multimodal audio-texto con cabeza CTC) |
| Parametros totales | 508.631.552 (aproximadamente 0,51 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona ejecucion en NPU de movil y CPU, sin detallar formatos) |
| Idiomas soportados | 45: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Reson8/Rumble-2-Flash |
| Tamano del repositorio | 1,4 GB |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-ASR: un codificador de audio que procesa la senal, un proyector que la alinea con el espacio del decodificador de texto y una cabeza CTC que proporciona marcas temporales a nivel de palabra en la misma pasada del codificador. El ajuste fino solo toco el lado de audio (codificador, proyector y cabeza CTC); el decodificador de texto y los embeddings permanecen identicos al modelo base, lo que explica que las opciones de prompt, el tokenizador y el comportamiento de las opciones `digits` y `filler` sean los mismos.

El entrenamiento fue por autodestilacion: el profesor (Rumble-2-Flash) escuchaba audio limpio y el estudiante recibia el mismo habla con ruido, reverberacion y voces de fondo anadidas. Se emparejaron ventanas reales de campo lejano de CHiME-6 y AMI con el audio close-talk de todos los hablantes y la transcripcion humana multi-hablante, de modo que el estudiante aprende a conservar todas las voces y no solo la mas fuerte. Se aplico un ancla L2-SP para mantener los pesos cerca del base. El proceso duro 3000 pasos sobre unas 790 horas de audio, y los pesos publicados son una media 50/50 entre el modelo ajustado y el base, decision que segun el autor conserva la mayor parte de la mejora y elimina la mayoria de regresiones.

## Capacidades

- Reconocimiento automatico del habla en 45 idiomas, con soporte de chino, arabe, hindi, japones, coreano, turco, espanol, frances, aleman, portugues y los idiomas nordicos, entre otros.
- Transcripcion de audio de campo lejano con multiples hablantes y ruido de fondo, incluyendo ventanas largas.
- Deteccion de idioma implicita: 99,7 % de acierto en FLEURS sin indicar el idioma.
- Marcas temporales a nivel de palabra mediante la cabeza CTC, con desplazamiento mediano de 0 fotogramas respecto al base.
- Opciones de prompt heredadas del base: `digits` y `filler` (rellenos conversacionales).
- Reduccion de alucinacion en audio sin habla objetivo: 83 palabras inventadas frente a 281 del base en la prueba Murmur.
- Ejecucion en vLLM y en transformers; despliegue en NPU de Snapdragon, Exynos, MediaTek y Google Tensor, ademas de CPU.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo ni vision.

## Casos de uso

- Transcripcion de reuniones en sala con microfono lejano: el modelo esta entrenado con ventanas de CHiME-6 y AMI y transcripciones multi-hablante, por lo que conserva las voces mas debiles en lugar de quedarse solo con la mas cercana al microfono.
- Grabacion de conversaciones en movil en entornos ruidosos: es el caso de uso declarado por el autor (app AutoRecordMoments), con inferencia en NPU de movil y CPU, y RTFx de 43 en la medicion de FFASR.
- Subtitulado y actas con marcas temporales: la cabeza CTC entrega tiempos de inicio de palabra en la misma pasada del codificador, sin un segundo modelo de alineamiento.
- Transcripcion de audio con ruido de fondo y voces cruzadas en ingles y otros idiomas: en FLEURS con ruido y babble mejora 2,1 puntos de WER sobre el base (25,35 frente a 27,45).
- Aplicaciones nordicas (danes, sueco, noruego): en FLEURS limpio obtiene 12,7, 13,3 y 9,1 de WER respectivamente, frente a 21,4, 20,2 y 19,5 de Qwen3-ASR-1.7B.
- Filtrado de audio sin habla: la caida de palabras inventadas en Murmur (de 281 a 83) lo hace adecuado para preprocesar grabaciones donde hay silencios o ruido sin voz.
- Pipelines de transcripcion en produccion con vLLM: el modelo es compatible con vLLM y con la libreria transformers, y su tamano de 0,51 B permite servir varias instancias por GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor frente al modelo base, con decodificacion greedy y prompt por defecto salvo indicacion. WER en porcentaje, menor es mejor; significancia por bootstrap emparejado al 95 %.

| Conjunto de prueba | Rumble-2-Flash | Este modelo |
|---|---|---|
| FLEURS limpio, media de 24 idiomas | 9,56 | 9,50 (empate) |
| FLEURS con ruido y babble anadidos, media de 24 idiomas | 27,45 | 25,35 (−2,1, significativo) |
| CHiME-6 dev, array lejano, ventanas largas | 37,7 | 37,0 (significativo) |
| NOTSOFAR-1, micro lejano, ventanas largas | 31,4 | 30,6 (significativo) |
| AMI micro lejano unico, ventanas largas | 26,7 | 25,7 (significativo) |
| Murmur sin habla objetivo, palabras inventadas | 281 | 83 |
| Identificacion de idioma en FLEURS sin idioma indicado | 99,2 % | 99,7 % |

Mayores ganancias en FLEURS con ruido: chino −9,4, danes −7,8, finlandes −5,2, portugues −3,5, noruego −2,8, turco −2,6. El autor advierte que FLEURS train estaba en los datos de entrenamiento, por lo que parte de la mejora en FLEURS ruidoso es in-domain; CHiME-6, NOTSOFAR y AMI usan solo sesiones reservadas y NOTSOFAR no se uso en entrenamiento.

Regresiones conocidas declaradas por el autor: NOTSOFAR-1 con micro close-talk 30,6 frente a 29,2; aleman ruidoso con `filler=true` 22,7 frente a 20,5; CHiME-6 close-talk con algunas frases repetidas mas en ventanas largas (6 frente a 4 ventanas).

Leaderboard FFASR (Treble Technologies, 7 de diciembre de 2026):

| Modelo | Parametros (B) | WER medio FFASR | RTFx | Nordicos |
|---|---|---|---|---|
| Cohere Transcribe 2.0 | 2,13 | 8,13 | 39 | no |
| ishiki-asr-1.0 (ensemble de 7) | 13,31 | 10,34 | 11 | no, solo ingles |
| Qwen3-ASR-1.7B y 6 ajustes | 2,04 | 11,39 a 15,29 | 17 a 28 | mas debil |
| Cohere Transcribe 2.0 Nano | 0,44 | 12,95 | 72 | no |
| TheStageAI Whisper large-v3-turbo | 0,81 | 14,54 | 14 | si |
| Granite Speech 5.0 2B y 4.1 2B NAR | 2,11 a 2,25 | 14,78 a 15,16 | 21 a 195 | no |
| Cohere Transcribe 03-2026 | 2,05 | 15,03 | 63 | no |
| Granite Speech 5.0 470M TurboCTC NC | 0,47 | 15,76 | 509 | no |
| Este modelo | 0,51 | 15,78 | 43 | si |
| Rumble-2-Flash | 0,51 | 16,20 | 45 | si |

En la columna Low SNR del FFASR obtiene 33,75 frente a 34,78 del base. El RTFx esta medido en la GPU del leaderboard, no en un movil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 508,6 millones de parametros en safetensors (1,4 GB de repositorio), una carga en precision completa ronda los 2 GB de pesos mas activaciones; no se detallan cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor no publica requisitos de GPU de escritorio.
- Despliegue en consumer GPU: no se indica explicitamente; por tamano (0,51 B) es compatible con GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: transformers (AutoProcessor y AutoModelForMultimodalLM), vLLM, y ejecucion en NPU de Snapdragon, Exynos, MediaTek y Google Tensor, ademas de CPU.
- Latencia y throughput: RTFx de 43 en la GPU del leaderboard FFASR y de 45 para el modelo base; no hay cifras de latencia en movil ni en CPU.
- El autor senala que la alternativa Whisper large-v3-turbo es un 60 % mas grande y tres veces mas lenta, lo que situa a este modelo en la franja de los despliegues ligeros.

## Comparativa con modelos similares

| Modelo | Parametros (B) | WER FFASR | RTFx | Licencia | Nordicos |
|---|---|---|---|---|---|
| Este modelo | 0,51 | 15,78 | 43 | Apache 2.0 | si |
| Rumble-2-Flash (base) | 0,51 | 16,20 | 45 | no disponible en la informacion | si |
| Cohere Transcribe 2.0 Nano | 0,44 | 12,95 | 72 | no disponible en la informacion | no |
| Granite Speech 5.0 470M TurboCTC NC | 0,47 | 15,76 | 509 | no disponible en la informacion | no |
| TheStageAI Whisper large-v3-turbo | 0,81 | 14,54 | 14 | no disponible en la informacion | si |
| Qwen3-ASR-1.7B | 2,04 | 11,39 a 15,29 | 17 a 28 | no disponible en la informacion | mas debil |

Frente al base, la mejora se concentra en audio ruidoso y de campo lejano, con un coste minimo en FLEURS limpio. Frente a Cohere Transcribe 2.0 Nano, este modelo es ligeramente mayor y con peor WER medio, pero cubre 45 idiomas frente a los 14 de Cohere y mantiene buen rendimiento en nordicos. Frente a Whisper large-v3-turbo, es un 37 % mas pequeno y unas tres veces mas rapido, con WER medio ligeramente peor. Frente a Qwen3-ASR-1.7B, es cuatro veces menor y rinde mejor en danes, sueco y noruego en FLEURS limpio.

## Limitaciones y advertencias

- Es un ajuste fino independiente: no esta hecho ni respaldado por Reson8, el autor del modelo base.
- Regresiones documentadas: NOTSOFAR-1 close-talk (30,6 frente a 29,2), aleman ruidoso con `filler=true` (22,7 frente a 20,5) y mas frases repetidas en ventanas largas de CHiME-6 close-talk.
- Parte de la mejora en FLEURS ruidoso es in-domain, porque FLEURS train estaba en los datos de entrenamiento; las cifras de CHiME-6, NOTSOFAR y AMI usan solo sesiones reservadas.
- Alucinacion: aunque la tasa de palabras inventadas en audio sin habla baja de 281 a 83 en Murmur, sigue existiendo y debe filtrarse en produccion.
- Cobertura desigual por idioma: las mayores ganancias se concentran en chino, danes, finlandes, portugues, noruego y turco; no hay datos de rendimiento por idioma para el resto de los 45.
- La informacion disponible no detalla sesgos demograficos ni de acento; no hay evaluacion publicada al respecto.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; el modelo base Reson8/Rumble-2-Flash no tiene licencia indicada en la informacion proporcionada, por lo que conviene verificar sus terminos antes de redistribuir.
- Solo se documentan capacidades ASR y marcas temporales; no es un modelo de texto general ni de razonamiento.
- La model card no detalla longitudes maximas de audio soportadas ni requisitos de memoria; el despliegue en movil se apoya en NPU especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mortenfc/rumble-2-flash-farfield
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Leaderboard FFASR: https://huggingface.co/spaces/treble-technologies/ffasr
- App Auto Record Moments: https://autorecordmoments.com/
- Google Play: https://play.google.com/store/apps/details?id=com.mfc.recentaudiobuffer&referrer=utm_source%3Dhuggingface%26utm_medium%3Dmodel_card%26utm_campaign%3Drumble_farfield
