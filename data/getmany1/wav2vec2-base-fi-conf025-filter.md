# GetmanY1/wav2vec2-base-fi-conf025-filter

## Resumen

wav2vec2-base-fi-conf025-filter es un punto de control de wav2vec 2.0 Base (95 millones de parametros) preentrenado de forma auto-supervisada sobre audio de archivo de television y radio en finlandes. Lo desarrolla Yaroslav Getman y colaboradores del grupo de investigacion en voz de la Universidad Aalto (autores tambien de Groesz, Lehtonen y Kurimo), y forma parte del estudio "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL". El modelo no es un sistema ASR listo para usar: es un extractor de representaciones acusticas que debe afinarse sobre voz transcrita para tareas de reconocimiento.

Su interes concreto es metodologico. Este checkpoint es una de las variantes del ablation de filtrado por confianza ASR descrito en la Figura 1 del paper, con umbral tau = -0.25, que retiene el 76 % de los datos deduplicados (670K horas). Sirve para comparar el efecto del filtrado sobre la calidad de las representaciones, no como modelo de produccion: la propia model card recomienda usar los modelos principales de la coleccion para uso general.

La relevancia practica es doble: por un lado, documenta que el filtrado por confianza ASR a distintos umbrales produce diferencias medibles en WER tras el afinado; por otro, pone a disposicion de la comunidad un modelo base de habla finlandesa con licencia Apache 2.0 y pesos en safetensors, algo poco habitual en lenguas de recursos medios como el finlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer convolucional + encoder de 12 capas, 768 / 3072) |
| Parametros totales | 95.044.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada a 16 kHz mono) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo con transformers); incluye `fairseq/checkpoint.pt` original |
| Entrada | audio mono a 16 kHz, `do_normalize=False` |
| Cabeza CTC / tokenizer | no incluye; requiere afinado con datos transcritos |
| Entrenamiento | 125K updates, learning rate 6e-4, 512 GPUs, ~3 min de audio por GPU |
| Datos de preentrenamiento | 670K horas tras filtrado por confianza ASR (tau = -0.25), 76 % del corpus deduplicado |
| Tamano del repo | 0.8 GB |

## Arquitectura y entrenamiento

La arquitectura es wav2vec 2.0 Base estandar: un extractor de caracteristicas convolucional sobre audio crudo de 16 kHz seguido de un transformer de 12 capas con dimension oculta 768 y feed-forward de 3072. El preentrenamiento es auto-supervisado con el objetivo de wav2vec 2.0 (enmascaramiento contrastivo en el espacio latente mas diversidad cuantizada), sin cabeza CTC ni tokenizer en este checkpoint. El modelo se entreno durante 125K updates con learning rate 6e-4 sobre 512 GPUs, procesando aproximadamente 3 minutos de audio por GPU.

Los datos proceden del archivo de television y radio de la Agencia Finlandesa de Artes y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Todo el material paso por deteccion de actividad de voz y deduplicacion basada en transcripciones; despues se aplico el filtro por confianza ASR con umbral tau = -0.25, que conservo 670K horas (76 % del corpus deduplicado). Este checkpoint concreto existe para aislar el efecto de ese umbral dentro del ablation: no incorpora ninguna innovacion arquitectonica adicional, sino que replica la receta base con un subconjunto distinto de datos. El codigo y las configuraciones estan en el repositorio aalto-speech/large-scale-monolingual-speech-foundation-models.

## Capacidades

- Extraccion de representaciones acusticas auto-supervisadas para habla en finlandes.
- Base para afinado en ASR (requiere anadir cabeza CTC o un decodificador seq2seq y datos transcritos).
- Base para otras tareas de habla de bajo nivel: clasificacion de emociones, deteccion de idioma, diarizacion o keyword spotting, previo afinado.
- No incluye generacion de texto, razonamiento, codigo ni matematicas: es un modelo puramente acustico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo finlandes; el preentrenamiento esta limitado a ese idioma.
- No dispone de modo thinking ni de capacidades de vision o audio generativo.
- Compatible con la libreria transformers (`Wav2Vec2Model`) y con fairseq mediante el checkpoint original.

## Casos de uso

- Investigacion sobre filtrado de datos en SSL de habla: este checkpoint permite reproducir la comparacion del ablation (tau = -0.25 frente a los demas umbrales) y medir el impacto del filtrado por confianza en el WER tras afinado, usando el mismo protocolo del paper (LP, FP, CV, FLEURS).
- Punto de partida para ASR en finlandes con recursos limitados: al ser un modelo base de 95M parametros, se puede afinar con unas pocas horas de audio transcrito en dominios especificos (por ejemplo, llamadas de atencion al cliente) y desplegar en CPU o GPU modesta.
- Transcribe de reuniones y actas parlamentarias: el preentrenamiento incluye el corpus del Parlamento finlandes, lo que lo hace especialmente adecuado como inicializacion para ASR en ese dominio formal tras afinado.
- Reconocimiento de habla en archivos audiovisuales: dado que el corpus base es radio y television, sirve como base para transcripcion de material de archivo de medios publicos finlandeses.
- Deteccion de actividad de voz y segmentacion acustica: las representaciones intermedias pueden alimentar clasificadores ligeros de VAD o de cambio de hablante en pipelines de preprocesado.
- Investigacion comparativa de arquitecturas SSL: al ser wav2vec 2.0 Base con la receta estandar, sirve como linea base frente a HuBERT, WavLM o modelos mas grandes en estudios de habla finlandesa.
- Extraccion de embeddings para busqueda por voz o clustering de hablantes: las representaciones del encoder pueden usarse como features en sistemas de recuperacion o agrupamiento, con el afinado correspondiente.

## Benchmarks y rendimiento

Resultados de WER (%) en validacion tras afinado sobre el conjunto transcrito de 4.6K horas, segun la Figura 1 del paper. LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice.

| Filtro de datos de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicacion) | 100% | 22.57 | 16.19 | 14.59 | 13.65 |
| Identificacion de idioma | 73% | 20.49 | 15.49 | 12.24 | 12.45 |
| Confianza, tau = -0.30 | 78% | 21.52 | 18.75 | 12.92 | 13.00 |
| **Confianza, tau = -0.25 (este modelo)** | **76%** | **20.50** | **15.14** | **12.70** | **12.59** |
| Confianza, tau = -0.20 | 72% | 20.00 | 15.37 | 12.00 | 12.64 |
| Confianza, tau = -0.15 | 66% | 19.94 | 14.89 | 11.78 | 11.81 |
| Confianza, tau = -0.10 | 53% | 19.92 | 14.34 | 11.70 | 11.67 |

El checkpoint tau = -0.25 queda en posicion intermedia: mejora claramente al modelo sin filtrado en los cuatro conjuntos, pero es superado por umbrales mas estrictos (tau = -0.10) en todos ellos, a costa de retener solo el 53 % de los datos. Destaca el resultado en Finnish Parliament (15.14), donde el filtrado por identificacion de idioma rinde peor (15.49) pese a retener menos datos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0.4 GB de pesos (95M parametros); con activaciones y batch pequeno, menos de 2 GB.
- En fp16 o bf16: aproximadamente 0.2 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100 para afinado a gran escala; para inferencia basta una GPU integrada o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos 2 GB de VRAM; en CPU funciona para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (`Wav2Vec2Model`), fairseq con el checkpoint original, ONNX Runtime tras exportacion. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para este tipo de modelo acustico.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 95M parametros, la inferencia es del orden de milisegundos por segundo de audio en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GetmanY1/wav2vec2-base-fi-conf025-filter | 95M | audio 16 kHz mono | fi | Apache 2.0 | Ablation de filtrado por confianza; requiere afinado |
| wav2vec 2.0 Base original (Facebook/Meta) | 95M | audio 16 kHz mono | multilingue (entrenado en 53 idiomas) | MIT / Apache 2.0 segun checkpoint | Referencia general; no especializado en finlandes |
| Modelos principales de la coleccion GetmanY1/wav2vec2-fi-471k | no disponible en la informacion | audio 16 kHz mono | fi | Apache 2.0 | Recomendados por el autor para uso general |
| HuBERT Base | 95M | audio 16 kHz mono | multilingue (LibriSpeech, Libri-Light) | MIT | Alternativa arquitectonica SSL; no especifico de finlandes |

La comparacion con los modelos principales de la coleccion es la mas relevante: el autor indica explicitamente que este checkpoint existe solo para el ablation y que, para uso general, se prefieran aquellos. Frente a wav2vec 2.0 Base original, la diferencia clave es el corpus de preentrenamiento (670K horas de habla finlandesa frente a las ~960 horas de LibriSpeech en la version inglesa), lo que deberia traducirse en mejores representaciones para finlandes tras afinado.

## Limitaciones y advertencias

- No es un modelo ASR listo para produccion: carece de tokenizer y de cabeza CTC; sin afinado sobre voz transcrita no transcribe nada.
- El propio autor desaconseja su uso general y remite a los modelos principales de la coleccion.
- Entrenado exclusivamente con habla en finlandes; su rendimiento fuera de ese idioma no esta caracterizado y previsiblemente sera pobre.
- Sesgos de dominio: el corpus es fundamentalmente radio y television publicas finlandesas, con sobrerrepresentacion de habla formal, locutores profesionales y registros estandar; el habla dialectal, infantil o con ruido de fondo puede estar infrarrepresentada.
- Riesgo de alucinacion: en un modelo acustico sin decodificador el concepto no aplica directamente, pero tras afinado con un decodificador generativo el sistema completo puede producir transcripciones plausibles pero incorrectas, especialmente en audio ruidoso.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los corpus de origen (KUVI, VoxPopuli, Lahjoita puhetta, Parlamento finlandes) por si imponen restricciones adicionales sobre los datos derivados.
- No hay datos publicados de cuantizacion ni de despliegue en motores de inferencia de alto rendimiento; el soporte se limita a transformers y fairseq.
- El checkpoint corresponde a un punto intermedio del ablation y no al mejor resultado del estudio (tau = -0.10 obtiene WER inferior en los cuatro conjuntos); usarlo como base de produccion implica asumir esa perdida de calidad a cambio de mas datos retenidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf025-filter
- Paper: https://arxiv.org/abs/2610.13102
- Coleccion de modelos finlandeses del autor: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Repositorio de audio de KUVI (KAVI): no disponible como enlace directo en la informacion proporcionada
