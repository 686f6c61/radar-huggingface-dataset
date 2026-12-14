# flintglass/Inkling-2-Mini-PrismSQL-DuckDB-GGUF

## Resumen

Inkling-2-Mini-PrismSQL-DuckDB-GGUF es la versión cuantizada en formato GGUF del modelo Flintglass Inkling-2-Mini-PrismSQL-DuckDB, un ajuste fino especializado en la generación de SQL analítico para DuckDB. Lo desarrolla Flintglass Labs partiendo del modelo base thinkingmachines/Inkling-2-Mini, y su propósito es resolver un problema muy concreto: que un modelo local de tamaño medio genere consultas SQL válidas y ejecutables contra DuckDB, un motor analítico con dialecto propio que los modelos generalistas suelen confundir con SQL estándar o con dialectos de PostgreSQL y MySQL.

El modelo pesa 26.070.385.152 parámetros (unos 26 000 millones) y se distribuye en cuantizaciones Q4_K_M, Q6_K y Q8_0, además de un proyector multimodal en BF16 (mmproj), lo que sugiere que el modelo base incorpora capacidad de visión. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y el único idioma declarado es el inglés.

La relevancia de esta ficha radica en que el autor publica métricas de evaluación sobre un corpus propio de tareas difíciles (PrismSQL-DuckDB-Hard, 500 tareas y 1000 instantáneas de DuckDB), donde el modelo ajustado alcanza un 59,80 % de Pass@1 en ejecución sobre ambas bases de datos, frente al 0 % del modelo base sin ajustar. Es, por tanto, un caso de especialización vertical sobre un modelo generalista mediante ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; la model card no detalla la arquitectura) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (16,28 GB), Q6_K (21,88 GB), Q8_0 (25,91 GB); proyector multimodal mmproj en BF16 (0,60 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y endpoints compatibles) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (thinkingmachines/Inkling-2-Mini), por lo que no se dispone de detalles sobre tipo de transformer, mecanismos de atención ni innovaciones estructurales. Lo que sí se documenta es el proceso de especialización: el modelo PrismSQL-DuckDB se obtiene mediante ajuste fino (la evaluación se realizó sobre el modelo fusionado BF16 / LoRA, según la propia model card) sobre el corpus flintglass/PrismSQL-DuckDB-Hard-Corpus, un conjunto de datos orientado a tareas difíciles de generación de SQL para DuckDB.

El dato más relevante del entrenamiento es su efecto medible: el modelo base sin ajustar obtiene un 0,00 % de Pass@1 en ejecución y un 0,00 % de SQL válido sobre el benchmark, mientras que el modelo ajustado alcanza un 88,60 % de SQL válido y un 59,80 % de Pass@1 en ejecución sobre ambas bases de datos. Además, el ajuste reduce la longitud media de salida de 511,6 a 239,9 tokens (una reducción del 53,1 %), lo que indica que el modelo aprende a producir consultas más concisas y directas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de SQL para DuckDB: consultas analíticas con el dialecto específico del motor, incluyendo funciones y sintaxis propias.
- Text-to-SQL sobre esquemas de bases de datos relacionales, orientado a tareas de dificultad alta según el corpus de evaluación del autor.
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Soporte multimodal potencial: el repositorio incluye un proyector mmproj en BF16, lo que sugiere que el modelo base admite entrada de imágenes, aunque la model card no detalla esta capacidad.
- Ejecución local mediante llama.cpp y Ollama, con compatibilidad declarada con endpoints.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento explícito.

## Casos de uso

- Generación de SQL analítico en producción sobre DuckDB: el modelo traduce preguntas en lenguaje natural a consultas ejecutables contra un esquema DuckDB, con un 88,60 % de tasa de SQL válido medido en el benchmark del autor, lo que reduce la necesidad de validación manual previa a la ejecución.
- Asistentes de datos integrados en notebooks y herramientas de análisis: al ejecutarse en local con llama.cpp u Ollama, permite incorporar un generador de consultas dentro de entornos de ciencia de datos sin enviar esquemas ni datos a servicios externos.
- Automatización de pipelines de ingeniería de datos: generación de consultas de transformación y agregación sobre tablas analíticas, aprovechando la reducción de tokens de salida (239,9 de media) para disminuir coste y latencia en llamadas por lotes.
- Agentes de data engineering: el modelo puede actuar como componente de generación de SQL dentro de un agente que inspecciona el esquema, formula la consulta y la ejecuta, aunque el soporte explícito de tool calling no está documentado y habría que orquestarlo externamente.
- Evaluación y benchmarking de text-to-SQL: el corpus PrismSQL-DuckDB-Hard y las métricas publicadas permiten usarlo como referencia o como modelo de comparación en investigaciones sobre generación de SQL.
- Despliegue en hardware de consumo: la cuantización Q4_K_M (16,28 GB) permite ejecutar el modelo en estaciones de trabajo con GPU de gama alta o en configuraciones con memoria unificada, habilitando prototipado local de asistentes SQL.
- Educación y formación en SQL analítico: generación de ejemplos de consultas DuckDB para materiales docentes, con la salvedad de que las salidas deben revisarse por el riesgo de alucinación en nombres de columnas y funciones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el benchmark PrismSQL-DuckDB-Hard (n = 500 tareas, 1000 instantáneas de DuckDB, evaluación en BF16; las cuantizaciones GGUF solo se probaron con llama-cli, sin evaluación completa):

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| Inkling-2-Mini-PrismSQL-DuckDB (BF16) | 59,80 % | 73,20 % | 88,60 % | 239,9 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00 % | 0,00 % | 0,00 % | 511,6 |

No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,3 GB con Q4_K_M, 21,9 GB con Q6_K y 25,9 GB con Q8_0, a los que hay que sumar el proyector mmproj (0,6 GB) si se usa la parte multimodal y la memoria para el contexto KV.
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones mayores con contexto amplio; RTX 4090 (24 GB) para Q4_K_M y Q6_K; RTX 3090 (24 GB) para Q4_K_M con margen.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más para Q4_K_M; Q8_0 requiere 32 GB o más, por lo que queda fuera de la mayoría de GPU de consumo salvo configuraciones con memoria unificada (por ejemplo, Apple Silicon con 32 GB o más).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y endpoints compatibles; el formato GGUF no es compatible con vLLM ni TGI sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que las cuantizaciones se probaron con llama-cli sin mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismSQL-DuckDB-GGUF | 26 070 385 152 | no disponible | SQL para DuckDB (ajuste fino) | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base generalista | no disponible en la información | Hugging Face |
| Alternativas de text-to-SQL de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos de text-to-SQL comparables en parámetros, contexto y rendimiento, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El benchmark publicado es propio del autor (PrismSQL-DuckDB-Hard) y no ha sido replicado de forma independiente; los resultados deben tomarse con cautela.
- Las cuantizaciones GGUF solo se probaron con llama-cli según la model card; no hay evaluación completa de las versiones cuantizadas, por lo que el rendimiento en Q4_K_M, Q6_K y Q8_0 puede diferir del 59,80 % reportado en BF16.
- El modelo solo declara inglés como idioma soportado; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Especialización estrecha: está ajustado para DuckDB, por lo que su uso con otros motores (PostgreSQL, MySQL, BigQuery) puede degradar la calidad de las consultas generadas.
- Riesgo de alucinación en nombres de tablas, columnas y funciones; el 88,60 % de SQL válido implica que aproximadamente una de cada diez consultas generadas no es válida y requiere validación o reintento.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un ajuste fino sobre un modelo base no identificado en detalle, las advertencias del modelo original aplican.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- No se especifica la longitud de contexto, lo que dificulta planificar su uso con esquemas de bases de datos grandes.
- El repositorio ocupa 69,4 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo la cuantización necesaria.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-DuckDB-GGUF
- Modelo base del ajuste fino: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-DuckDB
- Corpus de evaluación y entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base original: thinkingmachines/Inkling-2-Mini (referenciado en la model card; no se proporciona URL directa en la información disponible)
