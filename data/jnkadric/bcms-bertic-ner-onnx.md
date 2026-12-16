# jnKadric/bcms-bertic-ner-onnx

## Resumen

`jnKadric/bcms-bertic-ner-onnx` es una exportación a ONNX con cuantización int8 del modelo `classla/bcms-bertic-ner`, un modelo de reconocimiento de entidades nombradas (NER) para bosnio, croata, montenegrino y serbio (BCMS) desarrollado originalmente por el grupo CLASSLA. La tarea es token-classification: identifica personas, localizaciones, organizaciones y otras entidades en texto.

El modelo base emplea una arquitectura ELECTRA (BERTić), preentrenada específicamente para el diasistema BCMS, y está pensado para ejecutarse en el navegador mediante Transformers.js y ONNX Runtime Web. Esta versión ONNX cuantizada reduce el tamaño del repositorio a unos 0,1 GB, lo que la hace adecuada para despliegue en cliente (edge) y aplicaciones web sin backend de inferencia.

Su relevancia radica en ofrecer NER para lenguas del sur de los Balcanes con licencia Apache-2.0, un ámbito donde los modelos multilingües genéricos suelen rendir peor que los entrenados específicamente en el diasistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (modelo base BERTić) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica por canal) |
| Idiomas soportados | bosnio (bs), croata (hr), montenegrino (cnr), serbio (sr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo base `classla/bcms-bertic-ner` se construye sobre BERTić, un modelo de lenguaje transformer de arquitectura ELECTRA preentrenado para el diasistema bosnio-croata-montenegrino-serbio (Ljubešić y Lauc, 2021). Sobre ese backbone se ha realizado un ajuste fino para la tarea de token-classification con etiquetas de entidades (persona, localización, organización y otros).

Esta versión concreta es una exportación derivada: se convirtió el modelo PyTorch original a ONNX y posteriormente se aplicó cuantización dinámica int8 por canal mediante el script `kt-ner/izvezi_onnx.py`. Las ponderaciones originales no se modificaron más allá de la cuantización. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el ajuste fino.

## Capacidades

- Reconocimiento de entidades nombradas en textos en bosnio, croata, montenegrino y serbio.
- Clasificación de tokens en categorías de entidad: persona, localización, organización y otras.
- Inferencia en navegador mediante Transformers.js y ONNX Runtime Web.
- Ejecución en entornos con recursos limitados gracias a la cuantización int8.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Extracción de entidades en aplicaciones web del lado del cliente: el modelo puede ejecutarse directamente en el navegador con Transformers.js, permitiendo anonimizar o resaltar nombres de personas y organizaciones sin enviar el texto a un servidor.
- Procesamiento de documentos legales y administrativos en BCMS: detección automática de partes, instituciones y localizaciones en contratos o expedientes en croata, serbio, bosnio o montenegrino.
- Enriquecimiento de corpus periodísticos: identificación de entidades en artículos de medios de los Balcanes occidentales para construir índices de personas y organizaciones citadas.
- Anonimización previa a publicación de datos: sustitución de nombres propios y localizaciones detectados en textos antes de compartirlos en abierto.
- Análisis de redes sociales y comentarios: extracción de entidades mencionadas en publicaciones en lenguas BCMS para monitorización de opinión o detección de menciones a marcas e instituciones.
- Sistemas de búsqueda y recuperación de información: indexación de entidades para permitir consultas filtradas por persona, organización o lugar en bases documentales en estas lenguas.
- Pipelines de extracción en entornos sin GPU: al ser un modelo ONNX int8 de pequeño tamaño, puede integrarse en servicios ligeros o funciones serverless con requisitos mínimos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB en formato ONNX int8, por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU y en navegador (ONNX Runtime Web).
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos móviles, dado su tamaño reducido en int8.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime (Web, CPU o GPU), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| jnKadric/bcms-bertic-ner-onnx | no disponible | no disponible | hr, bs, sr, cnr | Apache-2.0 | ONNX int8 |
| classla/bcms-bertic-ner | no disponible | no disponible | hr, bs, sr, cnr | Apache-2.0 | PyTorch/safetensors |
| Modelos NER multilingües genéricos (p. ej. basados en XLM-R) | no disponible | no disponible | multilingüe | variable | variable |

La principal diferencia frente al modelo original `classla/bcms-bertic-ner` es el formato y la cuantización: esta versión está optimizada para inferencia en navegador con Transformers.js, mientras que el original está pensado para uso en PyTorch. Frente a modelos NER multilingües genéricos, el modelo BERTić está preentrenado específicamente en el diasistema BCMS, lo que suele traducirse en mejor rendimiento en estas lenguas, aunque no se dispone de cifras comparativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int8 puede introducir una ligera pérdida de precisión frente al modelo original en PyTorch; no se han publicado métricas que cuantifiquen esa diferencia.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la detección de entidades, especialmente en textos con ruido, abreviaturas o entidades poco frecuentes.
- Cobertura limitada a cuatro lenguas del diasistema BCMS; no está entrenado para otras lenguas.
- La longitud máxima de contexto no está documentada en la información disponible.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo está orientado a NER; no debe utilizarse para tareas generativas ni de razonamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnKadric/bcms-bertic-ner-onnx
- Modelo base: https://huggingface.co/classla/bcms-bertic-ner
- Artículo BERTić (Ljubešić y Lauc, 2021): https://www.aclweb.org/anthology/2021.bsnlp-1.5
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
