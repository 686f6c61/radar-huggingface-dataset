# LocalMode-AI/paraphrase-multilingual-MiniLM-L12-v2-compact

## Resumen

`paraphrase-multilingual-MiniLM-L12-v2-compact` es una versión compacta del modelo de embeddings de frases `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, publicada por LocalMode-AI bajo licencia Apache 2.0. Se trata de un modelo BERT de 12 capas y 384 dimensiones de salida, con 63,3 millones de parámetros de pesos completos, pensado para comparar frases cortas por su significado tanto dentro de un mismo idioma como entre idiomas distintos.

Su valor diferencial es el tamaño de descarga: el paquete de 8 bits para navegador ocupa 49,9 MB (46,0 MB de modelo y 3,9 MB de tokenizador), frente a los 135,4 MB de la build estándar de 8 bits. Esa reducción se consigue sin apenas pérdida de calidad: la caída media respecto al modelo original es de 0,6 puntos como máximo en las métricas publicadas, y el mayor descenso en un solo idioma es de 1,5 puntos.

Está empaquetado para ejecutarse en el navegador mediante Transformers.js sobre WebAssembly y WebGPU, lo que lo hace relevante para aplicaciones web que necesitan cálculo de similitud semántica en local, sin enviar texto a un servidor. El modelo original deriva del paper arXiv:1908.10084 (Sentence-BERT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) de 12 capas, 384 dimensiones de embedding |
| Parametros totales | 63.306.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (los tokens posteriores se ignoran) |
| Tipos de cuantizacion | 8 bits (ONNX) para navegador; pesos en precision completa (253 MB) para Sentence Transformers |
| Idiomas soportados | en, es, fr, de, pt, it, ru, ar, hi, zh, ja, ko (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo es un BERT de 12 capas con normalización de capas y pooling por media sobre los tokens de salida, que produce vectores de 384 dimensiones. No se emplean prefijos de tipo `query:` o `passage:`: el texto se pasa tal cual. El autor empaqueta los pesos cuantizados a 8 bits en ONNX para su uso con Transformers.js y LocalMode, y mantiene los pesos originales en precisión completa (253 MB) para la ruta de Sentence Transformers en Python.

No se detalla en la información disponible la composición del corpus de entrenamiento ni si hubo etapas de ajuste fino específicas. El modelo base, `paraphrase-multilingual-MiniLM-L12-v2`, procede de la familia Sentence Transformers entrenada sobre datos multilingües de paráfrasis; la versión compacta es una cuantización de ese modelo, no un entrenamiento nuevo. La comparación con el original en los benchmarks indica que la cuantización preserva prácticamente intactas las capacidades de similitud semántica.

## Capacidades

- Generación de embeddings de frases y textos cortos de 384 dimensiones, con normalización opcional de vectores.
- Similitud semántica y detección de paráfrasis, tanto en un mismo idioma como entre idiomas (por ejemplo, inglés con español, o inglés con japonés).
- Compatibilidad con índices existentes creados con el modelo original: los vectores son comparables usando similitud coseno, aunque el original no normaliza por defecto.
- Ejecución en el navegador mediante Transformers.js sobre WebAssembly y WebGPU, sin backend de servidor.
- Integración con la librería LocalMode (`@localmode/core` y `@localmode/transformers`) en modo cuantizado.
- Soporte de 12 idiomas: inglés, español, francés, alemán, portugués, italiano, ruso, árabe, hindi, chino, japonés y coreano.
- No incluye generación de texto, tool calling, agentes ni capacidades multimodales: es un modelo exclusivamente de extracción de features.

## Casos de uso

- **Búsqueda semántica en una web estática**: integrar el modelo vía Transformers.js para embeber consultas y documentos en el cliente, permitiendo búsqueda por significado sin que el texto salga del navegador. Adecuado porque el paquete de 50 MB se descarga en una visita y funciona en WebAssembly.
- **Sistema de preguntas frecuentes multilingüe**: incrustar preguntas de usuario y compararlas con una lista de preguntas frecuentes en cualquiera de los 12 idiomas soportados mediante similitud coseno. El ejemplo de la model card (la pregunta en español obtiene ~0,92 frente a la inglesa equivalente y ~0,32 frente a una pregunta sobre pasaportes) ilustra este uso.
- **Clasificación de opiniones o tickets por similitud con prototipos**: calcular el embedding de cada mensaje y asignarlo a la categoría cuyo vector prototipo presenta mayor similitud. El coste de inferencia es bajo (22 ms por texto en Chromium con WebAssembly) y no requiere GPU.
- **Deduplicación de documentos o entradas de CRM**: agrupar registros que describen el mismo objeto en distintos idiomas, comparando vectores con un umbral de similitud. La cercanía de embeddings al original permite reutilizar índices ya construidos con el modelo base.
- **Recomendación de contenido relacionado**: para sitios de artículos o catálogos, embeber títulos o descripciones cortas y mostrar elementos similares. El límite de 128 tokens encaja con títulos y resúmenes breves.
- **Reranking ligero en pipelines de recuperación híbrida**: usar el modelo para reordenar los primeros resultados de una búsqueda léxica (BM25) según similitud semántica, con un coste de cómputo mínimo en cliente. Para esta tarea es relevante tener en cuenta que el autor recomienda `multilingual-e5-small-compact` cuando el objetivo principal es la búsqueda documental.
- **Detección de paráfrasis en herramientas de edición**: comparar una frase reescrita con la original en el editor y señalar cuándo el significado cambia, todo en el navegador y sin llamada a servidor.

## Benchmarks y rendimiento

Correlación de Spearman con valoraciones humanas (0 a 100, más alto mejor), promediada sobre pares de idiomas:

| Benchmark | Original | Este modelo | Build 8 bits habitual | multilingual-e5-small-compact |
|---|---|---|---|---|
| STS17, entre idiomas, 5 pares | 81,8 | 81,5 | 81,7 | 69,7 |
| STS17, mismo idioma, 4 idiomas | 82,2 | 81,8 | 81,8 | 80,1 |
| STS benchmark, 8 idiomas | 80,6 | 80,3 | 80,3 | 78,7 |
| JSTS, japonés | 77,8 | 77,7 | 77,5 | 78,6 |
| IndicCrosslingualSTS, inglés con hindi | 48,4 | 47,8 | 47,7 | 55,2 |
| STS22, artículos de noticias, 13 conjuntos | 58,5 | 57,5 | 57,9 | 65,2 |

nDCG@10 (0 a 100, más alto mejor), promediado sobre idiomas:

| Benchmark | Original | Este modelo | Build 8 bits habitual | multilingual-e5-small-compact |
|---|---|---|---|---|
| NanoBEIR, 5 datasets, 9 idiomas | 41,3 | 41,0 | 41,1 | 56,6 |
| MIRACL reranking, 10 idiomas | 47,3 | 47,4 | 48,0 | 67,6 |
| NanoBEIR, 5 otros datasets, 9 idiomas | 36,6 | 36,1 | 36,3 | 52,8 |
| MIRACL reranking, otras consultas, 10 idiomas | 47,2 | 47,8 | 48,1 | 69,9 |

La caída media frente al original es de 0,6 puntos como máximo; la mayor caída para un idioma concreto en cualquier fila es de 1,5 puntos. Con un índice creado por el original, las consultas con este modelo en Chromium cambiaron la puntuación media en 0,7 puntos como máximo y redujeron un idioma concreto en 1,8 puntos como máximo.

## Requisitos de hardware

- **VRAM**: el modelo de 8 bits ocupa 46,0 MB (más 3,9 MB de tokenizador); la versión en precisión completa ocupa 253 MB. Cabe holgadamente en cualquier GPU moderna y en memoria de CPU.
- **GPU**: no requiere GPU dedicada. Funciona en CPU con WebAssembly y en GPU vía WebGPU (en navegadores compatibles); también en cualquier GPU para servidores (A100, H100, RTX 4090, etc.) mediante Sentence Transformers o Text Embeddings Inference.
- **Consumer GPU**: cabe en cualquier GPU de consumo; la ejecución en WebAssembly en CPU ya ofrece latencias de decenas de milisegundos.
- **Despliegue**: Transformers.js (navegador, WebAssembly o WebGPU), LocalMode, Sentence Transformers (Python), Text Embeddings Inference (el repositorio incluye el tag `text-embeddings-inference` y `endpoints_compatible` para Hugging Face Inference Endpoints).
- **Latencia**: tiempo mediano para embeber un texto corto en un Mac con Apple silicon, un texto cada vez: Chromium 149 con WebAssembly 22 ms y con WebGPU 53 ms; WebKit 26.5 con WebAssembly 48 ms; Firefox 151 con WebAssembly 211 ms. La build de 8 bits estándar rinde a una velocidad comparable, de modo que la ganancia está en el tamaño de descarga, no en el tiempo por texto. Para textos cortos embebidos de uno en uno, WebAssembly fue más rápido que WebGPU en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `paraphrase-multilingual-MiniLM-L12-v2-compact` (este) | 63,3 M | 128 tokens | 12 | Apache 2.0 | Transformers.js, LocalMode, Sentence Transformers |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (original) | no disponible (familia MiniLM-L12) | 128 tokens | 50+ según la model card del original; no disponible el dato exacto | Apache 2.0 | Sentence Transformers, Transformers |
| `multilingual-e5-small-compact` | no disponible | no disponible | no disponible | Apache 2.0 | LocalMode, Transformers.js |
| `multilingual-e5-small` | no disponible | no disponible | no disponible | Apache 2.0 (según la familia e5) | Transformers, Sentence Transformers |

Diferencias clave: el compacto reproduce la calidad del original (≤ 0,6 puntos de caída media) con un paquete de 49,9 MB frente a 135,4 MB de la build 8 bits habitual. Frente a `multilingual-e5-small-compact`, el compacto de MiniLM es mejor en similitud de frases cortas (STS17 entre idiomas: 81,5 frente a 69,7; STS benchmark: 80,3 frente a 78,7), mientras que e5 es notablemente mejor en recuperación documental (NanoBEIR: 56,6 frente a 41,0; MIRACL reranking: 67,6 frente a 47,4) y en inglés con hindi (55,2 frente a 47,8) y noticias (65,2 frente a 57,5).

## Limitaciones y advertencias

- **No usarlo con idiomas fuera de los 12 soportados**: el rendimiento cae drásticamente. En MIRACL reranking con 50 consultas por idioma, el original obtiene nDCG@10 de 13,5 en telugu y 13,0 en bengalí, y este modelo baja a 2,8 y 1,0 respectivamente; en tailandés, el original obtiene 46,7 (no se proporciona el valor de este modelo). Para cualquier otro idioma, el autor recomienda usar el modelo original.
- **Ventana de 128 tokens**: el modelo lee solo los primeros 128 tokens, aproximadamente 75 a 100 palabras en inglés, e ignora el resto. No es adecuado para documentos largos sin trocear.
- **No es un modelo de búsqueda documental óptimo**: el propio autor recomienda `multilingual-e5-small-compact` si el objetivo es recuperación de documentos (57 frente a 41 puntos en NanoBEIR).
- **Normalización de vectores**: el original no normaliza por defecto; si se compara con un índice creado por el original, hay que usar similitud coseno o normalizar el índice previamente.
- **Débil en inglés con hindi y en noticias**: en IndicCrosslingualSTS obtiene 47,8 y en STS22 57,5, valores bajos también en el original (48,4 y 58,5).
- **Licencia Apache 2.0**: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no impone restricciones adicionales conocidas.
- **Evaluaciones en condiciones de navegador**: las puntuaciones de 8 bits se obtuvieron en Python con los kernels Arm "extra-accurate" de ONNX Runtime desactivados, porque los navegadores no los tienen; Chromium ofrece el mismo resultado. Las cifras de latencia son de un Mac con Apple silicon y no representan todos los dispositivos.

## Enlaces

- Hugging Face: https://huggingface.co/LocalMode-AI/paraphrase-multilingual-MiniLM-L12-v2-compact
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Modelo recomendado para búsqueda: https://huggingface.co/LocalMode-AI/multilingual-e5-small-compact
- LocalMode: https://localmode.dev
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
