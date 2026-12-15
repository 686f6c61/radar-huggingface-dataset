# alphaedge-ai/siglip2-base-patch16-512-nld-32768

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-nld-32768` es una versión recortada (trimmed) del encoder visión-lenguaje `google/siglip2-base-patch16-512` de Google, especializada para neerlandés mediante reducción de vocabulario. El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens, lo que se traduce en una reducción del 87,20% en el tamaño del vocabulario y del 45,62% en el número total de parámetros (de 375,8 M a 204,4 M). El resultado es un modelo de 0,8 GB con una huella de memoria notablemente menor, pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en neerlandés.

La relevancia de esta variante radica en que permite desplegar un encoder SigLIP 2 en entornos con recursos limitados sin renunciar a la arquitectura original. El recorte se realizó mediante la técnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos en neerlandés del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes. El modelo se distribuye bajo licencia Apache 2.0 y se integra con las librerías `transformers` y `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, ViT patch16 a resolución 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizado por recorte de vocabulario) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un encoder visión-lenguaje basado en Vision Transformer con parches de 16x16 a resolución 512, entrenado con una función de pérdida sigmoidea en lugar de softmax para mejorar el rendimiento en tareas de clasificación zero-shot y recuperación multimodal. La variante `base` original tiene 375,8 M de parámetros y un vocabulario de 256.000 tokens.

El proceso de trimming consistió en analizar 200.000 textos en neerlandés del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario son relevantes para ese idioma, eliminando el resto. Esto reduce el vocabulario a 32.768 tokens y los parámetros totales a 204,4 M. No se realizó un reentrenamiento completo del modelo; el ajuste se limita a la capa de embeddings de texto, por lo que el rendimiento en neerlandés debería ser cercano al del modelo original, mientras que en otros idiomas puede degradarse al haberse eliminado tokens no neerlandeses.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas en neerlandés.
- Cálculo de similitud texto-imagen mediante embeddings conjuntos.
- Recuperación multimodal (búsqueda de imágenes por texto y viceversa) en neerlandés.
- Generación de embeddings de imagen y de texto compatibles para tareas de retrieval.
- Integración con `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al neerlandés por el recorte de vocabulario.

## Casos de uso

- Clasificación automática de imágenes en catálogos de comercio electrónico en neerlandés: el modelo permite asignar etiquetas en neerlandés a imágenes de producto sin entrenamiento adicional, usando el pipeline de zero-shot image classification.
- Moderación de contenido visual en plataformas neerlandesas: se pueden definir categorías en neerlandés y clasificar imágenes entrantes con un modelo de 0,8 GB desplegable en infraestructura modesta.
- Búsqueda multimodal en neerlandés: indexar embeddings de imágenes y permitir consultas en texto neerlandés mediante similitud coseno con `sentence-transformers`.
- Organización de archivos fotográficos con etiquetas en neerlandés: el modelo genera embeddings que permiten agrupar y filtrar imágenes por descripciones textuales.
- Sistemas de accesibilidad para usuarios neerlandeses: descripción y clasificación de imágenes en neerlandés en aplicaciones de asistencia visual.
- Filtrado de datasets de visión en neerlandés: usar el modelo para etiquetar o depurar grandes colecciones de imágenes con etiquetas en neerlandés antes de entrenar otros modelos.
- Detección de contenido no deseado en neerlandés: clasificación zero-shot de imágenes contra categorías definidas en neerlandés en pipelines de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "debería rendir de forma similar al original" en neerlandés, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32 (204 M de parámetros), menos de 1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y exportación a ONNX si se requiere. No se mencionan vLLM, llama.cpp ni Ollama (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-nld-32768 | 204,4 M | 32.768 | neerlandés | Apache 2.0 | no aplica |
| google/siglip2-base-patch16-512 | 375,8 M | 256.000 | multilingüe | Apache 2.0 | no aplica |
| SigLIP 2 base (otras variantes trimmed) | variable | variable | según recorte | Apache 2.0 | no aplica |

La comparativa principal es frente al modelo base original: la variante recortada reduce parámetros un 45,62% y vocabulario un 87,20%, a costa de perder cobertura multilingüe. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no neerlandeses, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- No es un modelo generativo: no sirve para tareas de generación de texto, razonamiento, código ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero la clasificación zero-shot puede producir etiquetas incorrectas si las categorías candidatas no están bien definidas en neerlandés.
- La model card advierte explícitamente de que el modelo "puede no funcionar bien para otros idiomas".
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de la licencia del modelo base de Google.
- No se han publicado benchmarks que validen el rendimiento real tras el recorte; la afirmación de rendimiento similar al original es una expectativa del autor, no un dato medido.
- El modelo tiene muy pocas descargas (27) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-nld-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
