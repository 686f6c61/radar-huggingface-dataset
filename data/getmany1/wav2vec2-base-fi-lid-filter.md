# GetmanY1/wav2vec2-base-fi-lid-filter

## Resumen

wav2vec2-base-fi-lid-filter es un checkpoint de wav2vec 2.0 Base (95 millones de parametros) preentrenado de forma auto-supervisada sobre audio de archivo de television y radio en finlandes. Lo desarrolla Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad Aalto (autores: Getman, Grosz, Lehtonen y Kurimo), y forma parte del estudio "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL" (arXiv 2610.13102).

No es un modelo de reconocimiento automatico del habla listo para usar: es un extractor de representaciones acusticas sin cabecera CTC ni tokenizer, pensado como base para fine-tuning en tareas de habla. Su interes concreto es metodologico: es una de las variantes del ablation de filtrado de datos del paper, en la que se aplica un filtro de identificacion de idioma (LID) para conservar unicamente segmentos en finlandes, reteniendo el 73 % de los datos tras la deduplicacion.

El autor indica explicitamente que, para uso general, conviene emplear los modelos principales del paper (coleccion wav2vec2-fi-471k); este checkpoint existe para comparar el efecto del filtrado LID frente a otras estrategias (filtrado por confianza con distintos umbrales). El modelo se distribuye con licencia Apache 2.0 y esta disponible en formato safetensors para transformers, ademas del checkpoint original de fairseq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer, 12 capas, dimension 768, FFN 3072) |
| Parametros totales | 95.044.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono; ventana de atencion no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y fairseq/checkpoint.pt (fairseq) |

## Arquitectura y entrenamiento

Se trata de un transformer wav2vec 2.0 Base estandar de 12 capas con dimension oculta 768 y dimension de feed-forward 3072, entrenado con el objetivo auto-supervisado de wav2vec 2.0 (enmascaramiento de representaciones latentes y contraste). El preentrenamiento se realizo durante 125K actualizaciones con tasa de aprendizaje 6e-4, procesando aproximadamente 3 minutos de audio por GPU en 512 GPUs. La entrada es audio mono a 16 kHz con `do_normalize=False`.

Los datos provienen del archivo de radio y television de la Agencia Finlandesa de Artes y Cultura (KUVI, antes Instituto Audiovisual Nacional, KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Todo el material paso por deteccion de actividad de voz (VAD) y deduplicacion basada en transcripciones. Sobre ese conjunto deduplicado se aplico el filtro especifico de esta variante: se conserva un segmento si tanto un modelo LID de audio (ECAPA-TDNN, VoxLingua107) como fastText sobre la transcripcion ASR lo identifican como finlandes. Se retuvieron 643K horas, el 73 % del total deduplicado. No se menciona RLHF ni DPO, algo coherente con un modelo puramente auto-supervisado.

## Capacidades

- Extraccion de representaciones acusticas auto-supervisadas a partir de audio en finlandes a 16 kHz.
- Base para fine-tuning en reconocimiento automatico del habla (ASR) tras anadir cabecera y tokenizer.
- Base para fine-tuning en otras tareas de habla (clasificacion, identificacion de hablante, etc.), aunque la model card solo documenta ASR.
- No incluye cabecera CTC ni tokenizer: no genera transcripciones por si mismo.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidad multilingue: no; el modelo esta entrenado especificamente sobre finlandes.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Investigacion en filtrado de datos para SSL de habla: sirve como punto de comparacion controlado frente a las variantes de filtrado por confianza del mismo paper, permitiendo reproducir la Figura 1.
- Fine-tuning para ASR en finlandes: partiendo de este checkpoint y anadiendo una cabecera CTC o un decodificador, se obtiene un sistema de transcripcion; el paper reporta WER de validacion tras fine-tuning en el conjunto de 4.6K horas transcritas.
- Reconocimiento de habla en dominios de radiodifusion: al haberse preentrenado sobre archivo de TV y radio, las representaciones se ajustan a audio de broadcast (locutores, entrevistas, variabilidad de canal).
- Extraccion de embeddings acusticos para tareas downstream: clasificacion de audio, segmentacion o agrupacion de hablantes, usando `Wav2Vec2Model` como extractor congelado.
- Experimentos de ablation reproducibles: comparar el efecto del filtrado LID (73 % retenido) frente a no filtrar o filtrar por confianza, con los mismos hiperparametros de preentrenamiento.
- Base para prototipos de investigacion en universidades o laboratorios que trabajen con corpus finlandeses y quieran partir de un modelo publico con licencia permisiva.

## Benchmarks y rendimiento

Resultados de WER (%) en validacion tras fine-tuning sobre el conjunto de 4.6K horas transcritas, segun la Figura 1 del paper. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice.

| Filtro de datos de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicacion) | 100% | 22.57 | 16.19 | 14.59 | 13.65 |
| Identificacion de idioma (este modelo) | 73% | 20.49 | 15.49 | 12.24 | 12.45 |
| Confianza, tau = -0.30 | 78% | 21.52 | 18.75 | 12.92 | 13.00 |
| Confianza, tau = -0.25 | 76% | 20.50 | 15.14 | 12.70 | 12.59 |
| Confianza, tau = -0.20 | 72% | 20.00 | 15.37 | 12.00 | 12.64 |
| Confianza, tau = -0.15 | 66% | 19.94 | 14.89 | 11.78 | 11.81 |
| Confianza, tau = -0.10 | 53% | 19.92 | 14.34 | 11.70 | 11.67 |

El filtrado LID mejora el WER frente a no filtrar en los cuatro conjuntos, pero queda por detras de los umbrales de confianza mas agresivos (tau = -0.15 y -0.10) en todos ellos, a pesar de retener mas datos que esos umbrales.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 95M parametros; en fp32 ocupa unos 0.4 GB y en fp16 unos 0.2 GB, mas el coste de activaciones (moderado para audio de pocos segundos).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son viables para extraccion de embeddings.
- Cabe en GPU de consumo: si, con amplio margen (incluso GPUs de gama baja con 4-6 GB).
- Opciones de despliegue: transformers (`Wav2Vec2Model`), fairseq (checkpoint original), y potencialmente ONNX o TorchScript para inferencia optimizada; no se documenta soporte especifico de vLLM, llama.cpp u Ollama (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| wav2vec2-base-fi-lid-filter (este) | 95M | audio 16 kHz, ventana no especificada | fi | Apache 2.0 | Variante de ablation con filtrado LID |
| Modelos principales del paper (coleccion wav2vec2-fi-471k) | no disponible | audio 16 kHz | fi | no disponible | Recomendados por el autor para uso general |
| wav2vec 2.0 Base original (Facebook/Meta) | 95M | audio 16 kHz | multilingue (entrenado en ingles principalmente) | MIT (no confirmado en la informacion) | Referencia generica de SSL de habla; no especifico de finlandes |

No se dispone de datos de benchmarks de los modelos principales del paper ni del wav2vec 2.0 Base original en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a la tabla del ablation.

## Limitaciones y advertencias

- No es un modelo de ASR listo para produccion: carece de tokenizer y cabecera CTC; requiere fine-tuning sobre habla transcrita.
- Especifico de finlandes: no funcionara bien sobre otros idiomas sin reentrenamiento.
- El autor recomienda no usarlo como modelo general, sino los modelos principales del paper; este checkpoint es una variante de comparacion.
- Sesgos potenciales derivados del corpus: el archivo de TV y radio, el Parlamento y Lahjoita puhetta pueden sobrerrepresentar ciertos registros, acentos o demograficos; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero un fine-tuning ASR puede producir transcripciones incorrectas en audio ruidoso o fuera de dominio.
- Limitaciones de contexto: la ventana de atencion efectiva para audio largo no esta documentada; para audios extensos habra que segmentar.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los corpus de origen (KUVI, VoxPopuli, Parlamento, Lahjoita puhetta) si se redistribuyen derivados.
- No se documentan cuantizaciones oficiales ni soporte en runtimes ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-lid-filter
- Coleccion de modelos principales del paper: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Paper (arXiv): https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
