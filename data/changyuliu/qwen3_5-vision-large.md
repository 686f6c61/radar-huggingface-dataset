# ChangyuLiu/qwen3_5-vision-large

## Resumen

Qwen3.5 Vision (Large) es un codificador de imágenes independiente (image encoder) más un módulo de fusión de parches (patch merger) extraídos del modelo multimodal Qwen3.8-27B y publicados por el usuario ChangyuLiu en Hugging Face. No es un modelo generativo completo: su función es transformar imágenes en representaciones vectoriales densas, es decir, extracción de características visuales. Se carga en Transformers como la clase `Qwen3_5VisionModel`.

El componente principal es un transformer de 27 capas que opera sobre parches de 16 × 16 píxeles y devuelve características de 1152 dimensiones por parche. El merger espacial 2 × 2 original proyecta esas características a vectores de 5120 dimensiones. El conjunto suma 460.730.096 parámetros en BF16 (415.891.440 en el encoder y 44.838.656 en el merger), con un repositorio de 2,7 GB.

Su relevancia práctica es que permite reutilizar el front-end visual de un modelo multimodal grande de forma aislada, sin cargar el modelo de lenguaje asociado. Esto resulta útil para pipelines de visión por computador, sistemas de recuperación multimodal o investigación sobre representaciones visuales, con una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 27 capas (vision encoder) + patch merger espacial 2 × 2 |
| Parametros totales | 460.730.096 (415.891.440 encoder + 44.838.656 merger) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidad de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un codificador visual tipo transformer de 27 capas que procesa la imagen dividida en parches de 16 × 16 píxeles y produce características de 1152 dimensiones por parche. Sobre esas características actúa un merger espacial 2 × 2 que agrupa parches vecinos y proyecta el resultado a 5120 dimensiones, que es la salida en `pooler_output`. La salida por parche queda en `last_hidden_state`.

Los pesos proceden directamente del modelo base Qwen/Qwen3.8-27B, del que se han extraído el encoder y el merger. Por tanto, el entrenamiento del encoder es el del modelo multimodal original; no se documenta en la model card ningún entrenamiento adicional, proceso de ajuste fino, datos de entrenamiento, número de tokens ni técnicas de alineación como RLHF o DPO. Tampoco se describen innovaciones técnicas específicas más allá de la propia arquitectura de parches y merger.

Un detalle relevante de esta revisión: sustituye a una exportación anterior basada en Qwen3.5-397B-A17B cuyo merger devolvía características de 4096 dimensiones. Si se necesita esa dimensión de salida, hay que usar una revisión previa del repositorio.

## Capacidades

- Extracción de características de imagen por parche (`last_hidden_state`) y características fusionadas a nivel de imagen (`pooler_output`).
- Codificación de imágenes RGB en representaciones densas de 1152 y 5120 dimensiones.
- Integración directa con Transformers mediante `AutoImageProcessor` y `AutoModel`, cargando como `Qwen3_5VisionModel`.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No incluye generación de texto, razonamiento, código ni matemáticas: es exclusivamente un encoder visual.
- No dispone de soporte de tool calling, agentes ni capacidades multilingües, al no tener componente de lenguaje.
- No se documentan modos especiales (thinking, audio, visión generativa) más allá de la codificación de imagen.

## Casos de uso

- Recuperación de imágenes por similitud: usar `pooler_output` (5120 dimensiones) como embedding de imagen para indexar un catálogo y recuperar imágenes similares mediante búsqueda vectorial, sin necesidad de cargar el modelo de lenguaje completo.
- Sistemas de búsqueda multimodal texto-imagen: combinar los embeddings de imagen con un encoder de texto y un espacio común para búsqueda cruzada, aprovechando que el encoder proviene de un modelo alineado con lenguaje.
- Clasificación y etiquetado de imágenes: congelar el encoder y entrenar una cabeza ligera de clasificación sobre las características extraídas, útil cuando se necesita un backbone visual de calidad sin coste de inferencia de un LLM.
- Detección y segmentación con cabezas externas: usar `last_hidden_state` (características por parche de 16 × 16) como entrada a cabezas de detección o segmentación, ya que conserva la estructura espacial.
- Investigación en representaciones visuales: analizar qué información codifica cada capa del encoder de un modelo multimodal grande, o comparar representaciones entre revisiones (4096 vs. 5120 dimensiones).
- Preprocesado en pipelines de visión por computador: extraer características una sola vez y reutilizarlas en múltiples tareas posteriores, reduciendo el coste frente a ejecutar el modelo multimodal completo en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 460,7 M de parámetros ocupan aproximadamente 0,92 GB de pesos; con activaciones y procesado de imágenes, el pico se sitúa en torno a 1,5-2,5 GB según la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso en GPUs de 4-6 GB), y también en CPU para uso puntual.
- Opciones de despliegue: Transformers (vía `AutoModel`), endpoints de Hugging Face; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, ya que es un encoder visual y no un modelo de generación de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChangyuLiu/qwen3_5-vision-large | 460,7 M | 1152 / 5120 dims | Apache 2.0 | Hugging Face |
| Revisión previa (base Qwen3.5-397B-A17B) | no disponible | 4096 dims | Apache 2.0 | Revisiones anteriores del repo |
| Qwen/Qwen3.8-27B (modelo completo) | 27B (aproximado por nombre) | multimodal completo | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder visual, no un modelo generativo: no produce texto ni respuestas, solo representaciones vectoriales.
- La dimensión de salida del merger cambió respecto a la revisión anterior (5120 frente a 4096); código que dependa de 4096 dimensiones fallará con esta revisión.
- No se documentan datos de entrenamiento, sesgos ni evaluación de robustez del encoder.
- Riesgo de alucinación no aplica directamente al no generar texto, pero las representaciones pueden heredar sesgos del modelo base Qwen3.8-27B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base del que se extrajo.
- El repositorio tiene pocas descargas (20) y ningún like, por lo que su mantenimiento y soporte comunitario son limitados.
- No se especifican idiomas ni capacidades multilingües al no haber componente de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/qwen3_5-vision-large
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/ChangyuLiu/qwen3_5-vision-large/blob/main/LICENSE
