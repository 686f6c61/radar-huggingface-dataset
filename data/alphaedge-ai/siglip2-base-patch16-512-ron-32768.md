# alphaedge-ai/siglip2-base-patch16-512-ron-32768

## Resumen

`siglip2-base-patch16-512-ron-32768` es una variante podada (*trimmed*) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo conserva la arquitectura SigLIP 2 original pero reduce el vocabulario del tokenizador de texto de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en rumano. El resultado es un modelo un 45,62 % más pequeño en número de parámetros (204.381.698 frente a 375.823.874) y con un tamaño de repositorio de 0,8 GB.

El modelo está orientado a tareas de clasificación de imágenes de cero disparos (*zero-shot image classification*) y a similitud texto-imagen, y se distribuye con integración para `sentence-transformers` y `transformers`. Su relevancia actual radica en que permite desplegar un codificador SigLIP 2 en entornos con memoria limitada para un único idioma (rumano), manteniendo el comportamiento del modelo base a cambio de perder cobertura multilingüe.

La ficha se basa en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks propios para esta variante podada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje con atención sigmoidea), variante base con patch 16 y resolución 512 |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; no se especifica ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | rumano (ro) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-base-patch16-512`, un codificador visión-lenguaje de la familia SigLIP 2 presentada en el artículo arXiv:2502.14786. SigLIP 2 emplea una función de pérdida sigmoidea en lugar de softmax para el alineamiento imagen-texto, lo que permite entrenar con pares independientes y mejora la comprensión semántica, la localización y las características densas respecto a SigLIP original. La variante base con patch 16 y resolución 512 procesa imágenes en parches de 16×16 píxeles a 512×512.

El proceso de poda (*trimming*) consiste en reducir el vocabulario del tokenizador de texto: se minaron 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en rumano y se conservaron 32.768 tokens (una reducción del 87,20 % respecto a los 256.000 originales). Esto elimina los embeddings de tokens descartados y reduce el tamaño total del modelo un 45,62 %. No se documenta un reentrenamiento adicional ni ajuste fino tras la poda; el autor indica que el modelo debería comportarse de forma similar al original en rumano, pero puede degradarse en otros idiomas.

## Capacidades

- Clasificación de imágenes de cero disparos (*zero-shot image classification*) mediante etiquetas candidatas en rumano.
- Generación de embeddings de imagen y de texto para similitud texto-imagen y búsqueda multimodal.
- Alineamiento imagen-texto con la pérdida sigmoidea característica de SigLIP 2.
- Soporte de localización y características densas heredado del modelo base SigLIP 2 (según el artículo de referencia).
- Integración con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers` (`encode`, `similarity`).
- Capacidad multilingüe limitada: el vocabulario podado está optimizado para rumano y puede degradarse en otros idiomas.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Clasificación automática de imágenes en rumano: el modelo permite etiquetar imágenes con categorías definidas en rumano sin entrenamiento específico, usando el pipeline de `zero-shot-image-classification` con etiquetas candidatas.
- Búsqueda multimodal en rumano: generando embeddings de imagen y texto con `sentence-transformers`, se puede construir un índice vectorial para recuperar imágenes a partir de consultas en rumano.
- Moderación de contenido visual: clasificación de imágenes en categorías predefinidas en rumano para filtrar contenido en plataformas dirigidas a ese idioma.
- Organización de catálogos de producto: asignación automática de categorías a imágenes de producto a partir de descripciones en rumano, sin necesidad de un clasificador supervisado por categoría.
- Anotación semiautomática de datasets: generación de etiquetas preliminares para conjuntos de imágenes en rumano que después se revisan manualmente.
- Despliegue en entornos con memoria limitada: al ser un 45,62 % más pequeño que el modelo base, es adecuado para servicios de inferencia con presupuesto de VRAM reducido y foco exclusivo en rumano.
- Sistemas de recomendación visual: cálculo de similitud entre imágenes y descripciones textuales en rumano para sugerir contenido relacionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 204.381.698 parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,8 GB de pesos, y en fp16/bf16 alrededor de 0,4 GB, más el coste de procesar imágenes a 512×512.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100, H100 o L4 para despliegues de servidor.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de `transformers`; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-ron-32768` | 204.381.698 | no disponible | no disponible | Apache 2.0 | Hugging Face (31 descargas) |
| `google/siglip2-base-patch16-512` | 375.823.874 | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Hugging Face |
| Otras variantes podadas de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado directamente es su base `google/siglip2-base-patch16-512`: la variante podada reduce parámetros un 45,62 % y vocabulario un 87,20 %, a cambio de perder cobertura multilingüe y conservar solo rumano. No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario podado está optimizado para rumano; el rendimiento en otros idiomas puede degradarse notablemente al haberse eliminado tokens poco frecuentes en rumano.
- No se han publicado benchmarks que validen la degradación exacta frente al modelo base.
- Riesgo de alucinación en la clasificación: al ser un modelo de similitud, puede asignar etiquetas incorrectas cuando las categorías candidatas no cubren bien el contenido de la imagen.
- La poda del vocabulario puede afectar a la calidad de los embeddings de texto para términos raros o fuera del dominio minado (200.000 textos de `lbourdois/fineweb-2-trimming`).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de minado.
- No se documentan cuantizaciones oficiales ni requisitos de hardware validados; el despliegue en producción requiere validación propia.
- El modelo no genera texto ni soporta tool calling, agentes o razonamiento multi-paso; su uso se limita a tareas de embeddings y clasificación de cero disparos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-ron-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo SigLIP 2: https://arxiv.org/abs/2502.14786
