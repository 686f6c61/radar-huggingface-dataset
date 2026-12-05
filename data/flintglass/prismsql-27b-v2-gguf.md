# flintglass/PrismSQL-27B-v2-GGUF

## Resumen

PrismSQL-27B-v2 es un modelo de lenguaje especializado en text-to-SQL desarrollado por flintglass, derivado de la familia Qwen3 y ajustado específicamente para la generación de consultas SQL a partir de lenguaje natural. El repositorio que nos ocupa, `flintglass/PrismSQL-27B-v2-GGUF`, contiene las cuantizaciones GGUF del modelo base `flintglass/PrismSQL-27B-v2`, publicadas para su uso con llama.cpp y Ollama. El modelo cuenta con 27.320.697.856 parámetros totales (aproximadamente 27,3 mil millones) y se distribuye bajo licencia Apache 2.0.

El modelo se posiciona como el buque insignia de text-to-SQL dentro del stack de flintglass, con una puntuación declarada de 82,00 % en el conjunto original PrismSQL y de 90,38 % en el conjunto out-of-distribution PrismSQL-Hard (717 consultas complejas). Según la model card, genera el 100 % de las respuestas en SQL puro y reduce el consumo de tokens en un 30 % respecto al modelo base, lo que resulta relevante para despliegues en producción donde el coste por consulta y la latencia importan.

La relevancia actual del modelo radica en su enfoque vertical: en lugar de ser un modelo generalista, está optimizado para una tarea concreta (traducción de lenguaje natural a SQL sobre SQLite) y se ofrece en cuantizaciones que caben en GPUs de consumo de 24 GB, lo que facilita su integración en herramientas de análisis de datos, asistentes de BI y pipelines de automatización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3); detalles especificos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales del modelo base no especificados |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen3, por lo que hereda una arquitectura transformer decoder-only. El repositorio GGUF no aporta detalles sobre el número de capas, dimensiones ocultas, mecanismos de atención ni configuración de cabezas. Tampoco se especifica si el modelo base emplea mezcla de expertos (MoE); dado el número de parámetros totales y la ausencia de mención a parámetros activos, lo más probable es que sea un transformer denso, pero este dato no está confirmado en la información disponible.

En cuanto al entrenamiento, la model card indica que el modelo está ajustado para text-to-SQL sobre SQLite y que supera al modelo base en 2,50 puntos en el conjunto original PrismSQL. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la reducción del 30 % en tokens generados respecto al modelo base manteniendo o mejorando la precisión, lo que sugiere un ajuste orientado a la eficiencia en la salida, aunque no se explica el mecanismo concreto.

## Capacidades

- Generación de consultas SQL a partir de descripciones en lenguaje natural, con especialización en SQLite.
- Producción de SQL puro: según la model card, el 100 % de las respuestas en el conjunto PrismSQL-Hard son SQL en bruto, sin explicaciones adicionales.
- Manejo de consultas complejas: el conjunto PrismSQL-Hard incluye 717 consultas complejas, lo que indica capacidad para esquemas y operaciones no triviales.
- Eficiencia en tokens: reducción del 30 % en tokens generados frente al modelo base.
- Conversacional: la etiqueta `conversational` sugiere soporte para interacción multi-turno, aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistentes de análisis de datos: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQLite ejecutables, lo que permite a usuarios no técnicos consultar bases de datos sin escribir SQL. Su especialización y su salida en SQL puro facilitan la integración directa en herramientas de BI.
- Automatización de informes: en pipelines de generación de informes periódicos, el modelo puede convertir especificaciones textuales en consultas SQL que alimenten dashboards, reduciendo el tiempo de desarrollo de cada informe.
- Integración en IDE y editores SQL: como asistente que sugiere consultas a partir de comentarios o descripciones, aprovechando su formato de salida limpio y su bajo consumo de tokens.
- Chatbots de soporte a bases de datos: un asistente conversacional que responde preguntas sobre el contenido de una base de datos SQLite generando y ejecutando consultas, adecuado por su etiqueta conversacional y su enfoque en SQL.
- Evaluación y test de esquemas: el modelo puede generar consultas de prueba sobre esquemas nuevos para validar su diseño, gracias a su rendimiento en consultas complejas out-of-distribution.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (~16 GB) permiten ejecutar el modelo en GPUs de consumo de 24 GB o en Apple Silicon, lo que habilita prototipos y entornos de desarrollo sin infraestructura dedicada.
- Generación de consultas en aplicaciones de autoservicio de datos: integrado en una API, el modelo puede servir consultas bajo demanda a aplicaciones internas, con latencia controlada gracias a la reducción de tokens de salida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| PrismSQL (original) | 82,00 % | +2,50 pts vs modelo base |
| PrismSQL-Hard (OOD) | 90,38 % | 717 consultas complejas; 100 % SQL puro; -30 % tokens vs base |
| Registro combinado 2 suites | 86,19 % | Según la model card, récord en 2 suites |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la model card del autor y han sido verificados, según esta, con `llama-cli`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M, 19 GB para Q5_K_M y 21 GB para Q6_K, según los tamaños de fichero indicados en la model card.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona 24 GB de VRAM para Q4_K_M y Q5_K_M, y 32 GB o más para Q6_K.
- ¿Cabe en GPU de consumo? Sí: Q4_K_M cabe en GPUs de 24 GB (por ejemplo, RTX 3090 o RTX 4090) y en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y Ollama; el ejemplo de quickstart usa `llama-server` con `--jinja` y `--ctx-size 16384`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-27B-v2 (GGUF) | 27,3 B | no disponible | Text-to-SQL (SQLite) | Apache 2.0 | GGUF en Hugging Face |
| Modelo base PrismSQL-27B-v2 | no disponible | no disponible | Text-to-SQL | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas de text-to-SQL de propósito general | no disponible | no disponible | Generico | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada; la única comparación disponible es con el modelo base, que queda 2,50 puntos por debajo en PrismSQL según la model card.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para text-to-SQL sobre SQLite; su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, etc.) no está documentado.
- Idioma: solo soporta inglés según la etiqueta de idioma, lo que limita su uso en entornos en castellano sin un paso de traducción previo.
- Sesgos conocidos: no se documentan en la información disponible; al ser un derivado de Qwen3, podría heredar sesgos del modelo base, pero no hay datos concretos.
- Riesgo de alucinación: como todo modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto; se recomienda validar las consultas antes de ejecutarlas en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3 y del modelo PrismSQL-27B-v2 original.
- Contexto: la longitud máxima de contexto no está especificada; el ejemplo de quickstart usa 16384 tokens, pero no se confirma que sea el máximo.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que su adopción y validación por la comunidad son aún inexistentes.
- Datos de benchmarks: los resultados provienen únicamente de la model card del autor y no han sido contrastados de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-27B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-27B-v2
- llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
