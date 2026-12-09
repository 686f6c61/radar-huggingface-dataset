# GetmanY1/wav2vec2-base-12l-fi-471k

## Resumen

wav2vec2-base-12l-fi-471k es un modelo de representacion del habla (speech encoder) auto-supervisado para finlandes, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en habla de la Universidad Aalto. Se trata de un wav2vec 2.0 Base con encoder Transformer de 12 capas y 95 millones de parametros, preentrenado sobre 471.000 horas de audio en finlandes. Forma parte de la familia de modelos publicada junto al articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL" (arXiv:2610.13102).

El modelo no es un sistema de reconocimiento automatico del habla (ASR) listo para usar: es un extractor de representaciones acusticas sin tokenizer ni cabeza CTC. Su proposito es servir como base para fine-tuning en tareas de habla en finlandes, principalmente ASR, pero tambien potencialmente diarizacion, clasificacion de audio o deteccion de emociones. La relevancia actual radica en la escala del preentrenamiento (471K horas, un volumen muy superior a la mayoria de corpus monoingles) y en que el articulo asociado analiza sistematicamente el efecto del filtrado por confianza ASR y de distintas arquitecturas (Transformer, Conformer, E-Branchformer) a igualdad de parametros.

Los pesos son identicos a los del modelo `GetmanY1/wav2vec2-base-fi-conf010-filter`, correspondiente a la ablacion de filtrado con umbral tau = -0.10. Existe una version ya ajustada para ASR en finlandes (`GetmanY1/wav2vec2-base-12l-fi-471k-finetuned`) que es la que debe usarse si se necesita transcripcion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Transformer (12 capas) |
| Parametros totales | 95.044.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; sin limite explicito publicado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de PyTorch, sin recetas publicadas) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal) y checkpoint fairseq original (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0: un extractor de caracteristicas convolucional que procesa audio mono a 16 kHz, seguido de un encoder Transformer de 12 capas con dimension de modelo 768 y dimension feed-forward 3072, totalizando 95M de parametros. El preentrenamiento es auto-supervisado (objetivo wav2vec 2.0 con enmascaramiento y contraste), sin etiquetas, y se realizo durante 125.000 actualizaciones con learning rate 6e-4 sobre 512 GPUs, procesando aproximadamente 3 minutos de audio por GPU.

Los datos de preentrenamiento proceden de 2,1 millones de horas de audio de radiodifusion en bruto, que tras un pipeline de deteccion de actividad vocal (VAD), deduplicacion basada en transcripciones y filtrado por confianza ASR con umbral tau = -0.10 quedaron reducidas a 471.000 horas. Las fuentes son el archivo de radio y television de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. El preprocesado de entrada requiere `do_normalize=False` en el feature extractor.

## Capacidades

- Extraccion de representaciones acusticas auto-supervisadas para audio en finlandes a 16 kHz.
- Base para fine-tuning supervisado en ASR (requiere anadir cabeza CTC o modulo de decodificacion y datos transcritos).
- Base potencial para otras tareas de habla: diarizacion, clasificacion de utterance, deteccion de emociones o keyword spotting, previo fine-tuning.
- No incluye tokenizer ni cabeza de decodificacion: no genera transcripciones por si mismo.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingue limitada al finlandes; no se ha entrenado en otros idiomas.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Fine-tuning para ASR en finlandes: partir de estos pesos e incorporar una cabeza CTC y datos transcritos (por ejemplo, Lahjoita puhetta o Common Voice fi) para obtener un sistema de transcripcion; el articulo demuestra que este modelo alcanza WER competitivo a 95M de parametros.
- Transcripcion de archivos de radiodifusion: el preentrenamiento sobre audio de archivo (KUVI/KAVI) lo hace especialmente adecuado para dominios de broadcast con ruido, musica de fondo y habla espontanea, donde el WER reportado (24,85 en KAVI) mejora al baseline previo.
- Subtitulado y transcripcion de reuniones institucionales: util para dominios parlamentarios y de debates, dado que el corpus del Parlamento finlandes forma parte del preentrenamiento.
- Investigacion en aprendizaje auto-supervisado del habla: sirve como punto de comparacion controlado (mismos parametros) frente a Conformer y E-Branchformer del mismo articulo.
- Extraccion de embeddings para busqueda por voz o clustering de hablantes: las representaciones de las capas del encoder pueden alimentar sistemas de recuperacion o segmentacion, previo ajuste.
- Desarrollo de prototipos de bajo coste en hardware modesto: con 95M de parametros, la inferencia de caracteristicas es viable en GPU de consumo, lo que permite experimentar con fine-tuning en un solo dispositivo.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Base ajustados para ASR, segun la Tabla III del articulo. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla de radiodifusion real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 12 capas (baseline previo, 158K h) | 95,0M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer 12 capas (este modelo) | 95,0M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer 18 capas | 95,1M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer 12 capas | 96,7M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer 17 capas | 96,5M | 18,50 | 9,83 | 7,94 | 5,69 | 10,56 | 22,71 |
| E-Branchformer 12 capas | 98,4M | 19,14 | 10,10 | 7,80 | 6,91 | 11,53 | 22,89 |
| E-Branchformer 17 capas | 96,6M | 18,80 | 9,54 | 7,85 | 6,19 | 11,09 | 22,44 |

Los resultados corresponden a los modelos fine-tuned derivados de cada checkpoint, no a este checkpoint sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 95M de parametros (0,38 GB de pesos), mas el coste de activaciones segun la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM sirve para extraccion de caracteristicas; para fine-tuning se recomienda A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares, incluso con batches moderados.
- Opciones de despliegue: transformers (AutoModel + Wav2Vec2FeatureExtractor), fairseq (checkpoint original), exportacion a ONNX o TorchScript no documentada, integracion en pipelines de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-12l-fi-471k (este) | 95,0M | audio 16 kHz | 24,85 (fine-tuned) | Apache 2.0 | Hugging Face |
| wav2vec2-base-fi-conf010-filter | 95,0M | audio 16 kHz | identico (mismos pesos) | Apache 2.0 | Hugging Face |
| Conformer 12 capas (mismo articulo) | 96,7M | audio 16 kHz | 23,71 | no disponible en la informacion | no disponible |
| E-Branchformer 12 capas (mismo articulo) | 98,4M | audio 16 kHz | 22,89 | no disponible en la informacion | no disponible |

Las arquitecturas Conformer y E-Branchformer del mismo articulo obtienen mejor WER a igualdad de parametros, pero el Transformer de 12 capas es la opcion mas ligera y compatible con el ecosistema transformers estandar.

## Limitaciones y advertencias

- No es un modelo de ASR listo para produccion: carece de tokenizer y cabeza CTC; sin fine-tuning solo produce representaciones.
- Entrenado exclusivamente en finlandes; su rendimiento en otros idiomas no esta garantizado ni documentado.
- Riesgo de sesgo hacia el dominio de radiodifusion (KUVI/KAVI) y hacia voces presentes en los corpus parlamentarios y de Lahjoita puhetta.
- El filtrado por confianza ASR (tau = -0.10) puede haber descartado segmentos con habla atipica, acentos marcados o audio de baja calidad, lo que puede reducir la robustez en esos casos.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez frente a ruido adverso en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin garantias, la responsabilidad del fine-tuning y de la evaluacion recae en el usuario.
- El checkpoint fairseq requiere la libreria fairseq, cuyo mantenimiento es limitado; para produccion se recomienda la ruta transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-12l-fi-471k
- Version fine-tuned para ASR: https://huggingface.co/GetmanY1/wav2vec2-base-12l-fi-471k-finetuned
- Checkpoint con pesos identicos: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf010-filter
- Articulo: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Perfil del autor: https://huggingface.co/GetmanY1
