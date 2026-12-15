# alphaedge-ai/siglip2-base-patch16-512-sin-16384

## Resumen

`siglip2-base-patch16-512-sin-16384` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, optimizada específicamente para el idioma cingalés (sinhala, código `si`). El modelo reduce el vocabulario original de 256.000 tokens a 16.384, lo que se traduce en una disminución del 93,60% en el tamaño del vocabulario y del 48,97% en el número total de parámetros (de 375.823.874 a 191.798.786). Lo publica el usuario `alphaedge-ai` bajo licencia Apache 2.0.

La poda se realizó mediante la técnica de *trimming* descrita en el blog de Hugging Face, que elimina del vocabulario los tokens poco frecuentes en el idioma objetivo para reducir la huella de memoria sin reentrenar el modelo desde cero. El resultado es un modelo de clasificación de imágenes zero-shot y de similitud texto-imagen mucho más ligero, adecuado para despliegues con recursos limitados en entornos de habla cingalesa.

Es relevante porque demuestra una vía práctica de especialización lingüística de modelos multimodal de propósito general: en lugar de entrenar un modelo nuevo, se recorta el vocabulario y se mantiene la arquitectura y los pesos del codificador visual, obteniendo un artefacto de 0,8 GB en el repositorio frente al modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje basado en transformer, patch size 16, resolución 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en precisión completa) |
| Idiomas soportados | cingalés (`si`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un codificador visión-lenguaje que combina un codificador de imágenes ViT con un codificador de texto transformer y se entrena con una función de pérdida sigmoidea (sigmoide loss) en lugar de softmax contrastivo. La variante `base-patch16-512` procesa imágenes con parches de 16x16 píxeles a resolución 512. El modelo base fue desarrollado por Google y presentado en el artículo *SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features* (arXiv:2502.14786, 2025).

La especialización se llevó a cabo mediante *trimming* de vocabulario: se minaron 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes en cingalés, y se conservaron únicamente 16.384 tokens en el vocabulario del codificador de texto. Los pesos del codificador visual y del codificador de texto se mantienen del modelo original; no se realizó un reentrenamiento completo ni ajuste fino con RLHF/DPO, según la información disponible. La model card advierte de que el rendimiento puede degradarse en otros idiomas distintos del cingalés, ya que se eliminaron tokens de uso poco frecuente en el idioma objetivo.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en cingalés.
- Cálculo de similitud texto-imagen mediante embeddings (integración con `sentence-transformers`).
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Procesamiento de imágenes a resolución 512 con parches de 16x16.
- Uso mediante `pipeline` de Transformers con la tarea `zero-shot-image-classification`.
- No dispone de generación de texto libre, tool calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de audio.

## Casos de uso

- Clasificación automática de imágenes en cingalés: el modelo permite etiquetar imágenes con categorías descritas en cingalés sin necesidad de entrenamiento específico, gracias a su tarea zero-shot-image-classification.
- Búsqueda multimodal en cingalés: usando `sentence-transformers`, se pueden generar embeddings de imágenes y consultas textuales en cingalés para construir un motor de búsqueda visual en aplicaciones locales.
- Moderación de contenido visual con etiquetas en cingalés: el modelo puede puntuar imágenes frente a un conjunto de etiquetas candidatas definidas por el operador, útil en plataformas que operan en ese idioma.
- Sistemas de recomendación visual de bajo coste: al ocupar menos de 1 GB en el repositorio, el modelo cabe en GPUs de consumo y puede desplegarse en servicios de recomendación por similitud imagen-texto.
- Organización de archivos fotográficos en cingalés: etiquetado automático de bibliotecas de imágenes con descripciones en cingalés para facilitar la recuperación.
- Investigación en visión-lenguaje de bajos recursos: sirve como referencia para estudiar el impacto del trimming de vocabulario en idiomas con pocos datos, comparando su rendimiento frente al modelo base.
- Despliegue en entornos con memoria limitada: su reducción del 48,97% en parámetros permite ejecutarlo en dispositivos edge o contenedores con poca VRAM donde el modelo original no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 191.798.786 parámetros; en precisión completa (fp32) ocuparía aproximadamente 0,77 GB de pesos, y en fp16/bf16 alrededor de 0,38 GB, más el overhead de activaciones y del codificador visual a resolución 512.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (pipeline zero-shot-image-classification), `sentence-transformers`, y servidores de inferencia compatibles con modelos de Transformers; no se mencionan despliegues con vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-sin-16384 | 191.798.786 | no disponible | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | 375.823.874 | no disponible | apache-2.0 | Hugging Face |
| Otros modelos SigLIP 2 podados para otros idiomas | no disponible | no disponible | apache-2.0 | Hugging Face |

El modelo comparativo directo es el original `google/siglip2-base-patch16-512`, del que este es una versión podada: reduce parámetros en un 48,97% y vocabulario en un 93,60%, a cambio de perder cobertura multilingüe fuera del cingalés. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en cingalés; su rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens del vocabulario original.
- La model card advierte explícitamente de que puede no funcionar bien para otros idiomas.
- No se han publicado benchmarks que validen la degradación o la retención de rendimiento frente al modelo base.
- Riesgo de alucinación en la clasificación: como modelo zero-shot, las etiquetas candidatas pueden puntuarse de forma imprecisa si no están bien formuladas en cingalés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de minería (`lbourdois/fineweb-2-trimming`) tienen sus propias condiciones que conviene revisar.
- No es un modelo generativo: no produce texto, solo embeddings y puntuaciones de similitud.
- El repositorio tiene pocas descargas (32) y ningún "like", lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-sin-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo SigLIP 2: https://arxiv.org/abs/2502.14786
