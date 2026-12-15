# alphaedge-ai/siglip2-base-patch16-512-sun-32768

## Resumen

`siglip2-base-patch16-512-sun-32768` es una versión podada (trimmed) del encoder visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens para optimizar el soporte del idioma sundanés (código ISO `su`), lo que se traduce en un 45,62% menos de parámetros (204.381.698 frente a 375.823.874) y un tamaño de repositorio de 0,8 GB.

El modelo mantiene la arquitectura SigLIP 2 de Google, un encoder multimodal de tipo transformer con atención sigmoidea, y se distribuye en formato `safetensors` bajo licencia Apache 2.0. Su tarea principal es la clasificación de imágenes zero-shot y la similitud texto-imagen mediante embeddings, tal como indica su pipeline `zero-shot-image-classification` y su integración con `sentence-transformers`.

La relevancia de esta versión radica en el ahorro de memoria y cómputo para despliegues centrados en sundanés, a costa de un rendimiento potencialmente degradado en otros idiomas, ya que los tokens poco frecuentes en la lengua objetivo se han eliminado del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (transformer multimodal visión-lenguaje con atención sigmoidea) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sundanés (`su`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`, un encoder visión-lenguaje que combina un codificador de imágenes con patch size de 16 píxeles y resolución de 512, y un codificador de texto, entrenados con una función de pérdida sigmoidea en lugar del contraste softmax clásico. El modelo base fue desarrollado por Google y presentado en el artículo arXiv 2502.14786.

Esta versión concreta no se ha reentrenado desde cero: es el resultado de aplicar el método de trimming descrito en el blog de Hugging Face, que reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens (una reducción del 87,20%). El proceso de minería utilizó 102.316 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación de imágenes zero-shot: permite etiquetar imágenes con etiquetas candidatas arbitrarias en sundanés.
- Similitud texto-imagen: genera embeddings de imágenes y textos para calcular similitudes coseno.
- Integración con `sentence-transformers` para pipelines de recuperación multimodal.
- Integración con `transformers` mediante el pipeline `zero-shot-image-classification`.
- Capacidades multilingües limitadas al sundanés; el resto de idiomas puede degradarse por la poda del vocabulario.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes en sundanés: el modelo puede etiquetar fotografías con categorías escritas en sundanés, útil para sistemas de organización de contenido local.
- Búsqueda multimodal en sundanés: mediante embeddings texto-imagen, se puede implementar un buscador que relacione consultas en sundanés con imágenes de un catálogo.
- Moderación de contenido visual con etiquetas locales: permite filtrar imágenes usando etiquetas candidatas en sundanés, aprovechando el menor consumo de memoria del modelo podado.
- Sistemas de recomendación visual: calcular similitudes entre imágenes y descripciones en sundanés para sugerir contenido relacionado.
- Etiquetado de datasets para investigación lingüística: clasificar imágenes con categorías en sundanés para construir corpus anotados.
- Despliegue en entornos con recursos limitados: su tamaño reducido (0,8 GB) facilita la inferencia en infraestructura modesta para tareas de clasificación zero-shot.
- Clasificación de imágenes en aplicaciones móviles o de borde con soporte para sundanés, donde el ahorro de parámetros es crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 204 millones de parámetros en precisión completa (fp32) se estiman aproximadamente 0,8 GB de pesos, más memoria para activaciones y procesamiento de imágenes a 512 píxeles.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100 o H100 para despliegues de mayor escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre, aunque no se especifica oficialmente.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-sun-32768` | 204.381.698 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` | 375.823.874 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras versiones trimmed de SigLIP 2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa principal es frente al modelo base original: esta versión podada reduce parámetros en un 45,62% y vocabulario en un 87,20%, a cambio de especializarse en sundanés.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del sundanés puede degradarse significativamente, ya que se eliminaron tokens del vocabulario.
- Riesgo de alucinación en clasificación: las etiquetas candidatas deben estar en sundanés para obtener resultados fiables.
- Sesgos conocidos: no disponibles; hereda los posibles sesgos del modelo base y del dataset de minería.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base.
- Caveat para producción: no se han publicado benchmarks que validen el rendimiento tras la poda; se recomienda evaluar en el caso de uso concreto antes de desplegar.
- La longitud de contexto y los tipos de cuantización no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-sun-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo SigLIP 2: https://arxiv.org/abs/2502.14786
