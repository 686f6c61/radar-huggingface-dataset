# alphaedge-ai/siglip2-so400m-patch16-512-sun-16384

## Resumen

`siglip2-so400m-patch16-512-sun-16384` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 tokens, seleccionados específicamente para el idioma sundanés (código ISO `su`), lo que se traduce en una reducción del 93,60% del vocabulario y del 24,29% del número total de parámetros (de 1.136.555.698 a 860.518.066).

La poda se realizó mediante la técnica de trimming documentada por Hugging Face, que elimina del vocabulario los tokens poco frecuentes en el idioma objetivo y reajusta las matrices de embeddings. El resultado es un modelo de clasificación de imágenes zero-shot y de similitud texto-imagen con una huella de memoria notablemente menor, pensado para despliegues en entornos con recursos limitados y para aplicaciones centradas en sundanés.

Es relevante porque demuestra una vía práctica de especialización lingüística de modelos multimodal sobre arquitecturas SigLIP 2, manteniendo el pipeline de `sentence-transformers` y `transformers` sin cambios en la API, y porque permite ejecutar un codificador de visión de ~860M de parámetros en hardware más modesto que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, ViT-SO400M con patch 16 y resolución 512) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; no aplica ventana de contexto de texto generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | sundanés (`su`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 3,4 GB, 44 descargas, 0 likes, creado el 2026-06-05 y actualizado el 2026-12-15. Librería declarada: `sentence-transformers`. Pipeline: `zero-shot-image-classification`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-so400m-patch16-512`: un codificador de visión tipo ViT con tamaño de parche 16 y resolución de entrada 512, acoplado a un codificador de texto, entrenado con la función de pérdida sigmoidea de SigLIP en lugar de softmax contrastivo. SigLIP 2 añade mejoras de comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

El proceso de trimming aplicado por `alphaedge-ai` parte del vocabulario de 256.000 tokens del modelo original y lo reduce a 16.384 tokens mediante minería sobre 102.316 textos del dataset `lbourdois/fineweb-2-trimming` filtrados para sundanés. Los tokens eliminados se descartan de las matrices de embeddings de texto, lo que reduce el número de parámetros en 276.037.632 (24,29%). No se ha realizado un reentrenamiento completo del modelo tras la poda; el autor indica que el modelo podado debería comportarse de forma similar al original en sundanés, pero puede degradarse en otros idiomas.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas candidatas en sundanés a una imagen y obtener puntuaciones de probabilidad.
- Similitud texto-imagen: genera embeddings de imagen y de texto en un espacio compartido, útiles para búsqueda y recuperación multimodal.
- Codificación de imágenes: extracción de representaciones vectoriales de imágenes para tareas de retrieval, clustering o deduplicación.
- Codificación de texto en sundanés: representaciones de texto alineadas con las de imagen.
- Integración directa con los pipelines `zero-shot-image-classification` de `transformers` y con `SentenceTransformer`.
- Capacidades multilingües: limitadas al sundanés; el vocabulario podado elimina tokens de otros idiomas.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un codificador, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en aplicaciones en sundanés: etiquetado de fotografías con categorías definidas por el usuario (por ejemplo, productos, escenas o especies) sin necesidad de entrenamiento adicional, usando el pipeline zero-shot.
- Búsqueda multimodal en catálogos: indexar imágenes y consultas textuales en sundanés en un espacio vectorial común para recuperar resultados relevantes con `SentenceTransformer.similarity`.
- Moderación de contenido visual con etiquetas en sundanés: clasificación rápida de imágenes frente a un conjunto de etiquetas candidatas definidas por el equipo de moderación.
- Sistemas de recomendación visual: generación de embeddings de imagen para calcular similitud entre ítems y sugerir contenido relacionado.
- Organización de archivos fotográficos: agrupación y etiquetado automático de colecciones de imágenes mediante embeddings y clustering.
- Accesibilidad y descripción de imágenes en sundanés: uso de los embeddings de texto e imagen para alinear descripciones breves con fotografías en herramientas de asistencia.
- Despliegue en entornos con recursos limitados: al reducir el tamaño en un 24,29% respecto al modelo original, es adecuado para servidores con VRAM moderada o inferencia en CPU con cuantización posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,4 GB de pesos (860M de parámetros); en fp16/bf16 alrededor de 1,7 GB.
- VRAM estimada con cuantización int8: aproximadamente 0,9 GB; con int4 alrededor de 0,5 GB (cuantizaciones no publicadas por el autor, requieren conversión manual).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer con 4 GB o más en fp16; en CPU es viable con cuantización.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportación a ONNX o GGUF mediante herramientas externas (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-sun-16384` | 860.518.066 | 16.384 | sundanés | apache-2.0 | Hugging Face |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingüe | apache-2.0 | Hugging Face |
| `google/siglip-so400m-patch14-384` | no disponible en la información | no disponible | multilingüe | apache-2.0 | Hugging Face |

El modelo podado ofrece un 24,29% menos de parámetros y un 93,60% menos de vocabulario que el SigLIP 2 base, a costa de perder cobertura multilingüe. Frente a SigLIP original, la comparación directa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens de otros idiomas; el rendimiento fuera del sundanés puede degradarse significativamente.
- No se han publicado benchmarks que verifiquen la equivalencia de rendimiento con el modelo original en sundanés.
- Riesgo de alucinación en clasificación: al ser un modelo de similitud, puede asignar etiquetas con alta confianza a imágenes ambiguas; conviene calibrar umbrales.
- Sesgos heredados del checkpoint base `google/siglip2-so400m-patch16-512` y de los datos de minería (`lbourdois/fineweb-2-trimming`), no evaluados en esta versión.
- Licencia apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el autor no ofrece garantías.
- El modelo es un codificador, no un generador: no debe usarse para tareas de generación de texto ni de razonamiento.
- La cuantización no está publicada; cualquier conversión a GGUF/ONNX corre a cargo del usuario y puede afectar a la precisión.
- Repositorio con 0 likes y 44 descargas: ecosistema de soporte limitado y sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-sun-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
