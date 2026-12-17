# artificiallouis/SYNTHSCAN-UK-v1

## Resumen

SYNTHSCAN-UK-v1 es un modelo de clasificación de texto desarrollado por el usuario artificiallouis, orientado a la detección de texto generado por inteligencia artificial en el ámbito del Reino Unido. Se trata de un fine-tuning del modelo base FacebookAI/xlm-roberta-base, una arquitectura transformer encoder-only multilingüe preentrenada por Meta AI. El modelo se publica bajo la licencia personalizada "synthscan-research" y su acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.

El modelo se distribuye en formato safetensors con pesos PyTorch, con un tamaño de repositorio de aproximadamente 0,1 GB, lo que es coherente con el tamaño de xlm-roberta-base (unos 278 millones de parámetros). Su pipeline declarado es text-classification y su único idioma soportado es el inglés. No se dispone de información pública sobre el dataset de entrenamiento, el proceso de fine-tuning ni métricas de evaluación.

Su relevancia radica en el creciente interés por herramientas de detección de contenido sintético, un área con aplicaciones en verificación de medios, integridad académica y moderación de plataformas. Sin embargo, al tratarse de un modelo con cero descargas, cero likes y acceso restringido, debe considerarse un artefacto de investigación en fase temprana y sin validación externa conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (fine-tuning de FacebookAI/xlm-roberta-base) |
| Parametros totales | No disponible (el modelo base xlm-roberta-base tiene ~278 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (xlm-roberta-base soporta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | synthscan-research (licencia personalizada, acceso restringido) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder-only con 12 capas, 768 dimensiones de representación y 12 cabezas de atención, preentrenado con el objetivo de masked language modeling sobre 100 idiomas. Sobre esta base se ha aplicado un fine-tuning para una tarea de clasificación de texto binaria o multiclase orientada a la detección de texto generado por IA, según indican los tags "ai-text-detection" y "text-classification".

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste como RLHF o DPO (poco habituales en tareas de clasificación), ni sobre innovaciones técnicas específicas. Tampoco se documenta si el fine-tuning fue completo o mediante adaptadores (LoRA, etc.), ni si se congelaron capas del encoder. La ausencia de una model card detallada impide verificar la metodología empleada.

## Capacidades

- Clasificación de texto: el modelo está diseñado para etiquetar fragmentos de texto, presumiblemente distinguiendo entre texto humano y texto generado por IA.
- Detección de contenido sintético en inglés: orientado al ámbito del Reino Unido según el sufijo "UK" del nombre.
- Procesamiento de entradas de hasta 512 tokens (limitación heredada de xlm-roberta-base, aunque no confirmada en la model card).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe efectiva, pese a que el modelo base es multilingüe; el tag de idioma indica únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificación de integridad académica: el modelo podría integrarse en plataformas de evaluación de trabajos para señalar ensayos o tareas sospechosas de haber sido generadas por IA, aprovechando su especialización en inglés y en el contexto del Reino Unido.
- Moderación de contenido en plataformas: uso como filtro auxiliar para detectar publicaciones generadas automáticamente en foros, redes sociales o secciones de comentarios en inglés.
- Verificación de medios y periodismo: apoyo a redacciones que necesiten una primera señal sobre si un texto recibido (comunicados, artículos) puede ser sintético, antes de una revisión humana.
- Detección de spam y fraude textual: clasificación de mensajes sospechosos en correos o formularios web donde se presume generación automática a gran escala.
- Investigación en detección de IA: uso como línea base o componente de un ensemble en estudios comparativos sobre detectores de texto generado.
- Auditoría de contenido en pipelines de datos: filtrado de datasets recolectados de la web para reducir la proporción de texto sintético antes de usarlos en entrenamiento de otros modelos.
- Evaluación de proveedores educativos: detección de respuestas generadas por IA en exámenes en línea o tutorías, siempre como señal complementaria a la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~278 M de parámetros en precisión FP32, requiere aproximadamente 1,1 GB de VRAM; en FP16, unos 0,6 GB; en int8, unos 0,3 GB. Estas cifras son estimaciones basadas en el modelo base, no en datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. GPU de datacenter como A100 o H100 son innecesarias para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo de clasificación basado en transformers, puede servirse con Hugging Face Transformers, Text Embeddings Inference (TEI), o exportarse a ONNX para inferencia optimizada. No se documenta compatibilidad con vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la documentación proporcionada. En una GPU consumer, un encoder de este tamaño suele procesar cientos de textos por segundo en lotes, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-UK-v1 | ~278 M (base) | No disponible (base: 512) | Deteccion de texto IA | synthscan-research (restringida) | Gated en HF |
| RoBERTa-base (OpenAI detector) | ~125 M | 512 | Deteccion de texto IA | Uso abierto (MIT en algunos derivados) | Publico en HF |
| XLM-RoBERTa-base | ~278 M | 512 | Clasificacion general / MLM | MIT | Publico en HF |

No se dispone de datos de rendimiento comparativo entre SYNTHSCAN-UK-v1 y los detectores públicos de texto generado por IA (como el detector de OpenAI basado en RoBERTa o clasificadores similares de la comunidad), por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un fine-tuning sobre xlm-roberta-base, hereda los sesgos del corpus de preentrenamiento multilingüe de CommonCrawl.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente en textos humanos con estilo formal o en textos generados por modelos no representados en el dataset de entrenamiento.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés; su uso en otros idiomas no está respaldado. La longitud máxima de entrada no está documentada, aunque el modelo base limita a 512 tokens.
- Restricciones de licencia: la licencia "synthscan-research" es personalizada y el acceso está restringido (gated). Es imprescindible revisar los términos antes de cualquier uso comercial o de redistribución; no se garantiza permiso para uso en producción.
- Caveats para producción: el modelo tiene cero descargas y cero likes, sin documentación de evaluación ni model card detallada. No se recomienda su uso en producción sin una validación propia exhaustiva sobre un conjunto de datos representativo del dominio objetivo.
- Ausencia de información sobre el dataset de entrenamiento: impide evaluar posibles sesgos de dominio (por ejemplo, si el corpus de entrenamiento procede exclusivamente de fuentes del Reino Unido) y la generalización a otros contextos.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-UK-v1
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
