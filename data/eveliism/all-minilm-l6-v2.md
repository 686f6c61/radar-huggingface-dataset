# Eveliism/all-MiniLM-L6-v2

## Resumen
all-MiniLM-L6-v2 es un modelo de embeddings de frases (sentence-transformers) que proyecta oraciones y parrafos cortos a un espacio vectorial denso de 384 dimensiones. Esta instancia concreta del repositorio la publica el usuario Eveliism como replica del conocido all-MiniLM-L6-v2 original de sentence-transformers, construido sobre el checkpoint base nreimers/MiniLM-L6-H384-uncased. No es un modelo generativo: su funcion es producir representaciones semánticas utiles para busqueda semantica, clustering y similitud entre textos.

El interes practico del modelo reside en su relacion tamano/rendimiento: con solo 22,7 millones de parametros ofrece embeddings de calidad razonable para recuperacion de informacion en ingles, y se ejecuta comodamente en CPU o en GPUs de consumo. Es un componente habitual en pipelines RAG, sistemas de deduplicacion y motores de busqueda vectorial donde el coste por embedding importa tanto como la precision.

La ficha se basa en la informacion disponible del repositorio de Hugging Face y en la model card heredada del modelo original. Los datos de benchmarks y de rendimiento cuantitativo no estan publicados en la informacion proporcionada, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM, 6 capas, 384 dimensiones ocultas) |
| Parametros totales | 22.713.728 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 word pieces (truncado por defecto); entrenamiento con secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors, PyTorch, TF, Rust, ONNX y OpenVINO) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (bin), TensorFlow, Rust, ONNX, OpenVINO |

## Arquitectura y entrenamiento
El modelo es un transformer encoder de tipo BERT reducido mediante la tecnica MiniLM: 6 capas, 384 dimensiones ocultas y atencion multi-cabeza estandar. Sobre el checkpoint preentrenado nreimers/MiniLM-L6-H384-uncased se aplica un ajuste fino con objetivo contrastivo: dado un par de frases, el modelo debe identificar cual de las frases muestreadas aleatoriamente del lote es la pareja real, optimizando entropia cruzada sobre la similitud coseno. La salida se obtiene mediante mean pooling con mascara de atencion y normalizacion L2.

El ajuste fino se realizo sobre mas de 1.000 millones de pares de frases procedentes de una veintena de datasets (S2ORC, StackExchange, MS MARCO, GooAQ, Yahoo Answers, CodeSearchNet, SearchQA, ELI5, SNLI, MultiNLI, WikiHow, Natural Questions, TriviaQA, QQP, SPECTER, PAQ, entre otros), con muestreo ponderado por dataset. El entrenamiento se ejecuto en 7 TPUs v3-8 durante 100.000 pasos, batch de 1024, learning rate 2e-5 con warmup de 500 pasos y AdamW. No se reporta RLHF ni DPO, ya que no es un modelo generativo.

## Capacidades
- Generacion de embeddings de frases y parrafos cortos en un espacio de 384 dimensiones.
- Similitud semantica entre textos y recuperacion de pares similares.
- Clustering de documentos y deduplicacion semantica.
- Busqueda semantica y recuperacion densa (dense retrieval) en ingles.
- Extraccion de caracteristicas (feature-extraction) para pipelines downstream.
- Compatible con la libreria sentence-transformers y con Transformers + pooling manual.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso
- Busqueda semantica en documentacion tecnica: indexar fragmentos en una base vectorial y recuperar los mas cercanos a la consulta del usuario; el bajo coste por embedding permite indexar corpus grandes en CPU.
- Pipeline RAG para asistentes: generar embeddings de los chunks de conocimiento y de la pregunta para recuperar contexto relevante antes de pasarlo a un LLM generativo.
- Deduplicacion de registros: calcular similitud coseno entre embeddings de titulos o descripciones para detectar duplicados en bases de datos y catalogos.
- Clustering de tickets de soporte: agrupar incidencias por tematica sin etiquetas previas, usando los vectores como entrada a k-means o HDBSCAN.
- Moderacion y similitud de contenido: comparar mensajes entrantes con una lista de referencias problematicas mediante umbral de similitud.
- Recomendacion basada en contenido: representar articulos o productos como vectores y recomendar items cercanos al historial del usuario.
- Evaluacion de similitud en control de calidad de traducciones o resumenes: comparar la salida con la referencia mediante similitud coseno de embeddings.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 M de parametros, ~91 MB de pesos) y del orden de 25-50 MB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; A100, H100 o RTX 4090 estan sobredimensionadas para este modelo y se usarian solo para procesar lotes muy grandes.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060 o superiores, y funciona en CPU con throughput aceptable para lotes moderados.
- Opciones de despliegue: sentence-transformers, Transformers, Text Embeddings Inference (TEI), ONNX Runtime, OpenVINO, llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2 (esta instancia) | 22,7 M | 384 | 256 tokens | Apache 2.0 | en |
| all-MiniLM-L12-v2 | ~33 M | 384 | 256 tokens | Apache 2.0 | en |
| all-mpnet-base-v2 | ~109 M | 768 | 384 tokens | Apache 2.0 | en |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 384 | 128 tokens | Apache 2.0 | multilingue |

La comparativa se basa en las familias publicas de sentence-transformers; los datos de rendimiento cuantitativo de cada alternativa no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo exclusivamente en ingles: el rendimiento en castellano u otros idiomas sera deficiente.
- Truncado por defecto a 256 word pieces; textos mas largos pierden informacion.
- No es un modelo generativo: no produce texto, solo vectores.
- Riesgo de sesgos heredados de los corpus de entrenamiento (Reddit, StackExchange, Yahoo Answers, etc.), que pueden reflejar estereotipos o desequilibrios de dominio.
- La similitud coseno no captura negacion ni matices complejos; conviene calibrar umbrales por caso de uso.
- Esta instancia concreta (Eveliism/all-MiniLM-L6-v2) no registra descargas ni likes y no aporta benchmarks propios; se recomienda validar contra el modelo original sentence-transformers/all-MiniLM-L6-v2 antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion correspondientes.

## Enlaces
- Hugging Face: https://huggingface.co/Eveliism/all-MiniLM-L6-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Documentacion de sentence-transformers: https://www.SBERT.net
- Paper MiniLM: https://arxiv.org/abs/2002.10957
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
- Paper SimCSE: https://arxiv.org/abs/2104.08727
- Hilo de la comunidad (1B training pairs): https://discuss.huggingface.co/t/train-the-best-sentence-embedding-model-ever-with-1b-training-pairs/7354
