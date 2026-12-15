# alphaedge-ai/siglip2-so400m-patch16-512-hun-16384

## Resumen

`siglip2-so400m-patch16-512-hun-16384` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 tokens seleccionados para húngaro, lo que recorta el tamaño total de 1.136.555.698 a 860.518.066 parámetros (un 24,29% menos) y reduce el repositorio a 3,4 GB en formato safetensors.

La poda se realizó con el método de trimming descrito por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en húngaro. El resultado es un modelo de clasificación de imágenes zero-shot y de similitud texto-imagen con una huella de memoria notablemente menor, pensado para despliegues en húngaro donde el vocabulario completo de SigLIP 2 resulta innecesario.

Es relevante porque demuestra una técnica práctica de compresión de vocabulario aplicada a un modelo multimodal moderno: mantiene la arquitectura y el pipeline de SigLIP 2 (compatible con `transformers` y `sentence-transformers`) mientras elimina el 93,60% de las entradas del vocabulario, lo que abarata el almacenamiento de embeddings y acelera la inferencia en un idioma concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje tipo transformer, patch 16, resolución 512) |
| Parámetros totales | 860.518.066 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en los metadatos del Hub) |
| Idiomas soportados | húngaro (hu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,4 GB |
| Vocabulario | 16.384 tokens (frente a 256.000 del original) |
| Pipeline | zero-shot-image-classification |
| Librería | sentence-transformers |
| Modelo base | google/siglip2-so400m-patch16-512 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google: un codificador de imágenes con parches de 16x16 a resolución 512 y un codificador de texto, entrenados conjuntamente con una función de pérdida sigmoidea para alineamiento visión-lenguaje. SigLIP 2 introduce mejoras de comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

Sobre esa base, `alphaedge-ai` aplica trimming de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 16.384 tokens más relevantes en húngaro, y se recortaron las matrices de embedding correspondientes. Esto reduce el número de parámetros en un 24,29% y el vocabulario en un 93,60%. No se indica en la información disponible si hubo reentrenamiento adicional tras la poda, ni detalles sobre el proceso de RLHF o ajuste fino.

## Capacidades

- Clasificación de imágenes zero-shot: permite etiquetar imágenes contra un conjunto arbitrario de etiquetas candidatas en húngaro.
- Similitud texto-imagen: genera embeddings de imágenes y de textos para calcular similitudes coseno.
- Recuperación multimodal: búsqueda de imágenes por descripción textual en húngaro y viceversa.
- Codificación de características densas y localización (heredadas de SigLIP 2, según el paper base).
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al húngaro; el autor advierte que puede no funcionar bien en otros idiomas.
- Capacidad especial: vocabulario reducido para húngaro, con menor huella de memoria.

## Casos de uso

- Clasificación automática de imágenes en húngaro: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en húngaro para categorizar fotos de producto, documentos escaneados o contenido de archivo sin entrenamiento específico.
- Búsqueda semántica de imágenes: generar embeddings de un catálogo de imágenes y de consultas en húngaro con `sentence-transformers` para construir un motor de búsqueda visual por texto.
- Moderación de contenido visual: clasificar imágenes contra etiquetas de contenido sensible en húngaro, aprovechando la ventana de inferencia reducida del modelo podado.
- Etiquetado de datasets: preetiquetar grandes colecciones de imágenes en húngaro antes de un entrenamiento supervisado, reduciendo el coste de anotación manual.
- Sistemas de accesibilidad: describir o clasificar imágenes para usuarios húngaros mediante similitud texto-imagen en una aplicación de asistencia visual.
- Clasificación de documentos y formularios: distinguir tipos de documentos escaneados (facturas, DNI, contratos) con etiquetas en húngaro en un pipeline de digitalización.
- Despliegue en entornos con memoria limitada: al ser un 24,29% más pequeño que el original, encaja mejor en servidores con VRAM reducida o en inferencia en CPU para tareas de clasificación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 860.518.066 parámetros en fp16 se estiman aproximadamente 1,7 GB de pesos, más overhead de activaciones y del codificador de texto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer con 4-8 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4 GB de VRAM (estimación por tamaño de parámetros, no confirmada por el autor).
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, según los ejemplos de la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-hun-16384 | 860.518.066 | 16.384 | húngaro | Apache 2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingüe | Apache 2.0 (según modelo base) | Hugging Face |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo podado ofrece un 24,29% menos de parámetros y un 93,60% menos de vocabulario que el original de Google, a cambio de perder cobertura multilingüe fuera del húngaro.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del húngaro: el autor advierte explícitamente que los tokens no comunes en húngaro fueron eliminados del vocabulario.
- Sesgos conocidos: no disponible en la información proporcionada; hereda los sesgos del modelo base SigLIP 2.
- Riesgo de alucinación: no aplica de forma directa (no es un modelo generativo), pero la clasificación zero-shot puede asignar etiquetas incorrectas con alta confianza.
- Limitaciones de contexto: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y cumplimiento de la licencia.
- Caveat para producción: el modelo tiene 44 descargas y 0 likes en el momento de la consulta; conviene validar su rendimiento en el dominio concreto antes de desplegarlo.
- Al ser una poda de vocabulario, las etiquetas candidatas deben formularse en húngaro para obtener resultados fiables.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-hun-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
