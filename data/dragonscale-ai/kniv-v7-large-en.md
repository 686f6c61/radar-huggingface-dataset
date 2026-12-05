# dragonscale-ai/kniv-v7-large-en

## Resumen

kniv-v7-large-en es un encoder transformer multi-tarea desarrollado por Dragonscale (dragonscale-ai) que, a partir de una única pasada, devuelve un análisis lingüístico completo y extrae conocimiento estructurado contra un esquema definido en tiempo de inferencia. Se construye sobre ModernBERT-base, con 221 millones de parámetros, y se distribuye en formato ONNX con variantes fp16 e int8. Su ventana de entrada es de hasta 512 palabras (1.024 subvocablos) por ventana, y solo soporta inglés.

El modelo cubre dos capas: una capa lingüística (etiquetado gramatical, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia) y una capa de conocimiento (entidades de los tipos que indique el usuario, hechos para las relaciones indicadas, con polaridad, modalidad, titular y tiempo). En conversaciones, cada hablante se trata como una entidad, de modo que "I live in Berlin" produce la tupla `(user, lives in, Berlin)`.

Es relevante porque es un estudiante destilado de los dos modelos kniv v7 xlarge (kniv-v7-xlarge-u-en, de 485M parámetros, y kniv-v7-xlarge-d-en, de 538M): ofrece las mismas salidas, grafos y runtime con menos de la mitad del tamaño y aproximadamente el doble de velocidad en CPU. Según el autor, queda a menos de un punto del mejor profesor en etiquetado, parsing, NER y roles semánticos, y a menos de dos en relaciones a nivel de documento. El repositorio ocupa 7,0 GB y acumula 176 descargas y 1 me gusta en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (ModernBERT-base) |
| Parametros totales | 221M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 palabras por ventana (1.024 subvocablos) |
| Tipos de cuantizacion | fp16, int8 (pesos ONNX cuantizados) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (variantes fp16 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea basado en answerdotai/ModernBERT-base, con 221M de parámetros. Sobre esa base se añaden cabeceras de token-classification para las distintas tareas lingüísticas y de extracción de conocimiento, de forma que una sola pasada produce etiquetas gramaticales, morfología, lemas, entidades, dependencias, roles semánticos, actos de diálogo, sentimiento y correferencia, además de entidades y hechos según el esquema proporcionado en inferencia.

El entrenamiento es por destilación: kniv-v7-large-en es un estudiante destilado de los dos profesores kniv-v7-xlarge-u-en (UltraBERT-380M, 485M parámetros) y kniv-v7-xlarge-d-en (deberta-v3-large, 538M parámetros). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La versión publicada corresponde a kniv v7.1.2 (`modernbert-base-nerkd`, 2026-11-13), con versiones previas v7.1.1 (2026-11-09), v7.1 (2026-11-03) y v7.0 (2026-10-30).

## Capacidades

- Análisis lingüístico completo: part of speech, morfología, lematización, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia.
- Extracción de entidades de los tipos definidos por el usuario en tiempo de inferencia, sin fine-tuning.
- Extracción de hechos para las relaciones indicadas por el usuario (nombre más descripción opcional), con polaridad, modalidad, titular y tiempo asociados a cada hecho.
- Tratamiento de hablantes como entidades en conversaciones, lo que permite construir memoria de agente y de conversación.
- Clasificación de relaciones zero-shot y reconocimiento de entidades zero-shot sobre tipos no vistos.
- Extracción de relaciones a nivel de documento.
- Soporte de knowledge graph: salida de entidades y relaciones apta para construir grafos de conocimiento.
- Capacidades multilingües: no disponibles; el modelo solo soporta inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Memoria de agentes conversacionales: el modelo identifica a cada hablante como entidad y extrae hechos con titular y tiempo, de modo que un agente puede almacenar y recuperar preferencias del usuario ("I live in Berlin" se convierte en `(user, lives in, Berlin)`) sin necesidad de fine-tuning.
- Construcción de grafos de conocimiento: a partir de un esquema de entidades y relaciones definido por el equipo, el modelo extrae tripletas con polaridad y modalidad, adecuadas para poblar bases de datos de conocimiento o motores de búsqueda semántica.
- Análisis de documentos y analítica de texto: al producir POS, dependencias, roles semánticos y correferencia en una sola pasada, sirve para pipelines de procesamiento lingüístico que antes requerían varios modelos especializados.
- Extracción de información en atención al cliente: la clasificación de actos de diálogo y sentimiento por oración permite enrutar conversaciones y detectar quejas o intenciones en transcripciones en inglés.
- Anonimización y enriquecimiento de datos: el reconocimiento de entidades nombradas con span F1 de 0,863 sobre OntoNotes 5.0 permite localizar personas, organizaciones y lugares en textos para su posterior tratamiento.
- Búsqueda y recuperación aumentada: la extracción de relaciones a nivel de documento (F1 de 0,725 con entidades gold sobre Re-DocRED) facilita indexar documentos por hechos y relaciones en lugar de solo por palabras clave.
- Despliegue en CPU: al ser un estudiante destilado con aproximadamente el doble de velocidad en CPU que sus profesores, encaja en servicios de extracción de información con requisitos de latencia ajustados y sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset (split test) | Metrica | Valor |
|---|---|---|---|
| Part-of-speech tagging | UD English EWT | UPOS accuracy | 0,981 |
| Dependency parsing | UD English EWT | LAS | 0,926 |
| Named entity recognition | OntoNotes 5.0 | span F1 | 0,863 |
| Semantic role labeling | PropBank EWT | end-to-end argument F1 | 0,807 |
| Coreference resolution | LitBank | CoNLL F1 | 0,671 |
| Document-level relation extraction | Re-DocRED | F1 (gold entities) | 0,725 |
| Document-level relation extraction | Re-DocRED | F1 (end to end) | 0,608 |
| Zero-shot relation classification | FewRel (15 unseen, train+validation) | macro F1, m=5 | 0,798 |
| Zero-shot named entity recognition | CrossNER (media de 4 dominios) | span F1 | 0,503 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 221M parámetros, las variantes fp16 e int8 en ONNX reducen sustancialmente el peso frente a los 7,0 GB del repositorio completo, que incluye todas las variantes.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está pensado para ejecución en CPU, donde el autor declara aproximadamente el doble de velocidad que sus profesores.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 221M de parámetros, aunque no se detallan modelos concretos.
- Opciones de despliegue: formato ONNX, con variantes fp16 e int8; no se especifican runtimes concretos (ONNX Runtime, vLLM, llama.cpp, Ollama o TGI no aparecen en la información disponible).
- Latencia y throughput: no disponibles más allá de la comparación cualitativa de "aproximadamente el doble de velocidad en CPU" respecto a los profesores.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| kniv-v7-large-en | 221M | ModernBERT-base | 512 palabras (1.024 subvocablos) | Apache-2.0 | Estudiante destilado; este modelo |
| kniv-v7-xlarge-u-en | 485M | UltraBERT-380M | no disponible | no disponible | Profesor; mejor en tipos de entidad no vistos y correferencia |
| kniv-v7-xlarge-d-en | 538M | deberta-v3-large | no disponible | no disponible | Profesor; mejor en tipos de entidad no vistos y correferencia |
| kniv-v7-medium-en | 122M | ettin-encoder-68m | no disponible | no disponible | Estudiante destilado de menor tamaño |
| kniv-v7-small-en | 76M | ettin-encoder-32m | no disponible | no disponible | Estudiante destilado de menor tamaño |
| kniv-v7-tiny-en | 55M | ettin-encoder-17m | no disponible | no disponible | Estudiante destilado de menor tamaño |

## Limitaciones y advertencias

- Solo soporta inglés; queda fuera de alcance cualquier otro idioma.
- No debe usarse para actuar sobre hechos extraídos sin revisión en dominios donde los errores importan (médico, legal, financiero), según la propia model card.
- Es más débil que sus profesores en tipos de entidad con nombres no vistos y en correferencia (CoNLL F1 de 0,671 en LitBank); para esos casos el autor recomienda elegir un profesor.
- El reconocimiento de entidades zero-shot sobre dominios no vistos obtiene un span F1 medio de 0,503 en CrossNER, lo que refleja una degradación notable fuera del dominio de entrenamiento.
- La extracción de relaciones a nivel de documento baja de F1 0,725 con entidades gold a 0,608 en modo end-to-end, por lo que los errores de entidades se propagan a las relaciones.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- La model card remite a GUIDE.md para los modos de fallo conocidos de la familia kniv v7, que también aplican a este modelo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; al ser un encoder de extracción, el riesgo principal es de falsos positivos en entidades y hechos, no de generación libre.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base y de los profesores usados en la destilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Profesor kniv-v7-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-u-en
- Profesor kniv-v7-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Estudiante kniv-v7-medium-en: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Estudiante kniv-v7-small-en: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Estudiante kniv-v7-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Versión posterior kniv-v8-large-en: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Guía de modos de fallo (GUIDE.md): https://huggingface.co/dragonscale-ai/kniv-v7-large-en/blob/main/GUIDE.md
