# cine-labs/cine-embed-mpnet-enrich-v1

## Resumen

cine-embed-mpnet-enrich-v1 es un modelo de embeddings de frases desarrollado por cine-labs, un fine-tune de sentence-transformers/paraphrase-multilingual-mpnet-base-v2 orientado especificamente a la similitud de catalogos de cine y television. Forma parte de cine-rec-engine, un motor de recomendacion que organiza su espacio vectorial en cinco "espacios" intercambiables; este es el pensado para catalogos multilingues (hebreo e ingles) con enriquecimiento de etiquetas cinematograficas.

El modelo resuelve el problema de recuperar titulos similares dentro de un catalogo a partir de descripciones canonicas enriquecidas (arco emocional, ritmo, narrativa, subgeneros, experiencia y sinopsis) o, en su defecto, del par titulo + sinopsis. Con 278 millones de parametros y una dimension de embedding de 768, se situa en la gama media de encoders multilingues, pero ajustado especificamente al dominio del catalogo audiovisual.

Es relevante porque demuestra que un fine-tune de dominio sobre un encoder multilingue generico supera a modelos generales mucho mas grandes (bge-m3, multilingual-e5-large) en la tarea concreta de similitud de catalogos, con una mejora medida de +0.026 en genre-Jaccard@5 sobre su modelo base, con intervalo de confianza del 95 % que excluye el cero. Su licencia MIT y su integracion con Text Embeddings Inference lo hacen directamente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base de paraphrase-multilingual-mpnet-base-v2) |
| Parametros totales | 278.043.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | he, en |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 768 |
| Tamano del repositorio | 0.6 GB |
| Modelo base | sentence-transformers/paraphrase-multilingual-mpnet-base-v2 (Apache-2.0) |
| Prefijos query/passage | no (sin prefijos) |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints_compatible, sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa heredado de paraphrase-multilingual-mpnet-base-v2, con 278 millones de parametros y salida de embeddings de 768 dimensiones. No emplea arquitecturas MoE, SSM ni hibridas: es un encoder denso clasico orientado a similitud semantica mediante sentence-transformers. El pooling y la normalizacion son los del modelo base, sin prefijos de query ni de passage, lo que simplifica la integracion en pipelines de recuperacion.

El entrenamiento consiste en un fine-tune de dominio sobre el modelo base, ajustado para la similitud de catalogos de cine y television. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no disponible). La innovacion principal no esta en la arquitectura sino en el diseno de la entrada: el modelo esta construido para la plantilla canonica enriquecida del motor, que incluye lineas de arco emocional, ritmo, narrativa, subgeneros y experiencia cuando la tabla opcional tmdb_cinematic esta poblada, y recurre al fallback de titulo + sinopsis en caso contrario. Los resultados reportados se midieron precisamente sobre ese fallback.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (feature-extraction).
- Similitud de catalogos audiovisuales: recupera titulos vecinos dentro de un catalogo de cine y television.
- Procesamiento de descripciones canonicas enriquecidas con etiquetas cinematograficas (arco emocional, ritmo, narrativa, subgeneros, experiencia).
- Modo fallback con entrada reducida a titulo y sinopsis cuando no hay enriquecimiento disponible.
- Capacidad multilingue limitada a hebreo e ingles; las consultas en hebreo de texto libre funcionan (7/12 aciertos en top-10 en la prueba del autor).
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Recomendacion de titulos similares en plataformas de streaming: se codifica el catalogo completo con la plantilla enriquecida y se buscan los vecinos mas cercanos por similitud coseno para alimentar un carrusel de "titulos relacionados". El modelo esta ajustado exactamente a esta tarea y supera a encoders generales mas grandes en la metrica del autor.
- Busqueda semantica en catalogos multilingues: permite que un usuario escriba una descripcion en hebreo o en ingles y recupere titulos relevantes, gracias a su cobertura bilingue y a su rendimiento medido en consultas libres en hebreo.
- Enriquecimiento de metadatos de catalogo: al generar embeddings de cada titulo se pueden detectar duplicados, agrupar titulos por tematica o construir clusters de subgeneros sin etiquetado manual.
- Deduplicacion y union de catalogos tras una fusion o adquisicion: los embeddings permiten identificar titulos equivalentes entre dos catalogos con distinto idioma de metadatos.
- Personalizacion ligera en produccion: al ser un encoder de 278 M de parametros y 0.6 GB, se puede servir con Text Embeddings Inference en CPU o GPU modesta y calcular recomendaciones por similitud en tiempo real sin un LLM generativo.
- Filtrado previo en pipelines RAG internos sobre documentacion de cine: los embeddings sirven como etapa de recuperacion antes de un modelo generativo que redacte la respuesta.
- Prototipado rapido con sentence-transformers: la API estandar permite integrar el modelo en pocas lineas para experimentar con un catalogo propio antes de comprometerse con una infraestructura mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), medidos sobre 80 titulos de TMDB nunca usados en entrenamiento, con vecinos extraidos solo de esos 80:

| Metrica | Valor |
|---|---|
| Held-out genre-Jaccard@5 | 0.290 |
| Mejora sobre el modelo base (paraphrase-multilingual-mpnet-base-v2) | +0.026 (IC 95 %: +0.002 a +0.049) |
| Mejora sobre beeformer/Llama-movielens-mpnet | +0.027 (IC 95 %: 0.000 a +0.053, borderline) |

Comparativa de catalog similarity (held-out, n=80) reportada en la model card:

| Encoder | Dim | genre-Jaccard@5 |
|---|---|---|
| cine-embed-bge-v1 | 768 | 0.325 |
| cine-embed-e5-enrich-v1 | 768 | 0.310 |
| BAAI/bge-base-en-v1.5 | 768 | 0.299 |
| cine-embed-mpnet-enrich-v1 | 768 | 0.290 |
| cine-embed-mpnet-v1 | 768 | 0.281 |
| BAAI/bge-m3 | 1024 | 0.274 |
| intfloat/multilingual-e5-large | 1024 | 0.272 |
| sentence-transformers/all-mpnet-base-v2 | 768 | 0.271 |
| paraphrase-multilingual-mpnet-base-v2 | 768 | 0.264 |
| beeformer/Llama-movielens-mpnet | 768 | 0.263 |
| cine-embed-minilm-v1 | 384 | 0.259 |
| intfloat/multilingual-e5-base | 768 | 0.257 |
| sentence-transformers/all-MiniLM-L6-v2 | 384 | 0.232 |

Consultas libres en hebreo (held-out, n=12):

| Encoder | Aciertos en top-10 | Rango mediano |
|---|---|---|
| cine-embed-mpnet-v1 | 8/12 | 6 |
| cine-embed-mpnet-enrich-v1 | 7/12 | 8 |
| cine-embed-e5-enrich-v1 | 6/12 | 8 |
| paraphrase-multilingual-mpnet-base-v2 | 7/12 | 6 |
| intfloat/multilingual-e5-base | 7/12 | 7 |
| BAAI/bge-m3 | 9/12 | 1 |
| intfloat/multilingual-e5-large | 7/12 | 2 |
| beeformer/Llama-movielens-mpnet | 0/12 | 468 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0.6 GB de pesos, con un pico de 1-2 GB contando activaciones y batches pequenos.
- VRAM estimada en FP32: aproximadamente 1.1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L4 para alto throughput; RTX 4090, RTX 3090, RTX 4060 Ti para despliegue de gama media.
- Cabe sobradamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 o incluso inferencia en CPU para catalogos pequenos.
- Opciones de despliegue: Text Embeddings Inference (soportado de forma nativa segun los tags), sentence-transformers, Hugging Face Inference Endpoints (endpoints_compatible), y exportacion a ONNX para servir en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera un throughput alto en GPU y viable en CPU para lotes moderados.
- Almacenamiento: 0.6 GB de repositorio, facil de cachear en disco o en un contenedor.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Idiomas | genre-Jaccard@5 (held-out) | Licencia |
|---|---|---|---|---|---|
| cine-embed-mpnet-enrich-v1 | 278 M | 768 | he, en | 0.290 | MIT |
| BAAI/bge-m3 | 568 M | 1024 | multilingue | 0.274 | MIT |
| intfloat/multilingual-e5-large | 560 M | 1024 | multilingue | 0.272 | MIT |
| paraphrase-multilingual-mpnet-base-v2 | 278 M | 768 | multilingue | 0.264 | Apache-2.0 |
| beeformer/Llama-movielens-mpnet | no disponible | 768 | en | 0.263 | no disponible |

Frente a bge-m3 y multilingual-e5-large, el modelo de cine-labs obtiene una puntuacion superior en la tarea especifica de similitud de catalogos pese a tener la mitad de parametros y la mitad de dimension de embedding, a costa de una cobertura linguistica mucho mas reducida (solo hebreo e ingles). En consultas libres en hebreo, sin embargo, bge-m3 rinde mejor (9/12 frente a 7/12), lo que sugiere que la ventaja del modelo se concentra en la similitud de catalogos y no en la recuperacion por consulta libre.

## Limitaciones y advertencias

- Disenado para la plantilla canonica enriquecida; sin las etiquetas cinematograficas funciona en modo fallback (titulo + sinopsis), y los resultados reportados se midieron precisamente en ese fallback.
- La ventaja sobre beeformer/Llama-movielens-mpnet es borderline: el limite inferior del intervalo de confianza es 0.000 a n=80.
- Los margenes por debajo de ±0.03 deben tratarse como paridad segun el propio autor.
- Evaluado sobre un unico catalogo demo de 828 titulos de TMDB con una particion held-out de 80; la generalizacion a otros catalogos no esta medida.
- Cobertura linguistica limitada a hebreo e ingles; otros idiomas no estan soportados de forma declarada.
- Al ser un encoder de similitud, no genera texto ni razona: no sirve para tareas generativas, tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperar vecinos espurios cuando la sinopsis es ambigua o muy corta.
- No se detallan sesgos conocidos en la model card (no disponible); como encoder entrenado sobre metadatos de TMDB, puede heredar sesgos de representacion del catalogo.
- Licencia MIT: permite uso comercial sin restricciones de atribucion mas alla de la propia licencia, pero conviene verificar la licencia del modelo base (Apache-2.0) y de los datos de entrenamiento, no detallados.
- El modelo solo tiene 155 descargas y 1 like en Hugging Face en el momento de la consulta: validacion externa muy limitada, por lo que conviene evaluarlo en el catalogo propio antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cine-labs/cine-embed-mpnet-enrich-v1
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Repositorio del motor: https://github.com/cine-labs/cine-rec-engine
- Script de evaluacion: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- Modelo comparable beeformer/Llama-movielens-mpnet: https://huggingface.co/beeformer/Llama-movielens-mpnet
