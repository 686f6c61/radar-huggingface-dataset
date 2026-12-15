# alphaedge-ai/siglip2-large-patch16-512-dan-32768

## Resumen

`siglip2-large-patch16-512-dan-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-large-patch16-512`, adaptada al danés mediante reducción del vocabulario. Lo publica `alphaedge-ai` y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y soporte para `sentence-transformers`. El objetivo es reducir la huella de memoria del modelo eliminando los tokens del vocabulario que no se usan habitualmente en danés, pasando de 256.000 a 32.768 tokens.

La reducción de vocabulario es del 87,20%, lo que se traduce en un modelo un 25,91% más pequeño (653.723.650 parámetros frente a 882.313.218 del original). El modelo conserva la arquitectura SigLIP 2 con parches de 16x16 y resolución de 512 píxeles, y está pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en danés. Es relevante porque permite desplegar un codificador visión-lenguaje grande en entornos con memoria limitada sin renunciar a la calidad del original en el idioma objetivo.

El recorte se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del danés. El modelo advierte explícitamente de que su rendimiento puede degradarse en otros idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer con parches de 16x16 y resolución 512) |
| Parámetros totales | 653.723.650 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión-lenguaje, no generativo de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | danés (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-large-patch16-512`, un codificador visión-lenguaje de la familia SigLIP 2 descrita en el paper arXiv:2502.14786. SigLIP 2 emplea una arquitectura de doble torre (imagen y texto) entrenada con una función de pérdida sigmoidea, orientada a comprensión semántica, localización y características densas. El modelo base tiene 882.313.218 parámetros y un vocabulario de 256.000 tokens.

La adaptación al danés consiste en un trimming de vocabulario: se analizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens son relevantes en danés y se eliminaron los demás, reduciendo el vocabulario a 32.768 tokens. No se indica que se haya realizado un reentrenamiento adicional del modelo tras el recorte; la model card afirma que el modelo recortado "debería comportarse de forma similar al original" en el idioma objetivo.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas candidatas en danés a una imagen y obtener puntuaciones de probabilidad.
- Similitud texto-imagen: genera embeddings de imágenes y de textos en un espacio compartido para calcular similitudes.
- Codificación de imágenes a resolución 512 con parches de 16x16.
- Búsqueda multimodal y recuperación imagen-texto en danés.
- No es un modelo generativo de texto: no soporta generación, tool calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada: el vocabulario recortado está optimizado para danés y puede degradarse en otros idiomas.

## Casos de uso

- Clasificación automática de imágenes en catálogos daneses: el modelo permite etiquetar productos o fotografías con categorías en danés sin entrenamiento específico, usando clasificación zero-shot.
- Búsqueda visual en comercio electrónico: generar embeddings de imágenes de producto y de descripciones en danés para recuperar artículos relevantes mediante similitud coseno.
- Moderación de contenido visual: clasificar imágenes frente a etiquetas candidatas en danés para detectar categorías no deseadas en plataformas locales.
- Organización de archivos fotográficos: agrupar y etiquetar imágenes por contenido usando etiquetas en danés generadas por el propio sistema.
- Accesibilidad y descripción de imágenes: emparejar imágenes con descripciones textuales en danés para sistemas de asistencia.
- Detección de contenido en redes sociales: clasificar publicaciones visuales en danés con etiquetas predefinidas para análisis de tendencias.
- Despliegue en entornos con memoria limitada: al ser un 25,91% más pequeño que el original, es adecuado para servidores con GPU de gama media que necesitan un codificador visión-lenguaje en danés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 653,7 millones de parámetros en precisión completa (fp32) se estiman aproximadamente 2,6 GB de pesos, y en fp16/bf16 alrededor de 1,3 GB, más el overhead de activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño de pesos (aproximadamente 1,3-2,6 GB según precisión), aunque no se detallan modelos concretos.
- Opciones de despliegue: `sentence-transformers` y `transformers` (pipeline `zero-shot-image-classification`), según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-dan-32768` | 653.723.650 | 32.768 | danés | Apache 2.0 |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | multilingüe | Apache 2.0 |
| Otros modelos SigLIP 2 recortados | no disponible | no disponible | no disponible | no disponible |

El modelo recortado reduce el tamaño un 25,91% y el vocabulario un 87,20% respecto al original, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento puede degradarse en idiomas distintos del danés, ya que se eliminaron tokens no habituales en el idioma objetivo.
- No es un modelo generativo: no sirve para generación de texto, razonamiento ni agentes.
- No se han publicado benchmarks que validen la degradación o la equivalencia de rendimiento frente al original.
- Riesgo de sesgos heredados del modelo base `google/siglip2-large-patch16-512` y de los datos de entrenamiento originales; no se detallan en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de trimming.
- El modelo tiene muy pocas descargas (23) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-dan-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
