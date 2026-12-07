# GetmanY1/wav2vec2-base-fi-conf020-filter

## Resumen

wav2vec2-base-fi-conf020-filter es un modelo de representacion del habla (speech SSL) basado en wav2vec 2.0 Base, preentrenado de forma auto-supervisada sobre audio en finlandes. Lo desarrolla Yaroslav Getman y colaboradores del grupo de investigacion en speech de la Universidad Aalto (autores del paper "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL"). No es un modelo ASR listo para usar: es un extractor de representaciones acusticas que debe afinarse con datos transcritos para tareas de reconocimiento del habla.

El modelo pertenece a un ablation study sobre tecnicas de filtrado de datos de preentrenamiento. En concreto, este checkpoint aplica un filtrado por confianza de ASR con umbral tau = -0.20, que conserva el 72% (640K horas) del corpus deduplicado. Su interes es metodologico: permite comparar como afecta el filtrado de datos al rendimiento final tras el fine-tuning, y sirve como referencia reproducible frente a los modelos principales de la coleccion del paper.

Con 95 millones de parametros y arquitectura transformer de 12 capas, es un modelo pequeno y ligero, pensado para servir de base a sistemas ASR en finlandes con requisitos de computo moderados. La model card recomienda explicitamente usar los modelos principales del paper para uso general, y reserva este checkpoint para experimentos comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer, 12 capas, 768 de dimension, 3072 de feed-forward) |
| Parametros totales | 95.044.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio a 16 kHz; ventana dependiente de la configuracion de fine-tuning) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar de transformers) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint.pt original de fairseq |

## Arquitectura y entrenamiento

wav2vec 2.0 Base es un modelo auto-supervisado que combina un extractor convolucional de caracteristicas con un transformer de 12 capas (768/3072). El preentrenamiento se realiza con la perdida contrastiva de wav2vec 2.0 sobre audio enmascarado, sin transcripciones. En este caso se entrenaron 125K updates con learning rate 6e-4 sobre 512 GPUs, procesando aproximadamente 3 minutos de audio por GPU. La entrada es audio mono a 16 kHz con `do_normalize=False`.

Los datos de preentrenamiento provienen del archivo de television y radio de la agencia finlandesa KUVI (antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Tras VAD y deduplicacion basada en transcripciones, se aplico un filtrado por confianza de ASR con umbral tau = -0.20, reteniendo 640K horas (72% del total deduplicado). No se documenta el uso de RLHF ni DPO, coherente con un modelo puramente auto-supervisado. El codigo y las configuraciones estan publicados en el repositorio aalto-speech/large-scale-monolingual-speech-foundation-models.

## Capacidades

- Extraccion de representaciones acusticas del habla en finlandes para fine-tuning posterior.
- Base para ASR tras anadir cabeza CTC o un decodificador seq2seq y afinar con audio transcrito.
- Preentrenamiento auto-supervisado: no requiere etiquetas durante la fase SSL.
- No incluye tokenizer ni cabeza CTC; no genera texto por si mismo.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingue limitada al finlandes; no se ha entrenado con otros idiomas.
- Adecuado como encoder para tareas downstream de speech (ASR, posiblemente clasificacion o diarizacion tras adaptacion, aunque no se documenta).

## Casos de uso

- Fine-tuning para ASR en finlandes: partiendo de este checkpoint y anadiendo una cabeza CTC o un decodificador, se puede entrenar un sistema de transcripcion con relativamente pocas horas de audio etiquetado, gracias a las representaciones ya aprendidas sobre 640K horas.
- Investigacion sobre filtrado de datos: el checkpoint sirve para reproducir el ablation study del paper y medir el impacto del umbral de confianza en el WER final tras fine-tuning.
- Transcripcion de archivos de radio y television finlandeses: el dominio de preentrenamiento (broadcast) coincide con el de aplicaciones de subtitulado y archivo audiovisual.
- Sistemas ASR de bajo coste en produccion: con 95M de parametros, el modelo afinado cabe en GPUs de consumo y permite despliegues con latencia baja en entornos con recursos limitados.
- Base para modelos de reconocimiento del habla en el Parlamento finlandes o en corpus ciudadanos (Lahjoita puhetta), dominios representados en el preentrenamiento.
- Punto de partida para experimentos de destilacion o adaptacion a dominios especificos del finlandes (medico, legal, conversacional) reutilizando el encoder congelado o parcialmente descongelado.
- Investigacion comparativa de encoders SSL en lenguas de bajos recursos: sirve como referencia finlandesa frente a XLS-R o wav2vec2 multilingue.

## Benchmarks y rendimiento

Resultados de validacion (WER, %) tras fine-tuning sobre el conjunto transcrito de 4.6K horas, segun la Figura 1 del paper. LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice.

| Filtro de datos de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicacion) | 100% | 22,57 | 16,19 | 14,59 | 13,65 |
| Identificacion de idioma | 73% | 20,49 | 15,49 | 12,24 | 12,45 |
| Confianza, tau = -0,30 | 78% | 21,52 | 18,75 | 12,92 | 13,00 |
| Confianza, tau = -0,25 | 76% | 20,50 | 15,14 | 12,70 | 12,59 |
| Confianza, tau = -0,20 (este modelo) | 72% | 20,00 | 15,37 | 12,00 | 12,64 |
| Confianza, tau = -0,15 | 66% | 19,94 | 14,89 | 11,78 | 11,81 |
| Confianza, tau = -0,10 | 53% | 19,92 | 14,34 | 11,70 | 11,67 |

Este checkpoint queda en una posicion intermedia del ablation: mejora claramente al modelo sin filtrado y al filtrado por identificacion de idioma, pero los umbrales mas agresivos (-0,15 y -0,10) obtienen WER ligeramente inferior a costa de descartar mas datos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (95M de parametros); en fp16 aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU moderna sirve para inferencia; para fine-tuning se recomienda al menos una RTX 3090/4090, A100 o H100 segun el tamano del lote y la duracion del audio.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia de representaciones.
- Opciones de despliegue: transformers (Wav2Vec2Model), fairseq para el checkpoint original, y exportacion a ONNX. No aplica vLLM ni Ollama, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-fi-conf020-filter (este) | 95M | audio 16 kHz | fi | Apache 2.0 | Hugging Face |
| wav2vec 2.0 Base original (Facebook) | 95M | audio 16 kHz | en (principalmente) | MIT | Hugging Face |
| XLS-R 300M | 300M | audio 16 kHz | 128 idiomas | MIT | Hugging Face |
| wav2vec2-large-fi (modelos principales del paper) | ~300M | audio 16 kHz | fi | no disponible en esta ficha | coleccion GetmanY1/wav2vec2-fi-471k |

Frente al wav2vec 2.0 Base original, este modelo esta especializado en finlandes y entrenado sobre un corpus sustancialmente mayor (640K horas filtradas). Frente a XLS-R, ofrece menor tamano y especializacion monolingue, con la contrapartida de no cubrir otros idiomas. Los modelos principales de la coleccion del paper (variantes large) deberian superar a este checkpoint en WER, segun la recomendacion del propio autor.

## Limitaciones y advertencias

- No es un modelo ASR listo para usar: carece de tokenizer y de cabeza CTC; requiere fine-tuning con audio transcrito.
- Entrenado exclusivamente en finlandes; su uso en otros idiomas producira representaciones de baja calidad.
- Sesgos derivados del corpus: predominan audio de television, radio, parlamento y corpus ciudadano finlandeses, lo que puede infrarepresentar acentos regionales, habla infantil o dominios especializados.
- Riesgo de alucinacion: no aplica en sentido estricto al no generar texto, pero un ASR afinado sobre este encoder puede producir transcripciones erroneas en audio ruidoso o fuera de dominio.
- La model card recomienda usar los modelos principales del paper para uso general; este checkpoint esta pensado para comparacion experimental.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los datos de preentrenamiento originales (KUVI, VoxPopuli, Parlamento, Lahjoita puhetta) si redistribuye derivados.
- No se documentan resultados de robustez ante ruido, solapamiento de hablantes ni audio telefónico.
- El checkpoint fairseq original se distribuye como `checkpoint.pt`; su carga requiere fairseq, no solo transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf020-filter
- Paper: https://arxiv.org/abs/2610.13102
- Repositorio de codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Coleccion de modelos principales del paper: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
