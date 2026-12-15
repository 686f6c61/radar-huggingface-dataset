# alphaedge-ai/siglip2-base-patch16-512-dan-16384

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-dan-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, especializada en danés mediante reducción del vocabulario. El autor, alphaedge-ai, aplica la técnica de trimming publicada por Hugging Face para eliminar los tokens menos relevantes del vocabulario original y quedarse con 16.384 entradas, lo que reduce el tamaño del modelo un 48,97 % (de 375.823.874 a 191.798.786 parámetros) con una ventana de contexto de 64 tokens para texto.

El modelo mantiene la arquitectura SigLIP 2 de Google y está pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en danés, con una huella de memoria notablemente menor que el original. Es relevante para despliegues en entornos con recursos limitados o para aplicaciones centradas exclusivamente en danés donde no se necesita cobertura multilingüe amplia. La licencia es Apache 2.0 y los pesos están en formato safetensors, compatibles con `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer dual) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | danés (da) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`, un codificador visión-lenguaje con parches de 16x16 y resolución de entrada de 512x512. SigLIP 2 combina objetivos de entrenamiento de tipo sigmoid loss con mejoras en comprensión semántica, localización y características densas respecto a SigLIP original. El modelo base fue entrenado por Google con datos multilingües y publicado en el paper arXiv:2502.14786.

La modificación de alphaedge-ai consiste en un proceso de trimming de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en danés para identificar los tokens más frecuentes, y se recortó el vocabulario de 256.000 a 16.384 entradas (reducción del 93,60 %). Esto elimina las filas correspondientes de la matriz de embeddings, reduciendo el número de parámetros casi a la mitad. No se realizó un reentrenamiento adicional del modelo más allá del ajuste de la matriz de embeddings al nuevo vocabulario.

## Capacidades

- Clasificación de imágenes zero-shot: permite etiquetar imágenes contra un conjunto de etiquetas candidatas en danés sin entrenamiento específico.
- Similitud texto-imagen: genera embeddings conjuntos para búsqueda y recuperación multimodal.
- Codificación de imágenes y textos en un espacio compartido, útil para ranking y clustering.
- Capacidades multilingües limitadas al danés: el recorte de vocabulario elimina tokens de otros idiomas.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso (es un codificador, no un modelo generativo).
- No dispone de modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación automática de imágenes en catálogos daneses: el modelo puede etiquetar productos o fotos contra categorías predefinidas en danés sin necesidad de entrenamiento adicional, aprovechando su naturaleza zero-shot.
- Búsqueda multimodal en danés: generar embeddings de imágenes y consultas textuales para un motor de búsqueda visual en aplicaciones danesas, con menor huella de memoria que el modelo original.
- Moderación de contenido visual: clasificar imágenes contra etiquetas de contenido sensible en danés en pipelines de moderación, con despliegue ligero en entornos con GPU modestas.
- Organización de archivos fotográficos: agrupar y etiquetar imágenes por similitud semántica en aplicaciones de gestión de medios para usuarios daneses.
- Filtrado de datasets: usar las puntuaciones de similitud texto-imagen para filtrar pares imagen-texto en corpus daneses durante la curación de datos.
- Sistemas de recomendación visual: calcular similitud entre imágenes de productos y descripciones en danés para recomendar artículos relacionados.
- Análisis de documentos escaneados: clasificar páginas o recortes de documentos según su contenido visual contra etiquetas en danés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" con 16.384 tokens, sin aportar métricas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en fp32 para los pesos (191,8 M de parámetros); en fp16/bf16 alrededor de 0,4 GB, más overhead de activaciones y procesamiento de imágenes.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para cargas ligeras.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportación a ONNX o cuantización adicional no documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-dan-16384 | 191,8 M | 64 tokens | danés | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | 375,8 M | 64 tokens | multilingüe | apache-2.0 | Hugging Face |
| SigLIP 2 base (otras variantes trimmed) | variable | 64 tokens | según recorte | apache-2.0 | Hugging Face |

El modelo recortado reduce parámetros un 48,97 % respecto al original, a costa de perder cobertura multilingüe y quedarse solo en danés. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no daneses, por lo que el rendimiento en otros idiomas será degradado o nulo.
- No se han publicado benchmarks que confirmen que el rendimiento en danés iguala al del modelo original; la afirmación de la model card es una expectativa, no un dato verificado.
- Es un codificador, no un modelo generativo: no produce texto ni responde preguntas.
- La ventana de contexto de texto es de solo 64 tokens, lo que limita descripciones largas.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento originales de SigLIP 2.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minería.
- El modelo tiene pocas descargas (32) y ningún like, lo que sugiere poca validación comunitaria; usar con cautela en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-dan-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
