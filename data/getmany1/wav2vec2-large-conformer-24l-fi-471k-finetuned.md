# GetmanY1/wav2vec2-large-conformer-24l-fi-471k-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-large-conformer-24l-fi-471k-finetuned` es un sistema de reconocimiento automatico del habla (ASR) para finlandes, desarrollado por Yaroslav Getman y Tamas Grosz en el grupo de investigacion Aalto Speech (Universidad de Aalto). Se trata de un wav2vec 2.0 Large cuya pila de codificacion Transformer ha sido sustituida por un encoder Conformer de 24 capas, preentrenado de forma auto-supervisada sobre 471.000 horas de audio finlandes y posteriormente ajustado con CTC para transcripcion.

El modelo forma parte de la familia publicada junto al articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL: Confidence Filtering and Architectural Analysis at Scale", que estudia el filtrado por confianza de ASR y el impacto de distintas arquitecturas (Transformer, Conformer, E-Branchformer) a gran escala. Con 317 millones de parametros y licencia Apache 2.0, es relevante para quien necesite un ASR finlandes de alta calidad con pesos abiertos y desplegable en infraestructura propia.

La innovacion principal es el uso de un encoder Conformer (convoluciones locales combinadas con atencion global) en lugar del Transformer puro, lo que segun la tabla de resultados del autor mejora el WER en dominios dificiles como audio de difusion real (KAVI), pasando de 21,02 a 19,86 respecto al Transformer de 24 capas equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Conformer (24 capas, dim. 768, feed-forward 2608) y cabecera CTC |
| Parametros totales | 315.984.034 (317M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; la ventana efectiva no se especifica) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp32/fp16; no se mencionan GGUF ni int8) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (`fairseq/checkpoint.pt`) |
| Entrada | audio mono a 16 kHz, `do_normalize=True` |
| Requiere codigo remoto | si (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de wav2vec 2.0, pero sustituye el encoder Transformer por un Conformer de 24 capas con dimension de modelo 768 y dimension feed-forward 2608 (317M parametros). El codificador convolucional de caracteristicas (CNN feature encoder) se congela durante el ajuste fino. El preentrenamiento auto-supervisado se realizo sobre 471.000 horas de habla finlandesa procedente del archivo de radio y television de la Agencia Finlandesa de Arte y Cultura, KUVI (antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Las 2,1 millones de horas de audio de difusion en bruto pasaron por deteccion de actividad de voz, deduplicacion basada en transcripciones y filtrado por confianza de ASR con umbral tau = -0,10.

El preentrenamiento se ejecuto durante 167.000 actualizaciones con tasa de aprendizaje 4e-4, procesando unos 2 minutos de audio por GPU en 512 GPUs. El ajuste fino posterior fue con CTC sobre 4.600 horas de habla transcrita (Parlamento finlandes y Lahjoita puhetta) durante 25.000 actualizaciones, con 2 minutos de audio por GPU en 128 GPUs. El modelo usa codigo de modelado personalizado para reproducir el encoder de fairseq, por lo que es obligatorio cargarlo con `trust_remote_code=True`.

## Capacidades

- Reconocimiento automatico del habla en finlandes a partir de audio mono a 16 kHz.
- Transcripcion con salida a nivel de caracter (CTC), decodificable con `Wav2Vec2Processor`.
- Buen rendimiento en dominios formales (Parlamento finlandes) y en habla espontanea (Lahjoita puhetta).
- Rendimiento destacado en audio de difusion real (KAVI), donde supera al Transformer equivalente.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico.
- No tiene capacidades multilingues: solo finlandes.
- No dispone de modo de razonamiento (thinking), vision ni audio generativo.

## Casos de uso

- Transcripcion de archivos de radio y television finlandeses: el modelo logra el mejor WER de su escala en KAVI (19,86 %), por lo que es adecuado para digitalizar y buscar contenido en archivos audiovisuales.
- Subtitulado automatico de contenido en finlandes: la salida CTC a nivel de caracter se puede alinear temporalmente para generar subtitulos con marcas de tiempo.
- Actas y transcripciones parlamentarias: con WER de 6,71 en FP'20 y 8,58 en FP'16, sirve para transcribir sesiones del Parlamento finlandes con alta fidelidad.
- Investigacion en ASR de bajos recursos: al ser un modelo abierto con checkpoint fairseq y configuraciones publicas, permite reproducir experimentos y comparar arquitecturas (Conformer frente a Transformer y E-Branchformer).
- Generacion de datos pseudo-etiquetados: puede usarse como profesor para transcribir grandes volumenes de audio finlandes y alimentar el entrenamiento de modelos mas pequenos.
- Analisis de habla espontanea: con WER de 16,46 en Lahjoita puhetta, es util para estudios sociolinguisticos o mineria de opiniones en audio no guionizado.
- Integracion en pipelines de accesibilidad: transcripcion en tiempo casi real de reuniones o clases en finlandes desplegando el modelo en servidor con GPU.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos Large ajustados, segun la Tabla III del articulo (LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla de difusion real). En negrita, los mejores resultados de la tabla original.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 24 capas (baseline previo, 158K h) | 317,4M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer 24 capas | 317,4M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| **Conformer 24 capas (este modelo)** | 317,2M | 16,46 | 8,58 | **6,71** | 4,52 | 9,69 | **19,86** |
| Conformer 36 capas | 317,1M | 16,36 | 8,16 | 6,81 | **4,28** | 9,43 | 21,02 |
| E-Branchformer 24 capas | 317,1M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| E-Branchformer 36 capas | 317,4M | **16,11** | **8,15** | 6,88 | 5,24 | **9,30** | 20,09 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 317M de parametros ocupan unos 1,3 GB, mas activaciones y buffers; en fp16, alrededor de 0,7 GB. En la practica, 2-4 GB de VRAM son suficientes para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB funciona; para alto throughput, A100, H100 o L40S. Una RTX 4090 o RTX 3090 permite procesar audio en tiempo real con holgura.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (`AutoModelForCTC` con `trust_remote_code=True`), fairseq con el fork del autor, y servidores de inferencia basados en transformers. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a un modelo CTC de audio).
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste por GPU durante el entrenamiento fue de unos 2 minutos de audio por GPU, dato no extrapolable directamente a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER KAVI | WER CV | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Conformer 24 capas (este modelo) | 317M | audio 16 kHz | 19,86 | 4,52 | Apache 2.0 | Hugging Face |
| Transformer 24 capas (mismo autor) | 317M | audio 16 kHz | 21,02 | 6,20 | Apache 2.0 | Hugging Face |
| E-Branchformer 36 capas (mismo autor) | 317M | audio 16 kHz | 20,09 | 5,24 | Apache 2.0 | Hugging Face |
| Conformer 36 capas (mismo autor) | 317M | audio 16 kHz | 21,02 | 4,28 | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos ASR finlandeses de otros autores (por ejemplo, wav2vec2 o Whisper ajustados a finlandes); esos datos no estan disponibles.

## Limitaciones y advertencias

- Solo soporta finlandes; no transcribe otros idiomas.
- Es un modelo acustico CTC: no genera texto libre, no razona y no admite instrucciones.
- Riesgo de alucinacion limitado al reconocimiento (puede insertar o omitir caracteres en audio ruidoso), pero sin generacion inventada de contenido.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- El checkpoint fairseq necesita el fork especifico del autor; la ruta de compatibilidad con transformers es la recomendada.
- No se documentan sesgos especificos, pero al entrenarse con audio de difusion y parlamento finlandes puede tener peor rendimiento en acentos regionales, habla infantil o audio con ruido de fondo no representado.
- No se especifica la ventana de contexto efectiva ni el comportamiento con audios muy largos; probablemente requiera segmentacion.
- Licencia Apache 2.0 permite uso comercial, pero el articulo y los datos de origen (archivos audiovisuales, corpus parlamentario) pueden tener condiciones propias que conviene revisar.
- No hay datos publicados de latencia ni throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-conformer-24l-fi-471k-finetuned
- Modelo base (preentrenado): https://huggingface.co/GetmanY1/wav2vec2-large-conformer-24l-fi-471k
- Articulo: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil de Yaroslav Getman: https://huggingface.co/GetmanY1
- Perfil de Tamas Grosz: https://huggingface.co/Grosy
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
