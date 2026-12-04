# ChangyuLiu/lfm3_vl-vision

## Resumen

LFM3-VL Vision es un codificador de imágenes independiente extraído del modelo multimodal LiquidAI/LFM3-VL-2B. Lo publica el usuario ChangyuLiu en Hugging Face y empaqueta únicamente la torre de visión del modelo original en precisión BF16, de modo que puede cargarse de forma aislada como `Lfm3VlVisionModel` en Transformers. Su función no es generar texto, sino extraer características visuales (embeddings de parches) que después pueden alimentar a un LLM, a un sistema de recuperación multimodal o a un pipeline de clasificación.

El encoder consta de 14 capas, procesa imágenes en parches de 16 × 16 píxeles y devuelve características de 1024 dimensiones por parche. El repositorio incluye además, en un fichero separado `projector.safetensors`, el merger de parches 2 × 2 preentrenado del modelo original, que proyecta esas características a 2048 dimensiones. El conjunto de pesos del encoder suma 164.206.336 parámetros (unos 0,4 GB en BF16), lo que lo sitúa en la gama ligera para tareas de visión.

Su relevancia es práctica: permite reutilizar la parte visual de un VLM de 2B sin cargar el modelo completo, algo útil para prototipar sistemas de búsqueda de imágenes, extracción de features para RAG multimodal o experimentación con la arquitectura LFM3-VL en entornos con recursos limitados. Es un artefacto derivado, no un modelo entrenado desde cero, y hereda la licencia LFM Open License v1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (encoder ViT de 14 capas, parches 16 × 16) |
| Parametros totales | 164.206.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una imagen por invocación; sin límite de tokens de texto) |
| Tipos de cuantizacion | BF16 en el repositorio; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | safetensors (encoder + `projector.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un encoder de visión tipo ViT con 14 capas que divide la imagen en parches de 16 × 16 píxeles y produce un vector de 1024 dimensiones por parche. No incluye cabecera de lenguaje ni proyector integrado en el checkpoint principal: el merger de parches 2 × 2 del modelo original se distribuye aparte en `projector.safetensors` y, aplicado sobre la salida del encoder, genera características de 2048 dimensiones. La configuración se recupera desde los metadatos del safetensors (`Lfm3VlConfig`) y la clase de proyector es `Lfm3VlMultiModalProjector`.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo etapas de alineación (RLHF/DPO). Al tratarse de un recorte del modelo base LiquidAI/LFM3-VL-2B, hereda el entrenamiento de ese VLM, pero el autor no documenta la composición del corpus ni innovaciones técnicas adicionales más allá del empaquetado independiente del encoder y del merger.

## Capacidades

- Extracción de características visuales: genera embeddings por parche de 1024 dimensiones (o 2048 tras aplicar el merger) a partir de imágenes RGB.
- Procesamiento de imágenes individuales mediante `AutoImageProcessor` y `AutoModel` de Transformers.
- Compatible con el pipeline `image-feature-extraction` de Hugging Face.
- Integración con visión + lenguaje: las features pueden alimentar a un LLM o a un proyector multimodal para construir un VLM completo.
- Uso como backbone congelado para tareas downstream (clasificación, recuperación, clustering de imágenes).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-step por sí mismo.
- Capacidades multilingües: no aplica (modelo puramente visual).

## Casos de uso

- Búsqueda de imágenes por similitud: extraer embeddings de 1024 dimensiones por parche y construir un índice vectorial para recuperación aproximada; el tamaño reducido del encoder (0,4 GB) permite indexar grandes catálogos en una sola GPU.
- RAG multimodal: usar las features visuales como entrada a un proyector y a un LLM para responder preguntas sobre documentos escaneados o capturas, reutilizando la torre de visión del VLM original sin cargar los 2B parámetros completos.
- Clasificación de imágenes con backbone congelado: entrenar una cabeza lineal sobre los embeddings de parche para detección de defectos en fabricación o moderación de contenido, aprovechando que el encoder ya está preentrenado.
- Preprocesamiento en pipelines de visión por computador: generar features una vez y reutilizarlas en múltiples tareas downstream (detección, segmentación gruesa, agrupamiento) para ahorrar cómputo.
- Prototipado de sistemas multimodales: experimentar con la arquitectura LFM3-VL en local antes de escalar al modelo completo LiquidAI/LFM3-VL-2B, validando el formato de features y el proyector.
- Análisis de imágenes satelitales o médicas de bajo coste: al ser un encoder ligero, puede desplegarse en GPUs de gama media para extracción de features en lotes, con revisión humana posterior.
- Deduplicación y clustering de imágenes: comparar embeddings normalizados para agrupar imágenes similares en bases de datos o catálogos de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en BF16 para los pesos del encoder; el merger añade una cantidad marginal. Con imágenes de alta resolución, la memoria de activaciones puede superar 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor).
- Opciones de despliegue: Transformers (PyTorch) es la vía documentada; al ser un encoder visual, no aplica llama.cpp, Ollama o vLLM de forma directa. Puede servirse con TorchServe, FastAPI o Triton.
- Latencia y throughput estimados: no disponibles; dependerán del tamaño de imagen y del lote, pero al ser un encoder de 14 capas y 164M de parámetros se espera un throughput alto en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL Vision (este) | 164 M | Imagen (parches 16×16) | Extracción de features visuales | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B | ~2 B (VLM completo) | Imagen + texto | Visión-lenguaje | LFM Open License v1.0 | Hugging Face |
| CLIP ViT-L/14 | ~428 M | Imagen + texto | Embeddings imagen-texto | MIT (variantes) | Hugging Face / OpenAI |
| SigLIP base | ~203 M | Imagen + texto | Embeddings imagen-texto | Apache 2.0 (variantes) | Hugging Face |

La comparación con CLIP o SigLIP es aproximada: este modelo no está entrenado con objetivo contrastivo imagen-texto, por lo que no produce embeddings alineados con texto. Su ventaja es la integración directa con el ecosistema LFM3-VL y su tamaño reducido; su desventaja es la falta de documentación pública sobre calidad de representación y la licencia restrictiva frente a alternativas Apache/MIT.

## Limitaciones y advertencias

- Es un artefacto derivado y no un modelo entrenado de forma independiente: su calidad depende enteramente del modelo base LiquidAI/LFM3-VL-2B.
- No genera texto ni razona: cualquier uso conversacional requiere acoplarlo a un LLM y a un proyector.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas de recuperación o clasificación frente a alternativas.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base, no documentado en esta ficha.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.
- No se documentan idiomas ni capacidades multilingües porque el modelo no procesa texto.
- La fecha de creación indicada (2026-11-26) es futura respecto a la información habitual; conviene verificar la vigencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangyuLiu/lfm3_vl-vision
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del modelo base (revisión referenciada): https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/23387beda43c60310348e83e25f78f33c3140d3a
- Licencia LFM Open License v1.0: https://huggingface.co/ChangyuLiu/lfm3_vl-vision/blob/main/LICENSE
