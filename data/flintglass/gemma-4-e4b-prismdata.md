# flintglass/Gemma-4-E4B-PrismData

## Resumen

Gemma-4-E4B-PrismData es un adaptador LoRA (PEFT) sobre el modelo instructivo `google/gemma-4-e4b-it` de Google, desarrollado por el usuario flintglass. Su objetivo es especializar un modelo local de aproximadamente 8.000 millones de parámetros (etiqueta "E4B") en la generación de expresiones correctas y ejecutables para ocho lenguajes de datos, consulta y esquema: SQL OLAP sobre DuckDB, jq, expresiones regulares de Python, JSON Schema Draft 2020-12, XPath 1.0, JMESPath, selectores CSS3 y GraphQL.

El modelo se entrenó sobre 12.000 tareas verificadas mediante ejecución real contra motores deterministas (DuckDB, jq, el módulo `re` de Python, `jsonschema`, `lxml`, `jmespath` y `graphql-core`), lo que permite medir la corrección funcional de la salida y no solo su parecido superficial con una referencia. Según la model card, la tasa de acierto macro en las ocho tareas pasa del 34,00 % en el modelo base al 60,31 % en el adaptador, con una reducción del 37,5 % en la longitud media de salida.

Es relevante porque demuestra una especialización muy acotada con presupuesto reducido: un adaptador LoRA distribuido en un repositorio de 0,6 GB que se aplica sobre un modelo base Apache-2.0 y que puede desplegarse en local mediante PEFT o a través de la versión GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-e4b-it`) con adaptador LoRA PEFT |
| Parametros totales | No disponible de forma explícita; la model card indica "8B (E4B)" para el modelo base |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio PEFT; existe una variante GGUF publicada por el autor (`flintglass/Gemma-4-E4B-PrismData-GGUF`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio complementario |
| Libreria | peft |
| Tamano del repositorio | 0,6 GB |
| Modelo base | `google/gemma-4-e4b-it` |
| Datasets de entrenamiento | 8 corpus Flintglass (SQL-DuckDB, JQ, Regex, JSONSchema, XPath, JMESPath, CSS, GraphQL) |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA entrenado mediante PEFT sobre el modelo instructivo `google/gemma-4-e4b-it`. No se modifican los pesos del modelo base: la especialización se concentra en matrices de bajo rango que se cargan junto al modelo original en `bfloat16`. La model card no detalla el rango, el alpha, las capas objetivo ni la tasa de aprendizaje del adaptador, por lo que esos hiperparámetros figuran como no disponibles.

El entrenamiento se realizó sobre 12.000 tareas repartidas en ocho corpus propios del autor, todos bajo licencia Apache-2.0 y sintetizados con profesores también Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). Cada tarea se verificó ejecutándola contra un motor determinista: DuckDB para SQL OLAP, jq para transformaciones JSON, `re` de Python para expresiones regulares, `jsonschema` para Draft 2020-12, `lxml` para XPath 1.0 y CSS3, `jmespath` para JMESPath y `graphql-core` para GraphQL. La selección del checkpoint se hizo exclusivamente con el conjunto de validación, dejando el `hard_test` sin tocar durante el entrenamiento. La evaluación comparativa entre base y adaptador se realizó en modo 1-shot, con `temperature=0.0` y `do_sample=False`, usando prompts y `max_new_tokens` idénticos en ambos casos.

## Capacidades

- Generación de consultas SQL OLAP para DuckDB, incluyendo casos con dos bases de datos simultáneas.
- Generación de filtros y transformaciones jq sobre cargas JSON.
- Escritura de expresiones regulares de Python seguras frente a ReDoS, evaluadas con 12 casos por tarea.
- Construcción de esquemas JSON Schema Draft 2020-12 validados con 12 cargas de prueba.
- Expresiones XPath 1.0 y selectores CSS3 evaluados contra tres documentos DOM reales.
- Expresiones JMESPath evaluadas contra tres cargas JSON.
- Consultas GraphQL evaluadas contra tres conjuntos de datos con `graphql-core`.
- Especialización en salidas concisas: la longitud media de respuesta baja de 213,4 a 133,4 tokens.
- Capacidades heredadas del modelo base (razonamiento general, conversación instructiva) en la medida en que el adaptador LoRA no las degrade.
- No se documenta soporte específico de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación asistida de consultas analíticas en DuckDB: el modelo produce SQL OLAP que se ejecuta contra el motor y se valida en tiempo de ejecución; es adecuado porque el entrenamiento se verificó con ese mismo motor y con esquemas de dos bases de datos.
- Transformación de documentos JSON en pipelines de datos: el adaptador genera expresiones jq que se aplican sobre cargas reales; el salto de 9,00 % a 46,50 % en esta tarea lo hace útil como generador de filtros en herramientas internas.
- Validación y autoría de esquemas JSON Schema Draft 2020-12: se emplea para redactar esquemas que después se comprueban con `jsonschema` sobre 12 cargas de prueba, lo que reduce iteraciones manuales en contratos de API.
- Extracción de datos desde HTML y XML: genera expresiones XPath 1.0 y selectores CSS3 que se evalúan con `lxml` sobre documentos DOM, útil en scrapers y procesos ETL de contenidos.
- Construcción de consultas GraphQL: el modelo redacta queries que se validan con `graphql-core` contra tres conjuntos de datos; encaja en herramientas de exploración de APIs GraphQL.
- Generación de expresiones regulares para validación de formularios y limpieza de logs: el adaptador se entrenó con casos explícitamente seguros frente a ReDoS, lo que reduce el riesgo de patrones catastróficos en producción.
- Consultas JMESPath sobre respuestas de AWS CLI y JSON anidado: con un 78,50 % de acierto en ejecución real, es el dominio donde el adaptador muestra mayor mejora respecto al base (68,50 puntos).
- Despliegue local en estaciones de trabajo: al publicarse también en GGUF, el modelo puede ejecutarse con Ollama, llama.cpp o LM Studio sin depender de servicios externos.

## Benchmarks y rendimiento

Resultados de la model card sobre `hard_test` (n = 200 por dominio, n = 1.600 en total), con verificación por ejecución real y protocolo 1-shot a temperatura 0,0:

| Dominio (motor de ejecución) | Base `google/gemma-4-e4b-it` | Gemma-4-E4B-PrismData | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (SQL OLAP con dos bases de datos) | 25,50 % | 41,00 % | +15,50 pts |
| PrismJQ (ejecución jq con 3 cargas) | 9,00 % | 46,50 % | +37,50 pts |
| PrismRegex (12 casos seguros frente a ReDoS) | 47,00 % | 51,00 % | +4,00 pts |
| PrismJSONSchema (12 cargas Draft 2020-12) | 36,50 % | 58,50 % | +22,00 pts |
| PrismXPath (3 DOM con lxml XPath 1.0) | 33,00 % | 54,00 % | +21,00 pts |
| PrismJMESPath (3 cargas JMESPath) | 10,00 % | 78,50 % | +68,50 pts |
| PrismCSS (3 DOM con CSS3) | 54,50 % | 70,50 % | +16,00 pts |
| PrismGraphQL (3 conjuntos con graphql-core) | 56,50 % | 82,50 % | +26,00 pts |
| Media macro de 8 dominios (n = 1.600) | 34,00 % | 60,31 % | +26,31 pts |

Longitud media de salida: 213,4 tokens en el base frente a 133,4 tokens en el adaptador (-37,5 %). No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo de 8.000 millones de parámetros en `bfloat16` requiere del orden de 16 GB de VRAM solo para los pesos, más memoria para la caché KV; en cuantizaciones de 4 bits el requisito baja a la franja de 5-6 GB.
- GPU recomendadas: no se especifican en la model card. Por tamaño del modelo base, encajan GPU de datacenter como A100 o H100 y GPU de consumo de gama alta como RTX 4090 o RTX 3090.
- Compatibilidad con GPU de consumo: el adaptador PEFT exige cargar el base en `bfloat16`, por lo que se necesita una GPU con al menos 16 GB de VRAM; la variante GGUF publicada por el autor permite ejecución en equipos con menos memoria mediante cuantización.
- Opciones de despliegue: PEFT junto a Transformers (código de ejemplo en la model card), y mediante el repositorio GGUF con Ollama, llama.cpp o LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismData | Base "8B (E4B)" + LoRA | No disponible | 8 lenguajes de datos y consulta | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| `google/gemma-4-e4b-it` (base) | "8B (E4B)" | No disponible | Propósito general instructivo | Apache-2.0 | Hugging Face |
| Modelos frontera zero-shot citados en la model card | No disponible | No disponible | Propósito general | No disponible | No disponible |

La model card menciona una columna de "Top Frontier Zero-Shot (n=500)" en su tabla de resultados, pero no incluye valores numéricos en la información disponible, por lo que no es posible establecer la comparación cuantitativa con modelos frontera.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un ajuste sobre un modelo base de Google, hereda los sesgos de este.
- Riesgo de alucinación: el adaptador está entrenado para producir expresiones ejecutables, pero la verificación se realizó contra motores deterministas en dominios sintéticos; fuera de ese reparto puede generar sintaxis plausible pero incorrecta.
- Limitación de idioma: el modelo está etiquetado únicamente para inglés (`en`); no se garantiza el comportamiento en castellano ni en otros idiomas.
- Distribución sintética: la propia model card advierte que los conjuntos `hard_test` comparten el estilo de prompt de los corpus Flintglass, por lo que cargas empresariales fuera de distribución con dialectos idiosincrásicos deben validarse con pruebas propias.
- Restricciones de licencia: el adaptador y los corpus se publican bajo Apache-2.0, pero el uso comercial está sujeto también a los términos del modelo base `google/gemma-4-e4b-it`.
- Requisito de ejecución: el adaptador no es autónomo; necesita cargarse junto al modelo base, lo que duplica el espacio en disco respecto a un modelo ya fusionado.
- Caveat de producción: el porcentaje de acierto macro es del 60,31 %, insuficiente para aplicar las salidas sin validación automática; se recomienda ejecutar la expresión generada contra el motor destino antes de usarla.
- No se documentan garantías de seguridad frente a inyección de prompts ni comportamiento en conversaciones multi-turno largas.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismData
- Repositorio GGUF del mismo autor: https://huggingface.co/flintglass/Gemma-4-E4B-PrismData-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Playground interactivo PrismDev Oracle: https://huggingface.co/spaces/flintglass/PrismDev-Oracle-Playground
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
- Perfil del autor: https://huggingface.co/flintglass
