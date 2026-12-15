# alphaedge-ai/siglip2-giant-opt-patch16-384-tat-32768

## Resumen

`siglip2-giant-opt-patch16-384-tat-32768` es una versión recortada (trimmed) del modelo de visión-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por `alphaedge-ai`. Se trata de un encoder SigLIP 2 de tipo vision-language, especializado en tareas de similitud texto-imagen y clasificación de imágenes zero-shot, cuyo vocabulario ha sido reducido de 256.000 a 32.768 tokens para optimizarlo en tártaro (código de idioma `tt`).

El recorte de vocabulario reduce el tamaño del modelo un 13,74% (de 1.871.885.426 a 1.614.722.162 parámetros) y el vocabulario un 87,20%, lo que disminuye la huella de memoria y acelera la inferencia en el idioma objetivo. El modelo conserva la arquitectura y los pesos del original, pero elimina los tokens poco frecuentes en tártaro, por lo que su rendimiento en otros idiomas puede degradarse.

Es relevante porque demuestra una técnica práctica de adaptación de modelos multimodales a idiomas de bajos recursos sin reentrenamiento completo, manteniendo la licencia Apache 2.0 del modelo base y publicando el dataset de minería de tokens utilizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer) |
| Parámetros totales | 1.614.722.162 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base es cuantizado según metadatos) |
| Idiomas soportados | tártaro (`tt`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6.5 GB |
| Tamaño de vocabulario | 32.768 tokens (original: 256.000) |
| Tamaño de parche | 16 px |
| Resolución de entrada | 384 px |
| Pipeline | zero-shot-image-classification |
| Librería | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un SigLIP 2 (descrito en el paper arXiv:2502.14786), un encoder vision-language que proyecta imágenes y textos a un espacio compartido para tareas de similitud y clasificación zero-shot. La variante `giant-opt-patch16-384` usa parches de 16×16 píxeles y resolución de entrada de 384 px. El modelo base fue entrenado por Google con objetivos de contraste imagen-texto y mejoras en comprensión semántica, localización y características densas.

El proceso de trimming aplicado por `alphaedge-ai` reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en tártaro. Para ello se minaron 27.911 textos del dataset `lbourdois/fineweb-2-trimming`. Los pesos de las filas del vocabulario correspondientes a tokens eliminados se descartan, y los restantes se conservan, lo que explica la reducción del 13,74% en parámetros. No se ha realizado un reentrenamiento completo del modelo tras el recorte, por lo que el rendimiento en tártaro debería ser similar al original, mientras que en otros idiomas puede verse afectado.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en tártaro.
- Similitud texto-imagen (embeddings conjuntos) vía `sentence-transformers`.
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Comprensión semántica de imágenes y localización (capacidades heredadas de SigLIP 2).
- Soporte multilingüe limitado al tártaro tras el recorte de vocabulario.
- No es un modelo generativo de texto: no produce respuestas ni razonamiento en lenguaje natural.
- No dispone de tool calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Clasificación automática de imágenes en tártaro: etiquetar fotografías con categorías candidatas definidas en tártaro usando el pipeline `zero-shot-image-classification`, sin necesidad de entrenar un clasificador específico.
- Búsqueda multimodal en tártaro: indexar imágenes y consultas textuales en un espacio vectorial común para recuperación texto-imagen en aplicaciones de catálogo o archivo.
- Moderación de contenido visual con etiquetas en tártaro: clasificar imágenes frente a un conjunto de etiquetas de contenido sensible definidas por el operador.
- Organización de archivos fotográficos: agrupar imágenes por similitud semántica mediante embeddings de imagen generados por el modelo.
- Sistemas de recomendación visual: calcular similitudes entre imágenes y descripciones textuales en tártaro para sugerir contenido relacionado.
- Etiquetado de datasets para entrenamiento posterior: usar el modelo como anotador zero-shot de imágenes en tártaro para construir conjuntos de datos etiquetados.
- Filtrado de contenido en plataformas locales en tártaro: clasificar imágenes entrantes contra etiquetas predefinidas antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de tamaño (reducción de vocabulario del 87,20% y de parámetros del 13,74%) y el número de textos usados para la minería (27.911).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB solo para pesos (1.614.722.162 parámetros × 2 bytes), más overhead de activaciones y del encoder de texto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,8 GB para pesos.
- GPU recomendadas para producción: A100, H100, L40S o A10G para lotes grandes; RTX 4090 o RTX 3090 para inferencia de una sola petición.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 8 GB o más en fp16; en cuantización de 8 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y servidores de embeddings compatibles con sentence-transformers; no se indica soporte explícito de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-tat-32768 | 1.614.722.162 | 32.768 | tártaro | apache-2.0 | safetensors |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingüe | apache-2.0 | safetensors |
| SigLIP 2 base/so400m (otras variantes) | no disponible en la información | no disponible | multilingüe | apache-2.0 | safetensors |

El modelo trimmed ofrece un 13,74% menos de parámetros y un 87,20% menos de vocabulario que el original de Google, a cambio de perder cobertura multilingüe fuera del tártaro. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en tártaro, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- No es un modelo generativo: no produce texto, razonamiento ni respuestas conversacionales.
- No se han publicado benchmarks que validen el rendimiento tras el trimming; la afirmación de que "debería rendir de forma similar al original" no está respaldada por métricas en la información disponible.
- Riesgo de alucinación en clasificación zero-shot: las etiquetas candidatas deben estar en tártaro y bien definidas; etiquetas ambiguas o fuera de dominio pueden producir asignaciones incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución del modelo base de Google.
- El modelo tiene solo 32 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada.
- La fecha de creación (2026-06-05) y actualización (2026-12-15) son posteriores a la información de benchmarks disponible; no hay evidencia de evaluación independiente.
- El pipeline declarado es `zero-shot-image-classification`, pero el uso vía `sentence-transformers` para similitud texto-imagen también está documentado; conviene validar ambos flujos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-tat-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadísticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-giant-opt-patch16-384-32768.png
