# GetmanY1/wav2vec2-xlarge-ebranch-48l-fi-471k

## Resumen

wav2vec2-xlarge-ebranch-48l-fi-471k es un modelo de representacion de voz (speech SSL) en finlandes desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en speech de la Universidad Aalto (proyecto aalto-speech). Se trata de un encoder E-Branchformer de 48 capas y 966 millones de parametros (964,2 millones segun los pesos safetensors) preentrenado de forma auto-supervisada sobre 471.000 horas de audio de habla finlandesa, extraidas de un corpus mayor de 2,1 millones de horas de audio de radiodifusion.

El modelo no es un sistema ASR listo para usar: es un extractor de caracteristicas (feature-extraction) que sirve como base para fine-tuning en tareas de reconocimiento de voz, y su utilidad practica se materializa en la version afinada publicada por el mismo autor. Su relevancia radica en dos aspectos: por un lado, la escala del preentrenamiento (471K horas, un orden de magnitud superior a los recursos habituales en lenguas de bajos recursos como el finlandes); por otro, la sustitucion del encoder Transformer clasico de wav2vec 2.0 por un E-Branchformer, una arquitectura hibrida que combina atencion global con convoluciones locales y conexiones de rama.

La model card lo presenta como uno de los modelos liberados junto al paper "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL: Confidence Filtering and Architectural Analysis at Scale" (arXiv:2610.13102), que analiza el efecto del filtrado por confianza ASR y la eleccion de arquitectura a gran escala. El modelo usa codigo de modelado personalizado para reproducir el encoder original de fairseq, por lo que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (encoder hibrido atencion + convolucion), 48 capas, dim. de modelo 1024, dim. feed-forward 2048 |
| Parametros totales | 964.212.864 (pesos safetensors); 966M segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada de 16 kHz mono, ventana no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El encoder es un E-Branchformer de 48 capas con dimension de modelo 1024 y dimension feed-forward 2048, que sustituye al bloque Transformer estandar de wav2vec 2.0. El E-Branchformer combina atencion global (self-attention) con ramas convolucionales locales y fusion de ramas, lo que en tareas de voz suele mejorar la captura de dependencias locales en el espectrograma sin renunciar al modelado de contexto largo. El modelo incorpora codigo de modelado personalizado para reproducir fielmente el encoder de fairseq, de ahi la necesidad de `trust_remote_code=True` al cargarlo con transformers.

El preentrenamiento es auto-supervisado (objetivo wav2vec 2.0) sobre 471.000 horas de habla finlandesa procedentes del Archivo de Radio y Television de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Las 2,1 millones de horas de audio de radiodifusion originales pasaron por deteccion de actividad vocal (VAD), deduplicacion basada en transcripciones y filtrado por confianza ASR con umbral tau = -0,10. El entrenamiento consistio en 400.000 actualizaciones con learning rate 1e-4, procesando aproximadamente un minuto de audio por GPU en 512 GPUs. La entrada es audio mono a 16 kHz con `do_normalize=True`.

## Capacidades

- Extraccion de representaciones de voz auto-supervisadas a partir de audio en finlandes (feature-extraction).
- Base para fine-tuning en reconocimiento automatico del habla (ASR) en finlandes; el autor publica una version ya afinada.
- Aprendizaje auto-supervisado que captura informacion acustica y fonetica sin necesidad de transcripciones durante el preentrenamiento.
- Capacidad de servir como backbone para tareas derivadas de voz (clasificacion, diarizacion, keyword spotting) mediante fine-tuning, aunque no se documentan resultados para estas tareas.
- No incluye tokenizer ni cabecera CTC: no genera texto por si mismo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades de vision, audio generativo ni modo thinking.
- Monolingue: unicamente finlandes.

## Casos de uso

- Fine-tuning para ASR en finlandes: el uso principal previsto. Se anade una cabecera CTC o un decodificador y se entrena sobre habla transcrita; la version afinada del autor sirve como referencia directa.
- Investigacion en speech SSL: reproduccion de experimentos del paper sobre filtrado por confianza y comparacion de arquitecturas (Transformer vs. Conformer vs. E-Branchformer) a escala de cientos de miles de horas.
- Reconocimiento de habla en dominios de radiodifusion: el preentrenamiento con audio de archivo de radio y television (KUVI/KAVI) hace al modelo especialmente adecuado para fine-tuning sobre habla broadcast, donde el paper reporta WER de 19,96 en el conjunto KAVI.
- Transcripcion de sesiones parlamentarias: el corpus del Parlamento finlandes forma parte del preentrenamiento, lo que facilita el ajuste para dominios legislativos y discurso formal.
- Extraccion de embeddings para tareas downstream: usar las representaciones del encoder como features para clasificacion de audio, deteccion de emociones o identificacion de hablante, previo fine-tuning ligero.
- Sistemas de subtitulado y archivo audiovisual: al estar entrenado sobre material de archivo real, es una base razonable para pipelines de transcripcion de fondos audiovisuales finlandeses.
- Comparacion de arquitecturas en produccion: permite evaluar el coste/beneficio del E-Branchformer frente a Transformer o Conformer con el mismo numero de parametros antes de comprometerse con una arquitectura en un sistema ASR.

## Benchmarks y rendimiento

Resultados del paper (Tabla III): WER (%) de los modelos X-Large afinados para ASR, con recuentos de parametros equiparables. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla broadcast real. Mejor resultado a esta escala en negrita.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 48 capas (baseline previo, 158K horas) | 965,5M | 16,37 | 7,81 | 6,43 | 5,42 | 9,96 | 22,42 |
| Transformer 48 capas | 965,5M | **16,27** | 7,83 | **6,26** | 3,85 | 9,37 | **19,54** |
| Conformer 48 capas | 964,7M | 17,13 | 7,78 | 6,45 | **3,68** | **9,08** | 20,75 |
| E-Branchformer 48 capas (este modelo) | 965,6M | 16,74 | **7,63** | 6,38 | 4,45 | 9,13 | 19,96 |

El E-Branchformer obtiene el mejor WER en FP'16 (7,63) y el segundo mejor en KAVI (19,96), mientras que el Transformer gana en LP y FP'20 y el Conformer en CV y FLEURS. Las diferencias entre arquitecturas son pequenas (del orden de decimas de punto), lo que sugiere que a esta escala el efecto de la arquitectura es modesto frente al del volumen de datos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para pesos (964M parametros x 4 bytes), mas activaciones y memoria del codigo personalizado; en la practica conviene reservar 6-8 GB.
- En fp16/bf16: unos 1,9 GB de pesos; con overhead, 3-4 GB.
- GPU recomendadas: A100 o H100 para fine-tuning a escala (el preentrenamiento uso 512 GPUs); para inferencia de extraccion de caracteristicas basta una GPU de gama media.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) para inferencia; el fine-tuning completo requiere mas memoria o tecnicas de gradient checkpointing y precision mixta.
- Opciones de despliegue: transformers con `trust_remote_code=True` (via oficial); fairseq con el fork del autor para cargar el checkpoint original. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder de voz).
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste computacional por segundo de audio es alto por las 48 capas y la dimension 1024, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (KAVI WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 48L fi 471K (este modelo) | 965,6M | audio 16 kHz | 19,96 | Apache 2.0 | Hugging Face (55 descargas) |
| Transformer 48L fi (mismo paper) | 965,5M | audio 16 kHz | 19,54 | Apache 2.0 (presumible, mismo paper) | Hugging Face (via repo del autor) |
| Conformer 48L fi (mismo paper) | 964,7M | audio 16 kHz | 20,75 | Apache 2.0 (presumible, mismo paper) | Hugging Face (via repo del autor) |
| wav2vec 2.0 XLS-R / mMSR (Meta) | 300M-1B | audio 16 kHz, multilingue | no comparable directamente (no especifico de finlandes) | MIT / CC-BY-NC segun variante | Hugging Face |

La comparacion mas justa es interna al paper, ya que los tres modelos comparten datos y recuento de parametros. Frente a modelos multilingues como XLS-R, este modelo esta especializado en finlandes y entrenado con un volumen de audio finlandes muy superior, pero no cubre otras lenguas.

## Limitaciones y advertencias

- No es un modelo ASR listo para usar: no tiene tokenizer ni cabecera CTC; sin fine-tuning solo produce representaciones.
- Monolingue: solo finlandes; su uso con otras lenguas dara resultados pobres.
- Requiere `trust_remote_code=True` por el codigo de modelado personalizado, lo que implica ejecutar codigo del repositorio del autor; conviene auditar el codigo antes de usarlo en produccion.
- Riesgo de sesgo hacia el dominio de radiodifusion: el preentrenamiento procede mayoritariamente de archivo de radio y television, lo que puede degradar el rendimiento en habla espontanea, dialectos o audio de baja calidad fuera de ese dominio.
- El filtrado por confianza ASR (tau = -0,10) puede haber descartado variedades dialectales o habla con acento marcado, sesgando el modelo hacia habla "estandar".
- No se documentan evaluaciones de sesgo demografico ni de robustez ante ruido.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar las condiciones de los corpus de origen (KUVI/KAVI, VoxPopuli, Parlamento finlandes, Lahjoita puhetta), que pueden tener restricciones propias.
- El modelo es reciente (creado en noviembre de 2026) y con muy pocas descargas (55); no hay evidencia de uso en produccion ni comunidad de soporte.
- No se publican requisitos de hardware, latencias ni soporte de frameworks de despliegue; habria que medirlos antes de comprometerse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-xlarge-ebranch-48l-fi-471k
- Version afinada para ASR: https://huggingface.co/GetmanY1/wav2vec2-xlarge-ebranch-48l-fi-471k-finetuned
- Paper: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil del autor en Hugging Face: https://huggingface.co/GetmanY1
- Perfil de Tamas Grosz: https://huggingface.co/Grosy
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
