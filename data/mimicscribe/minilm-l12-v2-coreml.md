# MimicScribe/minilm-l12-v2-coreml

## Resumen

MimicScribe/minilm-l12-v2-coreml es una conversión al formato Core ML del modelo de embeddings de frases sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2, publicado por el usuario MimicScribe. No se trata de un modelo nuevo entrenado desde cero, sino de una recompilación del modelo original de Sentence Transformers en un programa Core ML (formato `mlprogram`) con precisión FP16, pensada para ejecutarse de forma nativa en macOS 15 o superior y en hardware Apple Silicon.

El modelo resuelve el problema de desplegar embeddings multilingües de calidad en el ecosistema Apple sin depender de PyTorch ni de dependencias Python en tiempo de inferencia. Incorpora el pooling de media enmascarado y la normalización L2 directamente dentro del grafo Core ML, de modo que la salida ya es un vector de 384 dimensiones normalizado, listo para búsqueda por similitud coseno. Incluye además el tokenizador original `sentencepiece.bpe.model`.

Es relevante para desarrolladores que construyen aplicaciones de búsqueda semántica, clustering o deduplicación de texto en macOS e iOS, donde Core ML ofrece aceleración por GPU y Neural Engine con una huella de memoria reducida. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM (12 capas, encoder) convertido a Core ML `mlprogram` |
| Parametros totales | no disponible (el modelo base paraphrase-multilingual-MiniLM-L12-v2 ronda los 118 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (forma de entrada `[1..32, 1..128]`) |
| Tipos de cuantizacion | FP16 (compilado Core ML); no se documentan otras variantes |
| Idiomas soportados | multilingue (heredado del modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`mlprogram`, macOS 15+) con tokenizador `sentencepiece.bpe.model` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder MiniLM de 12 capas, el mismo del modelo sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2, que produce embeddings de 384 dimensiones. La conversión a Core ML integra en el grafo dos operaciones que en el modelo original se aplican fuera de la red: el masked mean pooling sobre la secuencia de tokens y la normalización L2 del vector resultante. La entrada se define con `input_ids` y `attention_mask` en `int32` con formas dinámicas de lote entre 1 y 32 y longitud entre 1 y 128 tokens; la salida es `embedding` en `float32` de forma `[B, 384]` ya normalizada.

No se aportan datos sobre el entrenamiento original (número de tokens, composición del corpus, uso de RLHF o DPO) más allá de la referencia al modelo base. La innovación técnica destacable de esta publicación es la paridad numérica documentada frente a PyTorch FP32: sobre 40 muestras multilingües más 128 muestras truncadas a 128 tokens y casos límite, el coseno mínimo por muestra es 0,999981 (media 0,999993) y el mínimo por lote es 0,999999 (media 1,000000). Esa cercanía a la referencia hace que la conversión sea apta para producción sin recalibrar umbrales de similitud.

## Capacidades

- Extracción de embeddings de frases y textos cortos (pipeline feature-extraction), con salida de 384 dimensiones normalizada.
- Similitud semántica y búsqueda por vecino más cercano mediante producto escalar o coseno.
- Capacidades multilingües heredadas del modelo base, aunque la lista exacta de idiomas no está documentada en esta ficha.
- Procesamiento por lotes de hasta 32 secuencias por inferencia.
- Ejecución nativa en macOS 15+ sobre Apple Silicon, con posible uso de GPU y Neural Engine a través de Core ML.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones macOS: indexar documentos y consultas como vectores de 384 dimensiones y recuperar por similitud coseno dentro de la propia app, sin servidor ni Python en tiempo de ejecución.
- Deduplicación y agrupamiento de textos: calcular embeddings por lotes de hasta 32 elementos y aplicar clustering para detectar registros duplicados o casi duplicados en catálogos y bases de datos.
- Clasificación de tickets de soporte: convertir cada mensaje en un embedding y entrenar un clasificador ligero encima para enrutar incidencias por temática, aprovechando el soporte multilingüe.
- Recomendación de contenido: generar embeddings de artículos o productos y mantener un índice vectorial local para sugerencias personalizadas en apps de escritorio.
- Filtrado de spam y contenido tóxico: comparar embeddings de mensajes entrantes contra un conjunto de referencia de ejemplos etiquetados y marcar los que superen un umbral de similitud.
- Búsqueda en notas personales: integrar el modelo en una app de notas para permitir consultas en lenguaje natural sobre el contenido guardado, con inferencia totalmente local y sin enviar datos a la nube.
- Preprocesado de pipelines RAG en dispositivos Apple: usar los embeddings como etapa de recuperación local antes de invocar un modelo generativo, reduciendo el tráfico hacia servicios remotos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta métricas de paridad numérica frente a PyTorch FP32:

| Metrica | Valor |
|---|---|
| Coseno minimo por muestra (40 multilingues + 128 truncadas + casos limite) | 0,999981 |
| Coseno medio por muestra | 0,999993 |
| Coseno minimo por lote | 0,999999 |
| Coseno medio por lote | 1,000000 |

## Requisitos de hardware

- Requiere macOS 15 o superior; el formato `mlprogram` no es compatible con versiones anteriores del sistema.
- Pensado para Apple Silicon (M1, M2, M3, M4 y posteriores); el repositorio pesa 0,2 GB, por lo que la huella en disco y memoria es reducida.
- VRAM estimada: no disponible de forma explícita; al ser un modelo de 12 capas y 384 dimensiones de salida, cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- No está diseñado para GPU NVIDIA ni para ejecución en Linux o Windows; para esos entornos conviene usar el modelo base en PyTorch, ONNX o GGUF.
- Opciones de despliegue: Core ML (framework nativo de Apple); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| MimicScribe/minilm-l12-v2-coreml | no disponible (base ~118 M) | 128 tokens | 384 dims L2 | Apache 2.0 | Core ML FP16 |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | 384 dims | Apache 2.0 | safetensors / PyTorch |
| sentence-transformers/all-MiniLM-L6-v2 | ~22 M | 256 tokens | 384 dims | Apache 2.0 | safetensors / PyTorch |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 tokens | 384 dims | MIT | safetensors / PyTorch |

La comparación con los dos últimos es aproximada: all-MiniLM-L6-v2 es monolingüe en inglés y más ligero, y bge-small-en-v1.5 también es monolingüe pero admite contexto más largo. La ventaja específica de esta publicación es el formato Core ML con pooling y normalización integrados y paridad documentada frente a PyTorch, algo que ninguno de los alternativos ofrece de fábrica.

## Limitaciones y advertencias

- Ventana de contexto limitada a 128 tokens: los textos más largos se truncan y pierden información, lo que degrada la calidad del embedding en documentos extensos.
- No es un modelo generativo: no produce texto, no razona y no admite tool calling; solo genera embeddings.
- La lista de idiomas soportados no está documentada en esta ficha; la cobertura multilingüe se hereda del modelo base y debe validarse empíricamente para idiomas concretos.
- Dependencia estricta de macOS 15 o superior y de hardware Apple; no hay artefactos para otras plataformas en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto más allá de las métricas de paridad del autor.
- Riesgo de sesgos y alucinaciones heredado del corpus de entrenamiento original, no documentado en esta publicación.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar la atribución al modelo base y revisar los términos del mismo.
- Al ser una conversión FP16, pueden existir diferencias mínimas frente a FP32 en casos límite, aunque la paridad reportada es muy alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MimicScribe/minilm-l12-v2-coreml
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
