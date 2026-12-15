# alphaedge-ai/siglip2-base-patch16-512-deu-16384

## Resumen

`siglip2-base-patch16-512-deu-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo aplica una reducción de vocabulario específica para alemán: pasa de 256.000 tokens a 16.384, lo que reduce el número de parámetros de 375.823.874 a 191.798.786 (un 48,97% menos) y el tamaño del repositorio a 0,8 GB.

El modelo conserva la arquitectura SigLIP 2 y la tarea de clasificación de imágenes zero-shot, pero está optimizado para textos en alemán. Al eliminar los tokens poco frecuentes en ese idioma, se obtiene una huella de memoria mucho menor a costa de degradar el rendimiento en otros idiomas.

Es relevante para despliegues en producción con restricciones de memoria o latencia donde el dominio lingüístico es exclusivamente alemán, ya que permite servir un codificador visión-lenguaje con la mitad de parámetros manteniendo un comportamiento cercano al modelo original según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos en precisión original); cuantizaciones adicionales no disponibles |
| Idiomas soportados | alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`: un codificador de imágenes con parches de 16x16 y resolución de entrada de 512 píxeles, emparejado con un codificador de texto, entrenado con una función de pérdida sigmoidea (SigLIP). El modelo base fue desarrollado por Google y presentado en el paper "SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features" (arXiv:2502.14786).

Sobre ese modelo base, `alphaedge-ai` aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en minar los tokens más relevantes para el alemán usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y recortar el vocabulario del tokenizador y las matrices de embeddings asociadas de 256.000 a 16.384 tokens. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas propias más allá del recorte de vocabulario.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas en alemán.
- Generación de embeddings de imagen y de texto para similitud texto-imagen (vía `sentence-transformers`).
- Recuperación y búsqueda multimodal texto-imagen en alemán.
- Integración con la librería `sentence-transformers` y con el pipeline `zero-shot-image-classification` de `transformers`.
- Capacidad multilingüe limitada: el vocabulario recortado está optimizado para alemán, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni modo thinking: es un codificador, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en catálogos alemanes: usar el pipeline de zero-shot image classification con etiquetas candidatas en alemán para etiquetar productos sin entrenamiento específico.
- Búsqueda visual en alemán: indexar imágenes con `model.encode(images)` y consultar con descripciones textuales en alemán mediante similitud coseno.
- Moderación de contenido con etiquetas en alemán: clasificar imágenes contra categorías definidas en alemán en un pipeline de revisión.
- Filtrado de imágenes en plataformas de contenido germano-parlantes: reducir el coste de memoria al servir un codificador visión-lenguaje con la mitad de parámetros.
- Sistemas de recomendación visual: generar embeddings de imagen para similitud entre productos en un catálogo alemán.
- Anotación asistida de datasets: pre-etiquetar imágenes con etiquetas candidatas en alemán antes de la revisión humana.
- Despliegue en entornos con memoria limitada: al tener 191,8 M de parámetros y 0,8 GB de repositorio, cabe en GPUs de gama media para inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo recortado "debería comportarse de forma similar al original" con 16.384 tokens, pero no se proporcionan métricas concretas (MMLU, ImageNet, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,8 GB en fp32 para los pesos (191,8 M de parámetros); en fp16/bf16 aproximadamente 0,4 GB. La memoria adicional para imágenes de 512x512 y lotes depende del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia por lotes pequeños; A100, H100 o RTX 4090 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en GPUs consumer con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, RTX 4090).
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de `transformers`. No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-deu-16384` | 191.798.786 | no disponible | alemán | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` | 375.823.874 | no disponible | multilingüe | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-384` | no disponible | no disponible | multilingüe | Apache 2.0 | Hugging Face |

El modelo recortado reduce parámetros un 48,97% respecto al original `google/siglip2-base-patch16-512`, a cambio de restringir el soporte lingüístico al alemán. Frente a otras variantes de SigLIP 2 de menor resolución (como la de 384 píxeles), la versión recortada mantiene la resolución de 512 píxeles pero con vocabulario reducido.

## Limitaciones y advertencias

- El vocabulario recortado está optimizado para alemán; el rendimiento en otros idiomas puede degradarse significativamente.
- Riesgo de alucinación en clasificación: al ser un modelo de similitud, puede asignar etiquetas incorrectas cuando las etiquetas candidatas no se corresponden con el contenido de la imagen.
- No se han publicado benchmarks que validen la degradación real frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base `google/siglip2-base-patch16-512`.
- Es un codificador, no un modelo generativo: no soporta generación de texto, tool calling ni razonamiento multi-paso.
- La longitud de contexto y las cuantizaciones disponibles no están documentadas en la información proporcionada.
- El modelo fue creado en 2026-03-05 y actualizado en 2026-12-14; conviene verificar la versión vigente antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-deu-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
