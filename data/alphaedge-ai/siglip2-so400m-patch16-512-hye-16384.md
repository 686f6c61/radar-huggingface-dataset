# alphaedge-ai/siglip2-so400m-patch16-512-hye-16384

## Resumen

`siglip2-so400m-patch16-512-hye-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512`, publicada por el usuario alphaedge-ai. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 tokens, seleccionados específicamente para el idioma armenio (código `hy`), lo que disminuye el número total de parámetros un 24,29 % (de 1.136.555.698 a 860.518.066) y reduce el repositorio a 3,4 GB.

La técnica de trimming consiste en eliminar del vocabulario los tokens poco frecuentes en el idioma objetivo, manteniendo las filas correspondientes de la matriz de embeddings. El resultado es un modelo con una huella de memoria notablemente menor, pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en armenio, con la contrapartida de que el rendimiento en otros idiomas puede degradarse.

Es relevante porque ejemplifica una estrategia práctica de compresión de modelos multimodales para idiomas de bajos recursos: en lugar de reentrenar, se recorta el vocabulario con 200.000 textos de minería del dataset `lbourdois/fineweb-2-trimming`. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje tipo transformer con atención sigmoide) |
| Parámetros totales | 860.518.066 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; ventana de texto no especificada en la información) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones derivadas no listadas) |
| Idiomas soportados | armenio (`hy`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-so400m-patch16-512`: un codificador de imágenes con parches de 16×16 píxeles a resolución 512, acoplado a un codificador de texto, entrenado con una función de pérdida sigmoide sobre pares imagen-texto. El tamaño "so400m" corresponde a la variante de aproximadamente 400 millones de parámetros del codificador visual.

La modificación respecto al original es exclusivamente de vocabulario: se pasó de 256.000 a 16.384 tokens (reducción del 93,60 %), seleccionados mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el idioma armenio. No se indica en la información disponible si hubo reentrenamiento adicional tras el recorte; la model card describe el proceso como trimming del vocabulario, lo que implica que los pesos restantes provienen del modelo base. No se detallan datos de RLHF, DPO ni innovaciones de decodificación, ya que el modelo no es generativo sino de representación.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en armenio.
- Generación de embeddings de imagen y de texto para cálculo de similitud texto-imagen.
- Búsqueda y recuperación multimodal (image-text retrieval) en armenio.
- Codificación de imágenes a resolución 512 con parches de 16×16.
- Integración con las librerías `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`.
- Soporte multilingüe limitado: el vocabulario recortado está optimizado para armenio, por lo que el rendimiento en otros idiomas no está garantizado.
- No dispone de generación de texto, tool calling, capacidades de agente ni modo de razonamiento, al ser un modelo de embeddings.

## Casos de uso

- Clasificación automática de imágenes en armenio: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en armenio para categorizar fotos sin necesidad de entrenamiento supervisado, aprovechando que el vocabulario recortado cubre el idioma objetivo.
- Búsqueda visual en catálogos: indexar embeddings de imágenes de producto y consultar con descripciones textuales en armenio mediante `sentence-transformers`, usando la similitud coseno entre embeddings.
- Moderación de contenido multimodal: comparar imágenes contra listas de etiquetas en armenio para detectar contenido no deseado en plataformas locales.
- Sistemas de recomendación visual: calcular similitud entre imágenes y textos de descripción en armenio para sugerir productos o contenidos relacionados.
- Organización de archivos fotográficos: etiquetar automáticamente grandes colecciones de imágenes con categorías en armenio, reduciendo el coste de memoria gracias al vocabulario de 16.384 tokens.
- Recuperación multimodal en aplicaciones de accesibilidad: asociar descripciones textuales en armenio a imágenes para sistemas de lectura o asistencia visual.
- Filtrado de datasets: usar el modelo para clasificar imágenes de conjuntos de datos en armenio antes de entrenar otros modelos, aprovechando su menor huella de memoria frente al SigLIP 2 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 860.518.066 parámetros en safetensors; en precisión completa (fp32) requeriría aproximadamente 3,4 GB de VRAM, y en fp16/bf16 alrededor de 1,7 GB, sin contar overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; GPU de datacenter como A100 o H100 no son necesarias para inferencia, aunque pueden usarse para procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores; también en GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y servidores de inferencia compatibles con modelos de embeddings; no se mencionan despliegues con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-hye-16384 | 860.518.066 | 16.384 | armenio | apache-2.0 | no disponible |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingüe | apache-2.0 | no disponible |
| SigLIP 2 base (otras variantes) | no disponible | no disponible | multilingüe | apache-2.0 | no disponible |

La comparativa principal es frente al modelo base: la versión recortada reduce parámetros un 24,29 % y vocabulario un 93,60 %, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado está optimizado para armenio; el rendimiento en otros idiomas puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en el idioma objetivo.
- No se han publicado benchmarks que validen la degradación real respecto al modelo original; la model card solo afirma que "debería rendir de forma similar" en armenio.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la clasificación zero-shot puede asignar etiquetas incorrectas si las etiquetas candidatas no están bien representadas en el vocabulario recortado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Google y del dataset de minería.
- El modelo no es generativo: no sirve para tareas de texto, razonamiento, código ni agentes.
- La información sobre longitud de contexto y cuantizaciones disponibles es limitada; verificar en el repositorio antes de desplegar en producción.
- El repositorio tiene 32 descargas y 0 likes, lo que indica poca validación comunitaria; se recomienda evaluar en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-hye-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
