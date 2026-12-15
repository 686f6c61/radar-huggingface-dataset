# alphaedge-ai/siglip2-so400m-patch16-512-san-32768

## Resumen

`siglip2-so400m-patch16-512-san-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo original pertenece a la familia SigLIP 2, que combina un codificador de imágenes ViT con un codificador de texto para tareas de similitud imagen-texto y clasificación zero-shot. Esta variante aplica la técnica de trimming de vocabulario para reducir el tokenizador de 256.000 a 32.768 tokens, orientándolo al sánscrito (código ISO `sa`).

El resultado es un modelo un 22,63% más pequeño en parámetros (879.392.434 frente a 1.136.555.698) y con una huella de memoria notablemente inferior, manteniendo la arquitectura y el pipeline de `zero-shot-image-classification`. Es relevante para despliegues en entornos con recursos limitados que operen exclusivamente con texto en sánscrito, ya que elimina del vocabulario los tokens poco frecuentes en ese idioma.

Al tratarse de una poda de vocabulario y no de un reentrenamiento completo, el rendimiento en sánscrito debería ser cercano al del modelo base, pero el modelo pierde cobertura multilingüe: los tokens eliminados no están disponibles para otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador de visión ViT + codificador de texto), patch 16, resolución 512 |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sánscrito (`sa`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-so400m-patch16-512`: un codificador de imágenes basado en Vision Transformer con parches de 16x16 a resolución 512, emparejado con un codificador de texto, entrenado con una función de pérdida sigmoidea sobre pares imagen-texto. SigLIP 2 introduce mejoras en comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

Esta variante no se ha reentrenado desde cero: se ha obtenido mediante trimming de vocabulario, una técnica que elimina los tokens del tokenizador menos relevantes para el idioma objetivo y recorta las filas correspondientes de la matriz de embeddings. El proceso de minería utilizó 14.725 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens conservar. La reducción de vocabulario es del 87,20% (de 256.000 a 32.768 tokens), lo que se traduce en una reducción del 22,63% en el número total de parámetros.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en sánscrito.
- Similitud imagen-texto (embeddings conjuntos) mediante `sentence-transformers`.
- Generación de embeddings de imagen y de texto por separado para búsqueda o recuperación.
- Procesamiento de imágenes a resolución 512 con parches de 16x16.
- Soporte de texto únicamente en sánscrito tras el trimming.
- Integración con la librería `sentence-transformers` y con el pipeline `zero-shot-image-classification` de `transformers`.
- No es un modelo generativo: no produce texto ni mantiene conversaciones.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en sánscrito: el pipeline `zero-shot-image-classification` permite asignar a una imagen la etiqueta candidata más probable sin entrenamiento adicional, usando vocabulario sánscrito.
- Recuperación multimodal en colecciones documentales en sánscrito: generar embeddings de imágenes y de textos en sánscrito para construir un índice de búsqueda por similitud coseno.
- Catalogación de patrimonio cultural: etiquetar fotografías de manuscritos, esculturas o artefactos con categorías en sánscrito reduciendo el coste de memoria respecto al modelo base.
- Sistemas de filtrado y moderación de imágenes con taxonomías en sánscrito, aprovechando la inferencia zero-shot sin reentrenamiento.
- Investigación en visión-lenguaje para lenguas clásicas: servir como punto de partida para experimentos de alineación imagen-texto en sánscrito con un modelo más ligero.
- Despliegue en entornos con VRAM limitada: al reducir parámetros un 22,63%, el modelo cabe en GPUs donde la versión completa de 1.136 millones de parámetros no sería viable.
- Prototipado rápido de aplicaciones de similitud imagen-texto en sánscrito con `sentence-transformers`, sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 879 millones de parámetros en fp32 se situaría en torno a 3,5 GB solo de pesos, y en fp16/bf16 alrededor de 1,8 GB, más el overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, GPUs consumer de gama media-alta (por ejemplo, RTX 3090, RTX 4090) y GPUs de datacenter (A100, H100) son opciones razonables, aunque el autor no especifica requisitos.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 8 GB o más de VRAM en precisión reducida, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: `sentence-transformers` y el pipeline de `transformers` (`zero-shot-image-classification`), según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-san-32768` | 879.392.434 | 32.768 | sánscrito | apache-2.0 | Versión trimmed |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingüe | no disponible en la información | Modelo base original |
| Otros modelos SigLIP 2 | no disponible | no disponible | no disponible | no disponible | Alternativas de la misma familia no detalladas |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El trimming elimina tokens no frecuentes en sánscrito: el modelo puede degradarse en otros idiomas y no debe usarse como codificador multilingüe general.
- No es un modelo generativo; no sirve para generación de texto, razonamiento ni conversación.
- Riesgo de alucinación no aplicable en el sentido habitual, pero la clasificación zero-shot puede producir etiquetas incorrectas con alta confianza si las etiquetas candidatas no se ajustan al dominio.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de minería (`lbourdois/fineweb-2-trimming`) antes de producción.
- El modelo tiene pocas descargas (26) y ningún like en el momento de la consulta: no hay evidencia comunitaria de validación en producción.
- No se han publicado benchmarks que confirmen que el rendimiento en sánscrito sea equivalente al del modelo base, pese a la afirmación de la model card.
- La longitud de contexto y los tipos de cuantización no están documentados, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-san-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
