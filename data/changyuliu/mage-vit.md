# ChangyuLiu/mage-vit

## Resumen

Mage-ViT es un codificador de imágenes y vídeo autónomo publicado por Microsoft y empaquetado por ChangyuLiu como repositorio independiente en Hugging Face bajo el identificador `ChangyuLiu/mage-vit`. Se trata de un ViT (Vision Transformer) de 24 capas con parches de 16 × 16 píxeles que devuelve características por parche de 1024 dimensiones y, mediante su cabeza de pooling, una característica global también de 1024 dimensiones. El modelo procede del checkpoint preentrenado de Microsoft `microsoft/Mage-ViT` y se distribuye en formato BF16.

Su función principal es la extracción de características visuales (pipeline `image-feature-extraction`), tanto para imágenes estáticas como para vídeo, donde admite coordenadas temporales de parche y una selección de parches dependiente del códec que se realiza aguas arriba en el pipeline Mage-VL. Con 315,7 millones de parámetros y un tamaño de repositorio de 0,6 GB, es un componente de tamaño medio pensado para integrarse como backbone visual en sistemas mayores, no como modelo generativo.

Es relevante ahora porque expone de forma aislada el codificador que forma parte del ecosistema Mage de Microsoft, lo que permite reutilizarlo en tareas de recuperación, clasificación o clustering visual sin arrastrar toda la pila multimodal. La licencia MIT facilita su adopción comercial, aunque el repositorio no incluye datos de benchmarks ni una descripción detallada del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 24 capas, parches 16 × 16, salida de 1024 dimensiones |
| Parámetros totales | 315.694.080 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; sin ventana de texto) |
| Tipos de cuantización | pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer estándar de 24 capas que tokeniza la imagen en parches de 16 × 16 píxeles y produce un tensor de características de forma `(num_tokens, 1024)` a través de `last_hidden_state`. Adicionalmente, una cabeza de pooling devuelve una representación global de 1024 dimensiones en `pooler_output`. Para vídeo, el codificador acepta coordenadas temporales de parche, de modo que puede procesar secuencias de fotogramas como una extensión del espacio de parches; la selección concreta de parches según el códec la realiza el pipeline Mage-VL aguas arriba, no este repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de lo descrito en la model card. El checkpoint es el preentrenado autónomo liberado por Microsoft, empaquetado con código personalizado (`trust_remote_code=True`) para su carga mediante `AutoModel` de Transformers.

## Capacidades

- Extracción de características por parche para imágenes RGB, con salida de 1024 dimensiones por token.
- Extracción de características globales mediante pooling, útil para tareas de recuperación o clasificación.
- Soporte de entrada de vídeo mediante coordenadas temporales de parche.
- Integración con el pipeline Mage-VL para selección de parches dependiente del códec.
- No incluye generación de texto, razonamiento, tool calling ni capacidades de agente.
- No se documentan capacidades multilingües ni modos de pensamiento (thinking mode).
- No se documentan capacidades de audio.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: usar `pooler_output` como embedding global de 1024 dimensiones para indexar un catálogo y recuperar imágenes similares mediante similitud coseno.
- Clasificación de imágenes por transferencia: congelar el codificador y entrenar una cabeza lineal sobre las características por parche o globales para tareas de clasificación con pocos datos.
- Segmentación semántica asistida: aprovechar las características por parche de 16 × 16 para alimentar un decodificador ligero de segmentación.
- Análisis de vídeo: procesar secuencias de fotogramas con coordenadas temporales de parche para tareas de reconocimiento de acciones o detección de cambios.
- Deduplicación y clustering de datasets visuales: generar embeddings globales y agrupar imágenes para limpiar corpus de entrenamiento.
- Backbone en pipelines multimodales: integrar el codificador como torre visual en un sistema visión-lenguaje propio, sustituyendo el componente original de Mage-VL.
- Moderación de contenido visual: extraer características y entrenar un clasificador de contenido sensible sobre ellas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,7 GB solo para pesos (315,7 M de parámetros × 2 bytes), más memoria de activaciones que depende de la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para imágenes de resolución moderada; A100, H100 o RTX 4090 para lotes grandes o vídeo.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) para inferencia por lotes pequeños.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChangyuLiu/mage-vit | 315,7 M | imagen y vídeo, parches 16 × 16 | MIT | Hugging Face |
| microsoft/Mage-ViT | no disponible | imagen y vídeo | no disponible en la información | Hugging Face |
| CLIP ViT-L/14 | ~428 M (torre visual) | imagen 224 × 224 | MIT (versión abierta) | Hugging Face |
| DINOv2 ViT-L/14 | ~300 M | imagen 518 × 518 | Apache 2.0 | Hugging Face |

La comparación se limita a parámetros y licencia; no hay datos de rendimiento publicados para mage-vit que permitan una comparación cuantitativa con CLIP o DINOv2.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de sesgo; se desconoce el comportamiento en dominios alejados de los datos de entrenamiento.
- Al ser un codificador sin cabeza generativa, no produce texto y no puede usarse directamente para tareas de razonamiento o diálogo.
- El soporte de vídeo depende de la selección de parches realizada aguas arriba por Mage-VL; su uso aislado para vídeo puede requerir implementación adicional.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo en producción.
- La licencia MIT permite uso comercial, pero el repositorio no detalla las condiciones del checkpoint original de Microsoft más allá de la referencia a `microsoft/Mage-ViT`.
- No se documentan limitaciones de idioma porque el modelo no procesa texto; cualquier sesgo visual proviene del dataset de preentrenamiento, no descrito.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí de representaciones poco fiables en imágenes fuera de distribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChangyuLiu/mage-vit
- Modelo base: https://huggingface.co/microsoft/Mage-ViT
- Revisión concreta del checkpoint base: https://huggingface.co/microsoft/Mage-ViT/tree/de3bd807f06fc9e8045540041dad3bf429a1eae7
- Licencia MIT: incluida en el repositorio como archivo LICENSE
