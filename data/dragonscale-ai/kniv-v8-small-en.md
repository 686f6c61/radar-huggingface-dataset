# dragonscale-ai/kniv-v8-small-en

## Resumen
kniv-v8-small-en es un encoder multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina una capa de análisis lingüístico clásico con una capa de extracción de conocimiento y un verificador de hechos. Se construye sobre el encoder jhu-clsp/ettin-encoder-32m (32 millones de parámetros) y se distribuye en formato ONNX con cuantizaciones fp16 e int8. El modelo resuelve la extracción de entidades y relaciones sin necesidad de fine-tuning: el usuario define en tiempo de inferencia los tipos de entidad y las relaciones que quiere extraer, o bien obtiene hechos sin esquema (sujeto, predicado, objeto).

La versión v8 se centra en reentrenar la capa de conocimiento respecto a v7.1, manteniendo las salidas lingüísticas de v7.1.2 (POS, morfología, lemas, NER, árboles de dependencias, roles semánticos, actos de diálogo, sentimiento y correferencia). Es un modelo destilado: tanto la capa de conocimiento como el verificador aprenden de dos profesores xlarge (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en). Su relevancia actual radica en su tamaño reducido (32M parámetros) y su enfoque de memoria de agente y grafos de conocimiento, con soporte para conversaciones multi-turno donde cada hablante se modela como una entidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer multi-tarea (base: ModernBERT/ettin-encoder-32m) con verificador de hechos |
| Parámetros totales | 32 millones (encoder base ettin-encoder-32m) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.024 subwords por ventana |
| Tipos de cuantización | fp16, int8 (ONNX) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (repo de 2.1 GB) |
| Versión | kniv v8.1.1 (ettin-32m-v8f2t, verificador ettin-32m-v8f2t-ver3biz) |
| Pipeline | token-classification |
| Librería | onnxruntime, tokenizers, numpy |

## Arquitectura y entrenamiento
El modelo es un encoder transformer multi-tarea basado en ettin-encoder-32m (una variante de ModernBERT de 32M de parámetros), al que se añaden cabezas para múltiples tareas lingüísticas y de extracción de conocimiento. La capa lingüística cubre POS tagging, morfología, lematización, NER, dependency parsing, semantic role labeling, clasificación de actos de diálogo, análisis de sentimiento por oración y correferencia. La capa de conocimiento extrae entidades de tipos definidos por el usuario, hechos para relaciones definidas (con polaridad, modalidad, titular y tiempo) y hechos sin esquema.

La innovación de v8 es el verificador de hechos, que relee cada hecho candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad. Los hechos sin esquema se decodifican de la capa lingüística y el verificador conserva los que el texto respalda, mapeando cada uno a la relación conocida más cercana. El modelo es un estudiante destilado: la capa de conocimiento y el verificador se entrenaron a partir de los dos profesores xlarge de la familia v8. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades
- Análisis lingüístico completo: POS tagging, morfología, lematización, NER, dependency parsing, semantic role labeling, clasificación de actos de diálogo, sentimiento por oración y correferencia.
- Extracción de entidades con tipos definidos en tiempo de inferencia (zero-shot, sin fine-tuning).
- Extracción de relaciones con esquema definido por el usuario (nombre y descripción opcional).
- Extracción de hechos sin esquema (sujeto, predicado, objeto) decodificados de la capa lingüística.
- Verificador de hechos que determina polaridad, modalidad, titular y tiempo de cada hecho candidato.
- Modelado de conversaciones multi-turno: cada hablante se trata como una entidad (por ejemplo, "I live in Berlin" produce (user, lives in, Berlin)).
- Soporte para memoria de agente y memoria conversacional.
- Capacidad multi-tarea en un único encoder de 32M de parámetros.
- No dispone de generación de texto, tool calling, visión ni audio: es un encoder de análisis, no un modelo generativo.

## Casos de uso
- Memoria de agente conversacional: el modelo procesa turnos de diálogo y extrae hechos como (user, lives in, Berlin) o (user, employer, Siemens), lo que permite construir una memoria estructurada del usuario sin esquema previo y con verificación de polaridad y modalidad.
- Construcción de grafos de conocimiento: a partir de documentos en inglés, extrae entidades y relaciones definidas por el usuario y las convierte en tripletas para poblar un grafo, aprovechando la ventana de 1.024 subwords por ventana.
- Búsqueda y analítica documental: la capa lingüística (POS, lemas, dependencias, roles semánticos) permite indexar documentos con anotaciones ricas para búsqueda semántica y análisis de texto.
- Verificación de hechos en pipelines de contenido: el verificador relee cada hecho candidato en su contexto y decide si el texto lo afirma, útil para filtrar extracciones antes de almacenarlas.
- Análisis de sentimiento y actos de diálogo en atención al cliente: clasifica el sentimiento por oración y el acto de diálogo en conversaciones multi-turno, con la ventaja de un modelo de 32M parámetros desplegable en CPU.
- Extracción de información en entornos con recursos limitados: al ser un encoder de 32M en ONNX con int8, puede ejecutarse en CPU o GPUs consumer para tareas de NER y extracción de relaciones en producción.
- Anonimización y análisis de conversaciones: la correferencia y el modelado de hablantes como entidades facilitan el análisis estructurado de transcripciones sin necesidad de modelos generativos.

## Benchmarks y rendimiento
La model card proporciona comparaciones frente a kniv-v7-small-en (v7.1.2), no benchmarks estándar tipo MMLU o HumanEval:

| Métrica | kniv-v8-small-en | kniv-v7-small-en (v7.1.2) |
|---|---|---|
| Precisión en textos cortos held-out (al recall de v7.1 small) | +14 puntos | referencia |
| Falsos hechos por 100 textos | 244 menos | referencia |
| CoNLL04 (con entidades gold) | 0.419 | 0.217 |
| Conversaciones plantilla exactas (de 400) | 198 | 77 |
| Conversaciones de negocio naturales exactas (de 212) | 34 | 4 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un encoder de 32M de parámetros en ONNX, el modelo cabe holgadamente en menos de 1 GB en fp16 e int8; el repositorio completo ocupa 2.1 GB por incluir múltiples grafos y el paquete Python.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU con onnxruntime.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: onnxruntime (requerido por el paquete kniv_v8), con dependencias tokenizers, numpy y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que es un encoder ONNX y no un modelo generativo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| kniv-v8-small-en | 32M | 1.024 subwords | Encoder multi-tarea + verificador de hechos | Apache-2.0 |
| kniv-v8-tiny-en | 17M (ettin-encoder-17m) | no disponible | Estudiante destilado, misma familia | Apache-2.0 |
| kniv-v8-medium-en | 68M (ettin-encoder-68m) | no disponible | Estudiante destilado, misma familia | Apache-2.0 |
| kniv-v8-large-en | ModernBERT-base | no disponible | Estudiante destilado, misma familia | Apache-2.0 |
| kniv-v8-xlarge-u-en | UltraBERT-380M | no disponible | Profesor | Apache-2.0 |
| kniv-v8-xlarge-d-en | deberta-v3-large | no disponible | Profesor | Apache-2.0 |

Dentro de la familia kniv v8, small ocupa la segunda posición por tamaño (entre tiny y medium). No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Solo soporta inglés; el resto de idiomas queda fuera de alcance.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso generativo.
- Riesgo de alucinación en la extracción de hechos: aunque incorpora un verificador, la model card advierte de que no debe actuarse sobre hechos extraídos sin revisión en dominios donde los errores importan (decisiones médicas, legales, financieras o de empleo sobre personas).
- Prohibido el perfilado de individuos sin su consentimiento según la model card.
- La ventana de contexto está limitada a 1.024 subwords por ventana, lo que obliga a trocear documentos largos.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero deben respetarse las condiciones de la licencia.
- El paquete kniv_v7 no ejecuta modelos v8 (omitiría el verificador); es necesario usar kniv_v8.
- No se detallan sesgos conocidos ni datos de entrenamiento en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- kniv-v8-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- kniv-v8-medium-en: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- kniv-v8-large-en: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- kniv-v8-xlarge-d-en (profesor): https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- kniv-v8-xlarge-u-en (profesor): https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- kniv-v7-small-en (versión anterior): https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Organización Dragonscale: https://huggingface.co/dragonscale-ai
