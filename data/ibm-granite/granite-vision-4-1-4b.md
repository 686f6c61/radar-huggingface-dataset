# ibm-granite/granite-vision-4.1-4b

## Resumen

Granite Vision 4.1 4B es un modelo de lenguaje y visión (VLM) desarrollado por IBM Research, publicado el 29 de abril de 2026 bajo licencia Apache 2.0. Se construye mediante fine-tuning sobre Granite-4.1-3B y combina un LLM de 3.4B parámetros con un codificador visual de 0.6B más proyectores, sumando un total de 3.997.203.904 parámetros. Su enfoque principal es la extracción estructurada de información a partir de documentos visuales: gráficos, tablas y pares clave-valor semánticos.

El modelo está diseñado para convertir gráficos en CSV, resúmenes o código Python, extraer tablas con diseños complejos a JSON, HTML u OTSL, y extraer valores mediante esquemas de claves y descripciones. Con solo 4B parámetros, IBM lo posiciona como una alternativa ligera a modelos frontera mucho más grandes para estas tareas, manteniendo además capacidades generales de descripción de imágenes (image-to-text) heredadas de Granite Vision 4.0 3B.

La relevancia actual radica en su integración con Docling, la herramienta de procesamiento de documentos de IBM, y en el lanzamiento del dataset ChartNet, un corpus multimodal de escala millonaria para comprensión de gráficos descrito en el paper asociado. El modelo está disponible en Hugging Face con 41.461 descargas y 117 likes, y su pipeline es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model: LLM transformer (3.4B) + vision encoder y proyectores (0.6B) |
| Parametros totales | 3.997.203.904 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Libreria | Transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 39.8 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo VLM compuesta por un LLM base de 3.4B parámetros (Granite-4.1-3B) y un codificador visual de 0.6B parámetros junto con proyectores que conectan ambos componentes. El fine-tuning se realiza sobre el LLM preentrenado, incorporando capacidades de comprensión visual orientadas a documentos. La metodología y los datos de entrenamiento se describen en el paper ChartNet, un dataset multimodal de escala millonaria y alta calidad para comprensión robusta de gráficos.

El entrenamiento está claramente orientado a tareas de extracción estructurada: Chart2CSV, Chart2Summary, Chart2Code, extracción de tablas en JSON, HTML y OTSL, y extracción de pares clave-valor basada en esquemas. El modelo emplea un sistema de etiquetas de tarea (task tags) que la plantilla de chat expande automáticamente en el prompt completo, de modo que el usuario no necesita redactar instrucciones verbosas. No se especifican en la información disponible detalles sobre el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de gráficos a CSV con encabezados y valores numéricos (etiqueta chart2csv).
- Generación de código Python que recrea un gráfico (etiqueta chart2code).
- Descripción en lenguaje natural del contenido de un gráfico (etiqueta chart2summary).
- Extracción de tablas con diseños complejos a JSON estructurado con dimensiones y celdas (etiqueta tables_json).
- Extracción de tablas a marcado HTML (etiqueta tables_html).
- Extracción de tablas a formato OTSL con etiquetas de celda y fusión (etiqueta tables_otsl).
- Extracción de pares clave-valor semánticos basada en nombres de clave y descripciones, con salida JSON que admite diccionarios anidados y arrays.
- Descripción detallada de imágenes en lenguaje natural (image-to-text).
- Integración con Docling para pipelines de procesamiento de documentos.
- Soporte de conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en Azure (tag deploy:azure).

## Casos de uso

- Digitalización de informes financieros: el modelo extrae tablas de balances y estados de resultados desde imágenes de PDF a JSON o HTML, lo que permite alimentar bases de datos o sistemas de análisis sin transcripción manual.
- Automatización de pipelines documentales con Docling: al integrarse en Docling, se puede incorporar la comprensión visual profunda de tablas y gráficos en flujos de extracción de documentos ya existentes sin modificar el workflow.
- Conversión de gráficos de artículos científicos a datos reutilizables: mediante chart2csv, un investigador puede recuperar los valores numéricos de una figura publicada y reutilizarlos en su propio análisis.
- Generación de código reproducible para figuras: con chart2code, se obtiene código Python que recrea un gráfico, útil para docencia, replicación de estudios o migración de visualizaciones a nuevos formatos.
- Extracción de formularios y documentos administrativos: la extracción de pares clave-valor basada en esquemas permite mapear campos de formularios escaneados (nombre, fecha, importe) a JSON estructurado para sistemas de gestión.
- Enriquecimiento de bases de conocimiento: a partir de tablas extraídas en OTSL o JSON, se pueden poblar bases de datos y motores de búsqueda con información tabular que antes solo existía en imágenes.
- Resumen automático de dashboards: chart2summary genera descripciones en lenguaje natural de gráficos, útil para informes ejecutivos automatizados o para accesibilidad.
- Procesamiento por lotes en la nube: gracias a su compatibilidad con endpoints y despliegue en Azure, se puede escalar horizontalmente para procesar grandes volúmenes de documentos.

## Benchmarks y rendimiento

La model card presenta resultados gráficos (imágenes) sin valores numéricos textuales en la información proporcionada. Se evalúa en:

- Chart extraction: promedio de puntuaciones (0-100) en Chart2CSV y Chart2Summary, con LLM-as-a-judge (GPT-4o) comparando predicciones contra ground truth, sobre el test-set verificado por humanos de ChartNet.
- Table extraction: suite unificada con TableVQA-Extract, OmniDocBench-tables y PubTablesV2, en ajustes de tabla recortada y página completa, usando TEDS (Tree-Edit Distance-based Similarity).

No se han publicado resultados numéricos de benchmarks en la información textual disponible; los datos solo aparecen en formato de imagen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4B parámetros en precisión FP16 se requieren aproximadamente 8 GB solo para los pesos, más overhead de activaciones y del codificador visual; en cuantización de 8 bits podría rondar los 5-6 GB y en 4 bits los 3-4 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100 o H100 para despliegues de producción con alto throughput; RTX 4090 o GPUs con 16-24 GB para inferencia en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y GPUs con al menos 8-12 GB de VRAM en cuantización, aunque no se confirman requisitos exactos.
- Opciones de despliegue: Transformers (librería nativa), endpoints compatibles, Azure (tag deploy:azure); no se confirma soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Vision 4.1 4B | ~4B | No disponible | Extraccion documental estructurada | Apache 2.0 | Hugging Face |
| Granite Vision 4.0 3B | ~3B | No disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Granite-4.1-3B | ~3B | No disponible | LLM texto (base del VLM) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo numérico en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación en la extracción: los valores numéricos o celdas generadas pueden no corresponder exactamente al contenido de la imagen, especialmente en gráficos o tablas de baja calidad o layouts atípicos.
- La evaluación de chart extraction usa LLM-as-a-judge (GPT-4o), lo que introduce dependencia de un evaluador externo y posible variabilidad.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegues.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo está especializado en tareas de extracción y no debe asumirse como un VLM generalista de propósito amplio.
- Existe una versión más reciente indicada en la model card (granite-vision-5.0-4b), por lo que conviene evaluar la migración.
- El tamaño del repositorio (39.8 GB) sugiere que la descarga e implementación requieren espacio de almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Version mas reciente: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- GitHub de IBM Granite: https://github.com/ibm-granite
- Docling: https://github.com/docling-project/docling
- Paper ChartNet: https://huggingface.co/papers/2603.27064
- Dataset ChartNet: https://huggingface.co/datasets/ibm-granite/ChartNet
- Paper TEDS: https://arxiv.org/abs/2208.00385
- TableVQA-Extract: https://github.com/naver-ai/tablevqabench
- OmniDocBench: https://github.com/opendatalab/OmniDocBench
- PubTablesV2: https://huggingface.co/datasets/kensho/PubTables-v2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
