# iapp/OpenThai2.1-ASR-Offline-20261212

## Resumen

OpenThai2.1 ASR Offline es un modelo de reconocimiento automático del habla (ASR) especializado en tailandés, desarrollado por iApp Technology a partir de OpenAI Whisper large-v3-turbo mediante ajuste fino. Con 809 millones de parámetros, está diseñado para transcribir audio grabado como reuniones, clases magistrales, vídeos y notas de voz, y también transcribe inglés. El modelo escribe las palabras inglesas con caracteres latinos dentro de transcripciones tailandesas, un detalle relevante para el uso real en contextos bilingües.

El modelo se distribuye con pesos abiertos bajo la OpenThai Community License 1.1, una licencia comunitaria que permite uso gratuito para investigación, docencia y uso personal, y uso comercial gratuito para organizaciones con ingresos anuales inferiores a 10 millones de dólares. Su relevancia actual radica en que encabeza la tabla pública Thai ASR Leaderboard con un error medio de 11,89 % en seis conjuntos de prueba, superando a alternativas como Genius-Tree Pruksa, VISAI OpenSpeech y Pathumma ASR.

Arquitectónicamente hereda el codificador-decodificador transformer de Whisper large-v3-turbo, con una ventana de procesamiento de 30 segundos por clip y un script auxiliar (`transcribe.py`) para segmentar grabaciones largas en pausas. Funciona en GPU NVIDIA, Apple Silicon y CPU, con velocidades que van de 27 a 51 veces tiempo real en una H100 hasta 1,2 veces en CPU de 8 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, ajuste fino) |
| Parametros totales | 808.878.080 (809M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Clips de hasta 30 segundos por inferencia; audio largo mediante segmentacion por pausas con `transcribe.py` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de OpenAI Whisper large-v3-turbo, un transformer encoder-decoder con atención estándar diseñado originalmente para ASR multilingüe. iApp Technology ha realizado un ajuste fino sobre este checkpoint base para especializarlo en tailandés, manteniendo la capacidad de transcribir inglés. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, aunque la model card indica que los datos de entrenamiento incluyen las particiones de entrenamiento de FLEURS, GigaSpeech 2, LOTUSDIS (las reuniones) y el conjunto de datos de Isan.

El entrenamiento se realizó en GPUs NVIDIA H100 proporcionadas por Siam AI Corporation. La configuración de generación recomendada (`num_beams=5` y `no_repeat_ngram_size=16`) está almacenada en `generation_config.json` y se aplica automáticamente; para decodificación greedy en código propio debe ajustarse `model.generation_config.num_beams = 1`. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Transcripción de voz a texto en tailandés e inglés.
- Escritura de palabras inglesas con caracteres latinos dentro de transcripciones tailandesas.
- Procesamiento de clips de hasta 30 segundos mediante el pipeline de transformers.
- Transcripción de grabaciones largas (reuniones, clases, vídeos) mediante segmentación por pausas con `transcribe.py`.
- Ejecución en GPU NVIDIA, Apple Silicon y CPU.
- Ajuste de velocidad frente a precisión mediante el parámetro `--beams` (beam 5 por defecto, greedy para aproximadamente tres veces más velocidad).
- Soporte de API alojada por iApp (endpoint de speech-to-text offline) con coste de 0,002 IC por segundo de audio.
- No dispone de etiquetado de hablantes (speaker diarization), timestamps a nivel de palabra ni vocabulario personalizado en la versión local; estas funciones están disponibles solo a través de la API.

## Casos de uso

- Transcripción de reuniones de trabajo: el modelo obtiene un 13,20 % de error en el conjunto de reuniones con micrófonos cercanos, lo que lo hace adecuado para actas automáticas de reuniones grabadas con micrófono de mesa o cercano.
- Digitalización de clases magistrales y ponencias: con 5,67 % de error en FLEURS y buen rendimiento en habla leída, puede transcribir grabaciones docentes para generar apuntes o subtítulos.
- Subtitulado de vídeos y contenido audiovisual: el pipeline procesa clips de 30 segundos y `transcribe.py` segmenta vídeos largos, permitiendo generar subtítulos en tailandés con palabras inglesas en alfabeto latino.
- Transcripción de notas de voz: para audio grabado con el móvil en contextos personales o profesionales, el modelo funciona en CPU (1,2 veces tiempo real con 8 hilos) o en Apple Silicon (12 veces tiempo real en M3 Max con beam 5).
- Procesamiento de audio en entornos sin conectividad: al ejecutarse localmente en GPU, Apple Silicon o CPU, el audio no sale de la máquina, lo que lo hace apto para entornos con requisitos de privacidad o sin acceso a la nube.
- Investigación lingüística sobre tailandés e isan: el modelo obtiene un 2,52 % de error en el conjunto Isan, el mejor de la comparativa, lo que lo hace útil para estudios dialectales y corpus orales.
- Integración en pipelines de transcripción por lotes: la API alojada permite procesar audio a 0,002 IC por segundo, adecuada para volúmenes altos sin infraestructura propia.

## Benchmarks y rendimiento

Tasa de error de caracteres (%) en seis conjuntos de prueba de la Thai ASR Leaderboard pública (menor es mejor). Las filas marcadas con * son mediciones propias de iApp; el resto son de la leaderboard (10 de diciembre de 2026).

| Modelo | Tamano | FLEURS | Isan | TVSpeech | GigaSpeech 2 | Reuniones, micros cercanos | Reuniones, micros lejanos | Media seis conjuntos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| OpenThai2.1 ASR Offline * | 809M | 5,67 | **2,52** | 5,70 | 9,74 | **13,20** | 43,75 | **11,89** |
| OpenThai2.1 ASR Offline, greedy * | 809M | 6,10 | 2,56 | 5,77 | 9,81 | 13,52 | 43,99 | 12,07 |
| Genius-Tree Pruksa | 618M | 5,86 | 3,58 | 7,01 | 10,66 | 14,24 | **41,14** | 12,51 |
| Genius-Tree Pruksa 2.0 * | 618M | **5,38** | 4,30 | 6,86 | 10,74 | 14,76 | 42,02 | 12,77 |
| Paxa PoopeyASR | 50,5M | 7,27 | 5,49 | 5,28 | 10,29 | 16,58 | 45,45 | 13,54 |
| VISAI OpenSpeech | 337M | 6,62 | 4,79 | **4,67** | **9,51** | 19,88 | 43,14 | 13,75 |
| Pathumma ASR RNNT 0.6B | 0,6B | 5,72 | 7,34 | 6,00 | 11,27 | 18,77 | 48,12 | 14,82 |

En la ejecución propia de la leaderboard (11 de diciembre de 2026) sobre los siete conjuntos, el modelo obtiene 13,67 y se sitúa primero de 54; Chinda ASR Pro v2.7 obtiene 13,82 y queda segundo.

Velocidad de inferencia:

| Máquina | Configuración almacenada (beam 5) | Greedy |
|---|---:|---:|
| Una NVIDIA H100 | 27-51 veces tiempo real | 115-173 veces |
| MacBook Pro (M3 Max) | 12 veces | 50 veces |
| 8 hilos de CPU (Xeon 8468) | 1,2 veces | 3,7 veces |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 809M parámetros en safetensors, la huella en memoria es moderada y cabe en GPUs de consumo, aunque no se especifica la cifra exacta.
- GPU recomendadas: NVIDIA H100 (27-51 veces tiempo real con beam 5); funciona también en Apple Silicon (M3 Max, 12 veces tiempo real) y en CPU (Xeon 8468 con 8 hilos, 1,2 veces tiempo real).
- Cabe en GPU de consumo: sí, por tamaño de parámetros (809M), aunque no se detallan modelos concretos ni VRAM mínima.
- Opciones de despliegue: pipeline de transformers, script `transcribe.py` incluido en el repositorio, API alojada de iApp. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de velocidad en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media seis conjuntos (CER %) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| OpenThai2.1 ASR Offline | 809M | Clips de 30 s; audio largo con segmentación | 11,89 | OpenThai Community License 1.1 | Pesos abiertos en Hugging Face y API de iApp |
| Genius-Tree Pruksa 2.0 | 618M | No disponible | 12,77 | No disponible | Pesos abiertos (leaderboard) |
| VISAI OpenSpeech | 337M | No disponible | 13,75 | No disponible | Pesos abiertos (leaderboard) |
| Pathumma ASR RNNT 0.6B | 0,6B | No disponible | 14,82 | No disponible | Pesos abiertos (leaderboard) |

El modelo de iApp lidera la media de seis conjuntos y destaca especialmente en Isan (2,52 %) y en reuniones con micrófonos cercanos (13,20 %), aunque Genius-Tree Pruksa es mejor en reuniones con micrófonos lejanos (41,14 % frente a 43,75 %) y VISAI OpenSpeech es mejor en TVSpeech (4,67 %) y GigaSpeech 2 (9,51 %).

## Limitaciones y advertencias

- Micrófonos lejanos al hablante (3 a 10 metros): el texto se lee bien pero con frecuencia es incorrecto; el error en reuniones con micrófonos lejanos sube al 43,75 %.
- Los conjuntos de prueba son terreno conocido: los datos de entrenamiento incluyen las particiones de entrenamiento de FLEURS, GigaSpeech 2, LOTUSDIS y el conjunto de Isan, por lo que cabe esperar más errores en grabaciones distintas a estas.
- Números: los dígitos aparecen en clases y habla leída, pero en conversación se escriben mayoritariamente como palabras.
- En audio poco claro puede repetir una frase; la configuración almacenada (beam 5 y `no_repeat_ngram_size=16`) mitiga la mayor parte de estos casos.
- Sin etiquetado de hablantes, timestamps a nivel de palabra ni vocabulario personalizado en la versión local; solo disponibles a través de la API de pago.
- Licencia: uso comercial gratuito solo para organizaciones con ingresos anuales de hasta 10 millones de dólares (o presupuesto anual en el caso de organismos públicos y sin ánimo de lucro); las organizaciones mayores necesitan una licencia Enterprise. Hay que mantener los avisos, indicar los cambios y compartir bajo la misma licencia.
- Riesgo de alucinación inherente a los modelos ASR en audio ambiguo o con ruido; no se documentan sesgos específicos más allá de las limitaciones acústicas descritas.
- Solo tailandés e inglés; no soporta chino ni otros idiomas (a diferencia de Chinda ASR Pro).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212
- Thai ASR Leaderboard: https://thai-asr-leaderboard.visai.ai
- API de speech-to-text offline de iApp: https://iapp.co.th/docs/speech/speech-to-text/offline
- Chinda ASR Pro (servicio comercial): https://iapp.co.th/docs/speech/speech-to-text/thai
- Contacto para licencia Enterprise: sale@iapp.co.th
- ffmpeg (dependencia): https://ffmpeg.org
