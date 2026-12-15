# alphaedge-ai/siglip2-large-patch16-512-mya-32768

## Resumen

`siglip2-large-patch16-512-mya-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-large-patch16-512` de Google, publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens, seleccionados específicamente para el idioma birmano (código ISO `my`), lo que disminuye el número de parámetros en un 25,91% (de 882.313.218 a 653.723.650) y el tamaño en disco hasta 2,6 GB.

La operación de trimming elimina los tokens poco frecuentes en birmano del vocabulario del tokenizador y recorta las filas correspondientes de la matriz de embeddings, manteniendo intacta la arquitectura SigLIP 2. El resultado es un modelo de clasificación de imágenes zero-shot y de similitud texto-imagen más ligero, pensado para despliegues en producción donde el coste de memoria y el rendimiento en birmano son prioritarios.

Es relevante porque demuestra una técnica práctica de compresión de modelos multimodales sin reentrenamiento completo, aplicable a cualquier codificador con vocabulario multilingüe grande. El modelo se distribuye bajo licencia Apache 2.0 y se integra con las librerías `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer de doble torre) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; ventana de texto no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un codificador visión-lenguaje de doble torre con pérdida sigmoide (en lugar de softmax contrastivo), diseñado para tareas de clasificación zero-shot, recuperación texto-imagen y características densas. El modelo base `google/siglip2-large-patch16-512` emplea parches de 16x16 píxeles a resolución 512 y fue entrenado por Google con datos multilingües; la ficha del modelo recortado no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación de esta variante es el trimming: se usaron 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en birmano, se redujo el vocabulario de 256.000 a 32.768 tokens (una reducción del 87,20%) y se recortaron las filas correspondientes de la matriz de embeddings del tokenizador. No se realizó un reentrenamiento completo; el modelo conserva los pesos del codificador visual y del codificador de texto salvo por el recorte del vocabulario.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en birmano.
- Cálculo de similitud texto-imagen (embeddings conjuntos) para recuperación y búsqueda.
- Generación de embeddings de imagen y de texto compatibles para tareas de retrieval.
- Soporte de la pipeline `zero-shot-image-classification` de `transformers`.
- Integración con `sentence-transformers` para codificación y cálculo de similitudes.
- Capacidad multilingüe limitada: el vocabulario recortado está optimizado para birmano y puede degradarse en otros idiomas.
- No dispone de generación de texto, razonamiento, tool calling ni modo thinking; es un codificador, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en birmano: usar la pipeline `zero-shot-image-classification` con etiquetas candidatas en birmano para etiquetar imágenes de catálogo sin entrenamiento adicional.
- Búsqueda visual en aplicaciones birmanas: codificar imágenes y consultas de texto en birmano con `sentence-transformers` y recuperar los resultados más similares por similitud coseno.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas en birmano para filtrar contenido no deseado en plataformas locales.
- Organización de archivos fotográficos: generar embeddings de imágenes y agruparlas por similitud semántica con consultas en birmano.
- Sistemas de recomendación visual: calcular similitud entre imágenes de producto y descripciones textuales en birmano para sugerir artículos relacionados.
- Accesibilidad y descripción de imágenes: emparejar imágenes con etiquetas o descripciones breves en birmano en aplicaciones de asistencia visual.
- Despliegue en entornos con recursos limitados: al reducir el tamaño un 25,91% respecto al modelo original, es adecuado para servidores con GPU de gama media o inferencia en CPU con cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-2,6 GB en fp16/bf16 según el tamaño del repo (2,6 GB); menor con cuantización a 8 o 4 bits.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de alto rendimiento; RTX 4090, RTX 3090 o RTX 4080 para inferencia en producción.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060) en fp16; con cuantización puede caber en GPUs de 2-3 GB.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y servidores de inferencia compatibles con modelos de `transformers` como TGI o vLLM (este último con soporte limitado para codificadores de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-mya-32768` | 653.723.650 | no disponible | birmano | Apache 2.0 | Hugging Face |
| `google/siglip2-large-patch16-512` | 882.313.218 | no disponible | multilingüe | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` | no disponible | no disponible | multilingüe | Apache 2.0 | Hugging Face |

El modelo recortado es un 25,91% más pequeño que el original de Google y está especializado en birmano, mientras que el original mantiene cobertura multilingüe completa. Frente a la variante base de SigLIP 2, el modelo recortado ofrece un vocabulario más reducido y específico para birmano, con menor huella de memoria.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en birmano; el rendimiento en otros idiomas puede degradarse significativamente.
- No se han publicado benchmarks que validen la degradación exacta frente al modelo original.
- Riesgo de alucinación no aplica directamente (es un codificador, no generativo), pero las etiquetas zero-shot pueden ser incorrectas si el vocabulario recortado no cubre bien el dominio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base de Google.
- El modelo está optimizado para birmano; para otros idiomas conviene usar el modelo original `google/siglip2-large-patch16-512`.
- No se especifica la longitud de contexto del codificador de texto en la ficha; conviene consultar la documentación de SigLIP 2 para límites de tokens.
- El modelo fue creado en 2026 y tiene pocas descargas (29) y 0 likes; no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-mya-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
