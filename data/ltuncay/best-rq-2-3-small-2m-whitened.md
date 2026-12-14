# ltuncay/BEST-RQ-2.3-small-2M-whitened

## Resumen

BEST-RQ-2.3-small-2M-whitened es un codificador de audio auto-supervisado desarrollado por Ludovic Tuncay (usuario `ltuncay` en Hugging Face), basado en la familia BEST-RQ-2. Se trata de un modelo ViT-S (Vision Transformer Small adaptado a espectrogramas de audio) que genera embeddings de audio de 384 dimensiones, tanto a nivel de frame como de clip, a partir de audio mono a 16 kHz. El modelo se distribuye bajo licencia MIT y con formato safetensors, con un total de 21.827.104 parámetros.

El modelo resuelve el problema de la extracción de representaciones de audio auto-supervisadas sin necesidad de etiquetas: se entrena con predicción de parches enmascarados sobre un codebook esférico de e-means, siguiendo el paradigma BEST-RQ (BERT-based Speech pre-Training with Random-projection Quantizer). Su relevancia radica en que ofrece un codificador compacto (ViT-S, ~22M de parámetros) entrenado durante 2.000.000 de pasos sobre una mezcla de YT-Temporal-1B (80%) y AudioSet (20%), lo que lo hace adecuado para tareas de extracción de características de audio en entornos con recursos limitados.

La particularidad de esta variante "whitened" es que aplica transformaciones de blanqueamiento (whitening) separadas para frames y clips, ajustadas sobre datos balanceados de AudioSet. Esto mejora la calidad de las representaciones para tareas downstream de recuperación y clasificación, aunque introduce un matiz importante: el promedio de frames blanqueados no equivale al embedding de clip, que debe obtenerse mediante `pooler_output`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S (Vision Transformer Small) adaptado a audio, auto-supervisado BEST-RQ-2 |
| Parametros totales | 21.827.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la longitud del audio de entrada; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en fp32/fp16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (el modelo es agnostico al idioma; procesa audio, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un ViT-S (Vision Transformer Small) que opera sobre representaciones espectrales del audio (presumiblemente espectrogramas de Mel), con un tamaño de parche no especificado en la model card. El modelo produce embeddings de 384 dimensiones tanto a nivel de frame (`last_hidden_state`) como de clip (`pooler_output`). El entrenamiento sigue el paradigma BEST-RQ-2: predicción de parches enmascarados con un codebook esférico de e-means de 8.192 entradas, con una tasa de enmascaramiento del 80% de los parches.

Los datos de entrenamiento se muestrearon con una proporción esperada del 80% de YT-Temporal-1B y 20% de AudioSet. El entrenamiento se prolongó durante 2.000.000 de pasos de optimizador, con un decaimiento coseno aplicado en el último 10% de los pasos. La innovación técnica destacable de esta variante es la aplicación de transformaciones de blanqueamiento separadas para frames y clips, ajustadas sobre datos de entrenamiento balanceados de AudioSet, lo que mejora la isotropía de las representaciones. No se documenta el uso de RLHF ni DPO, ya que es un modelo puramente auto-supervisado sin fase de alineación.

## Capacidades

- Extracción de embeddings de audio a nivel de frame (384 dimensiones por frame) y a nivel de clip (384 dimensiones por clip).
- Extracción de características auto-supervisadas sin necesidad de etiquetas, útil como backbone para tareas downstream.
- Procesamiento de audio mono a 16 kHz.
- Blanqueamiento integrado de representaciones (frames y clips por separado) para mejorar la calidad de los embeddings.
- No soporta tool calling ni function calling (no es un modelo generativo de texto).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en sentido textual; el audio procesado es agnóstico al idioma.
- No dispone de modo de razonamiento (thinking), visión ni audio generativo; es exclusivamente un extractor de características.

## Casos de uso

- Clasificación de eventos sonoros: el modelo puede usarse como extractor de características congelado para alimentar un clasificador lineal o una cabeza ligera sobre `pooler_output`, aprovechando sus embeddings de clip de 384 dimensiones para tareas como detección de eventos en AudioSet.
- Recuperación de audio por similitud (audio retrieval): los embeddings de clip permiten construir índices vectoriales para búsqueda por similitud entre fragmentos de audio, útil en bibliotecas de sonido o archivos multimedia.
- Segmentación de audio a nivel de frame: usando `last_hidden_state`, el modelo proporciona representaciones por frame adecuadas para tareas de diarización, detección de cambios de hablante o segmentación temporal.
- Preentrenamiento como backbone para tareas de habla: el codificador puede servir como inicialización para modelos de reconocimiento de habla (ASR) o clasificación de emociones, reduciendo la necesidad de datos etiquetados.
- Detección de anomalías acústicas: en entornos industriales o de monitorización, los embeddings de clip permiten detectar sonidos fuera de distribución mediante distancias en el espacio latente.
- Análisis de contenido multimedia a escala: al ser un modelo compacto (~22M de parámetros, repo de 0,1 GB), puede desplegarse en pipelines de procesamiento por lotes para extraer características de grandes volúmenes de audio con coste computacional bajo.
- Investigación en aprendizaje auto-supervisado de audio: el modelo y sus recetas de entrenamiento (enlazadas en el repositorio GitHub del autor) sirven como referencia reproducible para experimentos con BEST-RQ-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~22M de parámetros, los pesos en fp32 ocupan aproximadamente 87 MB, y en fp16 unos 44 MB. La VRAM real depende de la longitud del audio de entrada y del tamaño de lote, pero en cualquier caso es inferior a 1 GB para inferencia típica.
- GPU recomendadas: cualquier GPU moderna es suficiente. Se puede ejecutar en CPU sin problemas para audio corto; en GPU, una RTX 3060 o superior ofrece holgura. Para procesamiento por lotes a gran escala, una A100 o H100 permitiría un throughput muy alto, aunque el modelo no las requiere.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1-2 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); el modelo no documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto. Para producción se recomienda exportar a ONNX o TorchScript si se necesita latencia baja.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido, se espera una latencia de milisegundos por clip en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BEST-RQ-2.3-small-2M-whitened | 21,8M | Audio mono 16 kHz; longitud no especificada | MIT | Hugging Face | Variante con blanqueamiento de frames y clips |
| wav2vec 2.0 Base | ~95M | Audio 16 kHz; contexto limitado por arquitectura convolucional | MIT (fairseq) | Hugging Face, torchaudio | Referencia clásica en SSL de habla; más parámetros |
| HuBERT Base | ~95M | Audio 16 kHz | MIT | Hugging Face | Entrenado con clustering iterativo; más pesado |
| WavLM Base | ~94M | Audio 16 kHz | MIT | Hugging Face | Orientado a habla y diarización |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa de rendimiento con estos modelos.

## Limitaciones y advertencias

- El modelo es un extractor de características, no un modelo generativo: no produce texto, transcripciones ni respuestas, por lo que no debe evaluarse como un LLM.
- Requiere `trust_remote_code=True` y revisar el código personalizado antes de cargarlo; se recomienda fijar el mismo commit para ambos loaders (procesador y modelo) para garantizar inferencia reproducible.
- La model card advierte explícitamente que promediar los frames blanqueados no equivale al embedding de clip; debe usarse `pooler_output` para características de clip.
- Sesgos conocidos: no documentados en la información disponible. Al entrenarse sobre YT-Temporal-1B y AudioSet, puede heredar sesgos de dominio y de contenido de esas fuentes (predominio de contenido de YouTube y AudioSet).
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir representaciones poco fiables para dominios de audio muy alejados de los datos de entrenamiento.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de audio soportada; el modelo no está especializado en ningún idioma concreto al operar sobre audio.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, conviene verificar las licencias de los datasets de entrenamiento (YT-Temporal-1B y AudioSet) si se redistribuye el modelo o se usa en productos comerciales.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; se recomienda evaluarlo en el dominio objetivo antes de desplegarlo.
- No se documentan variantes cuantizadas ni formatos alternativos (GGUF, ONNX), lo que limita su uso en entornos de inferencia optimizados sin trabajo adicional de exportación.

## Enlaces

- Hugging Face: https://huggingface.co/ltuncay/BEST-RQ-2.3-small-2M-whitened
- Recetas de entrenamiento y resultados (GitHub): https://github.com/LudovicTuncay/audio-embeddings
- Colección de la familia BEST-RQ-2: https://huggingface.co/collections/ltuncay/best-rq-2-family-6aad761396dfe31da48ff91a
- Paper original de BEST-RQ-2: https://arxiv.org/abs/2606.30700
