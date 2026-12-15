# alphaedge-ai/siglip2-giant-opt-patch16-384-mkd-32768

## Resumen

`siglip2-giant-opt-patch16-384-mkd-32768` es una versión recortada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google, publicada por alphaedge-ai y optimizada para el idioma macedonio mediante reducción del vocabulario. El modelo original cuenta con 256.000 tokens en su vocabulario; esta variante lo reduce a 32.768 tokens (una reducción del 87,20 %), lo que se traduce en un 13,74 % menos de parámetros totales (1.614.722.162 frente a 1.871.885.426) y un peso en disco de 6,5 GB en formato safetensors.

El modelo resuelve tareas de clasificación de imágenes zero-shot y similitud texto-imagen, y se distribuye a través de las librerías `sentence-transformers` y `transformers`. Su relevancia radica en que demuestra el método de trimming aplicado a un modelo multimodal grande: mantiene el comportamiento del original para el idioma seleccionado con una huella de memoria notablemente menor, lo que facilita su despliegue en entornos con recursos limitados.

Es importante señalar que el recorte del vocabulario está orientado exclusivamente al macedonio, por lo que el rendimiento en otros idiomas puede degradarse significativamente al haberse eliminado tokens poco frecuentes en la selección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch size 16, resolución 384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como `base_model:quantized`) |
| Idiomas soportados | macedonio (mk) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 6,5 GB, 31 descargas, 0 likes, creado el 2026-06-05 y actualizado el 2026-12-14. Pipeline: `zero-shot-image-classification`. Región declarada: eu.

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-giant-opt-patch16-384`, un codificador visión-lenguaje de la familia SigLIP 2 (arXiv:2502.14786) con patch size 16 y resolución de entrada 384. SigLIP 2 combina un codificador de imágenes y un codificador de texto entrenados con una función de pérdida sigmoidea, orientada a mejorar la comprensión semántica, la localización y las características densas en comparación con SigLIP original.

La modificación principal de esta variante es el trimming del vocabulario: se redujo de 256.000 a 32.768 tokens, un 87,20 % menos. El proceso de minería de tokens se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los tokens relevantes para el macedonio. El resultado es un modelo un 13,74 % más pequeño en parámetros. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas candidatas a una imagen mediante similitud texto-imagen.
- Similitud texto-imagen: genera embeddings de imágenes y de textos para calcular similitudes (vía `sentence-transformers`).
- Codificación multimodal: produce representaciones conjuntas de imagen y texto.
- Capacidad multilingüe limitada al macedonio tras el recorte del vocabulario.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión generativa, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación automática de imágenes en macedonio: el modelo permite etiquetar imágenes con categorías definidas en macedonio sin necesidad de entrenamiento adicional, usando el pipeline `zero-shot-image-classification`.
- Búsqueda semántica de imágenes: generar embeddings de imágenes y consultas textuales en macedonio para construir un motor de búsqueda por similitud.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas en macedonio para filtrar contenido en plataformas locales.
- Organización de archivos multimedia: etiquetar automáticamente bibliotecas de imágenes con descripciones en macedonio para facilitar su gestión.
- Sistemas de recomendación visual: calcular similitudes entre imágenes y descripciones textuales para sugerir contenido relacionado.
- Análisis de catálogos de productos: clasificar imágenes de productos con etiquetas en macedonio en comercio electrónico.
- Investigación en visión-lenguaje: servir como modelo de referencia compacto para experimentos de embeddings multimodales en macedonio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo recortado "debería comportarse de forma similar al original" para el idioma seleccionado, pero no aporta métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 6,5 GB en safetensors; en precisión completa (fp32) los 1.614 millones de parámetros ocuparían aproximadamente 6,5 GB, y en fp16/bf16 alrededor de 3,2 GB. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs con al menos 8 GB de VRAM en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en fp16 (no confirmado por el autor).
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-mkd-32768 | 1.614.722.162 | 32.768 | no disponible | apache-2.0 | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | no disponible | apache-2.0 | Hugging Face |
| Otros modelos SigLIP 2 de Google | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

El modelo base es la referencia directa; esta variante reduce parámetros y vocabulario a cambio de especializarse en macedonio. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El recorte del vocabulario está optimizado solo para macedonio; el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un codificador multimodal, los sesgos heredados del modelo base no están documentados en esta ficha.
- No se documentan métricas de rendimiento que confirmen la equivalencia con el modelo original.
- Licencia Apache 2.0: permite uso comercial con las condiciones estándar de la licencia.
- Al ser una versión derivada y cuantizada/recortada, conviene validar el comportamiento en producción antes de sustituir al modelo base.
- No se dispone de información sobre longitud de contexto ni sobre el proceso de cuantización aplicado.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-mkd-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
