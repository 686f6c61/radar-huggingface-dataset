# flintglass/Gemma-4-E4B-PrismSQL-DuckDB-GGUF

## Resumen

Gemma-4-E4B-PrismSQL-DuckDB-GGUF es la distribucion en formato GGUF del modelo ajustado flintglass/Gemma-4-E4B-PrismSQL-DuckDB, especializado en generacion de SQL analitico para DuckDB. Lo desarrolla Flintglass Labs partiendo de google/gemma-4-e4b-it, sobre el que se aplico un ajuste fino supervisado con el corpus propietario flintglass/PrismSQL-DuckDB-Hard-Corpus. El objetivo es resolver text-to-SQL en entornos de ingenieria de datos donde el motor destino es DuckDB y las consultas requieren construcciones analiticas (CTEs, window functions, agregaciones complejas) en lugar de SQL transaccional simple.

El modelo base declara 7.463.013.674 parametros en pesos completos, lo que corresponde a la variante E4B de la familia Gemma 4 (arquitectura con expertos y aproximadamente 4.000 millones de parametros activos por token, segun la convencion de nomenclatura de la serie; el dato exacto de parametros activos no se detalla en la model card). Se publica bajo licencia Apache-2.0, lo que elimina las restricciones de uso comercial habituales en la familia Gemma original.

La relevancia actual esta en que ofrece una alternativa ejecutable en local (llama.cpp, Ollama) para asistentes de datos que generan SQL sobre DuckDB, con una mejora declarada de 12,40 puntos en Pass@1 de ejecucion frente al modelo base sin ajustar en el benchmark propio PrismSQL-DuckDB-Hard. No obstante, el repositorio es muy reciente, sin descargas ni likes, y las cifras de rendimiento proceden exclusivamente del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (variante E4B de la familia Gemma 4); detalles no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it, una arquitectura transformer con mezcla de expertos segun la nomenclatura E4B de la familia Gemma 4. Sobre esa base, Flintglass aplico un ajuste fino supervisado (el autor menciona un modelo LoRA fusionado en BF16 para la evaluacion) utilizando el dataset flintglass/PrismSQL-DuckDB-Hard-Corpus, orientado a tareas de generacion de SQL analitico sobre DuckDB. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron fases de RLHF o DPO posteriores al ajuste supervisado.

La innovacion principal no es arquitectonica sino de especializacion: el ajuste reduce la longitud media de salida un 17,1 % (de 281,2 a 233,2 tokens) manteniendo mayor tasa de SQL valido, lo que sugiere un estilo de generacion mas conciso y ejecutable. Las cuantizaciones GGUF se validaron con pruebas de humo mediante llama-cli, no con una evaluacion completa del benchmark.

## Capacidades

- Generacion de SQL analitico para DuckDB: CTEs, window functions, agregaciones y consultas sobre snapshots de bases de datos.
- Text-to-SQL condicionado a esquema: el modelo esta entrenado para tareas del corpus PrismSQL-DuckDB-Hard, que incluye contexto de base de datos.
- Generacion de texto general heredada del modelo base Gemma 4 E4B instruct.
- Conversacion multi-turno (tag conversational en el Hub).
- Compatibilidad con llama.cpp y Ollama, y con endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Asistente de analitica en local: un analista formula preguntas en lenguaje natural y el modelo genera SQL ejecutable sobre DuckDB sin enviar datos a la nube, gracias a la distribucion GGUF y su licencia Apache-2.0.
- Ingenieria de datos en pipelines: integracion en herramientas de orquestacion que necesitan transformar especificaciones en consultas DuckDB para capas de staging o mart, con la ventaja de la reduccion de tokens de salida (233,2 de media).
- Agentes de datos conversacionales: el modelo puede encadenar turnos para refinar una consulta a partir del esquema y del error de ejecucion previo, dado su formato conversacional.
- Generacion de consultas para notebooks y entornos de exploracion: ejecutable en estaciones de trabajo con GPU de consumo mediante Q4_K_M (4,94 GB).
- Educacion y formacion en SQL analitico: generar ejemplos de window functions y CTEs sobre DuckDB para material didactico.
- Prototipado de interfaces text-to-SQL: servir como backend local en demos o pruebas de concepto antes de escalar a un modelo mayor, con coste de infraestructura minimo.
- Automatizacion de informes: convertir preguntas de negocio en consultas sobre snapshots DuckDB para generar informes periodicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en PrismSQL-DuckDB-Hard (n = 500 tareas, 1.000 snapshots DuckDB, evaluacion en BF16 sobre el modelo fusionado):

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Tokens medios |
|---|---:|---:|---:|---:|
| Gemma-4-E4B-PrismSQL-DuckDB (BF16) | 41,60 % (+12,40 pts) | 61,20 % | 55,60 % | 233,2 (-17,1 %) |
| google/gemma-4-e4b-it (base sin ajustar) | 29,20 % | 44,40 % | 52,40 % | 281,2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BIRD, Spider) en la informacion disponible. Las cifras anteriores corresponden al modelo BF16 fusionado; las cuantizaciones GGUF solo se probaron con llama-cli y no se evaluaron con el benchmark completo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para Q4_K_M (4,94 GB de pesos mas overhead de contexto), 6-6,5 GB para Q5_K_M (5,33 GB) y 8,5-9 GB para Q8_0 (7,43 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso en consumo; A100 o H100 para servicio de alta concurrencia.
- Cabe en GPU de consumo: si, todas las cuantizaciones caben en tarjetas con 8 GB o mas de VRAM (Q8_0 requiere al menos 10 GB para contexto amplio).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y servidores compatibles con la API de endpoints; vLLM y TGI no estan confirmados para este formato GGUF en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismSQL-DuckDB-GGUF | 7,46 B (totales) | no disponible | Text-to-SQL DuckDB, GGUF | Apache-2.0 | Hugging Face |
| google/gemma-4-e4b-it | 7,46 B (totales) | no disponible | Instruct generalista | Licencia Gemma | Hugging Face |
| Modelos text-to-SQL especializados (p. ej. variantes de CodeLlama o Qwen ajustadas a SQL) | variable | variable | Text-to-SQL generico | variable | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a alternativas especializadas en text-to-SQL en la informacion proporcionada; la unica comparacion publicada es contra el modelo base sin ajustar.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a DuckDB y SQL analitico; el rendimiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no esta documentado.
- Solo ingles: los metadatos declaran unicamente el idioma en, por lo que las peticiones en castellano pueden degradar la calidad.
- Riesgo de alucinacion de esquemas: como todo modelo text-to-SQL, puede referenciar tablas o columnas inexistentes; la tasa de SQL valido es del 55,60 %, lo que implica que casi la mitad de las salidas no son SQL valido en el benchmark del autor.
- Cifras no verificadas de forma independiente: el benchmark es propietario del autor, con 500 tareas, y no hay evaluaciones de terceros ni resultados en benchmarks estandar.
- Cuantizaciones solo con pruebas de humo: no se ha medido la perdida de calidad de Q4_K_M, Q5_K_M ni Q8_0 frente a BF16.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que complica dimensionar esquemas grandes de bases de datos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Gemma 4 original.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la ficha, sin senales de validacion por la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL-DuckDB-GGUF
- Modelo base ajustado (safetensors): https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL-DuckDB
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base original: https://huggingface.co/google/gemma-4-e4b-it
