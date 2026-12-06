# EIDORA/AST_Audio_768

## Resumen

AST Audio 768 es una adaptación ONNX del checkpoint Audio Spectrogram Transformer (AST) de MIT, publicada por EIDORA dentro de su catálogo de modelos. Convierte un fragmento de audio corto en un vector denso de 768 dimensiones, útil para búsqueda por similitud acústica, agrupamiento y exploración de archivos sonoros. A diferencia del checkpoint original, no devuelve etiquetas de eventos sonoros: se ha eliminado la cabeza de clasificación y se expone únicamente la representación del pooler.

El modelo subyacente es un transformer aplicado a un espectrograma de audio, inicializado con pesos destilados de DeiT preentrenados en ImageNet y afinado después con AudioSet completo (527 clases, clips de YouTube de hasta 10 segundos). EIDORA integra en el propio grafo ONNX el preprocesado de espectrograma/filterbank compatible con AST, de modo que el consumidor solo aporta la forma de onda en bruto.

La relevancia práctica es doble: por un lado, ofrece embeddings de audio general con un formato de despliegue portable (ONNX opset 18, ejecutable en CUDA, CPU y CoreML); por otro, elimina la dependencia de librerías Python de audio para el preprocesado. El paquete ocupa 0,4 GB y está pensado para integrarse en pipelines de búsqueda o deduplicación de audio sin necesidad de un clasificador de eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), encoder transformer sobre espectrograma |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 segundos de audio por elemento (160.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (exportación ONNX en float32) |
| Idiomas soportados | no disponible (el modelo no transcribe ni procesa lenguaje; los tags de audio son universales) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (opset 18), repo de 0,4 GB |
| Dimension del embedding | 768 |
| Entrada | `waveform` float32 `[1, 160000]`; `valid_samples` int64 `[1]` |
| Salida | `embedding` float32 `[1, 768]` |
| Preprocesado | Espectrograma/filterbank AST integrado en el grafo ONNX |
| Pooling | Salida del pooler AST (tokens de clasificación y destilación) |
| Normalizacion | L2 sobre el vector de salida |
| Metricas de similitud | Similitud coseno |
| Execution providers declarados | CUDA, CPU, CoreML |
| Version del paquete | 1.1.0 |
| Version minima de EIDORA | 0.2.6 |
| Modelo base | MIT/ast-finetuned-audioset-10-10-0.4593 |

## Arquitectura y entrenamiento

AST es un transformer estándar que opera sobre un espectrograma 2D tratado como una secuencia de parches, análogo a ViT sobre imágenes. El checkpoint de origen se inicializó con pesos destilados de DeiT preentrenados en ImageNet y después se afinó de forma supervisada sobre AudioSet completo, que contiene clips cortos de YouTube con 527 etiquetas de eventos sonoros (voz, música, sonidos ambientales, etc.). El checkpoint 0.4593 corresponde al modelo entrenado con AudioSet completo y promediado de pesos (weight averaging), según la documentación de los autores.

La adaptación de EIDORA no reentrena el modelo: reexporta el encoder a ONNX, elimina la cabeza de clasificación y expone la representación del pooler (tokens de clasificación y destilación) seguida de normalización L2. El preprocesado de espectrograma y filterbank compatible con AST se integra en el grafo, de forma que la entrada es directamente la forma de onda a 16 kHz. El paquete no declara entrenamiento adicional específico de tarea ni fija la revisión exacta del checkpoint upstream.

## Capacidades

- Extracción de embeddings de audio general: un vector de 768 dimensiones por fragmento de hasta 10 segundos.
- Búsqueda por similitud acústica y agrupamiento (clustering) mediante similitud coseno.
- Deduplicación y detección de material sonoro repetido en archivos y archivos de sonido.
- Exploración de archivos de audio con texturas acústicas similares, incluidos grabaciones con habla y ruido de fondo.
- Manejo de múltiples formatos de entrada (WAV, FLAC, MP3, M4A, AAC, Ogg, Opus, WMA, AIFF) con decodificación, mezcla a mono y remuestreo a 16 kHz gestionados por EIDORA.
- Ejecución portable: ONNX Runtime con providers CUDA, CPU y CoreML.
- No realiza clasificación de eventos sonoros, transcripción de voz ni etiquetado de emociones.

## Casos de uso

- Búsqueda de audio por similitud: indexar un archivo de grabaciones ambientales y recuperar las más parecidas acústicamente usando similitud coseno sobre los embeddings de 768 dimensiones; adecuado porque el modelo está entrenado en sonidos generales de AudioSet.
- Deduplicación de archivos de sonido: generar un embedding por fragmento y agrupar por cercanía para detectar copias o versiones del mismo clip, aprovechando la normalización L2 del vector.
- Organización de archivos de efectos de sonido: agrupar automáticamente miles de clips cortos por textura acústica para facilitar la navegación, sin necesidad de etiquetas manuales.
- Detección de cambios de escena sonora: dividir una grabación larga en fragmentos de 10 segundos, calcular embeddings y medir la deriva entre vectores consecutivos para segmentar programas de radio o podcasts.
- Filtrado de calidad en pipelines de datos de audio: detectar clips con silencio, clipping o ruido de fondo comparando embeddings con los de una muestra de referencia, antes de alimentar un modelo de ASR o de clasificación.
- Integración en aplicaciones de escritorio o móviles: al ser ONNX con providers CoreML y CPU, permite ejecutar la extracción de embeddings en local sin depender de servicios en la nube.
- Análisis de contenido multimedia con habla y música: los embeddings capturan la textura acústica de fondo, útiles para separar entrevistas con música de fondo de grabaciones limpias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recuperación, mAP ni comparaciones numéricas con otros extractores de embeddings de audio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete ONNX ocupa 0,4 GB, por lo que la inferencia en float32 debería caber holgadamente en GPUs de consumo con 4-8 GB.
- GPU recomendadas: cualquier GPU compatible con CUDA; el modelo es lo bastante pequeño para ejecutarse en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas de memoria.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño del paquete.
- Despliegue: ONNX Runtime con providers CUDA, CPU o CoreML. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension del embedding | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| EIDORA/AST_Audio_768 | AST (encoder) | 768 | 10 s | BSD-3-Clause | ONNX |
| MIT/ast-finetuned-audioset-10-10-0.4593 | AST (clasificador) | no aplica (527 clases) | 10 s | BSD-3-Clause | PyTorch |
| Otros extractores de embeddings de audio | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de embeddings de audio (por ejemplo, modelos basados en wav2vec2 o CLAP) no está cubierta en la información proporcionada.

## Limitaciones y advertencias

- No identifica eventos sonoros ni devuelve las 527 etiquetas de AudioSet; es solo un extractor de representaciones.
- No transcribe palabras ni etiqueta emociones.
- Solo procesa hasta 10 segundos por elemento, tomados del inicio por defecto; es necesario dividir grabaciones más largas para cubrir el resto.
- Los embeddings pueden ser menos significativos para material acústico poco habitual, ya que el entrenamiento se basa en AudioSet.
- La calidad de la grabación (silencio, ruido, clipping, cambios de condiciones) puede alterar las similitudes aparentes.
- Los grupos obtenidos por proyección no implican necesariamente un evento, hablante o significado compartido.
- La revisión exacta del checkpoint upstream no está fijada en los metadatos del paquete; tampoco se identifica el subconjunto exacto de clips de YouTube recuperados.
- La licencia BSD-3-Clause permite uso comercial, pero el crédito corresponde a los autores de AST y a los mantenedores del checkpoint de MIT.
- No se declaran pruebas de todos los execution providers listados; el soporte efectivo depende del runtime, sistema operativo y hardware instalados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/AST_Audio_768
- Checkpoint upstream: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Paper AST: https://arxiv.org/abs/2104.01778
- Implementación AST: https://github.com/YuanGongND/ast/blob/master/src/models/ast_models.py
- Documentación de modelos preentrenados de los autores: https://github.com/YuanGongND/ast#pretrained-models
- Descripción del dataset AudioSet: https://research.google.com/audioset/
