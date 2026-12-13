# flintglass/Inkling-2-Mini-PrismExtract-GGUF

## Resumen

Inkling-2-Mini-PrismExtract-GGUF es la distribucion en formato GGUF del modelo flintglass/Inkling-2-Mini-PrismExtract, un ajuste fino especializado en extraccion de datos estructurados a partir de esquemas JSON anidados. Lo desarrolla Flintglass Labs sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer denso de aproximadamente 26.000 millones de parametros. El modelo resuelve un problema muy concreto: convertir texto libre en JSON que cumpla un esquema dado, incluyendo esquemas no vistos durante el entrenamiento, con validacion estricta de tipos y de invariantes matematicas.

La relevancia de esta version GGUF radica en que permite ejecutar el modelo con llama.cpp en hardware mas modesto mediante cuantizaciones Q4_K_M, Q6_K y Q8_0, manteniendo el comportamiento medido en el modelo BF16 sin cuantizar. El ajuste se realizo sobre el corpus PrismExtract-Hard-Corpus y se evaluo sobre 700 documentos con esquemas anidados, de los cuales el 95 por ciento eran esquemas no vistos, con una mejora de casi 5 puntos en exact match respecto al modelo base y una reduccion del 61,9 por ciento en tokens generados.

La ficha cubre las especificaciones tecnicas, la arquitectura y el entrenamiento, las capacidades, los casos de uso, los benchmarks publicados, los requisitos de hardware, la comparativa con alternativas y las limitaciones conocidas. Toda la informacion procede de la model card y de los metadatos del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base thinkingmachines/Inkling-2-Mini); incluye proyector multimodal mmproj en BF16 |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF) y pesos BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 safetensors en el modelo base |
| Tamano del repositorio | 69,4 GB |
| Modelo base | flintglass/Inkling-2-Mini-PrismExtract |
| Dataset de ajuste | flintglass/PrismExtract-Hard-Corpus |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer denso de 26.070.385.152 parametros. Sobre esa base, Flintglass Labs aplico un ajuste fino supervisado orientado a la generacion de JSON conforme a esquema, usando el corpus PrismExtract-Hard-Corpus, compuesto por documentos con esquemas JSON anidados. El repositorio GGUF incluye ademas un proyector multimodal mmproj-Inkling-2-Mini-BF16.gguf, lo que sugiere que el modelo base admite entrada de imagenes ademas de texto.

El checkpoint seleccionado corresponde a la epoca 2, elegido estrictamente sobre el conjunto de validacion (n = 300), donde el exact match paso del 84,33 por ciento al 99,00 por ciento. La evaluacion final se realizo sobre hard_test (n = 700, con 665 casos de esquemas no vistos) con decodificacion greedy identica para base y modelo ajustado: temperature=0.0, max_tokens=1200 y reasoning_effort=0.0, usando validadores deterministas validate_against_schema(), check_math_invariants() y canonicalize(). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las puntuaciones publicadas se midieron sobre el modelo BF16 fusionado antes de la cuantizacion; la cuantizacion Q4_K_M supero una prueba de humo con llama-cli.

## Capacidades

- Generacion de texto y extraccion de datos estructurados a partir de texto libre, con salida en JSON que cumple un esquema proporcionado.
- Manejo de esquemas JSON anidados y de esquemas no vistos durante el entrenamiento (el 95 por ciento de los casos de evaluacion eran esquemas nuevos).
- Validacion implicita de tipos y de invariantes matematicas en los valores extraidos, segun los validadores usados en la evaluacion.
- Soporte de structured output y json-schema como etiquetas declaradas del modelo.
- Compatibilidad con llama.cpp y con endpoints compatibles (etiqueta endpoints_compatible).
- Capacidad multimodal potencial a traves del proyector mmproj incluido en el repositorio, aunque la model card no detalla su uso.
- Generacion eficiente: reduce el numero medio de tokens generados de 615,5 a 234,7 en la tarea de extraccion evaluada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto de un documento y un esquema JSON con campos como importe, fecha, emisor y lineas de detalle, y devuelve el JSON validado. Es adecuado porque fue entrenado especificamente para esquemas anidados y validacion de invariantes matematicas.
- Procesamiento de formularios y solicitudes: en un pipeline de back office, se le pasa el texto de una solicitud y el esquema del sistema destino para obtener un objeto listo para insertar en base de datos, reduciendo la necesidad de post-procesado.
- Normalizacion de datos de CRM: extraer entidades (contactos, empresas, cargos) de correos y notas libres hacia un esquema fijo, aprovechando su tolerancia a esquemas no vistos.
- Enriquecimiento de catalogos de productos: convertir descripciones en texto a fichas estructuradas con atributos anidados (dimensiones, materiales, variantes), usando el esquema del catalogo como guia.
- Extraccion de datos cientificos o tecnicos: obtener tablas y valores numericos de articulos o informes en un JSON con invariantes comprobables, gracias al validador de invariantes matematicos incluido en la evaluacion.
- Despliegue en local o en el borde: al estar disponible en GGUF Q4_K_M, puede ejecutarse con llama.cpp en estaciones de trabajo sin GPU de datacenter, lo que encaja en flujos con requisitos de privacidad de datos.
- Integracion en pipelines de automatizacion documental: el modelo puede invocarse desde servicios que ya usan llama.cpp o endpoints compatibles, con un coste de generacion menor gracias a la reduccion de tokens observada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismExtract-Hard (n = 700 documentos con esquemas anidados, 95 por ciento de esquemas no vistos), con decodificacion greedy identica (temperature=0.0, max_tokens=1200, reasoning_effort=0.0):

| Modelo | Exact match global | Exact match en esquemas no vistos | Esquema valido | Invariantes matematicas validas | Tokens medios |
|---|---:|---:|---:|---:|---:|
| thinkingmachines/Inkling-2-Mini (base) | 93,00% | 93,53% | 99,57% | 99,57% | 615,5 |
| flintglass/Inkling-2-Mini-PrismExtract | 97,86% | 97,89% | 100,00% | 99,86% | 234,7 |
| Delta frente a la base | +4,86 pts | +4,36 pts | +0,43 pts | +0,29 pts | -380,8 (-61,9%) |

Linea base de referencia guardada en leaderboard.json (n = 700):

| Modelo de referencia | Exact match global | Exact match en esquemas no vistos | Esquema valido | Invariantes matematicas validas |
|---|---:|---:|---:|---:|
| Qwen3.6-35B-A3B | 99,00% | 99,25% | 100,00% | 100,00% |
| Qwen3.8-27B (base) | 97,71% | 98,35% | 100,00% | 100,00% |
| Gemma-4-26B-A4B-IT | 97,29% | 97,59% | 100,00% | 100,00% |
| Gemma-4-31B-IT | 96,86% | 97,59% | 100,00% | 100,00% |
| GPT-OSS-20B (base) | 96,14% | 96,39% | 100,00% | 100,00% |
| GPT-OSS-120B | 96,00% | 96,24% | 100,00% | 100,00% |
| DeepSeek-V4.1-Flash | 95,14% | 95,79% | 98,57% | 98,57% |
| Qwen3.5-9B (base) | 92,29% | 92,03% | 100,00% | 100,00% |
| Qwen3-Coder-30B-A3B | 90,57% | 90,83% | 99,86% | 99,86% |
| DeepSeek-V3.2 | 90,43% | 90,83% | 100,00% | 100,00% |
| Mistral-Small-2603 (24B) | 90,43% | 90,68% | 98,29% | 98,29% |
| Llama-3.3-70B-Instruct | 87,71% | 88,12% | 96,43% | 96,29% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 26,07 mil millones de parametros, las cuantizaciones GGUF requieren aproximadamente 16-18 GB en Q4_K_M, 22-24 GB en Q6_K y 28-30 GB en Q8_0, ademas de la memoria del contexto y del proyector mmproj.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encaja en GPU de 24 GB o mas para Q4_K_M y Q6_K, y en GPU de 32 GB o mas para Q8_0.
- GPU de consumo: puede caber en tarjetas de 24 GB (por ejemplo, RTX 4090) con Q4_K_M, y en configuraciones de 32 GB con Q8_0, siempre que el contexto no sea muy largo; no se detalla el soporte exacto.
- Opciones de despliegue: llama.cpp (verificado con llama-cli en Q4_K_M), y por la etiqueta endpoints_compatible, servicios compatibles con la API de endpoints. No se confirma soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se conoce la reduccion del 61,9 por ciento en tokens generados en la tarea de extraccion evaluada, lo que reduce el coste de decodificacion en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match (PrismExtract-Hard) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Inkling-2-Mini-PrismExtract | 26,07 mil millones | no disponible | 97,86% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen3.8-27B (base) | 27 mil millones | no disponible | 97,71% | no disponible en la informacion | Referencia en leaderboard.json |
| Gemma-4-26B-A4B-IT | 26 mil millones (MoE, A4B) | no disponible | 97,29% | no disponible en la informacion | Referencia en leaderboard.json |
| GPT-OSS-20B (base) | 20 mil millones | no disponible | 96,14% | no disponible en la informacion | Referencia en leaderboard.json |

La comparativa se limita a los datos de la tarea de extraccion estructurada publicados en la model card. No se dispone de comparaciones en benchmarks generales ni de datos de contexto para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente para extraccion estructurada sobre esquemas JSON; su rendimiento en tareas generales de generacion de texto no se ha evaluado en la informacion disponible.
- Idioma: solo se declara ingles (en). El rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible, lo que impide garantizar el procesamiento de documentos largos sin truncar.
- Las puntuaciones publicadas se midieron sobre el modelo BF16 fusionado antes de la cuantizacion; solo Q4_K_M supero una prueba de humo con llama-cli, por lo que el comportamiento de Q6_K y Q8_0 no esta verificado con la misma profundidad.
- Riesgo de alucinacion: aunque el modelo alcanza un 100 por ciento de esquema valido en la evaluacion, el exact match es del 97,86 por ciento, lo que implica que una parte de las extracciones puede contener valores incorrectos aunque el JSON sea sintacticamente valido.
- Los resultados de referencia de otros modelos provienen de leaderboard.json y no se han reproducido de forma independiente en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada.
- El proyector mmproj sugiere capacidades multimodales, pero no se documenta su uso ni su calidad en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismExtract-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/flintglass/Inkling-2-Mini-PrismExtract
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Modelo base original: thinkingmachines/Inkling-2-Mini (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
