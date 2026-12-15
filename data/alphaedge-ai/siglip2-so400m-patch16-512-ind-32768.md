# alphaedge-ai/siglip2-so400m-patch16-512-ind-32768

## Resumen

`siglip2-so400m-patch16-512-ind-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por el usuario `alphaedge-ai`. El modelo aplica una reducción de vocabulario de 256.000 a 32.768 tokens optimizada para el idioma indonesio, lo que reduce el tamaño del modelo en un 22,63% (de 1.136.555.698 a 879.392.434 parámetros) y disminuye la huella de memoria.

Se trata de un modelo SigLIP 2 de arquitectura transformer de doble torre (codificador de imagen y codificador de texto) con parches de 16x16 y resolución de entrada de 512 píxeles. No es un modelo generativo: está diseñado para tareas de clasificación de imágenes zero-shot y cálculo de similitud imagen-texto mediante embeddings. Su relevancia radica en que permite desplegar un codificador visión-lenguaje competitivo en entornos con recursos limitados para aplicaciones en indonesio, sacrificando cobertura multilingüe a cambio de eficiencia.

La reducción de vocabulario se realizó mediante la técnica de trimming documentada por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del indonesio. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con integración en `sentence-transformers` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (transformer de doble torre, codificador de imagen + codificador de texto) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,5 GB |
| Vocabulario | 32.768 tokens (reducido desde 256.000) |
| Resolucion de imagen | 512x512 (patch 16) |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un codificador visión-lenguaje de doble torre que proyecta imágenes y textos a un espacio de embeddings compartido mediante una función de pérdida sigmoidea (en lugar del contraste softmax de CLIP). La variante `so400m` corresponde a un tamaño de aproximadamente 400 millones de parámetros por torre en la versión original, con parches de 16x16 y entrada de 512 píxeles. SigLIP 2 incorpora mejoras sobre SigLIP original en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

El proceso de trimming aplicado por `alphaedge-ai` no reentrena el modelo desde cero: reduce el vocabulario del tokenizador y elimina las filas correspondientes de la matriz de embeddings de texto, conservando los tokens más frecuentes en indonesio según el corpus de minería de 200.000 textos de `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 87,20% más pequeño en vocabulario y un 22,63% más pequeño en parámetros totales. No se dispone de información sobre el proceso de entrenamiento original de SigLIP 2 en esta ficha (número de tokens, composición del dataset, uso de RLHF/DPO); dichos datos corresponden al modelo base de Google.

## Capacidades

- Clasificación de imágenes zero-shot: asigna una imagen a etiquetas candidatas en indonesio sin entrenamiento específico.
- Similitud imagen-texto: genera embeddings de imagen y de texto comparables para búsqueda y recuperación multimodal.
- Codificación de imágenes a 512x512 con parches de 16x16.
- Soporte de `sentence-transformers` para cálculo de similitudes por lotes.
- Integración con el pipeline `zero-shot-image-classification` de `transformers`.
- Capacidad multilingüe limitada: el vocabulario recortado está optimizado para indonesio, por lo que el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Moderación de contenido visual en indonesio: clasificar imágenes de usuario en categorías (violencia, desnudos, spam) mediante etiquetas candidatas en indonesio, aprovechando la reducción de memoria para desplegar en servidores modestos.
- Búsqueda multimodal en catálogos de e-commerce: indexar imágenes de productos y recuperarlas mediante consultas textuales en indonesio usando los embeddings de similitud imagen-texto.
- Organización automática de archivos fotográficos: etiquetar imágenes por contenido (paisajes, personas, comida) con etiquetas en indonesio para usuarios finales.
- Clasificación de imágenes médicas o agrícolas en regiones de Indonesia: zero-shot con etiquetas específicas del dominio sin necesidad de reentrenamiento, útil cuando no hay datasets etiquetados disponibles.
- Filtrado de imágenes en pipelines de datos: descartar o categorizar imágenes en corpus de entrenamiento para modelos de visión en indonesio, con menor coste de inferencia que el modelo original.
- Sistemas de recomendación visual: calcular similitud entre imágenes de usuario y catálogo de productos mediante embeddings, con latencia reducida gracias al menor tamaño del modelo.
- Detección de contenido no deseado en plataformas locales: clasificación rápida de imágenes con etiquetas en indonesio en entornos con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo "debería rendir de forma similar al original" con 32.768 tokens, pero no aporta métricas cuantitativas (ImageNet zero-shot, retrieval, etc.) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,5 GB en safetensors (aproximadamente 3,5 GB en fp32 o ~1,8 GB en fp16). Con cuantización a 8 bits podría reducirse a ~0,9 GB, aunque no se especifican formatos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son adecuadas.
- Cabe en GPU de consumo: sí, en GPUs consumer con 4 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: `transformers` (pipeline zero-shot-image-classification), `sentence-transformers`, y potencialmente `vLLM` no aplica (no es generativo); `llama.cpp` no aplica (no es GGUF); `TGI` no aplica (no es generativo). Para serving de embeddings se podría usar `text-embeddings-inference` o un servidor FastAPI propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto/Entrada |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-ind-32768 | 879.392.434 | 32.768 | indonesio | Apache 2.0 | 512x512 |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingüe | Apache 2.0 | 512x512 |
| google/siglip2-base-patch16-512 | no disponible en la informacion | no disponible | multilingüe | Apache 2.0 | 512x512 |
| CLIP ViT-L/14 (OpenAI) | ~428M | 49.152 | inglés | MIT (no confirmado) | 224x224 |

La comparativa principal es con el modelo base `google/siglip2-so400m-patch16-512`: el trimmed reduce parámetros un 22,63% y vocabulario un 87,20%, a cambio de perder cobertura multilingüe. Frente a CLIP ViT-L/14, SigLIP 2 ofrece mejor rendimiento en tareas de localización y características densas según el paper, aunque no se dispone de métricas comparativas en esta ficha.

## Limitaciones y advertencias

- El vocabulario recortado está optimizado para indonesio; el rendimiento en otros idiomas puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en el corpus de minería.
- No es un modelo generativo: no puede usarse para generación de texto, razonamiento, código ni agentes.
- Riesgo de alucinación en clasificación zero-shot: las etiquetas candidatas deben ser representativas; etiquetas mal formuladas o fuera de dominio pueden producir asignaciones incorrectas.
- Sesgos conocidos: hereda los sesgos del modelo base SigLIP 2 y del corpus de minería `fineweb-2-trimming`, no documentados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base de Google y del dataset de minería.
- Caveat para producción: la model card advierte explícitamente que "puede no rendir bien para otros idiomas"; no usar en aplicaciones multilingües sin validación previa.
- No se dispone de información sobre cuantización oficial ni benchmarks que validen el rendimiento tras el trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-ind-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
