# GetmanY1/wav2vec2-large-ebranch-36l-fi-471k-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-large-ebranch-36l-fi-471k-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finlandés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en habla de la Universidad Aalto (con la participación de Tamas Grosz, Tommi Lehtonen y Mikko Kurimo). Se trata de un modelo wav2vec 2.0 Large en el que el encoder Transformer original se ha sustituido por un encoder E-Branchformer de 36 capas, preentrenado de forma autosupervisada sobre 471 000 horas de audio finlandés y posteriormente ajustado con CTC para transcripción.

El modelo forma parte de una familia de modelos publicada junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", que analiza el impacto de la escala de datos y de distintas arquitecturas de encoder en modelos fundacionales de habla monolingües. Con 317 millones de parámetros, compite directamente con baselines Transformer y Conformer del mismo tamaño, y constituye una de las referencias actuales para ASR en finlandés en dominios como parlamento, radio y televisión.

Su relevancia radica en la combinación de un volumen de datos de preentrenamiento muy superior al habitual en modelos SSL de habla (471K horas frente a las decenas de miles típicas) con una arquitectura híbrida que captura dependencias locales y globales de forma más eficiente. La licencia Apache 2.0 y la disponibilidad del checkpoint original en fairseq facilitan su reutilización tanto en investigación como en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Large con encoder E-Branchformer de 36 capas |
| Parametros totales | 316 232 930 (317,4 M según la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana efectiva determinada por el encoder convolucional y la atención) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) y checkpoint original en fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma wav2vec 2.0: un extractor convolucional de características procesa audio mono a 16 kHz y lo alimenta a un encoder de 36 capas E-Branchformer con dimensión de modelo 640 y dimensión feed-forward 1280. El E-Branchformer combina atención global con agregación local tipo Branchformer, lo que permite modelar tanto dependencias de largo alcance como patrones acústicos locales. El preentrenamiento se realizó durante 167 000 actualizaciones con tasa de aprendizaje 4e-4, procesando aproximadamente 2 minutos de audio por GPU en 512 GPUs, sobre 471 000 horas de habla finlandesa procedente del archivo de radio y televisión de KUVI (antiguo KAVI), VoxPopuli finlandés, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de filtrado incluyó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza ASR con umbral τ = −0,10.

El ajuste fino se llevó a cabo con CTC sobre 4 600 horas de habla transcrita (Parlamento finlandés y Lahjoita puhetta) durante 25 000 actualizaciones en 128 GPUs, congelando el encoder convolucional de características. El modelo requiere `trust_remote_code=True` porque incluye código de modelado personalizado que reproduce el encoder de fairseq. Se distribuye también el checkpoint original en fairseq junto con el diccionario de caracteres en `fairseq/dict.ltr.txt`.

## Capacidades

- Reconocimiento automático del habla (ASR) en finlandés con salida a nivel de carácter mediante CTC.
- Transcripción de audio mono a 16 kHz con normalización de entrada (`do_normalize=True`).
- Robusto en dominios diversos: habla parlamentaria, conversacional (Lahjoita puhetta), lectura (Common Voice, FLEURS) y emisión real de radio y televisión (KAVI).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acústico-secuencial.
- Sin capacidades multimodales más allá del audio de entrada; no procesa texto ni imágenes.
- Monolingüe: únicamente finlandés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de archivos audiovisuales: el modelo puede procesar emisiones de radio y televisión del archivo KUVI y generar transcripciones con un WER en torno al 20 % en habla broadcast real, adecuado para indexación y búsqueda posterior.
- Subtitulado automático de contenido finlandés: con 317 M de parámetros y CTC, permite generar subtítulos alineados a nivel de carácter que luego pueden sincronizarse con el audio.
- Análisis de sesiones parlamentarias: entrenado parcialmente con el corpus del Parlamento finlandés (WER de 8,15 % en FP'16), es apropiado para transcripción de debates políticos y generación de actas.
- Investigación en modelos fundacionales de habla: sirve como baseline reproducible para estudiar el efecto de la arquitectura (E-Branchformer frente a Transformer o Conformer) y de la escala de datos SSL en finlandés.
- Sistemas de dictado y asistentes de voz en finlandés: puede integrarse en pipelines de ASR en tiempo casi real en servidores con GPU, dado su tamaño moderado.
- Evaluación comparativa de ASR multilingüe: al estar disponible en Transformers con `AutoModelForCTC`, se puede incorporar en benchmarks como FLEURS (WER 9,30 %) para comparar con otros sistemas finlandeses.
- Preentrenamiento base para tareas descendentes: el checkpoint preentrenado subyacente (`GetmanY1/wav2vec2-large-ebranch-36l-fi-471k`) puede reutilizarse para ajuste fino en tareas como reconocimiento de emociones o diarización.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos Large ajustados, según la Tabla III del artículo. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla broadcast real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 24 capas (baseline previo, 158K h) | 317,4M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer, 24 capas | 317,4M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| Conformer, 24 capas | 317,2M | 16,46 | 8,58 | **6,71** | 4,52 | 9,69 | **19,86** |
| Conformer, 36 capas | 317,1M | 16,36 | 8,16 | 6,81 | **4,28** | 9,43 | 21,02 |
| E-Branchformer, 24 capas | 317,1M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| **E-Branchformer, 36 capas (este modelo)** | 317,4M | **16,11** | **8,15** | 6,88 | 5,24 | **9,30** | 20,09 |

El modelo obtiene el mejor WER en Lahjoita puhetta (16,11 %), FP'16 (8,15 %) y FLEURS (9,30 %) entre los modelos de su escala, mientras que el Conformer de 24 capas lidera en FP'20 y KAVI y el Conformer de 36 capas en Common Voice.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos (317 M × 4 bytes), más activaciones y buffers; en la práctica, entre 2 y 3 GB para audio de duración moderada.
- En fp16/bf16: alrededor de 0,7 GB para pesos, con un consumo total estimado de 1,5 a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 ofrecen margen amplio para procesamiento por lotes y baja latencia.
- Cabe en GPUs de consumo: GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Transformers con `AutoModelForCTC` y `trust_remote_code=True`; también es posible exportar a ONNX o usar fairseq con el checkpoint original. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño moderado sugiere inferencia en tiempo real o más rápida en GPU modernas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Params | Contexto / datos | WER FLEURS (fi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 36L (este modelo) | 317,4M | 471K h preentrenamiento | 9,30 | Apache 2.0 | Hugging Face + fairseq |
| Conformer 36L (mismo paper) | 317,1M | 471K h preentrenamiento | 9,43 | Apache 2.0 (presumible, mismo paper) | Hugging Face |
| Transformer 24L (baseline previo) | 317,4M | 158K h preentrenamiento | 10,69 | no disponible | Hugging Face |
| Wav2Vec2-BERT o XLS-R fine-tuned (referencia externa) | no disponible | multilingüe | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con los otros encoders del mismo artículo, que comparten datos y protocolo de ajuste fino. Frente a modelos multilingües como XLS-R o MMS, este modelo está especializado en finlandés y no se han publicado comparaciones en la información disponible.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe finlandés; su uso con otros idiomas producirá salidas incorrectas.
- Riesgo de alucinación en ASR: en segmentos con ruido, música o habla solapada puede generar transcripciones plausibles pero incorrectas; el WER en KAVI (~20 %) refleja esta dificultad en habla broadcast real.
- Sesgos de dominio: entrenado principalmente con habla parlamentaria, radio y televisión; puede rendir peor en acentos regionales, habla infantil o jerga no representada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de desplegarlo en producción.
- La entrada debe ser audio mono a 16 kHz con normalización; otros formatos o frecuencias de muestreo requieren preprocesado.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en dominios no evaluados.
- No se documentan procesos de mitigación de sesgos ni evaluaciones de equidad.
- El repositorio tiene pocas descargas (54) y ningún like en el momento de la consulta, lo que sugiere adopción limitada y poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-ebranch-36l-fi-471k-finetuned
- Modelo base preentrenado: https://huggingface.co/GetmanY1/wav2vec2-large-ebranch-36l-fi-471k
- Artículo: https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq: https://github.com/Getmany1/fairseq
