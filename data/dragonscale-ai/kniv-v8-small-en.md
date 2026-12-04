# dragonscale-ai/kniv-v8-small-en

## Resumen

kniv-v8-small-en es un encoder transformer multi-tarea desarrollado por Dragonscale (dragonscale-ai) especializado en análisis lingüístico completo y extracción de conocimiento sobre texto en inglés. Se construye como un estudiante destilado a partir de dos modelos profesor de mayor tamaño (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en) y emplea como base el encoder Ettin de 32 millones de parámetros (jhu-clsp/ettin-encoder-32m), una arquitectura ModernBERT.

El modelo resuelve dos capas de análisis en una sola pasada: una capa lingüística (etiquetado gramatical, morfología, lematización, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia) y una capa de conocimiento (extracción de entidades y relaciones definidas por el usuario en tiempo de inferencia, o hechos sin esquema). La novedad de la versión v8 es un verificador de hechos que relee cada candidato en su contexto para decidir polaridad y modalidad, además de la extracción de hechos sin esquema.

Es relevante porque permite construir memoria de agentes, grafos de conocimiento y pipelines de analítica documental sin necesidad de ajuste fino y con un modelo de apenas 32M de parámetros, cuantizado a fp16 e int8 y distribuido en formato ONNX, lo que facilita su despliegue en entornos con recursos limitados. La versión se publicó el 28 de noviembre de 2026 bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (ModernBERT, base Ettin) con verificador de hechos |
| Parametros totales | 32M (base ettin-encoder-32m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 1.024 subtokens por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos ONNX + tokenizer + paquete Python kniv_v8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea basado en Ettin-encoder-32m (familia ModernBERT). Sobre esa base se añaden cabezas de predicción para múltiples tareas lingüísticas y de extracción de conocimiento, ejecutadas en una sola pasada sobre ventanas de hasta 1.024 subtokens. La capa lingüística cubre part-of-speech, morfología, lemas, entidades nombradas, dependencias sintácticas, roles semánticos, acto de diálogo y sentimiento, y correferencia. La capa de conocimiento extrae entidades y relaciones definidas en inferencia y, desde v8, hechos sin esquema en forma de tripletas (sujeto, predicado, objeto).

El entrenamiento sigue un esquema de destilación: este modelo small es un estudiante destilado de dos profesores de mayor tamaño (kniv-v8-xlarge-u-en sobre UltraBERT-380M y kniv-v8-xlarge-d-en sobre deberta-v3-large). La capa de conocimiento y el verificador se aprendieron de esos profesores, mientras que la capa lingüística conserva la de v7.1.2. La innovación principal de v8 es el verificador de hechos, que relee cada hecho candidato en su contexto para determinar si el texto lo afirma y asignar polaridad y modalidad. No se dispone de datos sobre número de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Etiquetado gramatical (part-of-speech), morfología y lematización.
- Reconocimiento de entidades nombradas (NER) con tipos definidos por el usuario en inferencia.
- Extracción de relaciones con nombre y descripción proporcionadas en tiempo de ejecución.
- Extracción de hechos sin esquema (tripletas sujeto-predicado-objeto) sin necesidad de definir relaciones.
- Verificación de hechos: relee cada candidato en contexto, decide si el texto lo afirma y asigna polaridad y modalidad.
- Análisis de dependencias sintácticas y etiquetado de roles semánticos.
- Resolución de correferencia.
- Clasificación de acto de diálogo y análisis de sentimiento por oración.
- Modelado de conversaciones: cada hablante es una entidad, permitiendo extraer hechos como (user, lives in, Berlin).
- Capacidad zero-shot sobre tipos de entidad y relaciones no vistos en entrenamiento.
- No soporta tool calling ni function calling de forma nativa; es un encoder de análisis, no un modelo generativo.
- Solo inglés.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa turnos de diálogo y extrae hechos atribuidos a cada hablante (por ejemplo, "user lives in Berlin"), lo que permite mantener una memoria estructurada de la conversación sin esquema predefinido.
- Construcción de grafos de conocimiento: a partir de documentos en inglés se extraen entidades y relaciones definidas por el usuario para poblar un grafo, con verificación de polaridad y modalidad de cada hecho.
- Analítica documental: análisis por oración de sentimiento y acto de diálogo para clasificar y resumir grandes volúmenes de documentos o transcripciones.
- Búsqueda semántica y aumentada: los hechos extraídos y las entidades permiten indexar documentos por relaciones concretas y recuperar pasajes relevantes.
- Verificación de afirmaciones (fact verification): el verificador integrado decide si un texto afirma un hecho candidato, útil en pipelines de control de calidad de datos.
- Preprocesado lingüístico para NLP: POS, lemas, dependencias y roles semánticos como paso previo a otros sistemas (traducción, resumen, análisis de opinión).
- Extracción de información en conversaciones de negocio: la model card reporta resultados en conversaciones de negocio naturales, adecuado para análisis de correos o chats de atención al cliente.

## Benchmarks y rendimiento

La model card proporciona comparaciones con la versión anterior (kniv-v7-small-en, v7.1.2) más que benchmarks estándar con cifras absolutas.

| Metrica | kniv-v8-small-en | kniv-v7-small-en (v7.1.2) |
|---|---|---|
| Precisión en textos cortos held-out (al recall de v7.1 small) | +14 puntos | referencia |
| Falsos hechos por 100 textos | 244 menos que v7.1 | referencia |
| CoNLL04 (con entidades gold) | 0,419 | 0,217 |
| Conversaciones plantilla exactas | 198 de 400 | 77 de 400 |
| Conversaciones de negocio naturales exactas | 34 de 212 | 4 de 212 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- Tamaño del repositorio: 1,4 GB (incluye grafos ONNX en fp16 e int8, tokenizer y paquete Python).
- VRAM estimada: muy baja; con 32M de parámetros el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1060 en adelante) y en CPU.
- Opciones de despliegue: ONNX Runtime (dependencia principal), con el paquete kniv_v8 incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder ONNX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v8-small-en | 32M | 1.024 subtokens | Análisis lingüístico + extracción de conocimiento | Apache-2.0 | Hugging Face (ONNX) |
| kniv-v8-tiny-en | 17M (ettin-encoder-17m) | no disponible | Igual, estudiante destilado menor | Apache-2.0 | Hugging Face |
| kniv-v8-medium-en | 68M (ettin-encoder-68m) | no disponible | Igual, estudiante destilado mayor | Apache-2.0 | Hugging Face |
| kniv-v8-large-en | ModernBERT-base | no disponible | Igual, estudiante destilado mayor | Apache-2.0 | Hugging Face |
| kniv-v8-xlarge-u-en | UltraBERT-380M | no disponible | Profesor | Apache-2.0 | Hugging Face |
| kniv-v8-xlarge-d-en | deberta-v3-large | no disponible | Profesor | Apache-2.0 | Hugging Face |

La comparativa más directa es con el resto de la familia kniv v8, ya que no se dispone de información sobre modelos externos equivalentes en la documentación proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no soporta otros idiomas.
- Es un encoder de análisis, no un modelo generativo: no produce texto libre ni soporta tool calling.
- Ventana de contexto limitada a 1.024 subtokens por ventana; textos largos requieren segmentación.
- Riesgo de alucinación en la extracción de hechos: aunque el verificador reduce falsos positivos, la model card reporta 244 falsos hechos menos por 100 textos respecto a v7.1, lo que implica que siguen existiendo errores.
- No debe usarse para actuar sobre hechos extraídos sin revisión en dominios críticos (médico, legal, financiero o decisiones laborales sobre personas).
- Prohibido el perfilado de individuos sin consentimiento.
- La capa lingüística es heredada de v7.1.2 y no se ha actualizado en v8.
- El paquete kniv_v7 no ejecuta modelos v8 (se saltaría el verificador); es necesario usar kniv_v8.
- Licencia Apache-2.0 permite uso comercial, pero las restricciones de uso indebido indicadas en la model card deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Versión anterior: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Profesor kniv-v8-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor kniv-v8-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- kniv-v8-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- kniv-v8-medium-en: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- kniv-v8-large-en: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
