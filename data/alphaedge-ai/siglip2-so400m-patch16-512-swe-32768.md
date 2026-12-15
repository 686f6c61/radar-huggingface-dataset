# alphaedge-ai/siglip2-so400m-patch16-512-swe-32768

## Resumen

`siglip2-so400m-patch16-512-swe-32768` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512`, publicado por `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens para optimizarlo en sueco, lo que se traduce en un 87,20 % menos de tokens en el vocabulario y un 22,63 % menos de parámetros totales (de 1.136.555.698 a 879.392.434). El pipeline declarado es `zero-shot-image-classification` y se distribuye en formato `safetensors` bajo licencia Apache 2.0.

La poda se realizó con el método de trimming descrito por Hugging Face, usando un corpus de minería de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Al eliminar los tokens poco frecuentes en sueco, el modelo conserva supuestamente un rendimiento cercano al original en esa lengua con una huella de memoria notablemente menor, pero pierde cobertura para otros idiomas. Es relevante para desarrolladores que despliegan clasificación o búsqueda imagen-texto en sueco con restricciones de VRAM o de tamaño de artefacto.

El repositorio ocupa 3,5 GB y tiene 26 descargas y 0 likes en el momento de la consulta. La arquitectura subyacente es SigLIP 2 (So400m, patch 16, resolución 512), un codificador dual imagen-texto de tipo transformer con objetivos de entrenamiento sigmoidales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual imagen-texto, transformer, So400m, patch 16, 512 px) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-so400m-patch16-512`: dos torres transformer (una de visión con parches de 16x16 a 512 px y otra de texto) entrenadas con una pérdida sigmoide en lugar de softmax contrastivo, lo que permite escalar el lote sin normalización global. SigLIP 2 añade mejoras de comprensión semántica, localización y características densas respecto a SigLIP original (paper arXiv:2502.14786).

Sobre ese checkpoint, `alphaedge-ai` aplica trimming de vocabulario: se minaron 200.000 textos en sueco del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 32.768 tokens más relevantes y se recortaron las filas correspondientes de la matriz de embeddings de texto. No se indica en la información disponible si hubo reentrenamiento posterior, ajuste fino o calibración tras la poda; el autor afirma que el modelo "debería comportarse de forma similar al original" en sueco.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en sueco.
- Similitud texto-imagen (embeddings conjuntos) vía `sentence-transformers`.
- Recuperación y búsqueda multimodal imagen-texto en sueco.
- Extracción de embeddings de imagen y de texto por separado (`model.encode`).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling, agentes ni modos de pensamiento.
- Capacidad multilingüe limitada al sueco por la poda de vocabulario.

## Casos de uso

- Clasificación automática de imágenes en catálogos suecos: etiquetar productos con categorías en sueco sin entrenamiento específico, usando `zero-shot-image-classification` con la lista de etiquetas candidatas.
- Moderación de contenido visual con taxonomías en sueco: definir categorías textuales y puntuar imágenes por similitud, aprovechando el menor tamaño del modelo para desplegar en servidores modestos.
- Búsqueda semántica multimodal en archivos suecos: indexar imágenes con `model.encode` y consultar con descripciones en sueco mediante similitud coseno.
- Filtrado de datasets de imagen: puntuar pares imagen-texto en sueco para detectar desalineaciones antes de entrenar otros modelos.
- Organización de galerías y archivos fotográficos: agrupar imágenes por etiquetas textuales generadas en sueco sin necesidad de un clasificador supervisado.
- Sistemas de recomendación visual: calcular embeddings de imagen y de descripciones de producto en sueco para recuperar ítems similares con baja huella de memoria (879 M de parámetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,5 GB por los 879 M de parámetros; en fp16/bf16 alrededor de 1,8 GB; en int8 alrededor de 0,9 GB (estimación a partir del número de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en fp32 y con 2 GB o más en fp16.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`; no se han publicado conversiones a GGUF, ONNX ni TensorRT en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / uso |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-swe-32768` | 879.392.434 | 32.768 | sueco | Apache 2.0 | Clasificación zero-shot y embeddings imagen-texto |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingüe | Apache 2.0 | Clasificación zero-shot y embeddings imagen-texto |
| Otros SigLIP 2 podados por trimming | no disponible | no disponible | según idioma | Apache 2.0 | no disponible |

La comparación directa con el modelo base muestra una reducción del 22,63 % en parámetros y del 87,20 % en vocabulario, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens no frecuentes en sueco; el rendimiento en otros idiomas puede degradarse notablemente, según advierte el propio autor.
- No es un modelo generativo: no sirve para chat, resumen, código ni tareas de razonamiento textual.
- Riesgo de alucinación en clasificación: las etiquetas candidatas pueden recibir puntuaciones altas aunque no correspondan, especialmente con etiquetas ambiguas o fuera de dominio.
- No se han publicado métricas de evaluación tras la poda; el rendimiento "similar al original" es una afirmación del autor no verificada en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del modelo base y del dataset de minería.
- El repositorio tiene muy poca tracción (26 descargas, 0 likes) y fue creado en 2026; no hay evidencia de mantenimiento continuado.
- No se han publicado cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos sin `transformers` o `sentence-transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-swe-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
