# ChangyuLiu/qwen4_moe_vision-large

## Resumen

Qwen4 MoE Vision (Large) es un codificador de visión independiente extraído del modelo multimodal Qwen/Qwen4-35B-A3B. Lo publica el usuario ChangyuLiu en Hugging Face como un repositorio derivado (finetune del modelo base) con licencia Apache 2.0, y se distribuye en formato safetensors para su uso con la librería transformers.

El componente es un vision encoder de 27 capas que procesa parches de 16 × 16 píxeles y devuelve características de 1.152 dimensiones por parche, además de una salida fusionada de 2.048 dimensiones mediante un merger espacial 2 × 2. El repositorio pesa 0,9 GB y contiene aproximadamente 446,6 millones de parámetros en BF16.

Su relevancia radica en que permite reutilizar el codificador visual de Qwen4 de forma aislada, sin cargar el modelo de lenguaje completo, lo que resulta útil para pipelines de extracción de características de imagen, sistemas de recuperación visual, preprocesado para VLMs propios o investigación sobre representaciones visuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer (qwen4_moe_vision), 27 capas, parches de 16 × 16 |
| Parámetros totales | 446.571.248 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es un modelo MoE a nivel de pesos; hereda el nombre del base) |
| Longitud de contexto | no disponible (depende del número de parches de la imagen de entrada) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; admite cuantización estándar de transformers) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión de características por parche | 1.152 |
| Dimensión tras merger 2 × 2 | 2.048 |
| Pipeline | image-feature-extraction |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo es un vision encoder de tipo transformer con 27 capas, extraído del componente visual de Qwen4-35B-A3B. Procesa imágenes divididas en parches de 16 × 16 píxeles y produce un tensor de características de 1.152 dimensiones por parche (`last_hidden_state`). Incluye además un merger espacial 2 × 2 que agrupa cada bloque de 2 × 2 parches en una única característica de 2.048 dimensiones (`pooler_output`), reduciendo la secuencia espacial a una cuarta parte.

Al ser un extracto del modelo base, no se documenta un entrenamiento independiente: los pesos provienen del Qwen4-35B-A3B original y conservan su proyección entrenada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de alineación (RLHF/DPO) específicas para el codificador visual. El autor indica que el modelo conserva el `vision_config.model_type` original (`qwen4_moe_vision`) y se carga como `Qwen4MoeVisionModel` en transformers.

## Capacidades

- Extracción de características visuales por parche (`last_hidden_state`, 1.152 dimensiones).
- Extracción de características fusionadas mediante merger 2 × 2 (`pooler_output`, 2.048 dimensiones).
- Procesamiento de imágenes RGB con preprocesado incluido (`AutoImageProcessor`).
- Integración con transformers mediante `AutoModel` y `AutoImageProcessor`.
- Uso como componente visual para VLMs propios que apliquen su propio merger espacial.
- Reutilización del merger y la proyección entrenados de Qwen4.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües (es exclusivamente un codificador visual).

## Casos de uso

- Recuperación de imágenes por similitud: usar `pooler_output` como embedding de imagen de 2.048 dimensiones para indexar y buscar imágenes en bases vectoriales, aprovechando que el merger reduce la secuencia a una cuarta parte y abarata el almacenamiento.
- Construcción de VLMs personalizados: emplear `last_hidden_state` como entrada visual para un modelo de lenguaje propio que aplique su propio merger espacial, evitando cargar el Qwen4 completo.
- Clasificación y etiquetado de imágenes: congelar el encoder y entrenar una cabeza lineal o MLP sobre las características fusionadas para tareas de clasificación con datasets pequeños.
- Detección y segmentación ligera: las características por parche de 1.152 dimensiones permiten alimentar cabezas de detección o segmentación basadas en parches.
- Preprocesado en pipelines de visión por computador: extraer características una sola vez y reutilizarlas en múltiples tareas posteriores, reduciendo coste de cómputo frente a ejecutar el VLM completo.
- Investigación sobre representaciones visuales: analizar la geometría del espacio de características de Qwen4 sin la carga del modelo de lenguaje, útil para estudios de interpretabilidad o destilación.
- Sistemas de moderación de contenido visual: usar los embeddings de imagen como entrada a clasificadores de contenido sensible en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,9 GB de pesos más activaciones; en la práctica, menos de 2 GB para imágenes de resolución moderada.
- VRAM estimada en FP16/INT8: alrededor de 0,5 GB de pesos; en INT4, en torno a 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este componente.
- Compatible con GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4070 y superiores, así como en GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers (vía `AutoModel`), y en general cualquier runtime que soporte safetensors y el modelo `Qwen4MoeVisionModel`; no se documenta soporte específico en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / parches | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChangyuLiu/qwen4_moe_vision-large | 446,6 M | 27 capas, parches 16 × 16, features 1.152 / 2.048 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (completo) | 35 B (A3B) | Multimodal completo | no disponible en la información | Hugging Face |
| CLIP ViT-L/14 | ~304 M | Parches 14 × 14, features 768 | MIT (según versión) | Hugging Face / OpenAI |
| SigLIP ViT-SO400M | ~400 M | Parches 14 × 14, features 1.152 | Apache 2.0 | Hugging Face |

La comparativa con CLIP y SigLIP es aproximada: ambos son codificadores visuales de tamaño similar, pero este modelo está especializado en el espacio de características de Qwen4 y no incluye proyección texto-imagen. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde a prompts; solo extrae características visuales.
- No se documentan sesgos conocidos del codificador visual; al heredar los pesos de Qwen4-35B-A3B, puede reflejar los sesgos del dataset original, que no se detalla.
- No hay información sobre idiomas ni sobre el dominio de entrenamiento, por lo que el comportamiento fuera de distribución es incierto.
- Riesgo de alucinación no aplica directamente al ser un extractor de características, pero las características pueden no ser fiables en imágenes muy distintas al dominio de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; conviene revisar el archivo LICENSE del repositorio.
- El repositorio es un derivado publicado por un usuario externo (ChangyuLiu), no por el equipo de Qwen; la procedencia y el mantenimiento no están garantizados.
- El nombre incluye "moe" por herencia del modelo base, pero el componente visual no es un modelo MoE en sí.
- No se documenta soporte en runtimes de inferencia habituales (vLLM, llama.cpp, Ollama), lo que puede limitar su despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/qwen4_moe_vision-large
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/ChangyuLiu/qwen4_moe_vision-large/blob/main/LICENSE
