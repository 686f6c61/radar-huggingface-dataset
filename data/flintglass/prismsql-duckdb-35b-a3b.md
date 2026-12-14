# flintglass/PrismSQL-DuckDB-35B-A3B

## Resumen

PrismSQL-DuckDB-35B-A3B es un ajuste fino mediante LoRA SFT (r=32) de Qwen/Qwen3.6-35B-A3B, desarrollado por flintglass (Flintglass Labs) y especializado en generación de SQL analítico para DuckDB. El modelo se ha entrenado exclusivamente sobre el corpus sintético flintglass/PrismSQL-DuckDB-Hard-Corpus, que contiene consultas OLAP verificadas por ejecución dual-snapshot en 14 dominios de entrenamiento. Su objetivo es resolver el problema del text-to-SQL analítico de alta complejidad, donde los modelos generalistas fallan con frecuencia ante casos límite como valores nulos, empates, denominadores cero o particiones vacías.

El modelo parte de la arquitectura MoE de Qwen3.6-35B-A3B (35B parámetros totales, A3B activos) y se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF publicadas en un repositorio separado. Es relevante ahora porque demuestra que un ajuste fino pequeño y dirigido sobre un corpus sintético verificado puede superar a modelos frontera mucho más grandes en una tarea vertical concreta: alcanza un 70,00% de Pass@1 en ejecución dual-DB frente al 51,40% del modelo base sin ajustar y frente a baselines como GPT-OSS-120B (53,40%) o DeepSeek-V3.2 (52,20%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe) derivada de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35B (según el nombre del modelo y el modelo base; no verificado en la información proporcionada) |
| Parametros activos | 3B (según el sufijo A3B del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF en flintglass/PrismSQL-DuckDB-35B-A3B-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen3.6-35B-A3B y se ha ajustado mediante LoRA SFT con rango r=32 usando la infraestructura Tinker. El entrenamiento se realizó exclusivamente sobre flintglass/PrismSQL-DuckDB-Hard-Corpus, un dataset 100% sintético generado por un pipeline oráculo de ejecución DuckDB dual-snapshot con dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). El corpus cubre 14 dominios analíticos de entrenamiento y las particiones de evaluación usan dominios estrictamente disjuntos.

La innovación técnica principal está en el método de verificación: cada consulta SQL se valida ejecutándola contra dos snapshots reales de DuckDB, uno visible y otro oculto con casos límite (NULLs, empates, denominadores cero, particiones vacías y fechas frontera). El checkpoint final (época 2) se seleccionó estrictamente por validación en validation.jsonl (300 tareas, mejor val Both-DB Pass@1 de 66,33%), no por el conjunto de test. No se proporcionan datos sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de SQL analítico (OLAP) para DuckDB, con verificación de ejecución en dos snapshots.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento multi-paso orientado a consultas analíticas complejas (agregaciones, particiones, ventanas, casos límite).
- Capacidad multilingüe limitada al inglés (tag language: en).
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Generación de consultas OLAP en pipelines de business intelligence: el modelo traduce preguntas de negocio en inglés a SQL de DuckDB con alta tasa de validez (94,40% de SQL válido) y ejecución correcta en dos snapshots (70,00% Pass@1), lo que reduce la revisión manual antes de integrar la consulta en un dashboard.
- Asistentes de análisis ad-hoc sobre datos tabulares: un analista formula preguntas complejas (rankings con empates, particiones vacías, fechas frontera) y el modelo devuelve SQL ejecutable, aprovechando su entrenamiento específico en casos límite que los modelos generalistas fallan.
- Validación automática de migraciones de consultas: el modelo puede reescribir o generar variantes de SQL analítico verificadas contra dos snapshots de base de datos, útil para entornos de staging con datos sintéticos.
- Educación y formación en SQL analítico: el modelo sirve como tutor que genera consultas DuckDB correctas y compactas (205,2 tokens de media, un 20,2% menos que el base), reduciendo la verbosidad en explicaciones.
- Automatización de informes periódicos: generación de consultas parametrizadas para informes recurrentes sobre dominios analíticos conocidos, con la ventaja de que el ajuste se hizo sobre 14 dominios sintéticos que cubren patrones OLAP habituales.
- Benchmarking interno de text-to-SQL: el modelo puede usarse como referencia en evaluaciones de pipelines de generación de SQL, dado que su metodología de evaluación dual-snapshot con ejecución real está documentada y es reproducible.
- Integración en agentes de datos: aunque no se documenta tool calling explícito, el modelo puede actuar como componente generador de SQL dentro de un agente que ejecute las consultas contra DuckDB y devuelva resultados.

## Benchmarks y rendimiento

Evaluación en PrismSQL-DuckDB-Hard (hard_test, n=500 tareas / 1.000 snapshots DuckDB, 4 dominios no vistos), con temperature=0.0 y max_tokens=512, ejecución real contra snapshot visible y snapshot oculto con casos límite:

| Modelo | Both-DB Exec Pass@1 ↑ | Sample DB Exact ↑ | Valid SQL Rate ↑ | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/PrismSQL-DuckDB-35B-A3B (Ep 2) | 70,00% | 79,60% | 94,40% | 205,2 |
| Qwen/Qwen3.6-35B-A3B (base sin ajustar) | 51,40% | 59,40% | 85,20% | 257,3 |
| Gemma-4-31B-IT | 64,60% | 74,20% | 86,20% | 223,2 |
| Qwen3.8-27B | 56,00% | 65,60% | 84,20% | 237,4 |
| GPT-OSS-120B | 53,40% | 60,80% | 71,20% | 326,3 |
| DeepSeek-V3.2 | 52,20% | 63,00% | 82,00% | 238,9 |
| Qwen3.6-35B-A3B | 46,80% | 54,60% | 77,80% | 257,9 |

Nota del autor: todos los splits usan dominios analíticos estrictamente disjuntos sintetizados por el mismo pipeline oráculo DuckDB dual-modelo (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b). Los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 74,1 GB en BF16, lo que orienta a un despliegue en GPU de alta gama (el tamaño exacto de pesos no está verificado).
- GPU recomendadas: no disponible. Por el tamaño del repositorio en BF16, se requerirían GPUs de clase A100/H100 de 80 GB para cargar los pesos completos sin cuantizar.
- Cabe en consumer GPU: no con BF16 completo; las cuantizaciones GGUF del repositorio hermano permitirían reducir el requisito, pero no se especifican tamaños ni VRAM concretos.
- Opciones de despliegue: no documentadas explícitamente; el formato safetensors y las cuantizaciones GGUF sugieren compatibilidad con vLLM, llama.cpp u Ollama, pero no hay confirmación en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Both-DB Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-DuckDB-35B-A3B | 35B (3B activos) | no disponible | 70,00% | Apache-2.0 | Hugging Face (flintglass) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (3B activos) | no disponible | 51,40% | Apache-2.0 | Hugging Face (Qwen) |
| Gemma-4-31B-IT | 31B | no disponible | 64,60% | no disponible | Hugging Face (google) |
| GPT-OSS-120B | 120B | no disponible | 53,40% | no disponible | Hugging Face (openai) |
| DeepSeek-V3.2 | no disponible | no disponible | 52,20% | no disponible | Hugging Face (deepseek) |

La comparativa se limita a los datos de evaluación del propio autor; no se dispone de información de contexto, licencia ni disponibilidad para todos los baselines.

## Limitaciones y advertencias

- Distribución sintética: todo el corpus de entrenamiento y evaluación es 100% sintético, generado por un pipeline con dos modelos concretos. El rendimiento en esquemas y dominios reales de producción puede diferir del reportado.
- Idioma: el modelo solo declara soporte de inglés (tag language: en); las preguntas en otros idiomas no están cubiertas.
- Especialización estrecha: el ajuste está orientado exclusivamente a SQL analítico para DuckDB; fuera de ese dominio, el comportamiento es el del modelo base sin garantías adicionales.
- Riesgo de alucinación en SQL: aunque la tasa de SQL válido es del 94,40%, un 5,60% de salidas no son SQL válido y un 30% no pasan la ejecución en ambos snapshots; en producción se requiere validación y ejecución real antes de usar las consultas.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B, que también se declara Apache-2.0.
- Contexto: la longitud de contexto no está disponible, lo que impide evaluar su idoneidad para esquemas de base de datos extensos.
- Métricas de reproducibilidad: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados independientes que validen los benchmarks del autor.
- Despliegue: no se documentan requisitos de hardware ni configuraciones recomendadas; el tamaño del repositorio (74,1 GB) implica infraestructura de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-DuckDB-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
