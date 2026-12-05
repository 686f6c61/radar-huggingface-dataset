# AquilaX-AI/Review

## Resumen

AquilaX-AI/Review es un modelo de clasificación de texto basado en la arquitectura DistilBERT, publicado por el usuario AquilaX-AI en Hugging Face. Con 66.955.010 parámetros, está diseñado específicamente para la clasificación de revisiones de código en el contexto de seguridad de aplicaciones, tomando como entrada una combinación estructurada de fragmento de código, identificador CWE (Common Weakness Enumeration), nombre de la debilidad, línea afectada, nombre de fichero e identificador de organización.

El modelo resuelve un problema concreto: automatizar la clasificación o el triaje de hallazgos de seguridad en pipelines de análisis estático de código (SAST), permitiendo categorizar revisiones de vulnerabilidades sin intervención manual. Su formato de entrada estructurado sugiere un uso como componente de un sistema mayor de gestión de vulnerabilidades o de revisión de código asistida.

Es relevante en el ecosistema de herramientas de seguridad para desarrolladores porque ofrece un modelo ligero, con licencia Apache 2.0 y compatible con transformers, que puede desplegarse en infraestructura modesta. No obstante, la información pública disponible es muy limitada: la model card solo incluye un ejemplo de inferencia, sin detalles sobre datos de entrenamiento, métricas o etiquetas de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) para clasificación de secuencias |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT soporta habitualmente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repositorio | 31,8 GB |
| Descargas | 156 |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, una versión destilada de BERT que reduce el número de capas y parámetros manteniendo gran parte de las capacidades del modelo original. Se utiliza como cabecera de clasificación de secuencias (`AutoModelForSequenceClassification`), lo que implica que produce logits sobre un conjunto de clases predefinidas accesibles mediante `model.config.id2label`.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. La model card únicamente proporciona un ejemplo de inferencia con un prompt estructurado que combina campos de código y metadatos de vulnerabilidad (CWE, línea afectada, fichero, organización), lo que sugiere un entrenamiento orientado a tareas de triaje de hallazgos de seguridad. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto: el modelo devuelve una clase predicha a partir de una entrada de texto estructurada.
- Triaje de vulnerabilidades: acepta campos como `cwe_id`, `cwe_name`, `affected_line`, `file_name` y `org_id` junto con un fragmento de código.
- Integración con pipelines de seguridad: el formato de entrada sugiere su uso en sistemas de análisis estático (SAST) para clasificar revisiones.
- Compatibilidad con transformers: carga directa mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Triaje automatizado de hallazgos SAST: el modelo puede clasificar revisiones de vulnerabilidades generadas por herramientas de análisis estático, usando el fragmento de código y el CWE como entrada para priorizar qué hallazgos requieren revisión manual.
- Priorización de vulnerabilidades en CI/CD: integrado en un pipeline, puede etiquetar automáticamente los hallazgos de seguridad de cada commit y bloquear o marcar Pull Requests según la clase predicha.
- Gestión de deuda de seguridad: en una plataforma de gestión de vulnerabilidades, el modelo puede clasificar el estado o la severidad de las revisiones asociadas a cada CWE y organización (`org_id`).
- Filtrado de falsos positivos: como clasificador ligero, puede actuar como primera capa para descartar hallazgos de baja prioridad antes de escalarlos a analistas humanos.
- Enrutamiento de revisiones por equipo: usando el `org_id` y el `file_name` como parte de la entrada, el modelo puede ayudar a dirigir cada revisión al equipo responsable.
- Despliegue en infraestructura modesta: al tratarse de un DistilBERT de ~67M de parámetros, puede servirse en CPU o en GPUs de gama baja dentro de herramientas internas de seguridad, con latencia baja.
- Componente de un sistema RAG o de embeddings: su compatibilidad con text-embeddings-inference permite integrarlo en arquitecturas de recuperación para búsqueda de vulnerabilidades similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~67M de parámetros en precisión FP32, los pesos ocupan aproximadamente 268 MB; en FP16, unos 134 MB. La VRAM adicional depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (nativo), text-embeddings-inference, endpoints compatibles; no se documenta soporte explícito para vLLM, llama.cpp u Ollama (formatos no confirmados).
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo de la model card mide el tiempo de inferencia con `time.time()`, pero no reporta valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AquilaX-AI/Review | 66.955.010 | no disponible | Clasificación de revisiones de seguridad | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | ~66M | 512 tokens | Clasificación / NLU general | Apache 2.0 | Hugging Face |
| CodeBERT | ~125M | 512 tokens | Comprensión de código | MIT | Hugging Face |
| GraphCodeBERT | ~125M | 512 tokens | Comprensión de código | MIT | Hugging Face |

La comparativa se limita a modelos de tamaño y familia similares; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa. CodeBERT y GraphCodeBERT están orientados a comprensión de código, mientras que AquilaX-AI/Review parece especializado en triaje de vulnerabilidades, una tarea más específica.

## Limitaciones y advertencias

- Información pública muy limitada: la model card no documenta datos de entrenamiento, etiquetas de salida, métricas ni evaluación, lo que dificulta validar su calidad.
- Riesgo de alucinación y clasificación errónea: al ser un clasificador, puede asignar clases incorrectas a hallazgos de seguridad, con impacto directo en la priorización de vulnerabilidades.
- Sesgos desconocidos: no se documenta la composición del dataset ni posibles sesgos por lenguaje de programación, tipo de CWE u organización.
- Idiomas no especificados: no se confirma el soporte multilingüe ni la cobertura de lenguajes de programación.
- Longitud de contexto no confirmada: aunque DistilBERT suele limitarse a 512 tokens, no se documenta en la model card; fragmentos de código largos podrían truncarse.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el entrenamiento implica riesgos de compliance si se usa en producción crítica de seguridad.
- No apto como única capa de decisión: debe combinarse con revisión humana y otras herramientas SAST.
- Tamaño del repositorio (31,8 GB) desproporcionado para 67M de parámetros: podría contener artefactos adicionales no documentados; conviene inspeccionar los ficheros antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AquilaX-AI/Review
- Perfil del autor: https://huggingface.co/AquilaX-AI
- Documentación de DistilBERT (referencia de arquitectura): https://huggingface.co/docs/transformers/model_doc/distilbert
- Documentación de AutoModelForSequenceClassification: https://huggingface.co/docs/transformers/model_doc/auto#transformers.AutoModelForSequenceClassification
- Common Weakness Enumeration (CWE): https://cwe.mitre.org/
