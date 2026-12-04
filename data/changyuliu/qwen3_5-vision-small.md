# ChangyuLiu/qwen3_5-vision-small

## Resumen

Qwen3.5 Vision (Small) es un codificador de imágenes independiente extraído del modelo multimodal Qwen/Qwen3.5-0.8B y publicado por el usuario ChangyuLiu en Hugging Face. No se trata de un modelo generativo completo, sino del componente de visión aislado: un transformer de 12 capas que procesa imágenes mediante parches de 16 × 16 píxeles y devuelve características espaciales de 1024 dimensiones tras el merger de parches 2 × 2. Con 100.592.896 parámetros totales (unos 100,6 millones) y pesos en BF16, el repositorio ocupa 0,2 GB.

El modelo resuelve un problema muy concreto: permitir la extracción de características visuales sin necesidad de cargar el modelo lingüístico completo de Qwen3.5-0.8B. Se carga como `Qwen3_5VisionModel` en Transformers y su pipeline declarado es `image-feature-extraction`, lo que lo sitúa como pieza reutilizable para tareas de visión por computador que necesiten embeddings de imagen, como recuperación multimodal, clasificación o alimentación de cabezales personalizados.

Es relevante ahora porque la comunidad tiende a desacoplar los componentes de los modelos multimodales para reutilizarlos en pipelines especializados, y porque su licencia Apache 2.0 permite uso comercial sin restricciones adicionales. No obstante, el repositorio no incluye información sobre idiomas, benchmarks ni datos de entrenamiento propios, y su adopción es aún nula (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (Qwen3_5VisionModel), 12 capas, parches 16 × 16 |
| Parámetros totales | 100.592.896 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Dimensión de características | 768 por parche; 1024 tras el patch merger 2 × 2 |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo es un codificador de visión tipo transformer con 12 capas que divide la imagen en parches de 16 × 16 píxeles. Cada parche se proyecta a un vector de 768 dimensiones, y el merger de parches 2 × 2 original agrupa las representaciones espaciales en características de 1024 dimensiones. La salida principal (`last_hidden_state`) tiene forma `(num_tokens, feature_dim)` para una imagen, mientras que `pooler_output` devuelve las características espaciales fusionadas. El modelo se carga con `AutoModel` y `AutoImageProcessor` de Transformers, y la inferencia requiere pasar tanto `pixel_values` como `grid_thw` (la rejilla temporal-alto-ancho) al forward.

No se dispone de información sobre el proceso de entrenamiento de este componente aislado: la model card no detalla el número de tokens, la composición del dataset, ni si hubo fases de alineación como RLHF o DPO. Al ser un extracto del modelo base Qwen3.5-0.8B, se asume que hereda los pesos del codificador visual de dicho modelo, pero el autor no documenta ninguna innovación técnica adicional ni modificaciones respecto al original.

## Capacidades

- Extracción de características visuales: genera embeddings por parche y representaciones espaciales fusionadas a partir de imágenes RGB.
- Procesamiento de imágenes con parches de 16 × 16 y salida de 768 dimensiones por token visual.
- Integración nativa con Transformers mediante `Qwen3_5VisionModel`, `AutoModel` y `AutoImageProcessor`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No incluye generación de texto, razonamiento, código, matemáticas ni tool calling: es exclusivamente un codificador visual.
- No se documentan capacidades multilingües ni modos especiales como thinking, audio o vídeo.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Recuperación de imágenes por similitud: usar los embeddings de 1024 dimensiones del `pooler_output` para indexar imágenes en una base vectorial y buscar vecinos cercanos en aplicaciones de búsqueda visual.
- Clasificación de imágenes con cabezal personalizado: congelar el codificador y entrenar una capa lineal sobre las características extraídas para tareas de clasificación específicas de dominio, aprovechando que solo requiere cargar 0,2 GB.
- Generación aumentada por recuperación multimodal: alimentar un LLM de texto con las características visuales del codificador para construir pipelines RAG que combinen imágenes y texto.
- Detección y segmentación asistida: usar los mapas de características espaciales por parche como entrada a cabezales de detección o segmentación, ya que la salida conserva la estructura de rejilla.
- Preprocesamiento en pipelines de visión industrial: extraer características de imágenes de inspección para detectar anomalías mediante distancia a un centroide de embeddings de imágenes normales.
- Prototipado de investigación en visión: sustituir el codificador visual de un modelo multimodal completo por este componente ligero para experimentar con arquitecturas propias sin cargar los 0,8B parámetros del modelo base.
- Extracción de características en entornos con recursos limitados: al ocupar 0,2 GB en BF16, puede ejecutarse en GPU de consumo para tareas de inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,4 GB en BF16 (100,6M parámetros × 2 bytes), más el espacio de activaciones según la resolución de imagen.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso una GPU integrada con suficiente memoria compartida puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Transformers (vía `AutoModel`), endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ChangyuLiu/qwen3_5-vision-small | 100,6M | No aplica (visión) | Apache 2.0 | Hugging Face | Codificador visual aislado de Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B (completo) | ~0,8B | No disponible | No disponible | Hugging Face | Modelo multimodal completo del que se extrae el codificador |
| CLIP ViT-B/32 | ~88M (visual) | No aplica (visión) | MIT (variantes) | Hugging Face | Codificador visual estándar para comparación de embeddings |
| SigLIP base | ~93M (visual) | No aplica (visión) | Apache 2.0 (variantes) | Hugging Face | Codificador visual con entrenamiento contrastivo |

La comparación con CLIP y SigLIP es orientativa: no se dispone de benchmarks del modelo de ChangyuLiu que permitan una comparación cuantitativa de calidad de embeddings. La ventaja principal de este modelo es su integración con el ecosistema Qwen3.5 y su licencia permisiva; la desventaja es la ausencia total de documentación sobre su rendimiento.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo extrae características visuales.
- Ausencia total de benchmarks: no hay evidencia publicada de la calidad de sus embeddings frente a alternativas como CLIP o SigLIP.
- Sin información sobre sesgos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos demográficos, culturales o de dominio.
- Riesgo de sobreajuste al dominio de Qwen3.5: los pesos provienen del modelo base y pueden estar optimizados para las tareas multimodales de Qwen, no para extracción genérica de características.
- Adopción nula: 0 descargas y 0 likes, sin validación por parte de la comunidad; el repositorio podría no recibir mantenimiento.
- Idiomas no documentados: aunque es un modelo de visión, las capacidades multilingües asociadas al modelo base no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B por si impone condiciones adicionales sobre los pesos derivados.
- Dependencia de la API de Transformers: requiere pasar `grid_thw` en el forward, lo que puede complicar la integración con frameworks que no soporten esta interfaz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChangyuLiu/qwen3_5-vision-small
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión específica del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación de Transformers: https://huggingface.co/docs/transformers
