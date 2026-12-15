# alphaedge-ai/siglip2-so400m-patch16-512-san-16384

## Resumen

`siglip2-so400m-patch16-512-san-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, adaptada al sánscrito (`sa`) mediante reducción de vocabulario. La desarrolla el usuario `alphaedge-ai` aplicando la técnica de trimming descrita en el blog de Hugging Face, que elimina del tokenizador los tokens poco relevantes para el idioma objetivo. El resultado es un modelo un 24,29 % más pequeño en número de parámetros (860.518.066 frente a 1.136.555.698) y con un vocabulario de 16.384 tokens frente a los 256.000 originales, una reducción del 93,60 %.

El modelo conserva la arquitectura SigLIP 2 (SoViT-400m con parches de 16x16 y resolución de entrada de 512x512) y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte para `sentence-transformers` y para la tarea de clasificación de imágenes zero-shot. Su interés práctico radica en que reduce de forma notable la huella de memoria del codificador de texto sin cambiar la arquitectura de visión, lo que facilita el despliegue en entornos con recursos limitados cuando el dominio de aplicación es exclusivamente sánscrito.

Es relevante ahora porque el recorte de vocabulario se ha consolidado como una técnica sencilla para especializar modelos multilingües de gran tamaño en un idioma concreto, reduciendo el coste de inferencia y almacenamiento. La contrapartida es clara: el modelo pierde capacidad para idiomas distintos del sánscrito, ya que los tokens eliminados no pueden recuperarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (SoViT-400m, patch 16, resolución 512) |
| Parámetros totales | 860.518.066 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base aparece como `base_model:quantized` en los tags) |
| Idiomas soportados | sánscrito (`sa`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,4 GB |
| Vocabulario | 16.384 tokens (original: 256.000) |
| Pipeline | zero-shot-image-classification |
| Librería | sentence-transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de visión SoViT-400m con parches de 16x16 sobre imágenes de 512x512, junto con un codificador de texto acoplado mediante una función de pérdida sigmoidea (sigmoide loss) en lugar de softmax contrastivo, lo que permite entrenar con pares imagen-texto independientes. SigLIP 2 añade mejoras de comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

El proceso de adaptación no es un reentrenamiento completo, sino un trimming de vocabulario: se minaron 14.725 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del sánscrito y se recortó el vocabulario de 256.000 a 16.384 tokens. Al reducir el vocabulario, se eliminan las filas correspondientes de la matriz de embeddings de texto, lo que explica la reducción del 24,29 % en parámetros. No se dispone de información sobre si hubo ajuste fino posterior, datos de entrenamiento adicionales, RLHF o DPO. Tampoco se especifica la longitud de contexto del codificador de texto.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas candidatas en sánscrito a una imagen dada mediante similitud de embeddings.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables con `sentence-transformers` para búsqueda y recuperación multimodal.
- Codificación de imágenes: extracción de características visuales con el codificador SoViT-400m a 512x512.
- Capacidad multilingüe limitada al sánscrito: el vocabulario recortado está optimizado para `sa`; el rendimiento en otros idiomas no está garantizado.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni modo de razonamiento extendido (no es un modelo de lenguaje generativo).
- No se documentan capacidades de audio ni de visión más allá de la codificación de imagen.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en sánscrito: catalogar ilustraciones, manuscritos digitalizados o fotografías de patrimonio cultural usando etiquetas candidatas en sánscrito, aprovechando la clasificación zero-shot sin necesidad de entrenamiento específico.
- Búsqueda multimodal en corpus sánscritos: indexar imágenes y recuperarlas mediante consultas textuales en sánscrito usando los embeddings de `sentence-transformers` y la similitud coseno entre imagen y texto.
- Digitalización de archivos y manuscritos: etiquetar automáticamente páginas escaneadas de colecciones sánscritas con categorías predefinidas, reduciendo el trabajo manual de catalogación.
- Sistemas de recomendación de contenido visual: filtrar y agrupar imágenes por temática a partir de descripciones en sánscrito, útil en plataformas educativas o culturales dedicadas a estudios sánscritos.
- Moderación y filtrado de imágenes en aplicaciones de nicho: detectar contenido no deseado comparando la imagen con etiquetas negativas en sánscrito, con un modelo de menor huella de memoria que el original.
- Despliegue en entornos con recursos limitados: al ser un 24,29 % más pequeño que el modelo base, es adecuado para servidores con VRAM reducida o para inferencia en CPU cuando el dominio es exclusivamente sánscrito.
- Investigación en visión-lenguaje para lenguas clásicas: servir como componente de codificación en experimentos de alineación imagen-texto en sánscrito, con un coste de almacenamiento menor que el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" para el idioma objetivo, sin cifras concretas de MMLU, ImageNet, COCO u otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 860.518.066 parámetros en safetensors (aproximadamente 3,4 GB en fp32), en fp16 ocuparía del orden de 1,7 GB de pesos, más el coste de activaciones del codificador de visión a 512x512.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer de gama media-alta (por ejemplo, RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas de memoria.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: `sentence-transformers`, `transformers` (pipeline `zero-shot-image-classification`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de codificador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-san-16384` | 860.518.066 | 16.384 | sánscrito | apache-2.0 | no disponible |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingüe | apache-2.0 | no disponible |
| Otros modelos SigLIP 2 recortados | no disponible | no disponible | según idioma | apache-2.0 | no disponible |

La comparativa principal es frente al modelo base de Google: el recortado reduce parámetros un 24,29 % y vocabulario un 93,60 %, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos web multilingües, puede heredar sesgos del modelo base.
- Riesgo de alucinación: al ser un codificador de similitud y no un generador, el riesgo de alucinación textual no aplica; sí puede producir clasificaciones erróneas cuando las etiquetas candidatas no se ajustan al contenido de la imagen.
- Limitaciones de idioma: el vocabulario recortado está optimizado para sánscrito; el rendimiento en otros idiomas puede degradarse notablemente porque los tokens eliminados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo tiene solo 33 descargas y 0 likes en el Hub, lo que sugiere poca validación comunitaria; no hay benchmarks publicados que confirmen el rendimiento tras el recorte; la fecha de creación (2026-06-05) y actualización (2026-12-15) indican un modelo reciente y poco rodado.
- El pipeline es de clasificación zero-shot de imágenes, no de generación; no debe usarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-san-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadísticas del recorte: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-so400m-patch16-512-16384.png
