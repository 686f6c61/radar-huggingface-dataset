# alphaedge-ai/siglip2-so400m-patch16-512-tam-16384

## Resumen

`alphaedge-ai/siglip2-so400m-patch16-512-tam-16384` es una variante podada (*trimmed*) de `google/siglip2-so400m-patch16-512`, un codificador vision-lenguaje SigLIP 2 desarrollado originalmente por Google y adaptado por el usuario alphaedge-ai para el idioma tamil. La poda se ha realizado mediante reducción del vocabulario: de 256.000 tokens se ha pasado a 16.384, lo que reduce el número de parámetros del modelo en un 24,29% (de 1.136.555.698 a 860.518.066) y el tamaño del repositorio a 3,4 GB en formato safetensors.

El modelo resuelve tareas de clasificación de imágenes zero-shot y de similitud texto-imagen, y se distribuye con la librería `sentence-transformers` bajo licencia Apache 2.0. Su relevancia radica en que demuestra una técnica de compresión práctica (trimming de vocabulario) que permite desplegar un codificador multimodal de 860 millones de parámetros con menor huella de memoria, a costa de perder cobertura lingüística fuera del tamil. No es un modelo generativo: es un codificador de embeddings que produce representaciones conjuntas de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje basado en transformer con atención SigLIP); patch size 16, resolución de entrada 512 |
| Parametros totales | 860.518.066 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings, no de contexto generativo) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el tag `base_model:quantized` indica la relación con el modelo base, no un formato de cuantización concreto) |
| Idiomas soportados | Tamil (`ta`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 256.000 del modelo original) |
| Tamano del repositorio | 3,4 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-so400m-patch16-512 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de imágenes y un codificador de texto entrenados conjuntamente con una función de pérdida sigmoidea (SigLIP) para alinear representaciones imagen-texto. La variante `so400m` corresponde a un tamaño de aproximadamente 400 millones de parámetros por torre, con parches de 16x16 píxeles y resolución de entrada de 512x512. El modelo base fue presentado en el artículo "SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features" (arXiv:2502.14786, 2025).

La adaptación realizada por alphaedge-ai consiste en una poda de vocabulario (*trimming*) documentada en el blog de Hugging Face "Introduction to Trimming". Para determinar qué tokens conservar se minaron 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming` en tamil. El resultado es un vocabulario de 16.384 tokens (reducción del 93,60%) que elimina los tokens poco frecuentes en tamil y reduce el total de parámetros en un 24,29%. No se documentan en la información disponible detalles sobre reentrenamiento posterior a la poda, ajuste fino, RLHF/DPO ni datos adicionales de entrenamiento.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en tamil.
- Generación de embeddings de imagen y de texto para cálculo de similitud texto-imagen.
- Búsqueda y recuperación multimodal (image-text retrieval) en tamil.
- Representaciones densas de imagen y texto alineadas en un espacio común.
- Integración con `sentence-transformers` (`encode`, `similarity`) y con el pipeline `zero-shot-image-classification` de Transformers.
- Soporte lingüístico restringido al tamil; el propio autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no usados en tamil.
- No dispone de capacidad generativa de texto, tool calling, agentes, visión generativa ni modo de razonamiento.

## Casos de uso

- Clasificación automática de imágenes en tamil: el modelo permite etiquetar imágenes con categorías descritas en tamil sin entrenamiento específico, usando el pipeline `zero-shot-image-classification` con etiquetas candidatas.
- Búsqueda multimodal en catálogos: generar embeddings de imagen y de consultas textuales en tamil para recuperar productos o documentos visuales por similitud semántica.
- Moderación de contenido visual con etiquetas en tamil: clasificar imágenes frente a un conjunto de categorías definidas por el operador, aprovechando la ventana de 512x512 para imágenes de calidad media.
- Indexación de archivos fotográficos con metadatos en tamil: construir un índice vectorial de embeddings de imagen y permitir consultas en lenguaje natural en tamil.
- Sistemas de recomendación visual: calcular similitudes entre imágenes y descripciones textuales en tamil para sugerir contenido relacionado.
- Filtrado y deduplicación de conjuntos de datos multimodales: usar los embeddings para agrupar imágenes similares o detectar duplicados en pipelines de curación de datos.
- Clasificación de imágenes médicas o industriales con vocabulario controlado en tamil: siempre que las etiquetas candidatas estén en tamil y el dominio esté razonablemente cubierto por el modelo base.
- Integración en aplicaciones de accesibilidad: describir o etiquetar imágenes para usuarios tamilohablantes mediante etiquetas candidatas predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadísticas de compresión (vocabulario y parámetros) y no incluye métricas de precisión, recall ni comparativas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,4 GB de pesos más activaciones; en fp16/bf16 alrededor de 1,7 GB de pesos.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de alto rendimiento; RTX 4090 o RTX A6000 para inferencia de producción en un solo nodo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3070, RTX 4060 Ti, RTX 4070) usando fp16/bf16; en fp32 se recomienda al menos 6-8 GB.
- Opciones de despliegue: `sentence-transformers`, `transformers` (pipeline `zero-shot-image-classification`), servidores de embeddings compatibles con sentence-transformers; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / entrada |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-tam-16384 | 860.518.066 | 16.384 | Tamil | Apache 2.0 | Imagen 512x512 |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | Multilingue | Apache 2.0 | Imagen 512x512 |
| google/siglip2-base-patch16-512 | No disponible en la informacion | No disponible | Multilingue | Apache 2.0 | Imagen 512x512 |

La comparativa directa es con el modelo base de Google: la variante podada reduce parámetros un 24,29% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe y quedarse en tamil. Frente a `siglip2-base-patch16-512`, la variante podada es de mayor tamaño (so400m frente a base), pero no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para tamil; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no usados en tamil.
- No se han publicado métricas de evaluación; no es posible verificar si el rendimiento se mantiene respecto al modelo original tras la poda.
- Riesgo de sesgo heredado del modelo base SigLIP 2 y de los datos de entrenamiento originales de Google, no evaluado en esta variante.
- Al ser un modelo de embeddings y clasificación, no genera texto ni razona; no debe usarse para tareas generativas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de minado (`lbourdois/fineweb-2-trimming`).
- La información sobre cuantización, contexto y benchmarks no está disponible; cualquier despliegue en producción debería validarse empíricamente.
- El número de descargas (32) y likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-tam-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo SigLIP 2: https://arxiv.org/abs/2502.14786
