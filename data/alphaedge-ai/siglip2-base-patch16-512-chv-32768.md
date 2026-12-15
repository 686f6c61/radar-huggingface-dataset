# alphaedge-ai/siglip2-base-patch16-512-chv-32768

## Resumen

`siglip2-base-patch16-512-chv-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. Se ha optimizado para el idioma chuvasio (código ISO `cv`) mediante la reducción del vocabulario del tokenizador de 256.000 a 32.768 tokens, lo que disminuye el tamaño del modelo un 45,62 % (de 375,8 M a 204,4 M de parámetros) y reduce el espacio de embeddings de texto de forma sustancial.

El modelo conserva la arquitectura SigLIP 2 y la tarea original de clasificación de imágenes zero-shot y similitud texto-imagen, pero su vocabulario está especializado en chuvasio, por lo que su rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes. La reducción se apoya en el método de trimming descrito por Hugging Face y en un conjunto de 77.005 textos del dataset `lbourdois/fineweb-2-trimming`.

Es relevante para quienes despliegan modelos de visión-lenguaje en entornos con recursos limitados y necesitan cobertura específica del chuvasio, ya que permite reducir el peso en disco (0,8 GB en el repositorio) y la memoria de inferencia manteniendo la funcionalidad de clasificación y recuperación multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch 16, resolución 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos en fp32/bf16 según repo); cuantizaciones GGUF/ONNX no disponibles |
| Idiomas soportados | chuvasio (`cv`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-base-patch16-512`, un codificador dual imagen-texto con parches de 16x16 y resolución de entrada de 512x512. SigLIP 2 introduce mejoras sobre SigLIP original en comprensión semántica, localización y características densas, y está entrenado de forma multilingüe. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

La modificación respecto al modelo base consiste en un proceso de trimming del vocabulario: se minaron 77.005 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en chuvasio y se recortó el vocabulario de 256.000 a 32.768 tokens. Esto reduce los parámetros del modelo un 45,62 % y el tamaño del vocabulario un 87,20 %. No se especifica si hubo reentrenamiento adicional de los pesos tras el recorte, aunque la model card indica que el modelo recortado debería comportarse de forma similar al original en el idioma objetivo.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en chuvasio.
- Cálculo de similitud texto-imagen y generación de embeddings multimodales (imagen y texto) con `sentence-transformers`.
- Recuperación multimodal (image-text retrieval) en el dominio del chuvasio.
- Procesamiento de imágenes a resolución 512x512 con parches de 16x16.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Clasificación zero-shot de imágenes en chuvasio: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en chuvasio para categorizar imágenes sin entrenamiento específico, aprovechando el vocabulario recortado especializado.
- Recuperación texto-imagen en catálogos chuvasios: indexar embeddings de imágenes y consultas textuales en chuvasio con `sentence-transformers` para búsqueda semántica en bibliotecas digitales o archivos culturales.
- Moderación de contenido visual con etiquetas en chuvasio: clasificar imágenes frente a categorías predefinidas en ese idioma en plataformas locales.
- Sistemas de accesibilidad y descripción de imágenes en chuvasio: generar embeddings que permitan emparejar imágenes con descripciones textuales en chuvasio para aplicaciones de lectura asistida.
- Despliegue en entornos con recursos limitados: el modelo de 204 M de parámetros y 0,8 GB de repositorio cabe en GPUs de consumo y en CPU para inferencia por lotes, útil en proyectos con presupuesto de memoria reducido.
- Investigación lingüística y preservación del chuvasio: análisis de similitud entre imágenes y textos en chuvasio para estudios de corpus multimodales.
- Filtrado y curación de datasets: usar el modelo para clasificar o filtrar imágenes en pipelines de curación de datos en chuvasio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en fp32/bf16 para los pesos (204 M de parámetros), más memoria para activaciones y lotes de imágenes a 512x512.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y potencialmente `ONNX`/`Optimum` si se exporta; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un encoder de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-chv-32768` | 204,4 M | 32.768 | chuvasio | apache-2.0 | zero-shot image classification |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | multilingüe | apache-2.0 | zero-shot image classification |
| `google/siglip2-base-patch16-384` | no disponible | 256.000 | multilingüe | apache-2.0 | zero-shot image classification |

La principal diferencia frente al modelo base es el tamaño (45,62 % menor) y el vocabulario especializado en chuvasio, a costa de cobertura multilingüe. Frente a variantes de menor resolución como `siglip2-base-patch16-384`, este modelo mantiene la resolución 512 pero con vocabulario reducido.

## Limitaciones y advertencias

- El vocabulario recortado a 32.768 tokens está optimizado para chuvasio; el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes.
- Riesgo de alucinación y errores de clasificación en etiquetas fuera del dominio del chuvasio o con vocabulario no representado.
- No se documentan sesgos específicos, pero al derivar de un modelo multilingüe recortado pueden persistir sesgos del modelo base.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución; revisar obligaciones de la licencia del modelo base `google/siglip2-base-patch16-512`.
- No se especifica si hubo reentrenamiento tras el trimming, por lo que el rendimiento real en chuvasio debe validarse empíricamente.
- Longitud de contexto y detalles de entrenamiento no disponibles; no apto para tareas generativas ni de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-chv-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
