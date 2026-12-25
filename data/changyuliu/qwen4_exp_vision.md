# ChangyuLiu/qwen4_exp_vision

## Resumen

Qwen4 Exp Vision es un codificador de imágenes independiente (vision encoder) extraído del modelo Qwen3.8-Flash-Next de Qwen. Lo publica el usuario ChangyuLiu en Hugging Face y su función es convertir imágenes en representaciones vectoriales de características (embeddings visuales), no generar texto ni responder preguntas. El repositorio incluye tanto el codificador de 27 capas como el módulo de fusión espacial (patch merger) original, ambos en un único `model.safetensors` en precisión BF16.

Con 415.891.440 parámetros en el codificador y 33.039.616 en el merger (448.931.056 en total según los metadatos del Hub), el modelo procesa parches de 16 × 16 píxeles y devuelve características de 1152 dimensiones por parche; el merger 2 × 2 reduce la resolución espacial y amplía la dimensión a 2560. Es relevante porque permite reutilizar el front-end visual de un modelo multimodal grande de forma aislada, por ejemplo para extracción de features, búsqueda visual o como componente de pipelines propios, sin cargar el modelo completo.

La información disponible sobre entrenamiento, idiomas y rendimiento es muy limitada: se trata de un repositorio recién creado, con 0 descargas y 0 likes, y la model card solo documenta arquitectura, uso y licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer de 27 capas con patch embedding de 16 × 16 y patch merger 2 × 2 |
| Parámetros totales | 448.931.056 (415.891.440 encoder + 33.039.616 merger) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no hay ventana de tokens documentada) |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (BF16), cargable con `transformers` como `Qwen4ExpVisionModel` |

## Arquitectura y entrenamiento

El modelo es un codificador visual tipo transformer de 27 capas que divide la imagen en parches de 16 × 16 píxeles y produce características de 1152 dimensiones por parche (`last_hidden_state`). Incluye además el merger espacial 2 × 2 original de Qwen3.8-Flash-Next, que agrupa bloques de 2 × 2 parches y proyecta a 2560 dimensiones (`pooler_output`). Ambos componentes se almacenan juntos en `model.safetensors` y se cargan mediante `AutoModel` con la clase `Qwen4ExpVisionModel` de Transformers, usando `AutoImageProcessor` para el preprocesado (incluye `pixel_values` e `image_grid_thw`).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo etapas de ajuste fino adicionales tras la extracción del modelo base Qwen3.8-Flash-Next. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura heredada del modelo base.

## Capacidades

- Extracción de características de imágenes: devuelve embeddings por parche de 1152 dimensiones y embeddings fusionados de 2560 dimensiones.
- Procesamiento de imágenes RGB con preprocesado estándar de Transformers (`AutoImageProcessor`).
- Soporte de rejilla variable mediante `image_grid_thw`, lo que permite imágenes de distintas resoluciones y relaciones de aspecto.
- Uso como componente visual en pipelines multimodales propios (por ejemplo, conectado a un LLM o a una cabeza de clasificación).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Búsqueda visual y recuperación de imágenes: generar embeddings con `pooler_output` (2560 dimensiones) para indexar un catálogo de imágenes y recuperar las más similares mediante similitud coseno.
- Clasificación de imágenes con cabeza propia: congelar el encoder y entrenar un clasificador lineal o MLP sobre las características fusionadas para tareas de dominio específico (defectos industriales, categorización de productos).
- Segmentación y detección densa: usar `last_hidden_state` (características por parche de 1152 dimensiones) como entrada a cabezas de segmentación o detección, aprovechando la rejilla espacial preservada.
- Componente visual de un VLM propio: sustituir o reutilizar el front-end visual de Qwen3.8-Flash-Next en un pipeline multimodal casero, conectando el merger de 2560 dimensiones a un proyector y a un LLM.
- Filtrado y deduplicación de datasets de imágenes: calcular embeddings a gran escala para detectar imágenes duplicadas o casi duplicadas antes de entrenar otros modelos.
- Análisis de imágenes médicas o satelitales: extraer representaciones con un encoder preentrenado en un modelo multimodal grande y ajustar cabezas ligeras para tareas específicas con pocos datos etiquetados.
- Sistemas de recomendación visual: representar productos o contenidos visuales como vectores y combinarlos con señales de usuario para ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,9 GB de pesos (448,9 M de parámetros), más activaciones; en la práctica cabe holgadamente en menos de 2 GB para imágenes de resolución moderada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, etc.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes bajos.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoImageProcessor` (método documentado); no se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI, y al ser un encoder de visión puro estas herramientas no son aplicables directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 Exp Vision (este) | 448,9 M | Vision encoder + merger | Parches 16 × 16, rejilla variable | qwen-community-1.0 | Hugging Face (repo de terceros) |
| Qwen3.8-Flash-Next (base) | No disponible | Modelo multimodal completo | No disponible | qwen-community-1.0 | Hugging Face (Qwen) |
| SigLIP / CLIP ViT-B | ~86-150 M | Vision encoder | Resolución fija típica 224-384 px | Apache 2.0 / MIT (según variante) | Hugging Face |
| DINOv2 ViT-B/14 | ~86 M | Vision encoder self-supervised | Parches 14 × 14, resolución variable | Apache 2.0 | Hugging Face |

La comparativa es aproximada: no hay datos de rendimiento publicados para Qwen4 Exp Vision que permitan comparar calidades con SigLIP, CLIP o DINOv2.

## Limitaciones y advertencias

- Repositorio de terceros (ChangyuLiu) con 0 descargas y 0 likes: no hay validación comunitaria ni garantías de mantenimiento.
- No se documentan benchmarks ni evaluación de calidad de las características extraídas.
- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones específicas; conviene revisar el archivo LICENSE antes de uso comercial.
- Al ser un encoder sin cabeza de tarea, no produce predicciones directamente: requiere añadir cabezas o pipelines propios.
- No hay información sobre sesgos, datos de entrenamiento ni posibles sesgos visuales heredados del modelo base.
- No se documenta el comportamiento con imágenes de resoluciones extremas ni el límite práctico de `image_grid_thw`.
- El código de ejemplo usa `dtype="auto"` y `torch.inference_mode()`; requiere versiones de Transformers que incluyan la clase `Qwen4ExpVisionModel`.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí el riesgo de embeddings poco representativos en dominios alejados de los datos de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChangyuLiu/qwen4_exp_vision
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia Qwen Community License 1.0: archivo LICENSE dentro del repositorio
