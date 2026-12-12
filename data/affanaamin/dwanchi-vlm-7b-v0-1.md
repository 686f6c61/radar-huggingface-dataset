# affanaamin/Dwanchi-VLM-7B-v0.1

## Resumen

Dwanchi-VLM-7B-v0.1 es un modelo de visión-lenguaje multimodal publicado por el desarrollador independiente affanaamin, afinado a partir de Qwen/Qwen2.5-VL-7B-Instruct mediante QLoRA de 4 bits con la librería Unsloth. Su propósito es la extracción, el anclaje visual y la auditoría de registros financieros públicos bilingües (urdu nastaliq e inglés) degradados: presupuestos municipales de saneamiento y obras cívicas, gacetas provinciales de Khyber Pakhtunkhwa y memorias corporativas de la Pakistan Stock Exchange. La versión v0.1 es la denominada "canary release", entrenada sobre 70 páginas escaneadas con una única tarea de extracción estructurada de tablas.

El problema que aborda es concreto: los documentos presupuestarios de Asia Meridional se publican como PDF escaneados no indexables, con columnas que mezclan códigos contables en inglés de izquierda a derecha con clasificaciones en urdu de derecha a izquierda. Los OCR clásicos y los VLM en la nube fallan por sangrado entre columnas numéricas e inversiones de dígitos RTL-LTR. Dwanchi-VLM propone un motor local, ejecutable en GPU de consumo con menos de 6 GB de VRAM, que exporta directamente a SQLite y JSON-LD sin enviar registros sensibles a API externas.

La relevancia actual radica en su enfoque de soberanía de datos y en la publicación de Dwanchi-Bench, un banco de pruebas abierto de 417 ítems que mide tasas de alucinación numérica, sangrado entre columnas e inversión de dígitos. La ficha que sigue documenta la versión v0.1; el autor mantiene además una v0.2 con más datos y tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen2.5-VL-7B-Instruct) con adaptadores QLoRA |
| Parametros totales | 8,34B (modelo base); adaptadores entrenables: 51.521.536 (0,62 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | 4 bits BNF4 para el entrenamiento QLoRA; inferencia en 4 bits con Unsloth (~5,5 GB de VRAM); otras cuantizaciones no disponibles |
| Idiomas soportados | urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); libreria unsloth |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imagen y texto para generar texto, y se afina con QLoRA de 4 bits (BNF4) mediante Unsloth. En la v0.1 el rango LoRA es r=16 con lora_alpha=16, lo que deja 51.521.536 parámetros entrenables sobre 8,34B totales (0,62 %). El entrenamiento se ejecutó en una configuración de doble T4 en Kaggle durante 437,7 segundos, con 60 pasos de optimización, optimizador adamw_8bit y tasa de aprendizaje 2,0e-4, alcanzando una pérdida final de entrenamiento de 0,7689.

El conjunto de datos de la v0.1 son 70 páginas municipales escaneadas, con una única tarea de extracción estructurada de tablas. La resolución máxima de imagen configurada es de 1280 × 28 × 28 píxeles (1.003.520 px). La innovación técnica destacable no está en la arquitectura, que se hereda del modelo base, sino en el tratamiento de dominios concretos: normalización de ligaduras nastaliq en cascada, conversión de numerales perso-árabes extendidos (۰-۹) y árabes orientales (٠-٩), y anclaje bidimensional de tablas con cajas delimitadoras en formato [ymin, xmin, ymax, xmax]. No se documenta en la información disponible el uso de RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Extracción estructurada de tablas financieras a partir de imágenes de documentos escaneados, con separación de columnas y campos contables.
- OCR bilingüe de urdu nastaliq y naskh combinado con inglés en el mismo documento.
- Normalización de numerales perso-árabes extendidos y árabes orientales a dígitos arábigos estándar.
- Anclaje visual 2D de regiones de tabla mediante cajas delimitadoras, evaluable con IoU.
- Exportación de resultados a SQLite y a JSON-LD con esquema Schema.org, según la model card.
- Ejecución local y air-gapped en GPU de consumo, sin dependencia de API en la nube.
- Capacidades conversacionales heredadas del modelo base Qwen2.5-VL-7B-Instruct (pipeline image-text-to-text).
- No se documenta en la información disponible soporte específico de tool calling, function calling ni modos de razonamiento extendido para esta versión.

## Casos de uso

- Auditoría de presupuestos municipales: el modelo extrae las columnas de estimaciones presupuestarias, estimaciones revisadas y ejecutadas de un escaneo de la TMA de Haripur y las vuelca a una tabla normalizada, lo que permite conciliar asignado menos ejecutado igual a desviación sin transcripción manual.
- Fiscalización de gacetas provinciales: procesamiento por lotes de los libros blancos de desarrollo y gasto corriente del Departamento de Finanzas de Khyber Pakhtunkhwa para construir un índice de búsqueda sobre documentos que de otro modo no serían indexables.
- Periodismo de investigación y veeduría cívica: un motor local que procesa registros sensibles sin enviarlos a la nube, adecuado para redacciones con requisitos de confidencialidad sobre las fuentes.
- Extracción de memorias corporativas de la Pakistan Stock Exchange: digitalización de divulgaciones de gobierno corporativo y de estructura de propiedad familiar para análisis de descuento dinástico.
- Construcción de bases de datos de gasto público: la salida directa a SQLite y JSON-LD permite alimentar paneles de transparencia y cruzar datos entre ejercicios fiscales.
- Evaluación de alucinación en pipelines OCR: el modelo sirve como referencia para medir la tasa de alucinación numérica y el sangrado entre columnas de otras soluciones sobre el mismo corpus.
- Procesamiento en entornos con hardware limitado: despliegue en una GPU de consumo con menos de 6 GB de VRAM para oficinas municipales o unidades de auditoría sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la suite Dwanchi-Bench (benchmark/hallucination_bench.py) con 417 ítems multi-tarea y métricas definidas (tasa de alucinación numérica, tasa de sangrado entre columnas, tasa de inversión de dígitos RTL-LTR, error de conciliación aritmética e IoU de cajas delimitadoras), pero no incluye cifras de resultados por modelo en el texto proporcionado. Los únicos datos numéricos publicados son de entrenamiento: pérdida final de 0,7689 en 60 pasos y 437,7 segundos sobre doble T4.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB con cuantización de 4 bits según la model card (Opción A: inferencia Unsloth 4 bits).
- GPU recomendadas: el entrenamiento se realizó en Kaggle con doble T4; para inferencia, cualquier GPU con al menos 6 GB de VRAM.
- Cabe en GPU de consumo: sí, según el autor, con menos de 6 GB de VRAM en 4 bits.
- Opciones de despliegue: Unsloth para inferencia 4 bits; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Dwanchi-VLM-7B-v0.1 | 8,34B (51,5M entrenables) | no disponible | Apache 2.0 | Extracción de tablas financieras bilingües urdu-inglés |
| Qwen2.5-VL-7B-Instruct (modelo base) | 7B | no disponible en esta ficha | Apache 2.0 | VLM generalista |
| Dwanchi-VLM-7B-v0.2 | 8,40B (103M entrenables) | no disponible | Apache 2.0 | Multitarea: extracción, Q&A de varianza fiscal y anclaje 2D |

La comparación con otros VLM especializados en OCR de documentos no está disponible en la información proporcionada. Frente a su modelo base, la v0.1 añade especialización en un dominio estrecho a costa de datos de entrenamiento muy limitados (70 páginas) y una única tarea; la v0.2 del mismo autor amplía el corpus a 294 páginas y 417 muestras multitarea.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: 70 páginas escaneadas y una sola tarea en la v0.1, lo que limita la generalización fuera del dominio municipal de Haripur y Khyber Pakhtunkhwa.
- Riesgo de alucinación numérica y de sangrado entre columnas en documentos degradados; el propio autor documenta estos modos de fallo como objeto de su banco de pruebas, sin publicar cifras de mitigación para esta versión.
- Idiomas limitados a urdu e inglés; no se documenta soporte de otras lenguas de Asia Meridional.
- Longitud de contexto no especificada en la información disponible; conviene verificar la heredada del modelo base antes de procesar documentos de muchas páginas.
- Resolución máxima de imagen de 1.003.520 px en la v0.1, inferior a la de la v0.2 (1.204.224 px), lo que puede afectar a escaneos de alta densidad.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct conserva sus propios términos; conviene revisarlos antes de un despliegue en producción.
- Al ser una versión "canary" con 0 descargas y 0 likes en el momento de la consulta, carece de validación externa por parte de la comunidad.
- No se documentan evaluaciones de sesgo ni de robustez fuera del dominio financiero pakistaní.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/affanaamin/Dwanchi-VLM-7B-v0.1
- Versión v0.2: https://huggingface.co/affanaamin/Dwanchi-VLM-7B-v0.2
- Dataset: https://huggingface.co/datasets/affanaamin/dwanchi-vlm-dataset
- Dataset en Kaggle: https://www.kaggle.com/datasets/affanaamin/dwanchi-vlm-dataset-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
