# flintglass/PrismPostgres-9B

## Resumen

PrismPostgres-9B es un adaptador LoRA de tipo PEFT desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B. Está especializado en la síntesis de esquemas, indexación y seguridad a nivel de fila (Row-Level Security, RLS) para PostgreSQL 16/17 en entornos de producción y arquitecturas multi-tenant. Su entrenamiento se realizó mediante LoRA SFT sobre el corpus flintglass/PrismPostgres-Hard-Corpus, con verificación automática de la sintaxis SQL mediante el parser oficial de PostgreSQL (pglast / libpg_query).

El modelo resuelve un problema muy concreto: la generación fiable de DDL, índices y políticas RLS estrictas en PostgreSQL, un dominio donde los modelos generalistas cometen errores de sintaxis o de semántica de seguridad. La propuesta es relevante porque demuestra que un adaptador LoRA de bajo coste (0,5 GB de repositorio) sobre un modelo de 9B puede igualar o superar a modelos frontera de 27B a 120B en una tarea vertical, con una mejora de +30,20 puntos en All-Pass@1 frente al modelo base.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA se distribuye en un repositorio de 0,5 GB (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismPostgres-9B-GGUF (llama.cpp / Ollama); otros formatos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio cuantizado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros. El entrenamiento se realizó mediante LoRA SFT (supervised fine-tuning) sobre el corpus flintglass/PrismPostgres-Hard-Corpus, compuesto por 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test held-out en dominios empresariales no vistos. El checkpoint se seleccionó estrictamente por rendimiento en validación (mejor época 1, All-Pass@1 de 98,67 %).

La innovación técnica principal es el pipeline de verificación con el parser oficial de PostgreSQL (libpg_query / pglast): las salidas SQL se validan sintácticamente contra el parser real de PostgreSQL 17, lo que reduce drásticamente los errores de sintaxis y de semántica RLS. La model card advierte de que tanto el split de entrenamiento como el hard_test fueron sintetizados por el mismo pipeline de oráculo dual con verificación libpg_query, aunque sobre dominios empresariales estrictamente disjuntos; los baselines frontera se evaluaron zero-shot sin fine-tuning. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de DDL de PostgreSQL 16/17: creación de tablas, tipos, restricciones y esquemas completos.
- Diseño de índices y optimización de esquemas (Schema/Idx).
- Generación de políticas de Row-Level Security (RLS) estrictas para arquitecturas multi-tenant.
- Cumplimiento de higiene de PostgreSQL (PG Hygiene: convenciones, buenas prácticas y evitación de patrones problemáticos).
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Salida SQL verificable sintácticamente mediante el parser oficial de PostgreSQL.
- Capacidad multilingüe: limitada al inglés según los metadatos del modelo.
- Tool calling, function calling, agentes multi-paso, visión, audio y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Migraciones de esquema en producción: el modelo genera DDL válido para PostgreSQL 16/17 que puede revisarse contra libpg_query antes de aplicarse, reduciendo el riesgo de errores sintácticos en pipelines de migración automatizados.
- Diseño de políticas RLS multi-tenant: dado un esquema con columna de tenant, el modelo produce políticas RLS estrictas (100 % Strict RLS en hard_test), adecuadas para SaaS con aislamiento de datos por cliente.
- Revisión y generación de índices: el modelo propone índices y ajustes de esquema (99,20 % Schema/Idx en hard_test), útil en herramientas de asesoramiento de rendimiento de bases de datos.
- Asistente de desarrollo integrado en IDE o CI/CD: al ser un adaptador LoRA de 0,5 GB sobre un 9B, puede desplegarse en infraestructura modesta para autocompletar y validar SQL de PostgreSQL en pull requests.
- Generación de esquemas para dominios empresariales nuevos: el modelo generaliza a dominios no vistos (hard_test con dominios empresariales disjuntos), por lo que sirve para prototipar esquemas de negocio nuevos con buenas prácticas de PostgreSQL.
- Auditoría de higiene de bases de datos: el modelo puede generar y revisar convenciones de nomenclatura, tipos y restricciones (99,40 % PG Hygiene), como apoyo en revisiones de calidad de esquemas.
- Sustitución de modelos frontera en tareas SQL especializadas: con 98,60 % All-Pass@1 frente a 99,80 % de Gemma-4-31B-IT o 99,00 % de GPT-OSS-120B, permite cubrir la tarea con un modelo de 9B y coste de inferencia mucho menor.

## Benchmarks y rendimiento

Resultados en hard_test (n = 500 dominios empresariales no vistos, greedy temp = 0.0, mismo prompt y oráculo libpg_query para base y entrenado):

| Modelo | All-Pass@1 | PG17 Parse | Schema/Idx | Strict RLS | PG Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismPostgres-9B (entrenado) | 98,60 % | 100,00 % | 99,20 % | 100,00 % | 99,40 % | 716,2 |
| Qwen/Qwen3.5-9B (base) | 68,40 % | 96,40 % | 70,20 % | 94,40 % | 95,40 % | 703,5 |
| Gemma-4-31B-IT | 99,80 % | 99,80 % | 99,80 % | 99,80 % | 99,80 % | 815,0 |
| GPT-OSS-120B | 99,00 % | 99,20 % | 99,00 % | 99,20 % | 99,20 % | 849,9 |
| Qwen3.8-27B | 98,80 % | 99,00 % | 98,80 % | 99,00 % | 99,00 % | 752,0 |
| DeepSeek-V3.2 | 98,60 % | 99,60 % | 99,40 % | 99,60 % | 98,80 % | 808,8 |
| Qwen3.6-35B-A3B | 98,40 % | 99,60 % | 98,60 % | 99,40 % | 99,60 % | 711,1 |

La mejora frente al modelo base es de +30,20 puntos en All-Pass@1. En validación, el mejor checkpoint (época 1) alcanzó 98,67 % All-Pass@1. Los baselines frontera se evaluaron zero-shot sin fine-tuning sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia por el tamaño del modelo base (9B), la inferencia en FP16 requiere aproximadamente 18-20 GB de VRAM, en cuantización 8 bits unos 10-12 GB y en 4 bits unos 6-8 GB; estas cifras son estimaciones basadas en el tamaño y no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, encajan GPUs de 24 GB o más (RTX 4090, A10, L4, A100, H100) para FP16; consumer GPUs de 8-12 GB podrían ejecutar versiones cuantizadas GGUF.
- Cabe en consumer GPU: probablemente sí en cuantización GGUF de 4-8 bits en GPUs de 8-12 GB, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF (flintglass/PrismPostgres-9B-GGUF); el adaptador PEFT puede cargarse con la librería peft sobre el modelo base. vLLM y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPostgres-9B | 9B (adaptador LoRA) | No disponible | 98,60 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 68,40 % | No disponible en la información | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 99,80 % | No disponible en la información | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 99,00 % | No disponible en la información | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 98,80 % | No disponible en la información | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 98,60 % | No disponible en la información | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | No disponible | 98,40 % | No disponible en la información | Hugging Face |

La comparativa se limita a los datos de la model card: no se dispone de información sobre contexto, licencia ni disponibilidad de los modelos alternativos más allá de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: aunque el 100 % de PG17 Parse en hard_test indica validez sintáctica verificada por parser, la corrección semántica de negocio de un esquema o política RLS no queda garantizada por el parser; se recomienda revisión humana en producción.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés según los metadatos; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; no obstante, el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat importante de evaluación: el hard_test fue sintetizado por el mismo pipeline de oráculo dual que el entrenamiento (aunque sobre dominios empresariales disjuntos), lo que puede sobreestimar el rendimiento en datos reales de producción; los baselines frontera se evaluaron zero-shot sin fine-tuning, lo que no es una comparación completamente justa.
- Dominio muy restringido: el modelo está especializado en PostgreSQL 16/17 y RLS multi-tenant; su rendimiento en otras tareas de propósito general no está evaluado y podría degradarse respecto al modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPostgres-9B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismPostgres-9B-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
