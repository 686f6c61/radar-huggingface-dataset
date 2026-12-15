# alphaedge-ai/siglip2-giant-opt-patch16-384-pan-32768

## Resumen

`siglip2-giant-opt-patch16-384-pan-32768` es una versión "trimmed" (podada en vocabulario) del modelo SigLIP 2 giant de Google, publicada por el usuario alphaedge-ai. Se trata de un codificador visión-lenguaje (vision-language encoder) bimodal orientado a tareas de clasificación de imágenes zero-shot y similitud texto-imagen, no de un modelo generativo. La poda reduce el vocabulario de 256.000 a 32.768 tokens, lo que disminuye el tamaño del modelo un 13,74% (de 1.871.885.426 a 1.614.722.162 parámetros) y su huella de memoria, a costa de perder cobertura lingüística fuera del punjabi.

El modelo conserva la arquitectura y los pesos del SigLIP 2 giant original (patch size 16, resolución 384), pero con un vocabulario especializado en punjabi (código `pa`). Está pensado para escenarios donde solo se necesitan etiquetas o consultas en punjabi y se quiere ahorrar memoria y almacenamiento. El repo ocupa 6,5 GB y se distribuye en formato safetensors, con integración en `sentence-transformers` y en el pipeline `zero-shot-image-classification` de Transformers.

Su relevancia es acotada: es un modelo de nicho, con muy pocas descargas (29) y sin likes, orientado a desarrolladores que trabajan con punjabi y necesitan un codificador multimodal más ligero que el original. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder bimodal, patch size 16, resolución 384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Punjabi (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-giant-opt-patch16-384`, un codificador visión-lenguaje de la familia SigLIP 2 descrita en el paper arXiv:2502.14786 (Tschannen et al., 2025). SigLIP 2 emplea un objetivo de pérdida sigmoide sobre pares imagen-texto y arquitecturas ViT para la torre visual y transformer para la torre textual, con mejoras en comprensión semántica, localización y features densas respecto a SigLIP original. El sufijo `opt` indica la variante optimizada del modelo base, y `patch16-384` fija el tamaño de parche (16x16) y la resolución de entrada (384x384).

La modificación respecto al original es una poda de vocabulario ("trimming") documentada en el blog de Hugging Face "Introduction to Trimming". Se minaron 26.653 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en punjabi y recortar el vocabulario de 256.000 a 32.768 tokens (reducción del 87,20%). Esto elimina los embeddings de tokens no usados en punjabi, reduciendo el número de parámetros totales un 13,74%. No se documenta reentrenamiento adicional ni ajuste fino tras la poda; el modelo resultante debería comportarse de forma similar al original en punjabi, pero degradarse en otros idiomas.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en punjabi.
- Similitud texto-imagen (embeddings conjuntos) para búsqueda y recuperación multimodal.
- Generación de embeddings de imagen y de texto por separado con `sentence-transformers`.
- Comprensión semántica y localización heredadas de SigLIP 2 (features densas).
- Soporte multilingüe limitado al punjabi tras la poda de vocabulario.
- No es un modelo generativo: no produce texto libre, no hace razonamiento ni tool calling.
- No soporta agentes, function calling ni modos de razonamiento extendido.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en punjabi: usar el pipeline `zero-shot-image-classification` con listas de etiquetas candidatas para etiquetar catálogos, fotos de producto o contenido de redes en punjabi sin entrenamiento específico.
- Búsqueda multimodal en punjabi: indexar imágenes y consultas textuales en punjabi como embeddings y recuperar por similitud coseno en un motor vectorial, aprovechando la reducción de memoria del vocabulario podado.
- Moderación de contenido visual con categorías en punjabi: definir etiquetas de riesgo o categorías y aplicar clasificación zero-shot sobre flujos de imágenes.
- Sistemas de recomendación visual: calcular similitud entre descripciones en punjabi y miniaturas para ordenar resultados en un feed.
- Etiquetado de datasets para entrenamiento posterior: generar etiquetas preliminares en punjabi sobre grandes volúmenes de imágenes antes de revisión humana.
- Despliegue en entornos con memoria limitada: al ser un 13,74% más pequeño que el original, encaja mejor en servidores con GPU de gama media que el SigLIP 2 giant completo, siempre que el dominio sea punjabi.
- Análisis de accesibilidad o descripción de imágenes: generar embeddings de imagen y emparejarlos con descripciones candidatas en punjabi para sistemas de asistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB solo para pesos (1.614.722.162 parámetros x 2 bytes), más overhead de activaciones y del pipeline; en la práctica, entre 4 y 6 GB según el tamaño de lote y la resolución de entrada (384x384).
- En fp32: unos 6,5 GB solo de pesos, más activaciones; se recomienda fp16 o bf16.
- GPU recomendadas: NVIDIA A100, H100 o L40S para servidores; RTX 4090, RTX 3090 o RTX A6000 para estaciones de trabajo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) usando fp16 y lotes pequeños.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, servidores de embeddings compatibles con `sentence-transformers` (por ejemplo, Text Embeddings Inference); no se documentan variantes GGUF para llama.cpp ni soporte en Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-pan-32768` | 1.614.722.162 | 32.768 | Punjabi | Apache 2.0 | Versión podada, 13,74% más pequeña |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | 256.000 | Multilingüe | Apache 2.0 | Modelo base original, mayor cobertura lingüística |
| SigLIP 2 base/large (otras variantes de la familia) | No disponible en la información | No disponible | Multilingüe | Apache 2.0 | Alternativas más pequeñas de la misma familia; datos concretos no disponibles |

La comparativa se limita al modelo base y a la familia SigLIP 2; no se dispone de datos de benchmarks ni de otros modelos podados comparables en la información proporcionada.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens no usados en punjabi: el modelo puede degradarse notablemente en otros idiomas, incluido el inglés.
- Es un modelo de embeddings y clasificación, no generativo: no sirve para chat, generación de texto ni razonamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas con alta confianza si las etiquetas candidatas no se ajustan al dominio.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la poda en precisión respecto al original.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft; conviene revisar las obligaciones de la licencia del modelo base (también Apache 2.0).
- Repositorio con muy poca tracción (29 descargas, 0 likes) y actualizado en 2026: no hay garantía de mantenimiento ni soporte por parte del autor.
- El pipeline de ejemplo en la model card usa etiquetas de ejemplo en inglés ("Potential label 1 in Punjabi"); en producción deben sustituirse por etiquetas reales en punjabi.
- No se documentan variantes cuantizadas ni formatos GGUF: el despliegue en CPU o en entornos sin GPU no está cubierto por la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-pan-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
