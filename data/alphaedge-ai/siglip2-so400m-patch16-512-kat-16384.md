# alphaedge-ai/siglip2-so400m-patch16-512-kat-16384

## Resumen

`siglip2-so400m-patch16-512-kat-16384` es una versión podada (*trimmed*) del codificador visión-lenguaje SigLIP 2 de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador original de 256.000 a 16.384 tokens, seleccionando los tokens más relevantes para el georgiano (`ka`), lo que disminuye el número de parámetros de 1.136.555.698 a 860.518.066 (un 24,29 % menos) y reduce el tamaño del repositorio a 3,4 GB.

La poda se realizó con el método *trimming* descrito por Loïck Bourdois y el equipo de Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar qué tokens del vocabulario conservar. El resultado mantiene la arquitectura y el comportamiento de SigLIP 2 en tareas de clasificación de imágenes zero-shot y similitud texto-imagen, pero con una huella de memoria menor y un vocabulario especializado en georgiano.

Es relevante porque demuestra una técnica práctica para adaptar modelos multimodales grandes a un idioma concreto sin reentrenar el codificador visual, reduciendo costes de almacenamiento e inferencia. La contrapartida es que el modelo pierde cobertura multilingüe: los tokens eliminados afectan a otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje tipo transformer, patch size 16, resolución 512) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | georgiano (`ka`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-so400m-patch16-512`: un codificador de imágenes con parches de 16x16 a resolución 512 y un codificador de texto, entrenados conjuntamente con una función de pérdida sigmoidea (SigLIP) en lugar de softmax contrastivo. El modelo original fue entrenado por Google con datos multilingües y capacidades mejoradas de comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

La modificación respecto al original es exclusivamente de vocabulario: se reduce de 256.000 a 16.384 tokens (un 93,60 % de reducción) mediante el método *trimming*. Para ello se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` y se conservaron los tokens más frecuentes/relevantes para el georgiano. No se indica si hubo reentrenamiento adicional de los pesos tras la poda; la model card afirma que el modelo podado "debería rendir de forma similar al original" con el vocabulario reducido.

## Capacidades

- Clasificación de imágenes zero-shot: permite etiquetar imágenes con etiquetas candidatas en georgiano sin entrenamiento específico.
- Similitud texto-imagen: genera embeddings de imágenes y de textos para calcular similitudes coseno.
- Recuperación multimodal: búsqueda de imágenes a partir de descripciones textuales en georgiano.
- Comprensión semántica de imágenes: características densas y localización heredadas de SigLIP 2.
- Soporte de `sentence-transformers` y del pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingüe limitada: el vocabulario podado está optimizado para georgiano, por lo que el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes en georgiano: usar el pipeline `zero-shot-image-classification` para etiquetar fotos con categorías definidas por el usuario en georgiano, sin necesidad de un conjunto de entrenamiento etiquetado.
- Búsqueda visual en catálogos: generar embeddings de imágenes de productos y de descripciones textuales en georgiano para implementar búsqueda semántica en un comercio electrónico local.
- Moderación de contenido visual: clasificar imágenes subidas por usuarios contra etiquetas de contenido no permitido definidas en georgiano, aprovechando la ventana de contexto visual de 512 píxeles.
- Organización de archivos multimedia: etiquetar automáticamente una fototeca con categorías en georgiano para facilitar la recuperación por texto.
- Accesibilidad y descripción de imágenes: combinar los embeddings del modelo con un generador de texto para asociar descripciones en georgiano a imágenes en aplicaciones de accesibilidad.
- Detección de objetos y localización aproximada: aprovechar las características densas de SigLIP 2 para tareas de localización y segmentación débilmente supervisada en pipelines de visión por computador.
- Filtrado de datasets: usar la similitud texto-imagen para depurar conjuntos de datos multimodales en georgiano, descartando pares imagen-texto poco coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas comparativas (MMLU, ImageNet zero-shot, COCO retrieval, etc.) ni del modelo original ni de la versión podada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 3,4 GB solo para pesos, más overhead de activaciones; en fp16/bf16 alrededor de 1,7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; A100, H100 o RTX 4090 para procesamiento por lotes de alto rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 4060, RTX 4070, etc.) en fp16.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y servidores de inferencia compatibles con modelos de embeddings (por ejemplo, Text Embeddings Inference de Hugging Face). No se indica soporte explícito de vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-kat-16384` | 860.518.066 | 16.384 | georgiano | Apache 2.0 | Versión podada para georgiano |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingüe | Apache 2.0 | Modelo original de Google |
| Otras versiones podadas de SigLIP 2 (por idioma) | variable | 16.384 | idioma específico | Apache 2.0 | Mismo método de trimming, distinto idioma |

La comparativa se limita al modelo original y a otras variantes podadas del mismo método, ya que no se dispone de datos de rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens está optimizado para georgiano; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens poco frecuentes en georgiano.
- No es un modelo generativo: no produce texto ni responde a instrucciones; solo genera embeddings y puntuaciones de similitud.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en zero-shot cuando las etiquetas candidatas no están bien representadas en el vocabulario podado.
- La model card no reporta métricas de evaluación; no hay evidencia cuantitativa de que el rendimiento sea equivalente al original en georgiano.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base de Google.
- El modelo tiene solo 32 descargas y 0 likes en el Hub; es una publicación reciente y poco validada por la comunidad.
- No se especifican requisitos de normalización de imágenes ni preprocesado concreto más allá de lo heredado de SigLIP 2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-kat-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
