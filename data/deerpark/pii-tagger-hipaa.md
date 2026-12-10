# Deerpark/pii-tagger-hipaa

## Resumen

Deerpark/pii-tagger-hipaa es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de información personal identificable (PII) y, de forma particular, información sanitaria protegida (PHI, *Protected Health Information*) bajo el marco regulatorio estadounidense HIPAA. Lo desarrolla el usuario Deerpark y se distribuye en Hugging Face bajo licencia Apache 2.0, aunque con acceso restringido (gated): es necesario aceptar las condiciones del repositorio antes de descargarlo.

El modelo no es un transformer generativo al uso, sino una implementación de GLiNER (Generalist and Lightweight Named Entity Recognition), una arquitectura de NER de tipo *zero-shot* que permite especificar las etiquetas de entidad en tiempo de inferencia mediante prompts. Se deriva del modelo base Deerpark/pii-tagger-edge, sobre el que aplica una cuantización y un ajuste orientado a las categorías de PHI definidas por HIPAA. Está empaquetado para PyTorch y ONNX y se carga a través de la librería `gliner`.

Su relevancia práctica reside en la desidentificación de textos clínicos: permite detectar nombres, identificadores, fechas, números de historia clínica y otras categorías sensibles antes de que los datos salgan de un entorno controlado. Soporta inglés y español, ocupa aproximadamente 0,5 GB en el repositorio y está pensado para integrarse en pipelines de token-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (NER zero-shot basado en encoder transformer con matching de etiquetas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el modelo base es una versión cuantizada de Deerpark/pii-tagger-edge; no se detallan los esquemas concretos |
| Idiomas soportados | inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y ONNX (librería gliner) |

## Arquitectura y entrenamiento

El modelo sigue la formulación de GLiNER: en lugar de un clasificador NER cerrado con un conjunto fijo de etiquetas, recibe en cada llamada una lista de tipos de entidad en lenguaje natural y puntúa la compatibilidad de cada span candidato del texto con cada etiqueta. Esto permite adaptar el conjunto de categorías (por ejemplo, "nombre de paciente", "número de seguro social", "fecha de ingreso") sin reentrenar. La inferencia se apoya en PyTorch y en una exportación ONNX, lo que facilita el despliegue en CPU y en entornos con requisitos de latencia estrictos.

Los detalles de entrenamiento no están documentados en la información disponible: no se especifican el número de tokens, la composición exacta del dataset ni si hubo fases de ajuste fino supervisado adicionales. El tag `dataset:nvidia/Nemotron-PII` sugiere el uso del corpus Nemotron-PII como fuente de datos de entrenamiento o evaluación, y el modelo se presenta como una especialización del checkpoint Deerpark/pii-tagger-edge hacia las categorías de PHI de HIPAA.

## Capacidades

- Detección de entidades PII y PHI mediante etiquetas definidas en tiempo de inferencia (NER zero-shot).
- Clasificación de spans a nivel de token (`token-classification`), adecuada para anonimización y enmascarado selectivo.
- Cobertura orientada a las categorías reguladas por HIPAA: identificadores de paciente, profesionales, fechas, localizaciones, números de registro y similares.
- Soporte bilingüe inglés y español en el mismo checkpoint.
- Exportación ONNX para inferencia sin dependencia de GPU.
- Integración con la librería `gliner` y con el ecosistema estándar de Hugging Face (`pipeline("token-classification")`).
- No dispone de generación de texto, tool calling ni razonamiento multi-paso: es un extractor de entidades, no un modelo conversacional.

## Casos de uso

- Desidentificación de historiales clínicos antes de compartirlos con equipos de investigación: el modelo marca nombres, fechas y números de historia para su sustitución por seudónimos, reduciendo la exposición de PHI en entornos no certificados.
- Preprocesado de corpus para entrenamiento de modelos médicos: se ejecuta sobre los documentos antes de la tokenización para eliminar identificadores y cumplir con los requisitos de minimización de datos.
- Enmascarado en pipelines de logging: integrado como paso previo al almacenamiento de transcripciones de consultas o chats clínicos, evita que datos identificativos queden en los registros.
- Cumplimiento normativo en integraciones de terceros: actúa como filtro de salida antes de enviar texto a APIs externas, detectando PHI que no debería cruzar el perímetro de la organización.
- Anonimización de notas de alta y resúmenes de urgencias en español: el soporte nativo de español permite procesar documentación clínica de sistemas sanitarios hispanohablantes sin traducción intermedia.
- Auditoría de datasets existentes: se puede ejecutar en modo batch sobre repositorios de documentos para cuantificar la presencia residual de identificadores y priorizar su limpieza.
- Etiquetado asistido para anotadores humanos: las predicciones del modelo sirven como preanotación en herramientas de revisión, acelerando la construcción de corpus desidentificados validados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,5 GB, por lo que la inferencia en FP32 o FP16 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la práctica; modelos como RTX 3060, RTX 4090, A100 o H100 no suponen cuello de botella para este tamaño.
- CPU: la exportación ONNX permite ejecución en CPU, adecuada para procesamiento por lotes de documentos.
- Opciones de despliegue: librería `gliner` (PyTorch u ONNX Runtime); no se documenta soporte específico para vLLM, TGI o llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Deerpark/pii-tagger-hipaa | GLiNER NER zero-shot | en, es | Apache 2.0 | Gated | Especializado en PHI/HIPAA, base cuantizada |
| Deerpark/pii-tagger-edge | GLiNER NER | no disponible | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| Modelos NER clínicos tipo spaCy/scispaCy | NER supervisado cerrado | en (principalmente) | MIT / Apache 2.0 | Abierto | Etiquetas fijas, requieren reentrenamiento para nuevas categorías |
| Microsoft Presidio (analizadores) | Framework con modelos NER | varios | MIT | Abierto | Enfoque de pipeline con reglas y modelos; no es un checkpoint único comparable |

La comparación cuantitativa de rendimiento entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga, lo que puede complicar la automatización en CI/CD.
- No hay datos publicados de precisión, recall ni F1; no debe asumirse un nivel de detección suficiente para cumplimiento HIPAA sin una evaluación propia sobre el dominio objetivo.
- La desidentificación automática nunca es completa: se recomienda revisión humana y validación con conjuntos de prueba representativos antes de usarla como control único.
- El rendimiento en español puede diferir del inglés; no se documenta el volumen de datos de entrenamiento por idioma.
- Riesgo de falsos negativos en identificadores poco frecuentes o con formatos atípicos (códigos internos, identificadores compuestos).
- Riesgo de falsos positivos en términos clínicos que coinciden con nombres propios o topónimos.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo recae en el implementador; el modelo no constituye por sí mismo una garantía de conformidad con HIPAA.
- No es un modelo generativo: no puede resumir, reescribir ni sustituir entidades; el enmascarado o la seudonimización deben implementarse en código alrededor del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deerpark/pii-tagger-hipaa
- Modelo base: https://huggingface.co/Deerpark/pii-tagger-edge
- Dataset referenciado: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Librería GLiNER: https://github.com/urchade/GLiNER
