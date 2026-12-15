# alphaedge-ai/siglip2-base-patch16-512-ron-16384

## Resumen

`siglip2-base-patch16-512-ron-16384` es una versión recortada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google, publicada por el usuario alphaedge-ai. El modelo original `google/siglip2-base-patch16-512` tiene un vocabulario de 256.000 tokens; esta variante lo reduce a 16.384 tokens mediante la técnica de trimming, especializándolo para el idioma rumano (`ro`). El resultado es un modelo un 48,97% más pequeño en parámetros (191.798.786 frente a 375.823.874) y con un repo de 0,8 GB.

La relevancia de esta ficha radica en que ejemplifica una estrategia de compresión de vocabulario aplicada a un modelo multimodal de embeddings: mantiene la arquitectura SigLIP 2 (encoder de visión y texto con patch size 16 y resolución 512) pero elimina los tokens poco frecuentes en rumano, lo que reduce el uso de memoria y el tamaño de los embeddings de texto. El modelo se distribuye en formato safetensors y se integra con las librerías `sentence-transformers` y `transformers` para tareas de zero-shot image classification y similitud texto-imagen.

El pipeline declarado es `zero-shot-image-classification` y la licencia es Apache 2.0, lo que permite uso comercial con atribución. No obstante, al estar especializado en rumano, su rendimiento fuera de ese idioma puede degradarse significativamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer con patch size 16 y resolución 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 0,8 GB) |
| Idiomas soportados | Rumano (`ro`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`, un codificador visión-lenguaje que combina un encoder de imágenes con patch size de 16 píxeles a resolución 512 y un encoder de texto, entrenados conjuntamente con una función de pérdida sigmoidea (de ahí el nombre SigLIP). SigLIP 2 introduce mejoras en comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

El proceso de trimming consiste en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, eliminando los tokens menos relevantes para el rumano. Para ello se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Esta reducción del 93,60% en vocabulario se traduce en una reducción del 48,97% en parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo fases de RLHF o DPO (no aplica en un modelo de embeddings). Tampoco se detalla si el trimming incluye reentrenamiento de las capas de embedding o solo recorte de filas.

## Capacidades

- Clasificación de imágenes zero-shot: el modelo asigna etiquetas textuales candidatas a una imagen sin entrenamiento específico.
- Similitud texto-imagen: genera embeddings de texto e imagen comparables mediante `sentence-transformers`.
- Recuperación multimodal: búsqueda de imágenes por descripción textual o viceversa.
- Especialización en rumano: el vocabulario recortado está optimizado para textos en rumano.
- Integración con pipelines de `transformers` (`zero-shot-image-classification`) y con `SentenceTransformer`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión generativa, audio ni capacidades de agente.

## Casos de uso

- Clasificación automática de imágenes en catálogos rumanos: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en rumano para categorizar productos sin entrenamiento supervisado, aprovechando el vocabulario especializado.
- Búsqueda semántica de imágenes en rumano: generar embeddings de imagen y texto con `SentenceTransformer` y calcular similitudes para un motor de búsqueda visual en una web rumana.
- Moderación de contenido visual con etiquetas en rumano: clasificar imágenes frente a categorías predefinidas en rumano para filtrar contenido no deseado en plataformas locales.
- Organización de archivos fotográficos: etiquetar automáticamente imágenes con descripciones en rumano para facilitar la gestión de bibliotecas multimedia.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones textuales en rumano para sugerir productos o contenidos relacionados.
- Análisis de redes sociales en rumano: clasificar imágenes publicadas junto a textos en rumano para estudios de mercado o monitorización de marca.
- Accesibilidad: generar descripciones alternativas mediante clasificación zero-shot de imágenes para usuarios rumanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,8 GB en safetensors; en FP32 los 191,8 M de parámetros requieren aproximadamente 0,77 GB de pesos, más overhead de activaciones. En FP16/BF16 se reduce a unos 0,38 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y potencialmente `vLLM` o `TGI` si se adapta como modelo de embeddings (no confirmado en la información disponible). `llama.cpp` y `Ollama` no son aplicables directamente por ser un modelo de embeddings multimodal.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-ron-16384 | 191.798.786 | No disponible (embeddings) | Rumano | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | 375.823.874 | No disponible (embeddings) | Multilingüe | Apache 2.0 | Hugging Face |
| SigLIP 2 base (otras variantes trimmed) | Variable | No disponible (embeddings) | Según idioma | Apache 2.0 | Hugging Face |

El modelo comparado principal es su base original `google/siglip2-base-patch16-512`: este último es multilingüe y más grande, mientras que la variante trimmed sacrifica cobertura lingüística por eficiencia en rumano. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de SigLIP 2, hereda los sesgos del dataset de entrenamiento original.
- Riesgo de alucinación: al ser un modelo de clasificación/embeddings, no genera texto, pero puede asignar etiquetas incorrectas en clasificación zero-shot.
- Limitaciones de contexto o idioma: el vocabulario está recortado para rumano; el rendimiento en otros idiomas puede degradarse significativamente, según advierte la propia model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo tiene solo 32 descargas y 0 likes, lo que sugiere poca validación comunitaria. No se han publicado benchmarks que confirmen que el rendimiento se mantiene tras el trimming. La fecha de creación (2026-03-05) y actualización (2026-12-14) indican un modelo reciente.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-ron-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
