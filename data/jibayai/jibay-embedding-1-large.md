# JibayAi/jibay-embedding-1-large

## Resumen

Jibay Embedding 1 Large es un modelo de embeddings de texto desarrollado por Jibay AI, disenado para generar representaciones semanticas densas de frases y documentos. Se trata del modelo de mayor capacidad de la familia Jibay Embedding 1, que se completa con las variantes Mini y Medium. Con 15,1 millones de parametros, transforma texto de entrada en vectores normalizados de 320 dimensiones, pensados para tareas de similitud semantica y recuperacion de informacion.

A diferencia de los modelos de embeddings derivados de LLMs (como los basados en BERT o en decoders adaptados), este modelo emplea una arquitectura Transformer encoder propia, con atencion bidireccional, RoPE, RMSNorm y SwiGLU, y una cabeza de pooling de tipo masked mean pooling seguida de normalizacion L2. Su vocabulario es un BPE a nivel de byte de 16.384 tokens y su longitud maxima de secuencia es de 512 tokens.

El modelo es relevante por su tamano reducido (apto para inferencia en CPU y GPU de consumo), su licencia Apache 2.0 y su integracion con Hugging Face Transformers. Esta pensado para escenarios donde el coste computacional y la latencia importan, como busqueda semantica a gran escala o pipelines de RAG. Los idiomas declarados son ingles y persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional propio (custom) |
| Parametros totales | 15.102.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | en, fa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |
| Tamano oculto | 320 |
| Numero de capas | 6 |
| Cabezas de atencion | 5 |
| Dimension por cabeza | 64 |
| Tamano intermedio (FFN) | 1.280 |
| Vocabulario | 16.384 (Byte-Level BPE) |
| Dimension del embedding | 320 |
| Codificacion posicional | RoPE |
| Normalizacion | RMSNorm |
| Feed-forward | SwiGLU |
| Pooling | Masked mean pooling + normalizacion L2 |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer bidireccional de 6 capas con 5 cabezas de atencion de 64 dimensiones cada una (320 en total), tamano oculto de 320 y una red feed-forward SwiGLU con dimension intermedia de 1.280. Incorpora embeddings de tokens de 16.384 entradas, codificacion posicional rotatoria (RoPE) aplicada dentro del mecanismo de atencion, RMSNorm como normalizacion y una capa final de normalizacion tras los bloques. La agregacion de las representaciones de token se realiza mediante masked mean pooling, es decir, media ponderada por la mascara de atencion, de modo que los tokens de padding no contribuyen al vector final. La salida se normaliza L2, por lo que la similitud coseno entre embeddings es directamente el producto escalar.

La model card no detalla el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de RLHF/DPO o entrenamiento contrastivo especifico. Tampoco se documentan objetivos de entrenamiento (por ejemplo, contrastivo tipo SimCSE o tripletas) ni el procedimiento de ajuste fino. Estos datos deben considerarse no disponibles. La familia se presenta en tres tamanos (Mini, Medium y Large), siendo Large la de mayor capacidad representacional segun el autor.

## Capacidades

- Generacion de embeddings densos de 320 dimensiones para frases, parrafos y documentos de hasta 512 tokens.
- Similitud semantica entre textos mediante similitud coseno sobre vectores normalizados.
- Busqueda semantica y recuperacion de informacion (retrieval) en colecciones de documentos.
- Clustering semantico de textos.
- Deteccion de duplicados y near-duplicates.
- Clasificacion de texto por similitud con prototipos o etiquetas.
- Soporte para sistemas de recomendacion basados en contenido.
- Integracion en pipelines de Retrieval-Augmented Generation (RAG) como encoder de consultas y documentos.
- Multilingue limitado a ingles y persa segun la model card.
- No soporta tool calling, agentes, vision ni audio: es un modelo puramente de embeddings (feature-extraction).

## Casos de uso

- Busqueda semantica en bases de conocimiento: el modelo codifica consultas y documentos en el mismo espacio de 320 dimensiones, permitiendo recuperar pasajes relevantes mediante similitud coseno. Su tamano reducido permite indexar grandes volumenes en CPU.
- RAG en produccion: se usa como encoder de retrieval para alimentar un LLM generador con pasajes relevantes. La ventana de 512 tokens es adecuada para fragmentos (chunks) de documentos, y la normalizacion L2 simplifica el calculo de similitud en bases vectoriales.
- Deduplicacion de catalogos y datasets: al comparar embeddings de registros textuales se detectan duplicados y variantes cercanas sin necesidad de coincidencia exacta de cadenas.
- Clustering de tickets de soporte o feedback de usuarios: agrupar mensajes por tematica usando los embeddings y un algoritmo de clustering (k-means, HDBSCAN) para priorizar y enrutar incidencias.
- Clasificacion zero-shot ligera: comparar el embedding de un texto con embeddings de descripciones de categorias para asignar etiquetas sin entrenamiento adicional.
- Recomendacion de contenido: calcular similitud entre el perfil textual de un usuario y el catalogo de articulos o productos para generar recomendaciones basadas en contenido.
- Moderacion y filtrado semantico: comparar mensajes entrantes con listas de referencia de contenido prohibido o permitido mediante similitud de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (15,1 M de parametros equivalen a unos 60 MB de pesos); en fp16, unos 30 MB. El cuello de botella es el batch y la longitud de secuencia, no el modelo.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo. Una GPU integrada o incluso CPU es viable.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (GTX 1060 en adelante) y tambien en CPU.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (requerido por la arquitectura custom); PyTorch nativo; exportacion a ONNX no documentada. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en CPU y GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Idiomas | Licencia |
|---|---|---|---|---|---|
| Jibay Embedding 1 Large | 15,1 M | 512 | 320 | en, fa | Apache 2.0 |
| Jibay Embedding 1 Medium | 8,4 M | 512 | 256 | en, fa | Apache 2.0 (segun familia) |
| all-MiniLM-L6-v2 | ~22,7 M | 256 | 384 | en (principalmente) | Apache 2.0 |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 | 384 | multilingue (50+) | Apache 2.0 |

La comparativa con all-MiniLM-L6-v2 y paraphrase-multilingual-MiniLM-L12-v2 se ofrece como referencia de categoria (modelos de embeddings ligeros); no se dispone de resultados de benchmarks de Jibay Embedding 1 Large que permitan una comparacion de rendimiento objetiva.

## Limitaciones y advertencias

- Ventana de contexto limitada a 512 tokens: documentos mas largos deben fragmentarse, lo que puede perder contexto global.
- Idiomas declarados solo ingles y persa; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- No se han publicado benchmarks ni evaluaciones de calidad (MTEB u otros), por lo que su rendimiento real frente a alternativas establecidas es desconocido.
- Ausencia de datos sobre el corpus de entrenamiento y el objetivo de entrenamiento, lo que dificulta evaluar sesgos y calidad de las representaciones.
- Riesgo de sesgos inhererentes a los datos de entrenamiento no documentados.
- Requiere `trust_remote_code=True` por la arquitectura custom, lo que implica ejecutar codigo del repositorio del autor; conviene revisar dicho codigo antes de usarlo en produccion.
- El modelo no genera texto ni razona: es exclusivamente un encoder de embeddings; no debe esperarse tool calling ni capacidades generativas.
- Licencia Apache 2.0 permite uso comercial, pero al no haber evaluaciones publicas se recomienda validar en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JibayAi/jibay-embedding-1-large
- Jibay Embedding 1 Mini: https://huggingface.co/JibayAi/jibay-emmbedding-1-mini
- Jibay Embedding 1 Medium: no disponible (enlace no incluido en la model card)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
