# alphaedge-ai/siglip2-large-patch16-512-mar-16384

## Resumen

`siglip2-large-patch16-512-mar-16384` es una versión podada (trimmed) de `google/siglip2-large-patch16-512`, un codificador visión-lenguaje de tipo SigLIP 2 especializado en la tarea de clasificación de imágenes zero-shot y similitud texto-imagen. Lo publica el usuario `alphaedge-ai` y su peculiaridad principal es la reducción drástica del vocabulario: de 256.000 tokens a 16.384 tokens, lo que reduce el tamaño del modelo un 27,81 % (de 882.313.218 a 636.946.434 parámetros) y su huella en memoria.

La poda se ha realizado optimizando el vocabulario para el idioma maratí (código `mr`), usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para decidir qué tokens conservar. El resultado es un modelo mucho más ligero y adecuado para despliegue en entornos con recursos limitados cuando el caso de uso es exclusivamente en maratí, pero que pierde capacidad para otros idiomas al haber eliminado tokens poco frecuentes en el idioma elegido.

Es relevante ahora porque ejemplifica una técnica práctica de compresión de modelos multimodales (trimming de vocabulario) que permite reducir el coste de almacenamiento e inferencia sin reentrenar desde cero, manteniendo un rendimiento cercano al original en el idioma objetivo. La licencia es Apache 2.0 y el modelo se distribuye en formato safetensors bajo la librería `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer dual encoder) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; resolución de imagen 512×512 con patch 16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | maratí (mr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`: un codificador dual de visión y texto basado en transformers, con parches de 16×16 sobre imágenes de 512×512 píxeles. SigLIP 2 introduce mejoras sobre SigLIP original en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786. No se ha realizado un reentrenamiento completo; la modificación consiste en una poda de vocabulario (trimming) que elimina los tokens menos relevantes para el maratí.

El proceso de trimming utilizó 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar qué tokens del vocabulario original (256.000) son necesarios para el maratí, conservando 16.384. Esto reduce el vocabulario un 93,60 % y el número total de parámetros un 27,81 %. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas específicas más allá del propio método de trimming descrito en el blog de Hugging Face.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en maratí.
- Similitud texto-imagen (embeddings conjuntos) para búsqueda y recuperación multimodal.
- Generación de embeddings de imagen y de texto compatibles para tareas de recuperación.
- Capacidad multilingüe limitada al maratí (los tokens de otros idiomas fueron eliminados).
- No es un modelo generativo de texto; no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en maratí: etiquetar fotografías con categorías descritas en maratí usando la pipeline `zero-shot-image-classification`, útil para moderación de contenido o catalogación en plataformas dirigidas a ese idioma.
- Búsqueda multimodal en maratí: construir un índice de embeddings de imágenes y consultar con texto en maratí mediante similitud coseno, para motores de búsqueda visual en aplicaciones locales.
- Organización de archivos fotográficos: agrupar y etiquetar imágenes automáticamente con descripciones en maratí en un sistema de gestión documental.
- Moderación de contenido visual: detectar categorías no deseadas descritas en maratí en plataformas de contenido generado por usuarios.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones textuales en maratí para sugerir productos o contenidos.
- Accesibilidad: generar descripciones o etiquetas en maratí para imágenes en aplicaciones de lectura asistida, aprovechando el menor tamaño del modelo para despliegue en dispositivo.
- Prototipado rápido en entornos con recursos limitados: al ser un 27,81 % más pequeño que el original, cabe en GPUs de consumo y permite iterar sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp16 (636 M parámetros × 2 bytes) más overhead de activaciones; alrededor de 0,7 GB en int8 y 0,35 GB en int4.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en GPUs de gama media y baja (por ejemplo, GTX 1650, RTX 3050) e incluso en CPU con cuantización.
- Opciones de despliegue: `transformers` (pipeline zero-shot-image-classification), `sentence-transformers`, y exportación a ONNX; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tamaño repo |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-mar-16384 | 636.946.434 | 16.384 | maratí | apache-2.0 | 2,5 GB |
| google/siglip2-large-patch16-512 | 882.313.218 | 256.000 | multilingüe | apache-2.0 | no disponible |
| google/siglip2-base-patch16-512 | no disponible | no disponible | multilingüe | apache-2.0 | no disponible |

La comparativa principal es frente al modelo original: el trimmed reduce parámetros un 27,81 % y vocabulario un 93,60 %, a costa de perder cobertura multilingüe. Frente a la variante base de SigLIP 2, el trimmed large sigue siendo más grande pero está especializado en maratí.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para maratí; su rendimiento en otros idiomas puede degradarse notablemente al haberse eliminado tokens.
- Riesgo de alucinación en clasificación: al ser un modelo de similitud, puede asignar etiquetas incorrectas si las descripciones candidatas son ambiguas.
- No es un modelo generativo: no produce texto libre ni descripciones, solo puntuaciones de similitud o clasificaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de trimming.
- Caveat para producción: la poda de vocabulario puede afectar a la tokenización de términos maratí poco frecuentes; conviene validar con un conjunto de evaluación propio antes de desplegar.
- No se han publicado benchmarks que respalden el rendimiento real tras el trimming; la afirmación de "rendimiento similar al original" es del autor y no está verificada con métricas públicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-mar-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
