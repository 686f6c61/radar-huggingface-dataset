# ibm-granite/granite-vision-5.0-4b

## Resumen

Granite Vision 5.0 4B es un modelo de visión-lenguaje (VLM) compacto desarrollado por IBM Research, especializado en comprensión de documentos visuales. Extrae datos de gráficos, convierte tablas complejas en formatos estructurados, captura campos de formularios y facturas, y describe imágenes, figuras y diagramas. Está diseñado como complemento de conversores de documentos como Docling: el conversor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos que contiene.

El modelo combina un LLM de 3,4B parámetros inicializado desde Granite-4.1-3B con un codificador visual SigLIP2 de 0,6B (encoder y proyectores), sumando un total de 3.997.203.904 parámetros. La versión 5.0 introduce mayor precisión en extracción de gráficos y pares clave-valor gracias a un reentrenamiento de los datos y una nueva etapa de post-entrenamiento GRPO con recompensas específicas por tarea, además de soporte nuevo para gráficos multi-panel y gráficos y tablas multilingües.

Es relevante ahora porque cubre una necesidad concreta en pipelines de automatización documental: la extracción fiable de datos estructurados a partir de elementos visuales que los conversores de documentos tradicionales no resuelven bien. Su licencia Apache 2.0 y su tamaño compacto lo hacen desplegable en infraestructura modesta, y mantiene compatibilidad de prompts con Granite Vision 4.1 4B, lo que facilita la migración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model: LLM transformer (Granite-4.1-3B) + encoder visual SigLIP2 (siglip2-so400m-patch16-384) con proyectores |
| Parametros totales | 3.997.203.904 (3,4B LLM + 0,6B encoder visual y proyectores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje compuesta por dos bloques: un modelo de lenguaje inicializado desde Granite-4.1-3B (3,4B parámetros) y un codificador visual SigLIP2 (siglip2-so400m-patch16-384, 0,6B parámetros incluyendo encoder y proyectores). La misma arquitectura que Granite Vision 4.1 4B, lo que garantiza compatibilidad de tareas y prompts.

El entrenamiento se apoya en el dataset ChartNet (propiedad de IBM) y en datos reworkeados para esta versión, e incorpora una nueva etapa de post-entrenamiento con GRPO (Group Relative Policy Optimization) con recompensas específicas por tarea, que mejora la precisión en extracción de gráficos y pares clave-valor. Las tareas de gráficos y tablas se activan mediante etiquetas cortas de tarea (`<chart2csv>`, `<chart2summary>`, `<chart2code>`, `<tables_html>`, `<tables_otsl>`) que la plantilla de chat expande al prompt completo. La versión 5.0 elimina la salida JSON de tablas (`<tables_json>`) en favor de los formatos HTML y OTSL. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de ChartNet.

## Capacidades

- Extracción de datos de gráficos como CSV (`<chart2csv>`), con soporte para 12 idiomas.
- Generación de resúmenes de gráficos (`<chart2summary>`) y de código Python que recrea el gráfico (`<chart2code>`).
- Procesamiento de figuras multi-panel: extrae los datos de cada panel y resume la figura completa.
- Conversión de tablas recortadas complejas (con celdas combinadas y layouts complejos) a HTML (`<tables_html>`) u OTSL (`<tables_otsl>`).
- Extracción de campos definidos por un esquema JSON (pares clave-valor) de facturas, recibos, formularios y otros documentos.
- Descripción y resumen de imágenes, diagramas y fotografías, con respuesta a preguntas simples sobre imágenes de documentos.
- Extracción de elementos de interfaz de usuario (bounding box, clase y texto) a partir de capturas de pantalla de aplicaciones web y de escritorio.
- Soporte multilingüe: gráficos en 12 idiomas y tablas en chino y japonés.
- Capacidades conversacionales en el contexto de documentos.

## Casos de uso

- Extracción de datos de gráficos en informes financieros: el modelo convierte gráficos de barras, líneas o sectores en CSV estructurado mediante `<chart2csv>`, permitiendo alimentar bases de datos o hojas de cálculo a partir de PDFs corporativos escaneados.
- Digitalización de tablas complejas en documentos regulatorios: convierte tablas con celdas combinadas y layouts irregulares a HTML u OTSL, integrándose en pipelines de conversión documental junto a Docling para preservar la estructura.
- Procesamiento automatizado de facturas y recibos: extrae campos definidos por un esquema JSON (importes, fechas, emisores, líneas de detalle) de documentos escaneados, útil en contabilidad y cuentas por pagar.
- Enriquecimiento de pipelines Docling: Docling parsea la página y Granite Vision completa la extracción de los elementos visuales complejos (gráficos, tablas, formularios), produciendo documentos estructurados completos.
- Generación de resúmenes de figuras científicas: resume figuras multi-panel de artículos académicos, extrayendo los datos de cada panel y describiendo la figura completa para revisiones de literatura.
- Reconstrucción de gráficos como código: genera código Python que recrea un gráfico a partir de su imagen (`<chart2code>`), útil para reproducir visualizaciones en notebooks o informes.
- Automatización de pruebas de interfaz: extrae bounding boxes, clases y texto de capturas de pantalla de aplicaciones web y de escritorio para generar localizadores o validar layouts.
- Búsqueda documental multimodal: combinado con Granite Embedding Vision, permite indexar y buscar contenido a través de texto e imágenes de documentos.

## Benchmarks y rendimiento

La model card indica que la evaluación media cubre 11 benchmarks (PubTables-v2 en recorte y página completa, TableVQA-Extract en recorte, Chart2CSV/Chart2Summary/Chart2Code sobre ChartNet, Chart2CSV en chino y japonés, MultiChart2CSV y MultiChart2Summary en figuras multi-panel, y VAREX), comparando con modelos abiertos de 4B a 24B y modelos frontera. Sin embargo, los resultados numéricos concretos se presentan únicamente como imágenes en la model card y no están disponibles como texto en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3.997.203.904 parámetros, en fp16 se requieren aproximadamente 8 GB solo para pesos, más overhead de activaciones y del encoder visual; en cuantización de 4 bits podría situarse en torno a 3-4 GB de pesos, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) en fp16, y potencialmente en GPUs con 8-12 GB si se aplican cuantizaciones.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 y GPUs con 8 GB o más en cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Granite Vision 5.0 4B | 3,997B (3,4B LLM + 0,6B vision) | No disponible | Apache 2.0 | VLM para documentos: gráficos, tablas, KVP, UI |
| Granite Vision 4.1 4B | No disponible | No disponible | No disponible | Versión anterior; misma arquitectura y prompts, sin multi-panel ni multilingüe en gráficos |
| Granite Docling v2 2B / 500M | 2B / 500M | No disponible | No disponible | Conversión de páginas completas (texto, layout, orden de lectura, fórmulas, tablas) |
| Granite Embedding Vision 748M | 748M | No disponible | No disponible | Embeddings multimodales para búsqueda texto-imagen |

La model card menciona comparaciones con modelos abiertos de 4B a 24B y modelos frontera, pero no se detallan sus nombres ni resultados numéricos en el texto disponible.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la información proporcionada.
- Riesgo de alucinación inherente a los modelos generativos; en tareas de extracción de datos de gráficos y tablas, los errores numéricos son posibles y deben validarse en producción.
- La longitud de contexto no está especificada, lo que limita la planificación de cargas con documentos largos o muchas imágenes por sesión.
- El soporte multilingüe es asimétrico: gráficos en 12 idiomas, pero tablas solo en chino y japonés además del inglés; el resto de tareas no especifica cobertura idiomática completa.
- La versión 5.0 elimina la salida JSON de tablas (`<tables_json>`); los flujos que dependían de ese formato deben migrarse a HTML u OTSL.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de los modelos base (Granite-4.1-3B y SigLIP2) para confirmar compatibilidad.
- Los benchmarks publicados como imágenes no permiten verificar cifras concretas en esta ficha; conviene consultar la model card original para datos numéricos.
- No se especifican cuantizaciones oficiales ni soporte confirmado en runtimes de inferencia alternativos a transformers.

## Enlaces

- Hugging Face: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- GitHub de IBM Granite: https://github.com/ibm-granite
- Demo Granite Vision Document Intelligence: https://huggingface.co/spaces/ibm-granite/granite-vision-document-intelligence
- Demo Granite Vision Document Chat: https://huggingface.co/spaces/ibm-research/Granite-Vision-Document-Chat
- Blog post (gráfico interactivo): https://huggingface.co/spaces/ibm-granite/granite-vision-5.0-4b
- Dataset ChartNet: https://huggingface.co/datasets/ibm-granite/ChartNet
- Modelo base LLM: https://huggingface.co/ibm-granite/granite-4.1-3b
- Modelo base vision: https://huggingface.co/google/siglip2-so400m-patch16-384
- Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Docling: https://github.com/docling-project/docling
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper TEDS: https://arxiv.org/abs/1911.10683
- Papers referenciados en tags: arxiv:2603.11243, arxiv:2502.09927, arxiv:2603.27064, arxiv:2402.03300, arxiv:2203.12555, arxiv:2406.04334
