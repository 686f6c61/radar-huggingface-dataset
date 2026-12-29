# ChangyuLiu/moonvit-v2

## Resumen

MoonViT-V2 es un codificador de imágenes independiente extraído del modelo multimodal Kimi K3.1 Pro de Moonshot AI. Lo publica el usuario ChangyuLiu en Hugging Face como un modelo de extracción de características visuales (`image-feature-extraction`) que permite reutilizar el componente de visión del modelo original sin cargar el modelo completo. Se distribuye en safetensors con código personalizado para Transformers bajo `trust_remote_code`.

La arquitectura es un transformer ViT de 27 capas con parches de 14 x 14 píxeles que agrupa cuatro características de 1024 dimensiones por cada bloque espacial 2 x 2. La proyección original de fusión de parches (patch-merger) de 7168 dimensiones se ofrece por separado en `projector.safetensors`. El repositorio ocupa 0,9 GB y está en BF16, lo que es coherente con un encoder visual de tamaño moderado.

Su relevancia práctica es acotada: la información disponible es escasa (51 descargas, sin likes, sin datos de benchmarks ni de idiomas) y su valor principal es servir como pieza reutilizable para pipelines de visión por computador que necesiten las características intermedias del encoder de Kimi K3.1 Pro, por ejemplo para clasificación, recuperación multimodal o experimentos de investigación con el espaciado de parches y la fusión originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT de 27 capas, parches de 14 x 14, agrupación 2 x 2 (4 features de 1024 dims por bloque) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3-1-pro (licencia `other` heredada del modelo base) |
| Formato de pesos | safetensors (`model.safetensors`; proyector separado en `projector.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un encoder de visión basado en transformer (ViT) de 27 capas, extraído del componente visual de Kimi K3.1 Pro. Procesa imágenes con parches de 14 x 14 píxeles y devuelve características agrupadas por bloques espaciales 2 x 2: la salida tiene forma `(num_blocks, 4, 1024)`. La proyección de fusión de parches (patch-merger MLP) original, de 7168 dimensiones, se publica aparte y puede aplicarse mediante la clase `PatchMergerMLPV2` incluida en el código del repositorio.

La implementación se basa en la referencia de Kimi K3 de Moonshot AI, cuya configuración de visión coincide con la de K3.1 Pro. El procesador de imágenes utiliza los ajustes y el transform de K3.1 Pro. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el proceso de ajuste (RLHF/DPO) ni innovaciones de entrenamiento específicas para este modelo extraído.

## Capacidades

- Extracción de características de imágenes en formato tensor `(num_blocks, 4, 1024)`.
- Proyección opcional a un espacio de mayor dimensión (7168) mediante `projector.safetensors`.
- Procesamiento de imágenes con un preprocesador basado en los ajustes de Kimi K3.1 Pro.
- Integración con Transformers mediante `AutoImageProcessor` y `AutoModel` con `trust_remote_code=True`.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo, al ser un encoder visual puro.

## Casos de uso

- Recuperación de imágenes por similitud: se extraen las características por bloque y se comparan con embeddings de consulta para búsqueda visual y filtrado de duplicados.
- Sistemas de clasificación visual con cabezales propios: las características de 1024 dims por bloque sirven como entrada a clasificadores ligeros sin recargar el modelo completo.
- Pipelines de visión para investigación: permite reproducir el procesamiento visual de Kimi K3.1 Pro en experimentos de ablación (tamaño de parche, agrupación 2 x 2) sin la carga del modelo multimodal.
- Identificación de regiones espaciales: al mantener la estructura por bloques 2 x 2, las características conservan correspondencia espacial útil para tareas de localización o segmentación con modelos posteriores.
- Integración en sistemas multimodales propios: al aplicar el projector original se obtienen embeddings en el espacio esperado por el LLM de Kimi K3.1 Pro, permitiendo construir variantes personalizadas.
- Servicio de embeddings visuales: el tamaño de 0,9 GB en BF16 permite desplegarlo en GPU moderadas para ofrecer embeddings bajo demanda en aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,9 GB (principalmente pesos en safetensors), por lo que la huella es acotada en comparación con modelos multimodales completos, pero no se publican cifras exactas.
- GPU recomendadas: no disponible. Un modelo de visión de tamaño moderado en BF16 suele ejecutarse en GPU consumer, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí según el tamaño del repo, aunque no se confirma con datos de la model card.
- Opciones de despliegue: Transformers con `AutoModel.from_pretrained(..., trust_remote_code=True)`; no se documentan vLLM, llama.cpp, Ollama ni TGI específicos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChangyuLiu/moonvit-v2 | Encoder ViT 27 capas, parches 14x14 | No aplica | kimi-k3-1-pro (`other`) | Hugging Face, safetensors, `trust_remote_code` |
| moonshotai/Kimi-K3.1-Pro | Modelo multimodal completo | No disponible en la información | kimi-k3-1-pro | Hugging Face |
| moonshotai/Kimi-K3 | Modelo multimodal completo | No disponible en la información | Kimi K3 | Hugging Face |

No se dispone de información suficiente para comparar el rendimiento numérico de MoonViT-V2 con alternativas; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un encoder visual independiente, no un modelo generativo: no produce texto ni respuestas.
- No se han publicado datos de entrenamiento, idiomas ni benchmarks, por lo que el rendimiento real no está verificado.
- Requiere `trust_remote_code=True` y clases personalizadas, lo que implica revisar el código antes de usarlo en producción.
- La licencia es la de Kimi K3.1 Pro (`other`), con restricciones adicionales; el uso comercial debe revisarse en los archivos LICENSE y LICENSE_KIMI_K3 del repositorio.
- El proyecto tiene escasa adopción (51 descargas, 0 likes) y actividad reciente (creado 2026-11-26), sin garantías de mantenimiento.
- Riesgo de alucinación: no aplica directamente al ser un extractor de características, pero las features pueden no representar bien imágenes fuera de la distribución de entrenamiento de Kimi K3.1 Pro.
- El tamaño de parámetros no está verificado en el recuento, por lo que las estimaciones de VRAM deben tratarse con cautela.

## Enlaces

- https://huggingface.co/ChangyuLiu/moonvit-v2
- https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- https://huggingface.co/moonshotai/Kimi-K3
- Licencia: archivos `LICENSE` y `LICENSE_KIMI_K3` dentro del repositorio de Hugging Face.
