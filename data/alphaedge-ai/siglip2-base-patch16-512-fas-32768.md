# alphaedge-ai/siglip2-base-patch16-512-fas-32768

## Resumen

`siglip2-base-patch16-512-fas-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai` y optimizada para persa (fa) mediante reducción del vocabulario. El proceso de trimming recorta el vocabulario del tokenizador de 256.000 a 32.768 tokens, lo que reduce el número de parámetros del modelo un 45,62 % (de 375.823.874 a 204.381.698) y el tamaño del repositorio a 0,8 GB. El modelo mantiene la arquitectura SigLIP 2 original (pares imagen-texto con pérdida sigmoidea) y se distribuye en formato safetensors, listo para su uso con `sentence-transformers` y el pipeline `zero-shot-image-classification`.

La relevancia práctica está en el despliegue en entornos con recursos limitados: al conservar el comportamiento del modelo original en persa con menos de la mitad de los parámetros, permite clasificación de imágenes zero-shot y búsqueda multimodal en persa con menor huella de memoria. La contrapartida es explícita en la model card: los tokens poco frecuentes en persa se han eliminado, por lo que el rendimiento en otros idiomas puede degradarse. No es un modelo generativo, sino un codificador de embeddings que produce representaciones conjuntas de imagen y texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer de doble torre) |
| Parámetros totales | 204.381.698 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings; no gestiona contexto de texto largo) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original) |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | zero-shot-image-classification |
| Biblioteca | sentence-transformers |
| Modelo base | google/siglip2-base-patch16-512 |
| Vocabulario | 32.768 tokens (original: 256.000) |
| Tamaño de parche | 16 |
| Resolución de imagen | 512 |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`, descrita en el paper arXiv:2502.14786. SigLIP 2 es una familia de codificadores visión-lenguaje de doble torre que emplea una pérdida sigmoidea sobre pares imagen-texto en lugar de la softmax contrastiva de CLIP, lo que permite entrenar con lotes más pequeños y mejora la comprensión semántica y las características densas. El modelo base está entrenado por Google con datos multilingües y soporta resolución de 512 píxeles con parches de 16.

El proceso de trimming aplicado por `alphaedge-ai` reduce el vocabulario del tokenizador a los 32.768 tokens más relevantes para persa. Según la model card, la minería se realizó sobre 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`. Al eliminar tokens del vocabulario, se recortan las filas correspondientes de la matriz de embeddings de texto, reduciendo el total de parámetros un 45,62 %. No se indica en la información disponible si hubo reentrenamiento adicional tras el trimming; la model card afirma que el modelo podado "debería comportarse de forma similar al original" en persa.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas candidatas en persa a una imagen sin entrenamiento específico.
- Similitud texto-imagen: genera embeddings conjuntos para búsqueda y recuperación multimodal.
- Codificación de imágenes y textos por separado mediante `SentenceTransformer.encode`.
- Cálculo de similitudes coseno entre embeddings de imagen y texto.
- Soporte multilingüe limitado a persa (los tokens de otros idiomas se eliminaron).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en persa: etiquetar fotos de catálogo con categorías en persa usando el pipeline `zero-shot-image-classification`, sin necesidad de entrenar un clasificador específico.
- Búsqueda multimodal en persa: indexar un corpus de imágenes y recuperarlas mediante consultas de texto en persa calculando similitudes entre embeddings.
- Moderación de contenido visual: filtrar imágenes que coincidan con descripciones de texto en persa (por ejemplo, contenido no deseado) en plataformas dirigidas a audiencia persa.
- Etiquetado de datos para entrenamiento: generar etiquetas preliminares en persa sobre grandes lotes de imágenes para acelerar la anotación humana.
- Sistemas de recomendación visual: calcular la afinidad entre descripciones de producto en persa y fotografías para ordenar resultados de búsqueda.
- Despliegue en dispositivos con recursos limitados: al ocupar 0,8 GB y 204 millones de parámetros, cabe en GPUs de consumo y en entornos edge donde el modelo original de 375 millones no sería viable.
- Filtrado de imágenes por relevancia temática: puntuar imágenes de un flujo de datos frente a una lista de temas en persa para descartar las irrelevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en fp32 según el lote y la resolución de imagen (0,8 GB de pesos en safetensors); en fp16 rondaría 0,4-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y GPUs integradas modernas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con 2 GB o más de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `sentence-transformers`, `transformers` (pipeline `zero-shot-image-classification`), y servidores de embeddings compatibles con sentence-transformers. No se indica soporte de GGUF, vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto / resolución |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-fas-32768 | 204.381.698 | 32.768 | Persa | Apache 2.0 | 512 px, parche 16 |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | Multilingüe | Apache 2.0 | 512 px, parche 16 |
| SigLIP 2 base (otras variantes podadas) | No disponible | No disponible | Según poda | Apache 2.0 | No disponible |

La comparativa principal es frente al modelo base original: el podado reduce parámetros y vocabulario un 45,62 % y un 87,20 % respectivamente, a cambio de perder cobertura multilingüe fuera del persa. No se dispone de datos de benchmarks para comparar el rendimiento numérico entre ambos.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del persa puede degradarse notablemente porque los tokens no frecuentes en persa se eliminaron del vocabulario.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de alucinación en el sentido de etiquetas incorrectas en clasificación zero-shot cuando las etiquetas candidatas no se ajustan al contenido visual.
- La model card no documenta sesgos específicos; al estar entrenado sobre datos multilingües de Google y podado con datos de FineWeb-2, pueden persistir sesgos del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minería.
- No se han publicado benchmarks que validen la afirmación de que el modelo podado mantiene el rendimiento del original en persa.
- El modelo tiene muy pocas descargas (28) y ningún like en el momento de la consulta, lo que indica una validación comunitaria escasa.
- No se indica soporte para cuantización GGUF ni para despliegue en motores de inferencia de alto rendimiento como vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-fas-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
