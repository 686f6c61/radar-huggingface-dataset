# ChangyuLiu/qwen3_5-vision-medium

## Resumen

Qwen3.5 Vision (Medium) es un codificador de imágenes independiente extraído del modelo multimodal Qwen/Qwen3.5-4B y publicado por el usuario ChangyuLiu. Se distribuye como un modelo de extracción de características visuales (`image-feature-extraction`) cargable como `Qwen3_5VisionModel` en Transformers, con pesos en safetensors y precisión BF16.

El componente consta de 24 capas con parches de 16 × 16 píxeles que devuelven características de 1024 dimensiones por parche, más un fusionador de parches 2 × 2 original que produce características espaciales de 2560 dimensiones. Con unos 333,5 millones de parámetros y un repositorio de 0,7 GB, está pensado para su uso como extractor de características en pipelines de visión por computador, no como generador de texto.

Su relevancia radica en que permite reutilizar el codificador visual de Qwen3.5-4B de forma aislada, sin cargar el modelo lingüístico completo, lo que reduce requisitos de memoria y facilita integrar la representación visual de Qwen3.5 en sistemas propios de recuperación, clasificación o visión multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer (Qwen3_5VisionModel), 24 capas, parches 16 × 16 |
| Parámetros totales | 333.514.240 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no gestiona texto) |
| Tipos de cuantización | No disponible (pesos en BF16; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | No disponible (modelo de extracción de características visuales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un codificador visual de 24 capas que opera sobre imágenes divididas en parches de 16 × 16 píxeles. Cada parche se proyecta a una característica de 1024 dimensiones, y el fusionador de parches 2 × 2 original del Qwen3.5-4B agrupa las representaciones en características espaciales de 2560 dimensiones (`pooler_output`). La salida principal (`last_hidden_state`) son las características por parche de 1024 dimensiones.

No se dispone de información sobre el proceso de entrenamiento: número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones de atención. El autor indica únicamente que los pesos se han empaquetado desde Qwen/Qwen3.5-4B como codificador independiente; cualquier detalle de entrenamiento heredado del modelo base no está documentado en esta ficha.

## Capacidades

- Extracción de características de imágenes por parche (1024 dimensiones) y características espaciales fusionadas (2560 dimensiones).
- Procesamiento de imágenes RGB mediante `AutoImageProcessor` con `pixel_values` y `image_grid_thw`.
- Uso como codificador visual en pipelines de visión multimodal o de recuperación de imágenes.
- Inferencia en BF16 con `torch.inference_mode()`.
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No dispone de tool calling, soporte de agentes ni capacidades multilingües documentadas.

## Casos de uso

- Recuperación de imágenes por similitud: usar `last_hidden_state` o `pooler_output` como embedding visual para construir índices vectoriales y búsqueda semántica de imágenes.
- Clasificación de imágenes con cabezas personalizadas: congelar el codificador y entrenar un clasificador ligero sobre las características de 2560 dimensiones.
- Segmentación y detección basadas en parches: aprovechar las características por parche de 1024 dimensiones como entrada a modelos de segmentación o detección.
- Integración en pipelines multimodales propios: sustituir el codificador visual de Qwen3.5-4B por esta versión aislada cuando solo se necesita la parte visual, reduciendo memoria frente a cargar el modelo completo.
- Indexación de catálogos de producto: generar embeddings visuales de imágenes de catálogo para búsqueda y recomendación.
- Preprocesado para sistemas de visión aumentada: extraer representaciones espaciales de 2560 dimensiones para tareas de descripción o razonamiento visual en un pipeline externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,7 GB de pesos más activaciones; el repositorio ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: Transformers (`AutoModel.from_pretrained` con `AutoImageProcessor`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/qwen3_5-vision-medium | 333,5 M | No aplica (visión) | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base completo) | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otros codificadores visuales de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo extrae características.
- No hay información sobre sesgos del codificador visual ni sobre el dataset de entrenamiento.
- Riesgo de alucinación no aplica directamente, pero las características pueden reflejar sesgos del modelo base Qwen3.5-4B.
- No se documentan limitaciones de idioma ni de contexto porque el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de licencia.
- El autor no documenta cuantizaciones soportadas ni integraciones con servidores de inferencia; el uso en producción requiere validar el pipeline Transformers.
- El modelo tiene 21 descargas y 0 likes en el momento de la consulta; es un artefacto poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/qwen3_5-vision-medium
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
