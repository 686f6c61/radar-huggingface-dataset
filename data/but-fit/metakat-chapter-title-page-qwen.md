# BUT-FIT/metakat-chapter-title-page-qwen

## Resumen

MetaKat Chapter Title Page Qwen es un modelo de visión-lenguaje especializado en la detección y extracción de aperturas de capítulos y secciones en páginas escaneadas de libros y monografías. Lo desarrolla el equipo BUT-FIT (Brno University of Technology, Faculty of Information Technology) como componente del motor de destinos de índice del proyecto MetaKat, un pipeline de procesamiento documental. El modelo recibe una imagen de página escalada a `line24` junto con su texto OCR en formato ALTO y devuelve un JSON estructurado con las entradas de capítulo detectadas, o un array vacío si la página no contiene ninguna apertura.

Técnicamente es un fine-tuning por LoRA sobre Qwen3.5-2B (distribuido por Unsloth), con 2.274.069.824 parámetros totales y exportación fusionada en 16 bits. La innovación principal no reside en la arquitectura base, sino en el anclaje de las cadenas extraídas a la geometría de palabras del ALTO, lo que permite localizar cada apertura en la página con coordenadas verificables. Es relevante para proyectos de digitalización bibliotecaria que necesitan segmentar índices y estructura de capítulos de forma automática y auditable.

El modelo está pensado para inferencia sin modo de razonamiento (thinking desactivado) y sin prompt de sistema, lo que simplifica su integración en pipelines deterministas. Su licencia Apache 2.0 y su tamaño compacto lo hacen desplegable en infraestructura modesta, aunque su ámbito de aplicación es muy estrecho: no es un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-2B |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantización | no disponible en la información proporcionada; el export es de 16 bits |
| Idiomas soportados | no disponible (el esquema de salida admite códigos ISO 639-2/B como `cze`, `ger`, `eng`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal de 2.274 millones de parámetros que procesa conjuntamente imagen y texto. Sobre esa base se aplicó un fine-tuning por LoRA cuyo resultado se fusionó en un export standalone de 16 bits (checkpoint 225). El entrenamiento está orientado a una tarea concreta: dado un par (imagen de página escalada a `line24`, texto ALTO sin prompt de sistema), producir un JSON que siga el esquema `schema.json`, con campos `entries`, `designation`, `partNumber` y `titleInfo` (que a su vez contiene `title` y `lang`).

La innovación técnica destacable es el anclaje (grounding) de las cadenas extraídas contra la geometría de palabras del ALTO, de modo que cada apertura de capítulo queda localizada en la página. El modelo se sirve con el modo de razonamiento desactivado (`enable_thinking: false`) y con límite de una imagen por prompt, lo que refleja un diseño para inferencia de una sola página por petición. No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extracción estructurada de aperturas de capítulo y sección desde imágenes de páginas escaneadas, con salida JSON conforme a un esquema formal.
- Detección de la designación impresa del capítulo o sección (por ejemplo, `Kapitola I.` o `§. 50.`).
- Normalización del número de capítulo o sección a un campo `partNumber` (por ejemplo, `I`, `50`, `2.3`).
- Extracción del título del capítulo con su código de idioma ISO 639-2/B.
- Anclaje de las cadenas extraídas a la geometría de palabras del ALTO OCR.
- Manejo explícito del caso negativo: devuelve `{"entries": []}` cuando la página no contiene aperturas.
- Procesamiento multimodal imagen-texto en una sola pasada, sin prompt de sistema.
- No soporta (según la información disponible) tool calling, uso como agente multi-paso ni otras capacidades de propósito general.

## Casos de uso

- Digitalización de índices en bibliotecas: el modelo identifica en cada página escaneada si comienza un capítulo o sección y devuelve la estructura en JSON, lo que permite construir automáticamente la tabla de contenidos de un libro sin intervención manual.
- Enriquecimiento de metadatos en repositorios documentales: al anclar las aperturas a la geometría ALTO, se pueden generar registros con coordenadas de página verificables para catálogos y visores de documentos.
- Segmentación de monografías para preservación digital: integrado en un pipeline OCR-ALTO existente, permite dividir un libro en capítulos y secciones para su publicación en plataformas de acceso abierto.
- Control de calidad de OCR: la comparación entre las designaciones extraídas y el texto OCR permite detectar páginas mal reconocidas o con estructura ambigua.
- Extracción multilingüe de títulos: el campo `lang` con códigos ISO 639-2/B facilita el procesamiento de fondos con obras en checo, alemán, inglés y otras lenguas, útil en bibliotecas con colecciones heterogéneas.
- Automatización de flujos de catalogación: al devolver un array vacío cuando no hay aperturas, el modelo puede ejecutarse sobre lotes completos de páginas sin necesidad de heurísticas previas de filtrado.
- Indexación de corpus para investigación: la estructura de capítulos extraída permite segmentar corpus textuales para estudios de humanidades digitales y análisis de contenido por secciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: en torno a 4,5-5 GB para los pesos, más el overhead de activaciones y del procesador de imagen; se recomienda un mínimo de 8 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 o RTX 3090 para entornos de desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores), siempre que se ajuste el contexto.
- Opciones de despliegue: vLLM es la opción documentada por el autor (`vllm serve` con `--max-model-len 8192`, `--limit-mm-per-prompt '{"image":1}'` y `--default-chat-template-kwargs '{"enable_thinking":false}'`). Al ser un modelo transformers con safetensors, también puede servirse con TGI o cargarse directamente con la librería transformers; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/metakat-chapter-title-page-qwen | 2.274 M | 8192 | Extracción de aperturas de capítulo en páginas escaneadas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2.000 M | no disponible | Multimodal de propósito general | no disponible | Hugging Face |
| unsloth/Qwen3.5-2B | ~2.000 M | no disponible | Multimodal de propósito general (distribución) | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este fine-tuning frente a la base o frente a alternativas especializadas en análisis de documentos.

## Limitaciones y advertencias

- Ámbito de aplicación muy restringido: solo detecta aperturas de capítulo y sección; no es un modelo de propósito general ni debe usarse para otras tareas.
- Requiere una entrada específica: imagen de página escalada a `line24` y texto ALTO OCR; sin ese preprocesamiento los resultados no son fiables.
- Diseñado para funcionar sin prompt de sistema y con el modo de razonamiento desactivado; usarlo de otra forma puede degradar la calidad de la salida.
- Riesgo de alucinación en designaciones o títulos cuando el OCR es deficiente o la tipografía es atípica; el anclaje a la geometría ALTO mitiga pero no elimina este riesgo.
- Idiomas soportados no documentados; el esquema admite códigos ISO 639-2/B, pero no se especifica qué lenguas cubre el entrenamiento.
- Sin datos publicados sobre sesgos, composición del dataset ni evaluación cuantitativa; la validación en producción debe hacerse con un conjunto propio.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-2B conviene revisar las condiciones de la licencia del modelo base.
- El repositorio tiene un uso muy bajo (31 descargas, 0 likes), lo que limita la evidencia comunitaria sobre su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-chapter-title-page-qwen
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Motor de destinos de índice de MetaKat (código de referencia): https://github.com/DCGM/MetaKat/blob/main/metakat/toc/engines/core/toc_destination/engine_vlm_chapter_opening.py
- Esquema JSON de salida: https://huggingface.co/BUT-FIT/metakat-chapter-title-page-qwen/blob/main/schema.json
- Licencia: https://huggingface.co/BUT-FIT/metakat-chapter-title-page-qwen/blob/main/LICENSE
