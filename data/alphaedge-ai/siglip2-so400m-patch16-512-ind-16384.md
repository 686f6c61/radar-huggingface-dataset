# alphaedge-ai/siglip2-so400m-patch16-512-ind-16384

## Resumen

siglip2-so400m-patch16-512-ind-16384 es una versión podada (trimmed) del codificador visión-lenguaje google/siglip2-so400m-patch16-512, desarrollada por alphaedge-ai. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 tokens mediante la técnica de trimming, lo que disminuye el número de parámetros en un 24,29% (de 1.136.555.698 a 860.518.066) y reduce la huella de memoria del repositorio a 3,4 GB. Está optimizado específicamente para el idioma indonesio (código `id`).

La poda se realizó a partir de 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming, eliminando los tokens poco frecuentes en indonesio. El modelo mantiene la arquitectura SigLIP 2 (ViT con patch de 16 píxeles y resolución de 512) y se distribuye en formato safetensors, integrable mediante las librerías transformers y sentence-transformers. Su tarea principal es la clasificación de imágenes zero-shot y la similitud texto-imagen.

Es relevante porque demuestra una vía práctica de reducir el coste de despliegue de modelos visión-lenguaje multilingües para un idioma concreto sin reentrenar desde cero, manteniendo un rendimiento esperado similar al original en indonesio, a costa de degradar el rendimiento en otros idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje basado en ViT, patch size 16, resolución 512) |
| Parámetros totales | 860.518.066 (original: 1.136.555.698) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el modelo se publica en safetensors; la poda es de vocabulario, no numérica) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 3,4 GB; pipeline `zero-shot-image-classification`; librería `sentence-transformers`; modelo base `google/siglip2-so400m-patch16-512`; relación `quantized`; vocabulario reducido de 256.000 a 16.384 tokens (reducción del 93,60%); 44 descargas y 0 likes en el Hub.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de visión y un codificador de texto entrenados de forma conjunta con una función de pérdida sigmoidea, orientada a representaciones alineadas imagen-texto. La variante `so400m` corresponde a un ViT de tamaño "shape-optimized 400M" con patch de 16 y entrada de 512 píxeles.

La modificación respecto al original es exclusivamente de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en indonesio y se eliminaron los tokens poco usados, pasando de 256.000 a 16.384 entradas en el vocabulario. Esto reduce los parámetros en 24,29% y la memoria asociada a las capas de embedding. No se indica en la información disponible si hubo reentrenamiento posterior a la poda, ni datos sobre número de tokens de entrenamiento originales, composición del dataset de SigLIP 2, RLHF/DPO ni innovaciones adicionales más allá de la propia técnica de trimming.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas en indonesio.
- Similitud texto-imagen mediante embeddings conjuntos (encode de imágenes y textos).
- Recuperación de imágenes por descripción textual y viceversa (image-text retrieval).
- Generación de embeddings de imagen y de texto alineados en un espacio común.
- Soporte de la técnica de trimming para reducir vocabulario y huella de memoria.
- Capacidades multilingües limitadas: aunque el modelo base es multilingüe, esta versión está optimizada solo para indonesio y puede degradarse en otros idiomas.
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Clasificación automática de imágenes en catálogos de comercio electrónico en indonesio: se pasan etiquetas candidatas en indonesio y el modelo asigna la clase más probable sin entrenamiento adicional, gracias a su naturaleza zero-shot.
- Moderación de contenido visual con etiquetas en indonesio: se define un conjunto de categorías (por ejemplo, contenido sensible) y se clasifican imágenes entrantes en tiempo real con un modelo de 860M parámetros.
- Búsqueda semántica de imágenes en bases de datos: se generan embeddings de imágenes y de consultas en indonesio y se recuperan las más similares mediante similitud coseno, aprovechando la alineación texto-imagen de SigLIP 2.
- Organización de archivos fotográficos o bibliotecas multimedia: se etiquetan imágenes automáticamente con descripciones en indonesio para facilitar la indexación y el filtrado.
- Sistemas de recomendación visual: se comparan embeddings de imágenes de productos con descripciones textuales de preferencias del usuario en indonesio para sugerir artículos similares.
- Detección de duplicados y agrupación de imágenes: se calculan embeddings y se agrupan imágenes visualmente cercanas, útil en pipelines de curación de datasets.
- Despliegue en entornos con memoria limitada: al ser un 24,29% más pequeño que el original, es adecuado para servidores con GPU de gama media que no podrían alojar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 860M parámetros en fp16 ocupa aproximadamente 1,7 GB de pesos, más memoria para activaciones y el codificador de texto; en cuantización de 8 bits o 4 bits sería aún menor, aunque no se ofrecen cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080, así como en A100, H100 o L4 para despliegue en servidor, pero no hay datos oficiales que lo confirmen.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño de 860M parámetros, aunque no se especifica en la información disponible.
- Opciones de despliegue: transformers (pipeline `zero-shot-image-classification`), sentence-transformers, y potencialmente vLLM, TGI o llama.cpp no están confirmados para este modelo; solo se documentan transformers y sentence-transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-ind-16384 | 860.518.066 | 16.384 | indonesio | apache-2.0 | zero-shot image classification, similitud texto-imagen |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingüe | apache-2.0 | zero-shot image classification, similitud texto-imagen |
| Otras variantes trimmed de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo directo es su base google/siglip2-so400m-patch16-512: mismo pipeline y licencia, pero con vocabulario completo y mayor tamaño. La versión podada sacrifica cobertura multilingüe para reducir parámetros y memoria en un 24,29%. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para indonesio; su rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens no frecuentes en ese idioma.
- La poda de vocabulario puede introducir sesgos hacia el dominio de los 200.000 textos minados, que pueden no representar todos los registros del indonesio.
- Riesgo de alucinación en la clasificación: al ser un modelo zero-shot, las etiquetas candidatas mal formuladas o ambiguas pueden producir asignaciones incorrectas.
- No se han publicado benchmarks que confirmen que el rendimiento se mantiene respecto al original; la model card solo afirma que "debería" comportarse de forma similar.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base de Google.
- Para producción, es necesario validar el rendimiento real en el dominio objetivo antes de sustituir al modelo original.
- No dispone de capacidades generativas ni de razonamiento; su uso se limita a tareas de representación y clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-ind-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
