# GetmanY1/wav2vec2-large-ebranch-24l-fi-471k-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-large-ebranch-24l-fi-471k-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finlandés desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad de Aalto, junto con el Instituto Nacional Audiovisual finlandés. Se trata de un modelo wav2vec 2.0 Large cuya pila de codificación transformer ha sido sustituida por un encoder E-Branchformer de 24 capas, preentrenado de forma autosupervisada sobre 471.000 horas de audio finlandés y posteriormente ajustado con CTC para transcripción.

El modelo forma parte de una familia más amplia publicada junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", que explora el escalado de modelos fundacionales de habla monolingües y el impacto de distintas arquitecturas (Transformer, Conformer, E-Branchformer) con recuentos de parámetros equiparables. Con 317 millones de parámetros, el modelo está pensado como un componente de ASR de gama media-alta para finlandés, con un equilibrio entre precisión y coste computacional.

Su relevancia radica en que demuestra que, a igualdad de parámetros, la arquitectura E-Branchformer ofrece mejoras consistentes frente al Transformer clásico en varios conjuntos de evaluación finlandeses, y en que pone a disposición de la comunidad un checkpoint entrenado con un volumen de datos muy superior al habitual en lenguas de recursos medios como el finlandés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder E-Branchformer (24 capas, dim. 768, FFN 1592) |
| Parámetros totales | 317,1 M (315.817.762 en safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana efectiva dependiente de la implementación) |
| Tipos de cuantización | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar, pero no se documenta) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint original en fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo parte de wav2vec 2.0, cuyo extractor convolucional de características se mantiene congelado durante el ajuste fino, y sustituye el bloque transformer estándar por un encoder E-Branchformer de 24 capas con dimensión de modelo 768 y dimensión feed-forward 1592. El E-Branchformer combina atención global con ramas convolucionales locales, lo que en la literatura se ha asociado a mejoras en tareas de habla frente a transformers puros. El modelo requiere `trust_remote_code=True` porque incluye código de modelado personalizado para reproducir el encoder original de fairseq.

El preentrenamiento autosupervisado se realizó sobre 471.000 horas de audio finlandés procedente del Archivo de Radio y Televisión de la Agencia Finlandesa de Artes y Cultura (KUVI/KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de filtrado incluyó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (τ = −0,10). Se realizaron 167.000 actualizaciones con learning rate 4e-4 sobre 512 GPUs, procesando aproximadamente 2 minutos de audio por GPU. El ajuste fino con CTC se hizo sobre 4.600 horas transcritas (Parlamento finlandés y Lahjoita puhetta) durante 25.000 actualizaciones en 128 GPUs.

## Capacidades

- Reconocimiento automático del habla (ASR) en finlandés con salida a nivel de carácter (CTC).
- Transcripción de audio mono a 16 kHz con normalización de entrada (`do_normalize=True`).
- Manejo de habla espontánea y de dominio público (debates parlamentarios, radio, podcast), gracias a la composición del corpus de entrenamiento.
- Robustez razonable ante audio de radiodifusión real (evaluado en el conjunto KAVI).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acústico-secuencial.
- No dispone de capacidades multimodales más allá del audio de entrada (sin visión, sin audio-texto generativo).
- Capacidad multilingüe limitada al finlandés; no se documenta transferencia a otras lenguas.
- Salida sin puntuación ni mayúsculas garantizadas (depende del decodificador y del diccionario de caracteres).

## Casos de uso

- Transcripción de archivos audiovisuales de radiodifusión finlandesa: el modelo está entrenado sobre audio de archivo (KUVI/KAVI) y obtiene WER de ~20 % en ese dominio, lo que lo hace adecuado para indexación y búsqueda de contenido histórico.
- Subtitulado automático de contenido parlamentario y debates públicos: el ajuste fino sobre el corpus del Parlamento finlandés (FP'16, FP'20) permite generar subtítulos con WER en torno al 7-8 %, útil para accesibilidad y archivo institucional.
- Generación de actas y resúmenes de reuniones en finlandés: combinado con un modelo de lenguaje posterior, el ASR proporciona la transcripción base para pipelines de resumen.
- Investigación lingüística y corpus: permite transcribir grandes volúmenes de audio finlandés (entrevistas, grabaciones de campo) para análisis cuantitativo.
- Sistemas de atención al cliente en finlandés: transcripción de llamadas para análisis de calidad, detección de intenciones y cumplimiento normativo, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Prototipado de aplicaciones de voz para finlandés: al ser un modelo de 317 M de parámetros, puede desplegarse en una sola GPU y servir como base para experimentos de ASR antes de escalar a modelos mayores.
- Evaluación comparativa de arquitecturas: sirve como referencia para estudiar el impacto del E-Branchformer frente a Transformer y Conformer en condiciones controladas de datos y parámetros.

## Benchmarks y rendimiento

Resultados de WER (%) en la Tabla III del artículo, con recuentos de parámetros equiparables. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 24 capas (baseline previo, 158K h) | 317,4 M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer 24 capas | 317,4 M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| Conformer 24 capas | 317,2 M | 16,46 | 8,58 | 6,71 | 4,52 | 9,69 | 19,86 |
| Conformer 36 capas | 317,1 M | 16,36 | 8,16 | 6,81 | 4,28 | 9,43 | 21,02 |
| E-Branchformer 24 capas (este modelo) | 317,1 M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| E-Branchformer 36 capas | 317,4 M | 16,11 | 8,15 | 6,88 | 5,24 | 9,30 | 20,09 |

El modelo de 24 capas E-Branchformer mejora al Transformer de 24 capas en LP (16,30 frente a 16,78), CV (4,33 frente a 6,20) y KAVI (20,01 frente a 21,02), y queda ligeramente por detrás del Conformer de 24 capas en CV y KAVI.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,3 GB solo para pesos (317 M × 4 bytes), más activaciones y buffers de audio; en la práctica, 2-3 GB son suficientes.
- En fp16/bf16: ~0,7 GB de pesos; inferencia cómoda en GPUs consumer con 6-8 GB (RTX 3060, RTX 4060, RTX 2070).
- En cuantización int8: ~0,35 GB de pesos; puede ejecutarse en CPU con latencia aceptable para audio corto.
- GPU recomendadas: RTX 3090/4090, A100, H100 para procesamiento por lotes de alto throughput; cualquier GPU con ≥8 GB para inferencia interactiva.
- Despliegue: compatible con `transformers` (AutoModelForCTC), vLLM no aplica (no es un modelo generativo), TGI no aplica; se puede servir con FastAPI + PyTorch, ONNX Runtime o TorchScript. Para CPU, es posible exportar a ONNX.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa, un modelo de 317 M en una RTX 4090 procesa audio en tiempo real con holgura, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | WER (CV) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 24L (este modelo) | 317,1 M | audio 16 kHz | 4,33 | Apache 2.0 | Hugging Face |
| Conformer 24L (misma familia) | 317,2 M | audio 16 kHz | 4,52 | Apache 2.0 | Hugging Face (familia del paper) |
| Transformer 24L (misma familia) | 317,4 M | audio 16 kHz | 6,20 | Apache 2.0 | Hugging Face (familia del paper) |
| Whisper large-v3 (referencia multilingüe) | 1.550 M | audio 16 kHz, 30 s | no disponible en la información | MIT | OpenAI / Hugging Face |

La comparación con Whisper no se ha medido en la información proporcionada; se incluye solo como referencia de categoría. Dentro de la familia del paper, el E-Branchformer de 24 capas es la opción más equilibrada en precisión y coste, superando al Transformer y quedando muy cerca del Conformer.

## Limitaciones y advertencias

- Es un modelo monolingüe: solo transcribe finlandés; su uso con otras lenguas producirá salidas incorrectas.
- El WER en habla de radiodifusión real (KAVI) ronda el 20 %, lo que implica una tasa de error considerable para aplicaciones de alta exigencia (subtitulado en directo, dictado médico).
- No se documentan sesgos específicos, pero al entrenarse con audio de archivo público y parlamentario puede reflejar sesgos de registro, acento o género presentes en esas fuentes.
- Riesgo de alucinación: en ASR con CTC, el modelo puede generar secuencias plausibles pero incorrectas en segmentos con ruido o solapamiento de hablantes.
- Requiere `trust_remote_code=True` para cargar el modelo en transformers, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la model card; conviene revisar las fuentes originales (KUVI/KAVI, VoxPopuli, Lahjoita puhetta).
- No se proporcionan métricas de latencia ni de throughput, lo que dificulta planificar despliegues en tiempo real sin pruebas propias.
- El checkpoint original en fairseq requiere un fork específico del repositorio, lo que añade complejidad de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-ebranch-24l-fi-471k-finetuned
- Modelo base (preentrenado): https://huggingface.co/GetmanY1/wav2vec2-large-ebranch-24l-fi-471k
- Artículo: https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq para el checkpoint original: https://github.com/Getmany1/fairseq
- Perfil del autor en Hugging Face: https://huggingface.co/GetmanY1
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de Tamas Grosz en Hugging Face: https://huggingface.co/Grosy
- Perfil de Tamas Grosz en LinkedIn: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
