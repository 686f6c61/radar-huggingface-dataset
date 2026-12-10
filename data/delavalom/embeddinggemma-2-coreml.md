# delavalom/embeddinggemma-2-coreml

## Resumen

EmbeddingGemma 2 para Core ML es una conversión no oficial del modelo de embeddings `google/embeddinggemma-2` de Google DeepMind, empaquetada como modelos multifunción de Core ML capaces de ejecutarse sobre la Apple Neural Engine. El modelo original proyecta texto e imágenes a un mismo espacio vectorial compartido de 768 dimensiones, lo que permite búsqueda cruzada entre modalidades (por ejemplo, encontrar fotos escribiendo palabras). Esta conversión, realizada por el usuario delavalom, mantiene únicamente las modalidades de texto e imagen; audio y vídeo no están convertidos.

El interés práctico del repositorio reside en que traslada un modelo de embeddings de alto rendimiento al entorno on-device de Apple, con un tamaño de descarga de entre 343 MB y 353 MB según el presupuesto de tokens de imagen, y con tiempos de inferencia de decenas de milisegundos por imagen en hardware móvil. La conversión se distribuye en dos variantes (`b70/` y `b280/`) que difieren en el número de tokens de imagen procesados, y cada una contiene las cuatro funciones de texto más las cinco funciones de imagen de su presupuesto.

La relevancia actual es doble: por un lado, permite construir aplicaciones de búsqueda semántica y recuperación multimodal completamente locales en iOS 18+ y macOS 15+, sin llamadas a servidores; por otro, demuestra un pipeline de compresión agresiva (int8 por canal en convoluciones, int4 por bloque en la tabla de embeddings) que conserva aproximadamente el 96 % de coincidencia en el top-10 respecto al modelo original a tamaño completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings multimodales (texto e imagen) convertido a Core ML; modelo base `google/embeddinggemma-2` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Texto: 16, 32, 64 o 128 tokens según función (`embed_text_16/_32/_64/_128`). Imagen: 60-70 tokens (presupuesto 70) o 256-280 tokens (presupuesto 280) |
| Tipos de cuantizacion | Variante `int8_table4`: pesos de convolución int8 por canal, tabla de embeddings int4 por bloque de 32, tablas y normalizaciones en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos derivados de `google/embeddinggemma-2`, con paso de la Gemma Prohibited Use Policy) |
| Formato de pesos | Core ML `.mlpackage` empaquetado en archivos `.aar` (Apple Archive con LZFSE); tokenizer en JSON |
| Dimension de embedding | 768 (float32, L2-normalizado) |
| Modalidades | Texto e imagen (audio y vídeo no convertidos) |
| Compatibilidad | iOS 18+ y macOS 15+; ejecución en `.cpuAndNeuralEngine` |
| Tamano de descarga | 343,2 MB (presupuesto 70) / 352,9 MB (presupuesto 280); descomprimido 435,0 / 454,9 MB |
| Repositorio | 1,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `google/embeddinggemma-2`, un modelo de embeddings de Google DeepMind que comparte un único espacio vectorial de 768 dimensiones para texto e imagen. La conversión reimplementa los pesos originales en PyTorch, los convierte a Core ML, los castea a FP16 y los comprime mediante cuantización int8 por canal en las convoluciones y una tabla de embeddings int4 por bloques de 32 elementos. Cada etapa del proceso fue verificada contra el modelo PyTorch original, según indica el autor.

El paquete Core ML se organiza en funciones de formas fijas: cuatro funciones de texto con longitudes de 16, 32, 64 y 128 tokens, y cinco funciones de imagen por presupuesto (orientaciones tall, portrait, square, landscape y wide). La variante `b70` procesa entre 60 y 70 tokens de imagen, mientras que `b280` procesa entre 256 y 280. Ambas variantes se obtuvieron dividiendo un único paquete de 14 funciones, y cada función produce exactamente los mismos bytes de salida que el paquete original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto con ventanas fijas de 16, 32, 64 o 128 tokens, con salida float32 de 768 dimensiones L2-normalizada.
- Generación de embeddings de imagen en cinco relaciones de aspecto, con dos presupuestos de tokens (70 y 280).
- Espacio vectorial compartido entre texto e imagen, lo que habilita búsqueda cruzada entre modalidades.
- Similitud semántica de frases (sentence-similarity) y recuperación de información.
- Soporte de embeddings Matryoshka, según las etiquetas del repositorio, lo que permite truncar la dimensión del vector.
- Ejecución on-device en Apple Neural Engine, CPU y GPU mediante Core ML.
- Integración con un paquete Swift que incluye descarga, verificación, tokenizer, preprocesado de imagen e índice vectorial en disco.
- No soporta tool calling, agentes, audio ni vídeo.

## Casos de uso

- Búsqueda de fotos por descripción textual en el carrete del iPhone: el usuario escribe una frase y la app calcula el embedding de texto con `embed_text_64` y lo compara contra los embeddings de imagen precalculados con `embed_image_70_*`, todo localmente con latencia de decenas de milisegundos por imagen.
- Indexación semántica de documentos en macOS: una aplicación de notas puede generar embeddings de fragmentos de hasta 128 tokens y almacenarlos en el índice vectorial en disco que proporciona el paquete Swift, permitiendo búsqueda por significado sin conexión.
- Clasificación y agrupación de imágenes en galerías: los embeddings de imagen permiten clustering por similitud visual y etiquetado automático de colecciones fotográficas en el dispositivo.
- Filtrado de contenido y moderación local: comparar embeddings de texto entrante contra un conjunto de referencia de contenido no deseado, manteniendo los datos del usuario en el dispositivo.
- Recomendación de contenido dentro de apps: calcular similitud entre el historial de lectura o visualización del usuario y nuevos elementos mediante embeddings de texto, sin enviar datos a servidores.
- Deduplicación de imágenes y detección de near-duplicates: comparar embeddings de imagen con el presupuesto `b280` para mayor fidelidad en la recuperación de imágenes casi idénticas.
- Asistentes de accesibilidad: describir o buscar imágenes mediante consultas de texto para usuarios con discapacidad visual, aprovechando la inferencia local y la ausencia de dependencia de red.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-10 con el modelo completo | 96 % | Sobre 200 textos y 200 imágenes |
| Tiempo de lectura por foto | 64 ms | Mediana de 1.000 fotos reales en iPhone 13 Pro Max |
| Tamano de descarga (presupuesto 70) | 343,2 MB | Archivo `.aar` comprimido |
| Tamano de descarga (presupuesto 280) | 352,9 MB | Archivo `.aar` comprimido |
| Umbral de compuerta s4 | 360 MB | Para la variante de mayor presupuesto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- Ejecución en Apple Neural Engine mediante Core ML; también compatible con CPU y GPU a través del framework, aunque el paquete está construido para `.cpuAndNeuralEngine`.
- Dispositivos compatibles: iPhone y iPad con iOS 18 o superior, y Mac con macOS 15 o superior.
- VRAM estimada: no disponible; el modelo está pensado para memoria unificada de dispositivos Apple, con un paquete descomprimido de 402,8 MB (presupuesto 70) o 422,8 MB (presupuesto 280).
- Cabe en cualquier dispositivo Apple que soporte iOS 18 o macOS 15, incluidos modelos de gama media; no requiere GPU dedicada.
- Despliegue mediante el paquete Swift `EmbeddingGemma` (descarga, verificación, tokenizer, preprocesado e índice vectorial) o directamente con Core ML.
- Latencia medida: 64 ms por imagen en iPhone 13 Pro Max. Throughput de texto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Despliegue |
|---|---|---|---|---|---|
| EmbeddingGemma 2 Core ML (este repo) | no disponible | 128 tokens texto; 70/280 tokens imagen | Texto e imagen | Apache 2.0 | Core ML, on-device Apple |
| google/embeddinggemma-2 (original) | no disponible | no disponible | Texto e imagen | Apache 2.0 | PyTorch, servidor o GPU |
| Otros modelos de embeddings on-device para Apple | no disponible | no disponible | no disponible | no disponible | Core ML |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Google; Gemma es una marca de Google LLC.
- Los vectores generados son cercanos a los del modelo original pero no idénticos, debido a la cuantización y al casteo a FP16.
- Solo texto e imagen; audio y vídeo no están soportados.
- Longitudes de contexto fijas y cortas (16 a 128 tokens para texto), lo que limita el tamaño de los fragmentos indexables.
- Sujeto a la Gemma Prohibited Use Policy del modelo original, que se hereda en esta conversión.
- El autor recomienda salvaguardas a nivel de aplicación (filtrado de recuperación, pruebas de equidad) según el caso de uso.
- Riesgo de sesgos y alucinaciones heredado del modelo base; no disponible información específica sobre sesgos conocidos.
- Idiomas soportados no declarados en la información disponible.
- Requiere iOS 18+ o macOS 15+, lo que excluye versiones anteriores del sistema operativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/delavalom/embeddinggemma-2-coreml
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Paquete Swift y código de conversión: https://github.com/Delavalom/embeddinggemma-coreml
- Fuentes de las métricas: https://github.com/Delavalom/embeddinggemma-coreml/blob/main/brand/NUMBERS.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
