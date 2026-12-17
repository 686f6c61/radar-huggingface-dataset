# iapp/OpenThai2.0-NLP-Core-Lite

## Resumen

OpenThai2.0-NLP-Core-Lite es un modelo ligero de procesamiento de lenguaje natural para tailandés desarrollado por iApp Technology, disenado para ejecutar todas las tareas fundamentales de NLP tailandés en una única red neuronal. A diferencia de los enfoques tradicionales que encadenan múltiples herramientas especializadas (segmentador de palabras, etiquetador POS, parser de dependencias, reconocedor de entidades), este modelo unifica todas estas tareas en una sola arquitectura de 26,5 millones de parámetros que se ejecuta exclusivamente en CPU.

El modelo aborda un problema específico del tailandés: la ausencia de espacios entre palabras en el texto escrito, lo que complica tareas básicas como la segmentación y el análisis sintáctico. Con solo 31 MB en formato ONNX int8, procesa aproximadamente 25.000 caracteres por segundo en segmentación de oraciones y 8.900 en análisis de dependencias en un solo hilo de CPU, lo que lo hace entre 14 y 69 veces más rápido que las mejores herramientas alternativas en cada tarea.

Es relevante ahora porque ofrece una solución comercialmente viable (entrenada solo con datos de licencia permisiva, publicada bajo CC BY-SA 4.0) para pipelines de NLP tailandés en producción, sin necesidad de GPU ni de infraestructura compleja, y con soporte para texto sin puntuación ni espacios como el de redes sociales o transcripciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal unificada multi-tarea (no se especifica el tipo exacto de transformer o arquitectura base) |
| Parametros totales | 26,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (modelos ONNX de 31 MB) |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea una única red neuronal que comparte representaciones entre todas las tareas de NLP: segmentación de oraciones, segmentación de cláusulas, segmentación de palabras en tres unidades distintas (long, short, minimal), etiquetado de partes de la oración con dos esquemas (UD y 37 etiquetas basadas en ORCHID), análisis de dependencias según UD, análisis de constituyentes al estilo Penn Treebank y reconocimiento de entidades nombradas con los 16 tipos de ThaiNER. Todas las tareas leen las mismas palabras y comparten la misma red, lo que elimina la propagación de errores típica de los pipelines encadenados.

El entrenamiento se realizó exclusivamente con datos cuyas licencias permiten uso comercial, según indica la model card. Los datasets citados incluyen HuggingFaceFW/fineweb-2, wikimedia/wikipedia, pythainlp/wisesight_sentiment, pythainlp/wisesight1000, typhoon-ai/khammoon-data, airesearch/scb_mt_enth_2020 y pythainlp/blognone_news. No se especifican el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es la unificación de tareas en una sola red ligera optimizada para CPU mediante ONNX Runtime, con capacidad para detectar finales de oración en texto tailandés sin espacios ni puntuación.

## Capacidades

- Segmentación de oraciones en texto tailandés continuo sin espacios ni puntuación, incluyendo texto de estilo conversacional.
- Segmentación de cláusulas dentro de oraciones.
- Segmentación de palabras en tres granularidades: `long` (unidades léxicas largas), `short` (por defecto) y `minimal`.
- Etiquetado de partes de la oración con dos esquemas: Universal Dependencies (UD) y 37 etiquetas basadas en el conjunto ORCHID.
- Análisis de dependencias sintácticas según el esquema UD (cabezas y relaciones).
- Análisis de constituyentes al estilo Penn Treebank.
- Reconocimiento de entidades nombradas con 16 tipos del esquema ThaiNER (ORGANIZATION, LOCATION, DATE, etc.).
- Ejecución offline en CPU con solo ONNX Runtime y NumPy, sin necesidad de GPU.
- Procesamiento por lotes (`tokenize_batch`) y múltiples lecturas (`tokenize_nbest`).
- API unificada (`analyze`) que devuelve un documento completo con todas las anotaciones, o selección de tareas específicas (`tasks=["pos", "ner"]`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Procesamiento de texto de redes sociales y foros: el modelo puede segmentar y analizar publicaciones tailandesas sin espacios ni puntuación, como las del dataset wisesight, detectando oraciones y entidades en texto informal donde las herramientas tradicionales fallan.
- Análisis sintáctico para investigación lingüística: los árboles de dependencias UD y de constituyentes Penn Treebank permiten construir corpus anotados automáticamente para estudios de sintaxis tailandesa sin depender de anotación manual.
- Extracción de entidades para sistemas de información: en pipelines de extracción de datos de noticias o documentos, el modelo identifica organizaciones, ubicaciones y fechas con los 16 tipos ThaiNER, integrándose en flujos de indexación o bases de datos.
- Preprocesamiento para motores de búsqueda tailandeses: la segmentación de palabras en diferentes granularidades permite construir índices invertidos y consultas más precisas en un idioma sin delimitadores léxicos.
- Normalización y anonimización de documentos: combinando la segmentación de palabras y el reconocimiento de entidades, se pueden localizar y enmascarar nombres de personas, organizaciones y ubicaciones en textos antes de su publicación o almacenamiento.
- Análisis de opiniones y sentimiento a nivel de cláusula: la segmentación de cláusulas permite dividir reseñas o comentarios en unidades analizables, facilitando la extracción de aspectos y opiniones en sistemas de análisis de sentimiento.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con 31 MB de modelo, es adecuado para servicios en contenedores sin GPU, dispositivos edge o entornos de CI/CD donde el coste de infraestructura es crítico.
- Etiquetado POS para sistemas de texto a voz: la identificación de categorías gramaticales (UD u ORCHID) ayuda a resolver ambigüedades de pronunciación y entonación en síntesis de voz tailandesa.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad en CPU (un hilo, una línea por llamada) comparados con la mejor herramienta alternativa de cada tarea:

| Tarea | Velocidad (caracteres/s) | Comparación |
|---|---|---|
| Segmentación de oraciones | ~25.000 | 14 a 69 veces más rápido que la mejor alternativa |
| Etiquetado POS | ~20.000 | 14 a 69 veces más rápido que la mejor alternativa |
| Reconocimiento de entidades | ~18.000 (17.600 en sesión posterior) | phayathaibert-thainer a 932 caracteres/s |
| Análisis de dependencias | ~8.900 | 14 a 69 veces más rápido que la mejor alternativa |

No se han publicado resultados de benchmarks de precisión (F1, exactitud, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB (ejecución exclusiva en CPU).
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU.
- Cabe en cualquier equipo consumer, incluyendo dispositivos de gama baja y entornos sin aceleración gráfica.
- Opciones de despliegue: ONNX Runtime con NumPy (Python 3.10 o superior); paquetes `iapp-ai[nlp]` o `openthai2.0-nlp-core-lite`; instalación desde PyPI o desde el wheel del repositorio de Hugging Face.
- Latencia y throughput: aproximadamente 25.000 caracteres/s para oraciones, 20.000 para POS, 18.000 para entidades y 8.900 para dependencias en un solo hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.0-NLP-Core-Lite | 26,5 M | No disponible | Segmentación, POS, dependencias, constituyentes, NER | CC BY-SA 4.0 | Hugging Face, PyPI |
| phayathaibert-thainer | No disponible | No disponible | NER (referenciado en la model card) | No disponible | No disponible |
| Herramientas PyThaiNLP | No disponible | No disponible | Segmentación, POS, NER (pipeline de herramientas) | No disponible | No disponible |

La comparativa se limita a los datos mencionados en la model card: phayathaibert-thainer se cita como referencia de velocidad en NER (932 caracteres/s frente a 18.000 del modelo), y PyThaiNLP aparece como fuente de varios datasets de entrenamiento. No se dispone de datos detallados de parámetros, contexto o licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tailandés; no soporta otros idiomas.
- No se han publicado métricas de precisión (F1, exactitud) en la información disponible, solo datos de velocidad, lo que dificulta evaluar su calidad frente a alternativas.
- La longitud de contexto no está especificada, lo que limita la planificación de documentos largos.
- La licencia CC BY-SA 4.0 exige compartir derivados bajo la misma licencia y atribuir al autor; para uso comercial es necesario cumplir estas condiciones.
- Riesgo de alucinación no aplicable en el mismo sentido que en modelos generativos, pero sí existe riesgo de errores de segmentación o etiquetado en texto ambiguo o dominios no representados en el entrenamiento.
- El modelo está entrenado con datasets específicos (fineweb-2, wikipedia, wisesight, khammoon-data, scb_mt_enth_2020, blognone_news); su rendimiento en dominios muy alejados (texto legal, médico, técnico especializado) no está documentado.
- La API requiere Python 3.10 o superior; en versiones anteriores se instala una versión de `iapp-ai` sin NLP Core.
- No se especifica la arquitectura interna exacta (transformer, SSM, híbrida), lo que limita el análisis técnico en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/iapp/OpenThai2.0-NLP-Core-Lite
- Repositorio de assets de model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
- Instalación vía PyPI: `pip install "iapp-ai[nlp]"` o `pip install openthai2.0-nlp-core-lite`
- Descarga del wheel desde Hugging Face: `hf download iapp/OpenThai2.0-NLP-Core-Lite openthai2_0_nlp_core_lite-0.2.2-py3-none-any.whl --local-dir .`
