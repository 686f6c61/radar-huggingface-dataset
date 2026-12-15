# alphaedge-ai/siglip2-base-patch16-512-sun-16384

## Resumen

`siglip2-base-patch16-512-sun-16384` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, optimizada específicamente para el idioma sundanés mediante la reducción del vocabulario de tokens de 256.000 a 16.384. Lo publica el usuario `alphaedge-ai` y se apoya en la metodología de trimming documentada por Loïck Bourdois y el equipo de Hugging Face, usando textos extraídos del dataset `lbourdois/fineweb-2-trimming`.

El modelo conserva la arquitectura SigLIP 2 (pares de codificadores de imagen y texto con pérdida sigmoidea) y la resolución de entrada de 512 píxeles con parches de 16x16 del modelo base, pero reduce el número de parámetros totales de 375.823.874 a 191.798.786 (un 48,97% menos), lo que se traduce en un repositorio de 0,8 GB y una huella de memoria notablemente menor.

Es relevante porque demuestra una técnica práctica de compresión de vocabulario para lenguas de bajos recursos: mantiene el pipeline de `zero-shot-image-classification` y la compatibilidad con `sentence-transformers` para similitud texto-imagen, a costa de degradar el rendimiento fuera del sundanés. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual imagen-texto con pérdida sigmoidea), parches de 16x16 a resolución 512 |
| Parametros totales | 191.798.786 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings imagen-texto; no es un modelo generativo con ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo del podado; el resto de idiomas del modelo base queda degradado al eliminar tokens |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Tamano del repositorio | 0,8 GB |
| Modelo base | google/siglip2-base-patch16-512 |
| Vocabulario | 16.384 tokens (reducción del 93,60% frente a los 256.000 del original) |
| Dataset de minado | lbourdois/fineweb-2-trimming (102.316 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del base `google/siglip2-base-patch16-512`: un codificador de visión tipo ViT con parches de 16x16 y resolución de entrada de 512 píxeles, emparejado con un codificador de texto, entrenados con una función de pérdida sigmoidea sobre pares imagen-texto en lugar del contraste softmax clásico de CLIP. SigLIP 2 añade mejoras de comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

El proceso de trimming consiste en identificar los tokens del vocabulario del tokenizador y de la matriz de embeddings de texto que son más frecuentes en un corpus del idioma objetivo (en este caso, 102.316 textos en sundanés procedentes de `lbourdois/fineweb-2-trimming`), conservar únicamente esos 16.384 tokens y descartar el resto, recortando en consecuencia las filas correspondientes de la matriz de embeddings. No se ha realizado un reentrenamiento completo documentado: el autor indica que el modelo podado "debería comportarse de forma similar al original" dentro del idioma objetivo, pero advierte de que puede rendir peor en otros idiomas. No se documentan detalles de RLHF, DPO ni fases de ajuste adicionales.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas textuales arbitrarias (en sundanés) a una imagen y obtener puntuaciones de probabilidad.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers` (`model.encode` y `model.similarity`).
- Recuperación multimodal: búsqueda de imágenes por descripción textual o viceversa dentro del vocabulario sundanés.
- Representaciones densas de imagen y texto para tareas de visión-lenguaje (el modelo base SigLIP 2 incluye capacidades de localización y características densas).
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al sundanés; el podado elimina tokens de otros idiomas y degrada su rendimiento.
- Capacidad especial: no es un modelo de chat ni tiene modo de razonamiento; es un codificador de embeddings.

## Casos de uso

- Clasificación automática de imágenes en sundanés: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas escritas en sundanés para categorizar fotos sin entrenamiento específico, aprovechando la reducción de memoria del vocabulario podado.
- Búsqueda visual en catálogos locales: indexar embeddings de imágenes de productos y recuperarlos mediante consultas de texto en sundanés con `sentence-transformers`, gracias a la similitud coseno entre embeddings de imagen y texto.
- Moderación de contenido con etiquetas en sundanés: definir categorías textuales (por ejemplo, contenido sensible) y puntuar imágenes entrantes en tiempo casi real con un modelo de 191M de parámetros que cabe en GPU de consumo.
- Etiquetado de datasets para lenguas de bajos recursos: generar etiquetas zero-shot sobre corpus de imágenes para preanotar datos de entrenamiento en sundanés antes de una revisión humana.
- Filtrado de imágenes en pipelines de datos web: descartar o clasificar imágenes según descripciones textuales en sundanés durante la curación de datasets, aprovechando la huella de 0,8 GB del repositorio.
- Sistemas de accesibilidad o descripción visual: emparejar imágenes con descripciones breves en sundanés para generar alternativas textuales o verificar la correspondencia imagen-texto en aplicaciones locales.
- Prototipado en entornos con recursos limitados: desplegar un codificador multimodal en una sola GPU consumer o incluso en CPU para demos y pruebas de concepto centradas en sundanés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta métricas de compresión (vocabulario reducido un 93,60% y parámetros reducidos un 48,97%), sin valores de exactitud, recall ni comparativas numéricas frente al modelo original en tareas de clasificación o recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en precisión completa (fp32) para los 191,8M de parámetros, y del orden de 0,2-0,4 GB en fp16/bf16; el repositorio ocupa 0,8 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funcionan RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de embeddings compatibles con sentence-transformers; no se documentan variantes GGUF para llama.cpp ni soporte específico de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-sun-16384 | 191,8M | 16.384 | 512 px, parches 16x16 | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | 375,8M | 256.000 | 512 px, parches 16x16 | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-384 | No disponible en la informacion | No disponible | 384 px, parches 16x16 | Apache 2.0 | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | No disponible en la informacion | No disponible | 224 px, parches 32x32 | MIT (según publicación original) | Hugging Face |

La comparativa se limita a los datos disponibles: el modelo podado reduce parámetros y vocabulario frente a su base, pero no hay cifras de rendimiento publicadas que permitan afirmar equivalencia o pérdida de calidad en tareas concretas. Frente a CLIP ViT-B/32, SigLIP 2 aporta resolución de entrada mayor (512 px frente a 224 px) y pérdida sigmoidea, aunque no se dispone de comparación numérica en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo entrenado con datos web, es previsible que herede sesgos del corpus original, pero no se detallan.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto libre), pero las puntuaciones de similitud pueden ser poco fiables fuera del dominio o del idioma objetivo.
- Limitaciones de contexto o idioma: el podado elimina tokens no frecuentes en sundanés, por lo que el rendimiento en otros idiomas (incluido el castellano) puede degradarse notablemente; el autor lo advierte explícitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: no se han publicado benchmarks que validen la equivalencia con el modelo original; el proceso de minado usó 102.316 textos, una muestra limitada que puede no cubrir todo el vocabulario real del sundanés; el modelo tiene 27 descargas y 0 likes, sin evidencia de validación comunitaria; no se documentan cuantizaciones ni formatos alternativos para despliegue en entornos sin PyTorch.
- Al ser un modelo de embeddings y no generativo, no debe esperarse soporte de chat, instrucciones, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-sun-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadísticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-base-patch16-512-16384.png
