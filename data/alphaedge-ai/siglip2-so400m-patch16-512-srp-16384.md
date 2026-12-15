# alphaedge-ai/siglip2-so400m-patch16-512-srp-16384

## Resumen

`alphaedge-ai/siglip2-so400m-patch16-512-srp-16384` es una variante "trimmed" (recortada en vocabulario) del codificador visión-lenguaje SigLIP 2 de Google, en su configuración SO400M con parches de 16x16 y resolución de entrada de 512 píxeles. El autor, alphaedge-ai, parte de `google/siglip2-so400m-patch16-512` y reduce el vocabulario del tokenizador de texto de 256.000 a 16.384 tokens mediante la técnica de trimming, especializándolo para serbio (código de idioma `sr`). El resultado es un modelo un 24,29 % más pequeño en número de parámetros (860,5 M frente a 1.136,6 M) y con una huella de memoria notablemente menor.

El modelo mantiene la tarea original de SigLIP 2: clasificación de imágenes zero-shot y cálculo de similitud texto-imagen mediante embeddings conjuntos. Es relevante porque demuestra una vía práctica de compactar codificadores multimodales para idiomas de recursos medios sin reentrenar desde cero: solo se recorta el vocabulario y se ajustan las capas de embedding, lo que permite desplegar el modelo en entornos con restricciones de memoria y con etiquetas en serbio.

La ficha se basa en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks específicos para esta versión recortada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje dual con atención SigLIP), variante SO400M, patch 16x16, resolución 512 |
| Parametros totales | 860.518.066 (frente a 1.136.555.698 del modelo original; reducción del 24,29 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings texto-imagen; no es un modelo generativo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | Serbio (`sr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (reducción del 93,60 % respecto a 256.000) |
| Tamano del repositorio | 3,4 GB |
| Libreria | sentence-transformers / transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-so400m-patch16-512 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un codificador visión-lenguaje de tipo dual encoder con atención SigLIP (función de pérdida sigmoidea en lugar de softmax contrastivo), diseñado para producir embeddings alineados de imágenes y textos. La variante SO400M usa parches de 16x16 sobre imágenes de 512 píxeles y un tamaño de modelo de aproximadamente 400 M de parámetros en el backbone, más las cabezas de proyección.

El proceso de trimming consiste en reducir el vocabulario del tokenizador de texto a los 16.384 tokens más relevantes para serbio, seleccionados a partir de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`. Tras el recorte se ajustan las capas de embedding y la proyección de salida para que el modelo conserve la alineación texto-imagen. No se documenta en la información disponible un reentrenamiento completo ni datos sobre RLHF/DPO (no aplica a un modelo de embeddings). La model card advierte que el modelo puede rendir peor en otros idiomas distintos del serbio, ya que se eliminaron tokens poco frecuentes en el idioma objetivo.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas en serbio mediante el pipeline `zero-shot-image-classification`.
- Cálculo de similitud texto-imagen mediante embeddings conjuntos con `sentence-transformers`.
- Recuperación de imágenes por descripción textual (image-text retrieval) en serbio.
- Generación de embeddings de imagen y de texto para búsqueda semántica multimodal.
- No es un modelo generativo: no produce texto libre, código ni razonamiento multi-paso.
- No soporta tool calling ni flujos de agentes.
- Capacidad multilingüe limitada al serbio según la documentación del autor.

## Casos de uso

- Búsqueda visual en catálogos en serbio: indexar imágenes de producto con embeddings de imagen y recuperarlas mediante consultas textuales en serbio, aprovechando la alineación texto-imagen del modelo.
- Moderación de contenido con etiquetas en serbio: clasificar imágenes en categorías predefinidas (por ejemplo, contenido sensible) sin entrenamiento adicional, usando clasificación zero-shot.
- Organización automática de archivos multimedia: etiquetar imágenes de una biblioteca con descripciones en serbio para facilitar su clasificación y archivado.
- Filtrado de imágenes en pipelines de datos: descartar o priorizar imágenes según su similitud con descripciones textuales en serbio antes de alimentar otros modelos.
- Sistemas de recomendación visual: calcular la similitud entre la imagen de un producto y descripciones o títulos en serbio para ordenar resultados.
- Accesibilidad y descripción de imágenes: generar etiquetas candidatas en serbio para imágenes y combinarlas con un modelo generativo posterior que redacte descripciones.
- Detección de duplicados o near-duplicates visuales: comparar embeddings de imagen para agrupar imágenes similares en un corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería rendir de forma similar al original" para serbio, sin cifras concretas de MMLU, ImageNet zero-shot, retrieval u otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 860,5 M de parámetros; en precisión completa (fp32) ocuparía unos 3,4 GB de pesos, en fp16/bf16 unos 1,7 GB, y en int8 aproximadamente 0,9 GB (estimación a partir del número de parámetros; no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en inferencia por lotes pequeños; GPU de datacenter como A100, H100 o L40S para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification), `sentence-transformers`, y servidores de inferencia compatibles con modelos de embeddings; no se documentan conversiones a GGUF, ONNX ni TensorRT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-srp-16384 | 860,5 M | 16.384 | Serbio | Apache 2.0 | Versión recortada para serbio |
| google/siglip2-so400m-patch16-512 | 1.136,6 M | 256.000 | Multilingüe | Apache 2.0 | Modelo base original, más pesado |
| SigLIP 2 SO400M (otras variantes trimmed) | Variable | Variable | Según idioma | Apache 2.0 | Misma técnica de trimming aplicada a otros idiomas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario está optimizado para serbio; el rendimiento en otros idiomas puede degradarse significativamente, según advierte el autor.
- La selección de tokens se basa en 200.000 textos de `lbourdois/fineweb-2-trimming`; dominios poco representados en ese corpus pueden verse perjudicados.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, código o razonamiento.
- Riesgo de alucinación en clasificación zero-shot: las etiquetas candidatas deben formularse con cuidado y en serbio para obtener resultados fiables.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- No se han publicado benchmarks que validen la pérdida de rendimiento frente al modelo original.
- El repositorio tiene 30 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-srp-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
