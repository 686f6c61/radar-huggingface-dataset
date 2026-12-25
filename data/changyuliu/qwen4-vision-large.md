# ChangyuLiu/qwen4-vision-large

## Resumen

ChangyuLiu/qwen4-vision-large es un codificador de visión independiente (vision encoder) extraído del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario ChangyuLiu bajo licencia Apache 2.0. Se trata de un componente especializado para extracción de características de imagen (pipeline `image-feature-extraction`), no de un modelo generativo: procesa imágenes y devuelve representaciones vectoriales por parche y una versión fusionada espacialmente.

El modelo conserva la configuración de visión original de Qwen4 (`vision_config.model_type` = `qwen4_moe_vision`) y se carga en Transformers como `Qwen4MoeVisionModel`. Consta de 27 capas con parches de 16 × 16 píxeles que producen características de 1.152 dimensiones, y un merger espacial 2 × 2 que las reduce a 2.048 dimensiones con un cuarto del número de tokens espaciales.

Su relevancia radica en que permite reutilizar el codificador visual de Qwen4 de forma aislada en pipelines de visión por computador, sistemas de recuperación multimodal o arquitecturas VLM personalizadas, sin necesidad de cargar el modelo de lenguaje completo de 35B parámetros. El repositorio ocupa 0,9 GB y registra 446.571.248 parámetros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer de 27 capas (tipo `qwen4_moe_vision`), parches 16 × 16, merger espacial 2 × 2 |
| Parametros totales | 446.571.248 (metadatos del Hub) |
| Parametros activos | no disponible (el componente es un codificador de visión denso; el modelo base es MoE) |
| Longitud de contexto | no disponible (depende del número de parches de la imagen de entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un codificador de visión transformer de 27 capas que divide la imagen en parches de 16 × 16 píxeles y devuelve características de 1.152 dimensiones por parche (`last_hidden_state`). Incluye un merger espacial 2 × 2 que agrupa cada bloque de 2 × 2 parches en una única característica de 2.048 dimensiones (`pooler_output`), reduciendo la secuencia espacial a una cuarta parte.

No es un modelo entrenado desde cero: se extrae del modelo base Qwen/Qwen4-35B-A3B, por lo que hereda los pesos del codificador visual y del merger del VLM original. La model card no documenta detalles sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo etapas de ajuste específicas para este componente aislado. Tampoco se mencionan innovaciones técnicas adicionales más allá de la propia arquitectura de parches y merger.

## Capacidades

- Extracción de características de imagen a nivel de parche (`last_hidden_state`, 1.152 dimensiones).
- Extracción de características fusionadas espacialmente (`pooler_output`, 2.048 dimensiones, 1/4 de tokens espaciales).
- Procesamiento de imágenes RGB mediante `AutoImageProcessor` y `AutoModel` de Transformers.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling, agentes ni conversación multi-turno.
- No dispone de capacidades multilingües (no procesa texto).
- No se documentan modos especiales como thinking, audio o vídeo.

## Casos de uso

- Recuperación de imágenes por similitud (image retrieval): usar `pooler_output` como embedding de imagen para indexar y buscar en bases de datos vectoriales; los 2.048 dimensiones y la reducción 2 × 2 lo hacen adecuado para búsqueda aproximada con FAISS o Milvus.
- Construcción de un VLM personalizado: integrar `last_hidden_state` como codificador visual en una arquitectura propia que aplique su propio merger y proyector hacia un modelo de lenguaje.
- Clasificación de imágenes por transferencia: congelar el codificador y entrenar una cabeza lineal o MLP sobre `pooler_output` para tareas de clasificación con pocos datos etiquetados.
- Detección y segmentación de objetos: aprovechar las características por parche (`last_hidden_state`) como backbone congelado para cabezas de detección o segmentación.
- Búsqueda multimodal texto-imagen: combinar los embeddings del codificador con un codificador de texto entrenado por separado para construir un espacio compartido de recuperación.
- Análisis de documentos y capturas: extraer representaciones de imágenes de documentos escaneados o capturas de pantalla para tareas de comprensión visual downstream.
- Destilación o compresión: usar el codificador como profesor para entrenar modelos visuales más pequeños en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16 (coincide con el tamaño del repositorio de 0,9 GB para 446,6 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 2 GB o más de VRAM; también puede ejecutarse en CPU para lotes pequeños.
- Opciones de despliegue: Transformers (`AutoModel` + `AutoImageProcessor`), endpoints del Hub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (al ser un codificador de visión, no un modelo de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/qwen4-vision-large | 446,6 M | Parches 16 × 16, 27 capas | Extracción de características de imagen | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (MoE) | Multimodal completo | VLM generativo | no disponible | Hugging Face |
| Codificadores de visión tipo SigLIP / CLIP | no disponible | Imagen completa | Embeddings imagen-texto | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas oficiales con otros codificadores de visión en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas ni generar texto; solo produce representaciones vectoriales.
- La model card no documenta sesgos conocidos del codificador visual heredado de Qwen4.
- No hay información sobre el dataset de entrenamiento ni sobre posibles sesgos de dominio.
- El modelo está pensado para imágenes RGB; no se documenta soporte para otros formatos o modalidades.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El identificador del repositorio en la model card aparece como `ChangyuLiu/qwen4_moe_vision-large`, mientras que el ID del Hub es `ChangyuLiu/qwen4-vision-large`; conviene verificar cuál es el correcto antes de usarlo en producción.
- No se documenta compatibilidad con cuantizaciones (GGUF, GPTQ, AWQ) ni con motores de inferencia de alto rendimiento.
- Al ser un componente extraído, puede requerir ajustes para integrarse con otros modelos de lenguaje o pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/qwen4-vision-large
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
