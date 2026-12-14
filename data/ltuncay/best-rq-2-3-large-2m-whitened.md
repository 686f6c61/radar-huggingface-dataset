# ltuncay/BEST-RQ-2.3-large-2M-whitened

## Resumen

BEST-RQ-2.3-large-2M-whitened es un codificador de audio auto-supervisado desarrollado por ltuncay, publicado en Hugging Face bajo licencia MIT. Se trata de un transformer de tipo ViT-L (Vision Transformer Large adaptado a audio) que genera embeddings de audio de 1024 dimensiones, tanto a nivel de frame como de clip, a partir de audio mono a 16 kHz. El modelo se enmarca en la familia BEST-RQ-2 y emplea la tecnica de preentrenamiento BEST-RQ (BERT-based Speech pre-Training with Random-projection Quantizer), una aproximacion de aprendizaje auto-supervisado que no requiere etiquetas.

El modelo fue entrenado durante 2.000.000 de pasos de optimizador sobre una mezcla que muestrea en expectativa un 80% de YT-Temporal-1B y un 20% de AudioSet, con un 80% de enmascaramiento de parches y un codebook esferico de e-means de 8.192 entradas. La variante "whitened" aplica transformaciones de blanqueo (whitening) separadas, ajustadas sobre datos de entrenamiento balanceados de AudioSet, para las representaciones nativas de una sola fase.

Su relevancia radica en que ofrece representaciones de audio de alta dimensionalidad (1024) listas para tareas de extraccion de caracteristicas y downstream, con un pipeline sencillo via `transformers` y `AutoModel`, aunque requiere `trust_remote_code=True` por incluir codigo personalizado. Con 305 millones de parametros y un repositorio de 1,2 GB, es un modelo de tamano medio que puede ejecutarse en GPU de consumo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L (Vision Transformer Large) adaptado a audio, preentrenamiento BEST-RQ |
| Parametros totales | 305.291.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio mono a 16 kHz; numero de frames no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1024 (frame y clip) |
| Frecuencia de muestreo | 16 kHz, mono |
| Pasos de entrenamiento | 2.000.000 |
| Codebook | esferico de e-means, 8.192 entradas |
| Mascara de parches | 80% |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BEST-RQ-2, que adapta un transformer ViT-L a senales de audio. El preentrenamiento es auto-supervisado: se enmascara el 80% de los parches de entrada y el modelo debe predecir las proyecciones cuantizadas correspondientes, usando un codebook esferico de e-means de 8.192 entradas generado con una proyeccion aleatoria. Los datos de entrenamiento combinan, en expectativa, un 80% de YT-Temporal-1B y un 20% de AudioSet. El entrenamiento se extendio durante 2.000.000 de pasos de optimizador, con un decaimiento coseno aplicado en el ultimo 10% de los pasos.

La innovacion principal de esta variante es la aplicacion de transformaciones de blanqueo (whitening) separadas, ajustadas sobre datos de entrenamiento balanceados de AudioSet, en el modo de extraccion por defecto `native_one_phase`. Esto produce representaciones con mejores propiedades estadisticas para tareas downstream. La model card advierte que, para caracteristicas de clip, debe usarse `pooler_output`, ya que promediar los frames blanqueados da un resultado distinto.

## Capacidades

- Extraccion de embeddings de audio a nivel de frame (secuencia de vectores de 1024 dimensiones) y a nivel de clip (un vector de 1024 dimensiones).
- Extraccion de caracteristicas para tareas downstream de audio (clasificacion, deteccion de eventos, recuperacion, etc.).
- Procesamiento de audio mono a 16 kHz mediante `AutoFeatureExtractor`.
- Aprendizaje auto-supervisado, lo que permite representaciones utiles sin necesidad de etiquetas en la fase de preentrenamiento.
- Integracion con la libreria `transformers` mediante `AutoModel` y `AutoFeatureExtractor`, con `trust_remote_code=True`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo thinking; es un modelo exclusivamente de embeddings de audio.

## Casos de uso

- Clasificacion de eventos sonoros: usar los embeddings de frame o clip como entrada a un clasificador ligero (por ejemplo, una regresion logistica o una cabeza MLP) para detectar eventos en AudioSet o dominios similares, aprovechando las representaciones preentrenadas sobre 2M de pasos.
- Recuperacion de audio por similitud: indexar los embeddings de clip (`pooler_output`) de una base de datos de audio y realizar busquedas por similitud coseno para tareas de retrieval, gracias a la dimensionalidad de 1024 y al blanqueo aplicado.
- Deteccion de habla y segmentacion: emplear los embeddings de frame (`last_hidden_state`) para tareas de segmentacion temporal, como voice activity detection o diarizacion basica, alimentando un modelo secuencial sobre la secuencia de frames.
- Analisis de contenido audiovisual: extraer caracteristicas de pistas de audio de videos (por ejemplo, YT-Temporal-1B, dominio de entrenamiento) para tareas de moderacion, etiquetado o recomendacion.
- Preentrenamiento de modelos downstream: usar el codificador como inicializacion congelada o con fine-tuning para tareas de audio con pocos datos etiquetados, reduciendo el coste de anotacion.
- Investigacion en representaciones de audio: servir como baseline reproducible para estudiar el efecto del blanqueo y del enmascaramiento en representaciones auto-supervisadas, con recetas de entrenamiento publicadas en el repositorio del autor.
- Extraccion de caracteristicas en pipelines de produccion: integrar el modelo en un servicio de inferencia que reciba audio mono a 16 kHz y devuelva embeddings para un sistema de recomendacion o busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 305 millones de parametros en precision fp32, los pesos ocupan aproximadamente 1,2 GB; con activaciones y overhead, se estima un uso de VRAM de 2 a 4 GB en fp32 y de 1 a 2 GB en fp16/bf16. No se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; se sugiere NVIDIA RTX 3060, RTX 4090, A100 o H100 para mayor throughput. No hay datos oficiales de latencia ni throughput.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se disponga de suficiente VRAM para el lote y la longitud de audio.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoFeatureExtractor` (requiere `trust_remote_code=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales con otros modelos de embeddings de audio en la informacion proporcionada. Como alternativas de la misma categoria (codificadores de audio auto-supervisados) podrian citarse wav2vec 2.0, HuBERT o WavLM, pero no se dispone de datos comparativos verificados en esta ficha, por lo que la comparativa cuantitativa se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BEST-RQ-2.3-large-2M-whitened | 305 M | no disponible | MIT | Hugging Face |
| wav2vec 2.0 | no disponible en esta ficha | no disponible | no disponible | no disponible |
| HuBERT | no disponible en esta ficha | no disponible | no disponible | no disponible |
| WavLM | no disponible en esta ficha | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usa mayoritariamente YT-Temporal-1B (80%) y AudioSet (20%), por lo que las representaciones pueden estar sesgadas hacia los dominios y la distribucion de esos corpus (audio de YouTube y eventos de AudioSet).
- Riesgo de alucinacion: no aplica directamente, ya que el modelo no genera texto; sin embargo, los embeddings pueden no representar fielmente audios fuera de distribucion.
- Limitaciones de contexto o idioma: solo se especifica audio mono a 16 kHz; no se documentan limites de duracion ni cobertura linguistica. Los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero se recomienda revisar los terminos de los datos de entrenamiento (YT-Temporal-1B y AudioSet) para usos derivados.
- Codigo personalizado: requiere `trust_remote_code=True`, por lo que conviene revisar el codigo antes de cargar el modelo y fijar ambos loaders al mismo commit para inferencia reproducible, tal como advierte la model card.
- Uso de caracteristicas de clip: debe usarse `pooler_output`; promediar frames blanqueados produce un resultado distinto y no recomendado.
- Dependencias: requiere versiones compatibles de PyTorch y torchaudio segun `requirements.txt`.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento downstream en la informacion disponible, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltuncay/BEST-RQ-2.3-large-2M-whitened
- Recetas de entrenamiento y resultados: https://github.com/LudovicTuncay/audio-embeddings
- Coleccion de la familia BEST-RQ-2: https://huggingface.co/collections/ltuncay/best-rq-2-family-6aad761396dfe31da48ff91a
- Paper original de BEST-RQ-2: https://arxiv.org/abs/2606.30700
