# GetmanY1/wav2vec2-large-conformer-36l-fi-471k

## Resumen

wav2vec2-large-conformer-36l-fi-471k es un modelo de representacion de habla (feature extraction) auto-supervisado para finlandes, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad Aalto (equipo de Mikko Kurimo). Se trata de un modelo wav2vec 2.0 de escala Large en el que el codificador transformer clasico se sustituye por un codificador Conformer de 36 capas, preentrenado sobre 471.000 horas de audio en finlandes.

El modelo forma parte de la publicacion "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL: Confidence Filtering and Architectural Analysis at Scale" (arXiv:2610.13102), que explora como filtrar y aprovechar grandes volumenes de audio de difusion en bruto para el preentrenamiento auto-supervisado de modelos de habla. Con 315,9 millones de parametros reales (317 M segun la model card) y una dimension de modelo de 640, es un modelo de tamano contenido pero con un contexto acustico amplio gracias a sus 36 capas.

Es relevante porque demuestra que un Conformer de 36 capas con el mismo presupuesto de parametros que un transformer de 24 capas mejora el WER en varios corpus finlandeses (Common Voice 16.1, FLEURS, Lahjoita puhetta), y porque libera tanto los pesos en formato transformers (con codigo personalizado) como el checkpoint original de fairseq. No es un modelo de ASR listo para usar: es una base de representaciones que debe afinarse con habla transcrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con codificador Conformer (36 capas) |
| Parametros totales | 315.896.064 (segun safetensors); 317 M segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana de atencion no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint.pt (fairseq) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma wav2vec 2.0: un extractor de caracteristicas convolucional sobre audio mono a 16 kHz, seguido de un codificador de contexto que en este caso es un Conformer de 36 capas con dimension de modelo 640 y dimension feed-forward 2048. El Conformer combina bloques de atencion multi-cabeza con convoluciones depthwise, lo que captura dependencias locales y globales en la senal acustica. El preentrenamiento se realizo con 167.000 actualizaciones, tasa de aprendizaje 4e-4 y aproximadamente 2 minutos de audio por GPU en 512 GPUs.

Los datos de preentrenamiento son 471.000 horas de habla finlandesa: el archivo de radio y television de la Agencia Finlandesa de Arte y Cultura, KUVI (antes Instituto Audiovisual Nacional, KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. A partir de 2,1 millones de horas de audio de difusion en bruto se aplico deteccion de actividad vocal, deduplicacion basada en transcripciones y filtrado por confianza de ASR con umbral tau = -0,10. La innovacion tecnica principal es el analisis arquitectonico a escala: comparar transformer, Conformer y E-Branchformer con el mismo numero de parametros y distintas profundidades sobre un corpus masivo de un solo idioma.

## Capacidades

- Extraccion de representaciones acusticas auto-supervisadas a partir de audio de 16 kHz (pipeline feature-extraction).
- Base para ajuste fino en reconocimiento automatico del habla (ASR) en finlandes, como demuestra la variante afinada publicada por el mismo autor.
- Captura de contexto acustico amplio gracias a las 36 capas del Conformer.
- Procesamiento de audio de difusion real (radio, television, parlamento) tras el filtrado aplicado en el preentrenamiento.
- No incluye tokenizer ni cabeza CTC: no genera transcripciones directamente.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues limitadas al finlandes.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Reconocimiento automatico del habla en finlandes: afinar el modelo con habla transcrita (por ejemplo, Lahjoita puhetta o Common Voice) para obtener un sistema ASR con WER competitivo en el rango de 4-10 % en corpus limpios.
- Transcripcion de archivos audiovisuales: el preentrenamiento sobre KUVI y audio de difusion lo hace adecuado para transcribir material de radio y television finlandesa, donde otros modelos genericos rinden peor.
- Subtitulado automatico de contenido en finlandes: usar el modelo como extractor de caracteristicas en un pipeline ASR para generar subtitulos con marcas temporales.
- Investigacion en tecnologia del habla: servir de linea base reproducible para estudiar arquitecturas Conformer frente a transformer o E-Branchformer con el mismo presupuesto de parametros.
- Analisis fonetico y de habla: extraer representaciones para tareas descendentes como clasificacion de fonemas, deteccion de emociones o diarizacion en finlandes.
- Sistemas de dictado o asistentes de voz en finlandes: integrar el modelo afinado en aplicaciones de voz a texto para dominios administrativos o parlamentarios, donde el vocabulario especializado es frecuente.
- Preentrenamiento de modelos derivados: usar los pesos como inicializacion para nuevas tareas de habla en finlandes con pocos datos etiquetados.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Large afinados (Tabla III del paper), con recuentos de parametros equiparables. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla de difusion real. Mejores resultados a esta escala en negrita.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 24 capas (linea base previa, 158K horas) | 317,4M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer, 24 capas | 317,4M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| Conformer, 24 capas | 317,2M | 16,46 | 8,58 | **6,71** | 4,52 | 9,69 | **19,86** |
| **Conformer, 36 capas (este modelo)** | 317,1M | 16,36 | 8,16 | 6,81 | **4,28** | 9,43 | 21,02 |
| E-Branchformer, 24 capas | 317,1M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| E-Branchformer, 36 capas | 317,4M | **16,11** | **8,15** | 6,88 | 5,24 | **9,30** | 20,09 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 (315,9 M de parametros), alrededor de 0,65 GB en fp16 y unos 0,35 GB en int8. El consumo real depende de la longitud del audio de entrada por la atencion del Conformer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; para afinamiento se recomienda A100, H100 o RTX 4090 con al menos 16-24 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas para inferencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por el codigo personalizado), fairseq mediante el fork del autor para el checkpoint original, y exportacion a ONNX no documentada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El preentrenamiento uso 512 GPUs con unos 2 minutos de audio por GPU, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER CV 16.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer 36 capas (este modelo) | 317,1M | no disponible | 4,28 | Apache 2.0 | Hugging Face |
| Transformer 24 capas (misma publicacion) | 317,4M | no disponible | 6,20 | Apache 2.0 | Hugging Face |
| E-Branchformer 36 capas (misma publicacion) | 317,4M | no disponible | 5,24 | Apache 2.0 | Hugging Face |
| Variante afinada para ASR del mismo autor | 317 M aprox. | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos finlandeses comparables (por ejemplo, wav2vec 2.0 o XLS-R afinados a finlandes) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de ASR listo para usar: carece de tokenizer y de cabeza CTC; requiere afinamiento con habla transcrita.
- Requiere `trust_remote_code=True` por el codigo de modelado personalizado que reproduce el codificador de fairseq; esto implica ejecutar codigo del autor y conviene revisarlo antes de usarlo en produccion.
- Solo soporta finlandes; su rendimiento en otros idiomas no esta evaluado.
- El WER en habla de difusion real (KAVI) es notablemente peor (21,02 %) que en corpus limpios, lo que refleja la dificultad del dominio y el ruido acustico.
- Riesgo de sesgo hacia los dominios presentes en el preentrenamiento (radio, television, parlamento), con posible peor rendimiento en habla coloquial, dialectos o acentos no representados.
- No hay datos publicados sobre cuantizacion ni sobre latencia, lo que dificulta planificar despliegues de baja latencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base por si solo no produce transcripciones; el cumplimiento depende del modelo afinado que se construya encima.
- El numero de descargas (55) y de likes (0) indica una adopcion muy baja, por lo que hay poco soporte comunitario y pocas validaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-conformer-36l-fi-471k
- Variante afinada para ASR: https://huggingface.co/GetmanY1/wav2vec2-large-conformer-36l-fi-471k-finetuned
- Paper: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq para el checkpoint original: https://github.com/Getmany1/fairseq
- Perfil de Hugging Face del autor: https://huggingface.co/GetmanY1
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de Hugging Face de Tamas Grosz: https://huggingface.co/Grosy
- Perfil de LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
