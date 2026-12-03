# laolida-w/GAR-Lite-9B

## Resumen

GAR-Lite-9B es un modelo multimodal de tipo imagen-texto desarrollado por el autor laolida-w en el marco del proyecto Grasp Any Region v2 (GAR-v2), vinculado a la Universidad de Pekín (MSALab-PKU). Se trata de un checkpoint destilado a partir de GAR-v2-9B mediante destilación on-policy con doble profesor en dos etapas, construido sobre la arquitectura nativa Qwen3.5-9B sin modificaciones estructurales. Su especialidad es la comprensión de regiones arbitrarias de una imagen: dado un recuadro delimitador (bbox), el modelo genera descripciones detalladas, responde preguntas sobre esa región o razona sobre ella.

El modelo resuelve el problema de la comprensión localizada de imágenes a escala generalista, una tarea relevante para pipelines de visión por computador que necesitan pasar de la detección de objetos a la descripción semántica de regiones concretas. Con 9.409.813.744 parámetros totales y un repositorio de 18,8 GB en safetensors, se posiciona en la gama de 9B, un tamaño manejable para despliegue en una sola GPU profesional.

Es relevante ahora porque mantiene el rendimiento generalista del modelo base (una caída media de solo 0,3 puntos en el promedio de 11 benchmarks generales) mientras añade capacidades específicas de región, y porque se integra sin código personalizado en Transformers y vLLM estándar, lo que reduce la fricción de adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal nativa Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), sin modificaciones estructurales |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nativa de Qwen3.5-9B en su variante `Qwen3_5ForConditionalGeneration`, es decir, un transformer multimodal que procesa entradas de imagen y texto y genera texto. No se introducen cambios estructurales respecto al modelo base: la especialización proviene del entrenamiento, no de la arquitectura. El pipeline declarado es image-text-to-text, con soporte nativo de recuadros delimitadores como entrada para delimitar la región de interés.

El entrenamiento se basa en destilación on-policy (OPD) con doble profesor en dos etapas, partiendo de GAR-v2-9B como referencia. La model card no detalla el volumen de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación destacable es precisamente el esquema de destilación que permite conservar el rendimiento generalista del modelo base mientras se transfieren las capacidades de comprensión de región del profesor, con una pérdida media de solo 0,3 puntos en el promedio de 11 benchmarks generales.

## Capacidades

- Comprensión de regiones arbitrarias: acepta recuadros delimitadores y genera descripciones detalladas o respuestas sobre la región indicada.
- Generación de texto e imagen-texto conversacional en formato multimodal.
- Descripción detallada de regiones (modo `detailed_caption` en la CLI de inferencia).
- Respuesta a preguntas visuales localizadas (GAR-VQA) y captioning de región (GAR-Cap).
- Razonamiento multimodal de un solo paso sobre regiones; la model card menciona `enable_thinking=False` como configuración recomendada en vLLM, lo que sugiere soporte de un modo de pensamiento desactivable mediante etiquetas think.
- Integración nativa en Transformers (`AutoModelForImageTextToText`, `AutoProcessor`) y en vLLM estándar sin plugin personalizado.
- Soporte de CLI de inferencia independiente (`inference/lite_inference.py`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Anotación automática de datasets de visión: dado un conjunto de recuadros generados por un detector, el modelo produce descripciones semánticas de cada región, acelerando el etiquetado de corpus para entrenamiento de modelos de detección o segmentación.
- Accesibilidad de imágenes: generar descripciones localizadas de elementos concretos de una escena (por ejemplo, un objeto señalado por el usuario) para lectores de pantalla que necesitan detalle contextual y no solo una descripción global.
- Búsqueda visual por región: indexar regiones de imágenes con descripciones textuales para permitir consultas del tipo "el cartel de la esquina superior derecha" en catálogos o archivos fotográficos.
- Inspección de documentos y capturas: extraer y describir regiones específicas de capturas de pantalla, diagramas o formularios, útil en pipelines de automatización de procesos documentales.
- Moderación y análisis de contenido: analizar regiones concretas de imágenes para clasificar o describir elementos sensibles, con la ventaja de que el modelo razona sobre el recorte indicado y no solo sobre la imagen completa.
- Asistentes visuales interactivos: integrar el modelo en un agente que recibe coordenadas de un clic del usuario y responde preguntas sobre ese elemento, gracias a su soporte nativo de bboxes y a la compatibilidad con vLLM para servir peticiones concurrentes.
- Automatización de control de calidad industrial: describir regiones de imágenes de inspección (piezas, defectos) indicadas por un sistema de visión previo, generando informes textuales por región.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Benchmark | GAR-Lite-9B |
|---|---|
| GAR-VQA | 74.3 |
| GAR-Cap | 70.1 |
| DLC-Bench | 68.4 |
| ParaDLC | 58.5 |
| Ferret-Bench | 46.6 |
| MDVP Macro | 124.5 |
| 11-General Avg. (Δ Base) | 81.4 (−0.3) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 19-20 GB solo para pesos, más el overhead de activaciones y del procesador de imagen; se recomienda una GPU con al menos 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs con menos VRAM requerirían cuantización, cuyos formatos no se detallan en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16, con margen ajustado; en GPUs de 16 GB probablemente requiera cuantización no documentada.
- Opciones de despliegue: Transformers estándar (`AutoModelForImageTextToText`), vLLM nativo sin plugin personalizado (con `enable_thinking=False`), y CLI propia (`inference/lite_inference.py`). No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAR-Lite-9B | 9,4B | no disponible | Comprensión de región multimodal | Apache 2.0 | Hugging Face, Transformers, vLLM |
| GAR-v2-9B (profesor) | 9B (según nomenclatura) | no disponible | Comprensión de región multimodal | no disponible | Referenciado en el proyecto GAR-v2 |
| Qwen3.5-9B (base) | 9B (según nomenclatura) | no disponible | Multimodal generalista | no disponible | Modelo base de Qwen |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada, por lo que la comparación numérica no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Qwen3.5, es previsible que arrastre sesgos de sus datos de entrenamiento, no cuantificados.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de captioning de región el modelo puede describir elementos no presentes en el recorte.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican, lo que impide garantizar un comportamiento multilingüe fiable.
- Dependencia de los bboxes: la calidad de la salida depende de que las coordenadas de entrada sean correctas; recuadros mal ajustados degradan la respuesta.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las posibles restricciones heredadas de los datos de destilación del profesor GAR-v2.
- Madurez: el modelo es muy reciente (creado en diciembre de 2026) y con muy poca tracción (31 descargas, 1 like), por lo que carece de validación comunitaria amplia.
- Modo de pensamiento: la configuración recomendada en vLLM desactiva el modo de pensamiento (`enable_thinking=False`); el comportamiento con etiquetas think activas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laolida-w/GAR-Lite-9B
- Página del proyecto Grasp Any Region v2: https://msalab-pku.github.io/projects/Grasp-Any-Region-v2/
- Paper (arXiv): https://arxiv.org/abs/2612.03255
- Colección GAR-v2 en Hugging Face: https://huggingface.co/collections/laolida-w/grasp-any-region-v2-6b002a71be1352a0fb2ccbd4
