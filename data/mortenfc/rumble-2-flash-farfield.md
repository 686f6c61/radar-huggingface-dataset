# mortenfc/rumble-2-flash-farfield

## Resumen

Rumble-2-Flash Far-Field es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla Reson8/Rumble-2-Flash, desarrollado de forma independiente por el usuario mortenfc. Su objetivo es mejorar la transcripcion en entornos ruidosos y en conversaciones multihablante captadas a distancia (far-field), un escenario tipico de grabaciones con el microfono de un telefono movil en lugares con ruido de fondo, reverberacion y varias voces simultaneas. Mantiene exactamente la misma arquitectura, tokenizador, opciones de prompt y cabeza CTC de tiempos que el modelo base, por lo que funciona como sustituto directo.

El modelo tiene 508.631.552 parametros (aproximadamente 0,51 mil millones) y esta construido sobre la pila qwen3_asr, con licencia Apache 2.0 y soporte para 46 idiomas. Su relevancia actual reside en que ofrece una mejora significativa y estadisticamente significativa en pruebas de far-field (CHiME-6, NOTSOFAR-1, AMI) y en FLEURS con ruido anadido, manteniendo el rendimiento en audio limpio, y todo ello con un tamano reducido que permite su ejecucion en telefonos moviles mediante los aceleradores neuronales de Snapdragon, Exynos, MediaTek y Google Tensor, asi como en CPU.

El ajuste se realizo mediante autodestilacion del modelo base: el profesor escuchaba audio limpio y el estudiante la misma locucion con ruido, reverberacion y voces de fondo anadidas. Los pesos publicados son una media 50/50 entre el modelo ajustado y el base, lo que conserva la mayor parte de la mejora y elimina la mayoria de las regresiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (pila qwen3_asr), con encoder de audio, proyector y cabeza CTC de tiempos |
| Parametros totales | 508.631.552 (aprox. 0,51 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base se ejecuta en moviles y CPU, lo que sugiere cuantizacion posterior, pero no se detalla) |
| Idiomas soportados | 46: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Reson8/Rumble-2-Flash: un sistema ASR con encoder de audio, un proyector que conecta con el decodificador de texto y una cabeza CTC que proporciona tiempos de inicio de palabra a partir de la misma pasada del encoder. En este ajuste solo se entreno el lado del audio (encoder, proyector y cabeza CTC); el decodificador de texto y los embeddings permanecen sin cambios respecto al modelo base.

El entrenamiento consistio en autodestilacion desde Rumble-2-Flash: el profesor recibia audio limpio y el estudiante la misma locucion con ruido, reverberacion y voces de fondo. Se emparejaron ventanas reales de far-field de CHiME-6 y AMI con el audio close-talk de todos los hablantes y la transcripcion humana de todos ellos, de modo que el estudiante aprende a conservar a todos los hablantes y no solo al mas fuerte. Se aplico un ancla L2-SP para mantener los pesos cerca del modelo base. El entrenamiento duro 3000 pasos sobre aproximadamente 790 horas de audio. Los pesos liberados son una media 50/50 entre los pesos ajustados y los del base.

## Capacidades

- Transcripcion de voz a texto (ASR) en 46 idiomas, incluidas lenguas nordicas (danes, sueco, noruego), chino, japones, coreano, arabe, hindi y cantonés.
- Deteccion automatica de idioma cuando no se especifica (99,7% de acierto en FLEURS sin indicar idioma).
- Reconocimiento robusto en entornos ruidosos y far-field: ruido de fondo, reverberacion y multiples hablantes.
- Transcripcion multihablante que conserva a todos los hablantes de una conversacion, no solo al dominante.
- Cabeza CTC que proporciona tiempos de inicio de palabra alineados con el modelo base (desplazamiento mediano de 0 fotogramas).
- Opciones de prompt del modelo base: `digits` (transcripcion de digitos) y `filler` (incluir muletillas), con el mismo comportamiento.
- Salida de transcripcion con marcas de tiempo por palabra.
- Ejecucion en moviles mediante aceleradores neuronales (Snapdragon, Exynos, MediaTek, Google Tensor) y en CPU.
- Compatibilidad con vLLM y con transformers (AutoProcessor, AutoModelForMultimodalLM).

## Casos de uso

- **Transcripcion de reuniones en salas ruidosas**: el modelo esta entrenado con datos de AMI y CHiME-6, por lo que puede transcribir conversaciones multihablante captadas por un micro distante conservando a todos los participantes, algo util para actas automaticas de reuniones.
- **Grabacion de conversaciones con el movil en entornos ruidosos**: es el caso de uso original (app AutoRecordMoments); el modelo transcribe en el propio telefono usando los aceleradores neuronales, sin enviar audio a la nube, lo que aporta privacidad y reduce latencia.
- **Subtitulado y actas de entrevistas de campo**: para periodistas o investigadores que graban entrevistas con microfono de telefono en exteriores o lugares concurridos, la robustez frente a ruido y reverberacion reduce la tasa de error frente al modelo base.
- **Transcripcion de podcasts y contenido multimedia con multiples voces**: la capacidad de conservar todos los hablantes y la deteccion automatica de idioma permiten procesar contenido en varios idiomas sin configuracion manual.
- **Sistemas de accesibilidad y dictado por voz**: el tamano reducido (0,51 B) y la ejecucion en CPU o NPU movil lo hacen adecuado para dictado en dispositivos de gama media y para aplicaciones de accesibilidad que requieren transcripcion local.
- **Analisis de llamadas de atencion al cliente**: con tiempos de palabra por CTC, permite alinear la transcripcion con el audio para analisis posterior (deteccion de momentos clave, busqueda por palabra) en grabaciones telefonicas con ruido.
- **Investigacion en ASR far-field**: sirve como modelo de referencia pequeno y reproducible para experimentos de robustez frente a ruido, con puntos de comparacion publicados en el leaderboard FFASR.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER %, menor es mejor; misma decodificacion greedy para ambos modelos; significacion mediante bootstrap pareado al 95%):

| Conjunto de prueba | Rumble-2-Flash | Este modelo |
|---|---|---|
| FLEURS limpio, media de 24 idiomas | 9,56 | 9,50 (empate) |
| FLEURS con ruido y babble anadidos, media de 24 idiomas | 27,45 | 25,35 (−2,1, significativo) |
| CHiME-6 dev, array far, ventanas largas | 37,7 | 37,0 (significativo) |
| NOTSOFAR-1, micro far, ventanas largas | 31,4 | 30,6 (significativo) |
| AMI micro distante unico, ventanas largas | 26,7 | 25,7 (significativo) |
| Murmur sin habla objetivo, palabras inventadas | 281 | 83 |
| Identificacion de idioma en FLEURS, sin idioma dado | 99,2% | 99,7% |

Mayores mejoras en FLEURS con ruido: chino −9,4, danes −7,8, finlandes −5,2, portugues −3,5, noruego −2,8, turco −2,6. El conjunto de entrenamiento de FLEURS formaba parte de los datos, por lo que parte de la mejora en FLEURS con ruido es in-domain; CHiME-6, NOTSOFAR y AMI usan solo sesiones reservadas y NOTSOFAR nunca se uso en entrenamiento.

Regresiones conocidas:
- NOTSOFAR-1 con micro close-talk: 30,6 frente a 29,2.
- Aleman con ruido y `filler=true`: 22,7 frente a 20,5.
- CHiME-6 close-talk: algunas frases repetidas mas en ventanas largas (6 frente a 4 ventanas).

Leaderboard FFASR (ejecutado de forma independiente por Treble Technologies): media de 15,78 WER frente a 16,20 del modelo base; en la columna Low SNR, 33,75 frente a 34,78. El 7 de diciembre de 2026 ocupaba el puesto 16 de 68 modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,51 B de parametros, en precision completa (fp32) ocupa aproximadamente 2 GB; en fp16/bf16, alrededor de 1 GB; con cuantizacion a 8 bits, en torno a 0,5-0,6 GB. Cifras estimadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2-4 GB de VRAM libre.
- Opciones de despliegue: transformers (AutoProcessor + AutoModelForMultimodalLM), vLLM (etiqueta vllm en el repo) y ejecucion en los aceleradores neuronales de Snapdragon, Exynos, MediaTek y Google Tensor, ademas de CPU.
- Latencia y throughput: RTFx de 43 en el leaderboard FFASR (medido en la GPU de FFASR, no en telefono); el modelo base obtiene 45. Para comparacion, en la misma tabla, Cohere Transcribe 2.0 Nano logra RTFx 72 y Granite Speech 5.0 470M TurboCTC NC alcanza RTFx 509.

## Comparativa con modelos similares

Datos de la tabla del leaderboard FFASR publicada en la model card (7 de diciembre de 2026):

| Modelo | Parametros (B) | FFASR WER medio | RTFx | Danes, sueco, noruego |
|---|---|---|---|---|
| Cohere Transcribe 2.0 | 2,13 | 8,13 | 39 | no |
| ishiki-asr-1.0 (ensemble de 7) | 13,31 | 10,34 | 11 | no (solo ingles) |
| Qwen3-ASR-1.7B y 6 fine-tunes | 2,04 | 11,39 a 15,29 | 17 a 28 | mas debil |
| Cohere Transcribe 2.0 Nano | 0,44 | 12,95 | 72 | no |
| TheStageAI Whisper large-v3-turbo | 0,81 | 14,54 | 14 | si |
| Granite Speech 5.0 2B / 4.1 2B NAR | 2,11 a 2,25 | 14,78 a 15,16 | 21 a 195 | no |
| Cohere Transcribe 03-2026 | 2,05 | 15,03 | 63 | no |
| Granite Speech 5.0 470M TurboCTC NC | 0,47 | 15,76 | 509 | no |
| **Este modelo** | **0,51** | **15,78** | **43** | **si** |
| Rumble-2-Flash (base) | 0,51 | 16,20 | 45 | si |

En FLEURS limpio (ejecucion propia del autor), Qwen3-ASR-1.7B obtiene 21,4, 20,2 y 19,5 WER en danes, sueco y noruego, frente a 12,7, 13,3 y 9,1 de Rumble-2-Flash. Los unicos modelos mejor situados en FFASR que cubren bien las lenguas nordicas son cuatro veces mas grandes o mas, o la variante Whisper turbo, un 60% mas grande y tres veces mas lenta.

## Limitaciones y advertencias

- Es un ajuste fino independiente: no esta hecho ni respaldado por Reson8.
- Regresiones documentadas: NOTSOFAR-1 close-talk (30,6 frente a 29,2), aleman con ruido y `filler=true` (22,7 frente a 20,5) y algunas frases repetidas mas en CHiME-6 close-talk con ventanas largas.
- Parte de la mejora en FLEURS con ruido es in-domain, ya que el conjunto de entrenamiento de FLEURS estaba en los datos; los resultados de CHiME-6, NOTSOFAR y AMI usan solo sesiones reservadas.
- Riesgo de alucinacion en audio sin habla objetivo: aunque mejora notablemente el modelo base (83 frente a 281 palabras inventadas en Murmur), sigue generando palabras cuando no hay habla.
- El autor no publica datos de sesgos por genero, acento o variedad dialectal.
- La longitud de contexto y los tipos de cuantizacion no estan documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Reson8/Rumble-2-Flash y de los datos de entrenamiento (CHiME-6, AMI) antes de un despliegue en produccion.
- El rendimiento en telefonos depende de los aceleradores neuronales del dispositivo; RTFx de 43 se midio en GPU, no en movil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mortenfc/rumble-2-flash-farfield
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Leaderboard FFASR (Treble Technologies): https://huggingface.co/spaces/treble-technologies/ffasr
- App AutoRecordMoments: https://autorecordmoments.com/
