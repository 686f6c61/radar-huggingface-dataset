# flintglass/Gemma-4-26B-A4B-PrismData

## Resumen

Gemma-4-26B-A4B-PrismData es un adaptador PEFT (LoRA) publicado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`. Su objetivo es especializar un modelo MoE de 26.000 millones de parámetros totales (4.000 millones activos) en la generación de consultas, expresiones y esquemas en ocho lenguajes de datos y consulta: SQL sobre DuckDB (OLAP), jq, expresiones regulares de Python, JSON Schema Draft 2020-12, XPath 1.0, JMESPath, selectores CSS3 y GraphQL.

El adaptador se entrenó sobre 12.000 tareas verificadas mediante ejecución real contra motores deterministas (DuckDB, jq, `re`, `jsonschema`, `lxml`, `jmespath`, `graphql-core`), lo que lo convierte en un caso de estudio de fine-tuning orientado a corrección ejecutable más que a similitud textual. El autor reporta una mejora de la tasa de aprobación macro en los ocho dominios del 16,58 % al 68,83 % (+52,25 puntos) sobre el modelo base, con una reducción del 64,2 % en la longitud media de salida.

Su relevancia práctica radica en que ofrece un especialista local y con licencia Apache-2.0 para tareas de manipulación de datos estructurados que suelen resolverse con modelos frontera por API, reduciendo coste y dependencia de servicios externos. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, heredada del modelo base `google/gemma-4-26b-a4b-it`; el artefacto publicado es un adaptador LoRA (PEFT) |
| Parámetros totales | 26.000 millones (modelo base); el adaptador LoRA no declara su número de parámetros entrenables |
| Parámetros activos | 4.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada; existe una versión GGUF publicada por el mismo autor |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `google/gemma-4-26b-a4b-it`, un modelo de arquitectura MoE con 26.000 millones de parámetros totales y 4.000 millones activos por token. El adaptador se entrenó con 12.000 tareas repartidas en ocho corpus propios del autor: PrismSQL-DuckDB-Hard-Corpus, PrismJQ-Hard-Corpus, PrismRegex-Hard-Corpus, PrismJSONSchema-Hard-Corpus, PrismXPath-Hard-Corpus, PrismJMESPath-Hard-Corpus, PrismCSS-Hard-Corpus y PrismGraphQL-Hard-Corpus.

La innovación metodológica declarada es la verificación por ejecución: cada respuesta de entrenamiento se valida ejecutando la consulta o expresión generada contra un motor determinista real (DuckDB para SQL OLAP, jq para transformaciones JSON, el módulo `re` de Python para regex, `jsonschema` para Draft 2020-12, `lxml` para XPath y CSS3, `jmespath` y `graphql-core`). Los datos se sintetizaron con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). La selección de checkpoint se hizo con el conjunto de validación, dejando el `hard_test` sin tocar durante el entrenamiento. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de consultas SQL analíticas (OLAP) para DuckDB, incluyendo casos con doble base de datos.
- Generación de expresiones jq para transformación de payloads JSON.
- Escritura de expresiones regulares de Python seguras frente a ReDoS, evaluadas con 12 casos por tarea.
- Generación de esquemas JSON Schema Draft 2020-12 validados contra 12 payloads.
- Expresiones XPath 1.0 sobre documentos DOM evaluadas con `lxml`.
- Expresiones JMESPath sobre payloads JSON.
- Selectores CSS3 sobre DOM.
- Consultas GraphQL sobre conjuntos de datos evaluadas con `graphql-core`.
- Salidas más concisas que el modelo base: reducción del 64,2 % en longitud media de salida (de 370,3 a 132,5 tokens).
- No se declaran capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento extendido; el modelo está orientado a la generación de expresiones y esquemas en los ocho dominios citados.

## Casos de uso

- Validación y generación de consultas analíticas en pipelines de datos: el modelo produce SQL para DuckDB que puede ejecutarse directamente en procesos ETL locales, reduciendo la intervención manual en la escritura de consultas OLAP.
- Enriquecimiento de APIs JSON: generación de expresiones jq para transformar respuestas de servicios externos antes de almacenarlas o reenviarlas, con la ventaja de que las expresiones se han verificado contra payloads reales.
- Saneamiento de entradas con expresiones regulares: creación de patrones de validación en Python con protección frente a ReDoS, útil en formularios, parsers de logs y filtros de contenido.
- Contratos de datos y validación de esquemas: generación automática de JSON Schema Draft 2020-12 para validar payloads en ingesta de eventos o mensajería, con validación contra múltiples ejemplos.
- Extracción de información de documentos XML/HTML: consultas XPath 1.0 y selectores CSS3 para scraping estructurado o migración de datos desde sistemas heredados.
- Consulta de APIs GraphQL: generación de queries para clientes que consumen múltiples grafos, especialmente en entornos con esquemas cambiantes.
- Asistencia en herramientas de desarrollo: integración en IDE o CLI para autocompletar expresiones JMESPath, jq o regex a partir de una descripción en lenguaje natural, aprovechando que el modelo es local y de licencia permisiva.
- Automatización de tareas de business intelligence: traducción de preguntas en inglés a consultas DuckDB sobre almacenes de datos locales, con la ventaja de no depender de APIs externas.

## Benchmarks y rendimiento

El autor reporta resultados de evaluación con ejecución real sobre 1.200 tareas de `hard_test` (150 por dominio), comparando el modelo base con el adaptador. La evaluación se realizó en modo 1-shot, con temperatura 0,0 y prompts idénticos.

| Dominio (motor de ejecución) | Base `google/gemma-4-26b-a4b-it` | Gemma-4-26B-A4B-PrismData | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (SQL OLAP dual-DB) | 22,00 % | 42,00 % | +20,00 pts |
| PrismJQ (jq en 3 payloads) | 4,67 % | 59,33 % | +54,66 pts |
| PrismRegex (regex segura ReDoS, 12 casos) | 14,67 % | 76,00 % | +61,33 pts |
| PrismJSONSchema (Draft 2020-12, 12 payloads) | 19,33 % | 67,33 % | +48,00 pts |
| PrismXPath (XPath 1.0 sobre 3 DOM) | 7,33 % | 61,33 % | +54,00 pts |
| PrismJMESPath (3 payloads) | 6,00 % | 81,33 % | +75,33 pts |
| PrismCSS (selectores CSS3 sobre 3 DOM) | 46,00 % | 74,67 % | +28,67 pts |
| PrismGraphQL (3 datasets, graphql-core) | 12,67 % | 88,67 % | +76,00 pts |
| Media macro de 8 dominios (n=1.200) | 16,58 % | 68,83 % | +52,25 pts |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,3 GB en disco; para inferencia hay que cargar el modelo base `google/gemma-4-26b-a4b-it` completo.
- VRAM estimada para el modelo base en bfloat16: aproximadamente 52 GB de pesos (26.000 millones de parámetros), más overhead de activaciones y caché KV. Con cuantización de 4 bits, el modelo base podría situarse en torno a 14-16 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas para el modelo base en precisión nativa: A100 80 GB, H100 80 GB o configuraciones multi-GPU. En consumer GPU, una RTX 4090 de 24 GB solo sería viable con cuantización agresiva; no se dispone de datos confirmados.
- Opciones de despliegue: el adaptador se carga con PEFT + Transformers (código de ejemplo en la model card). Para Ollama, llama.cpp o LM Studio, el autor publica una versión GGUF separada en `flintglass/Gemma-4-26B-A4B-PrismData-GGUF`. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros adaptadores especializados en los mismos dominios. La comparación más directa es con el propio modelo base, del que se separa por la especialización en los ocho dominios y por la verificación por ejecución.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismData | 26B totales / 4B activos (base) + LoRA | no disponible | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos | no disponible | Apache-2.0 | Hugging Face |
| Modelos frontera por API (no especificados) | no disponible | no disponible | propietaria | API |

El autor menciona en la model card la existencia de un leaderboard propio (`Flintglass PrismBench Leaderboard`) con modelos Apache-2.0 comparados, pero no se incluyen los resultados en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés (`en`); no se declara soporte multilingüe.
- Los conjuntos de evaluación `hard_test` comparten el estilo de prompt de los corpus Flintglass. El propio autor advierte de que cargas empresariales fuera de distribución con dialectos idiosincrásicos deben validarse con conjuntos de prueba propios.
- Riesgo de alucinación en expresiones o consultas: aunque el entrenamiento es verificado por ejecución, el modelo puede generar sintaxis válida pero semánticamente incorrecta para el esquema o payload concreto del usuario.
- El repositorio contiene solo el adaptador LoRA; es imprescindible descargar y cargar el modelo base `google/gemma-4-26b-a4b-it`, con los requisitos de hardware asociados.
- No se documentan sesgos conocidos, límites de contexto ni restricciones adicionales de licencia más allá de Apache-2.0.
- No se especifican detalles de cuantización, número de tokens de entrenamiento ni hiperparámetros del LoRA, lo que dificulta reproducir el entrenamiento.
- El modelo está orientado a tareas de generación de expresiones y esquemas; no se declaran capacidades de razonamiento general, visión, tool calling ni agentes.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismData
- Versión GGUF para Ollama, llama.cpp y LM Studio: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismData-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Playground interactivo de los ocho oráculos: https://huggingface.co/spaces/flintglass/PrismDev-Oracle-Playground
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Corpus de entrenamiento (SQL/DuckDB): https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Corpus de entrenamiento (jq): https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Corpus de entrenamiento (regex): https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Corpus de entrenamiento (JSON Schema): https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Corpus de entrenamiento (XPath): https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Corpus de entrenamiento (JMESPath): https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- Corpus de entrenamiento (CSS): https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
- Corpus de entrenamiento (GraphQL): https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
