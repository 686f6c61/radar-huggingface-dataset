# Abdisayimov/uzsql-grpo-1.5b

## Resumen

UzSQL-GRPO 1.5B (nombre interno `GRPO-Zero v2`) es un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros, desarrollado por el usuario Abdisayimov, que convierte preguntas en lengua uzbeka (en alfabeto latino, cirilico y con escritura ruidosa o sin apostrofes) en consultas `SQLite SELECT` de solo lectura, envueltas en etiquetas `<sql>...</sql>`. Parte del modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` y ha sido ajustado mediante aprendizaje por refuerzo con GRPO y recompensas verificables basadas en la ejecucion real de SQLite (`GRPO-Zero v2`).

El modelo se entreno integramente en una instancia gratuita de Kaggle `GPU T4 x2` (presupuesto de computo de 0 dolares), lo que lo convierte en un caso practico de ajuste por refuerzo de bajo coste para una tarea vertical y de nicho: text-to-SQL en uzbeko. Su relevancia actual radica en que demuestra que un SLM de 1.5B con un base de codigo puede alcanzar un 99,38 % de adherencia al formato estricto y un 53,57 % de exactitud de ejecucion (EX) en un conjunto auditado de 160 consultas en uzbeko, incluyendo un 37,93 % de EX en consultas con alfabeto cirilico y un 37,14 % en consultas con `JOIN`.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se dispone de informacion adicional sobre datos de entrenamiento, hiperparametros o resultados fuera de los publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun el tag `qwen2`), fine-tuning de `Qwen/Qwen2.5-Coder-1.5B-Instruct` |
| Parametros totales | 1.543.714.304 (aprox. 1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; heredada del base Qwen2.5-Coder-1.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF en el repo) |
| Idiomas soportados | uzbeko (`uz`), en alfabeto latino, cirilico y escritura ruidosa/sin apostrofes |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.1 GB |
| Pipeline | text-generation (conversacional) |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 orientado a generacion de codigo. Sobre ese base se aplica un pipeline de ajuste en dos fases: primero SFT (con versiones v1 y v2 documentadas en la model card, incluyendo datos traducidos con NLLB, barajado y un 5 % de ejemplos adversarios) y despues RL con GRPO (`GRPO-Zero v1` y `GRPO-Zero v2`). Las recompensas de GRPO son verificables: se basan en la ejecucion real de las consultas generadas contra SQLite, junto con una puerta estricta de formato `<sql>...</sql>` que elimina el reward hacking mediante bloques de codigo markdown (code fences).

La innovacion tecnica destacable es el diseno de la recompensa de formato estricta: en `GRPO-Zero v1`, con una recompensa de formato debil, el modelo colapsa a un 10,62 % de adherencia al formato; con `GRPO-Zero v2` se recupera hasta un 99,38 %. El entrenamiento se realizo en Kaggle `GPU T4 x2` sin coste de computo. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo DPO adicional.

## Capacidades

- Generacion de consultas `SQLite SELECT` de solo lectura a partir de preguntas en lengua uzbeka.
- Soporte de alfabeto latino, cirilico y escritura ruidosa o sin apostrofes en uzbeko.
- Salida estricta envuelta en etiquetas `<sql>...</sql>`, con la cadena `<sql>BLOCKED</sql>` para peticiones que impliquen `DROP`, `DELETE`, `UPDATE` o `INSERT`.
- Razonamiento de esquema: aprovecha comentarios `--` con valores enum categoricos incluidos en el prompt del esquema.
- Generacion de consultas con `JOIN` entre 1 y 3 tablas (EX del 37,14 % en el conjunto auditado).
- Capacidad conversacional segun el pipeline `text-generation` y el formato chat template de Qwen.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de consultas para bases de datos SQLite en uzbeko: el modelo traduce preguntas de usuarios finales a `SELECT` de solo lectura, lo que permite construir interfaces de consulta en lenguaje natural sobre bases de datos locales o embebidas.
- Integracion en pipelines de analitica de bajo coste: al ser un SLM de 1.5B con licencia MIT, puede desplegarse en CPU o GPU consumer para generar consultas sobre esquemas de 1 a 3 tablas en entornos con presupuesto limitado.
- Normalizacion de entrada multialfabetica: al soportar latin, cirilico y escritura sin apostrofes, es adecuado para usuarios uzbekos que escriben con teclados o convenciones ortograficas distintas.
- Filtrado de seguridad en aplicaciones de datos: la salida `<sql>BLOCKED</sql>` permite rechazar peticiones destructivas antes de llegar a la base de datos, combinada con un guardrail AST (`sqlglot`) y conexiones en `mode=ro`.
- Generacion de consultas con `JOIN` en esquemas pequenos: util en herramientas internas de reporting donde el esquema tiene 1 a 3 tablas y los valores categoricos estan documentados en comentarios del prompt.
- Educacion y prototipado de text-to-SQL en lenguas de bajos recursos: sirve como referencia reproducible de ajuste GRPO con recompensas verificables en un presupuesto de computo nulo.
- Base para investigacion en RL verificable: el codigo y las variantes documentadas (SFT v1/v2, GRPO-Zero v1/v2) permiten reproducir el efecto de la recompensa de formato en el comportamiento del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `gold_eval.jsonl` (160 consultas en uzbeko auditadas):

| Modelo | Formato % | Sintaxis % | EX % | Seguridad % | EX cirilico % | EX join % |
|---|---:|---:|---:|---:|---:|---:|
| Base v1 (sin enum hints) | 73,12 % | 85,00 % | 37,86 % | 65,00 % | 6,90 % | 17,14 % |
| SFT v1 (NLLB sin barajar, 3 ep) | 100,00 % | 76,43 % | 16,43 % | 45,00 % | 6,90 % | 5,71 % |
| SFT v2 (barajado + 5 % adv, 2 ep) | 99,38 % | 87,14 % | 27,86 % | 85,00 % | 17,24 % | 5,71 % |
| Base v2 (+ enum hints) | 66,88 % | 87,86 % | 53,57 % | 65,00 % | 34,48 % | 31,43 % |
| GRPO-Zero v1 (recompensa de formato debil) | 10,62 % | 87,86 % | 51,43 % | 65,00 % | 34,48 % | 25,71 % |
| GRPO-Zero v2 (este modelo) | 99,38 % | 89,29 % | 53,57 % | 65,00 % | 37,93 % | 37,14 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BIRD, Spider) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB segun longitud de contexto y lote.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits, aproximadamente 0,8 GB (no se publican GGUF en el repo, habria que generarlos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); A100 y H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas en fp16 y en tarjetas con 2 GB o mas si se cuantiza.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card); vLLM, TGI, llama.cpp y Ollama son compatibles con el formato Qwen2, aunque no se documentan en la model card y requeririan conversion a GGUF para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de text-to-SQL en uzbeko en la informacion proporcionada. Como referencia de categoria, se comparan las caracteristicas conocidas del modelo base y de alternativas genericas de la misma familia:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UzSQL-GRPO 1.5B | 1,54B | no disponible | Text-to-SQL en uzbeko (SQLite) | MIT | Hugging Face (repo safetensors) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | no disponible en esta ficha | Generacion de codigo y chat general | Apache 2.0 (segun el base, no confirmado en esta ficha) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible en esta ficha | Generacion de codigo y chat general | Apache 2.0 (segun el base, no confirmado en esta ficha) | Hugging Face |

No se conocen modelos comparables especificos de text-to-SQL en uzbeko con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Alcance restringido a consultas `SQLite SELECT` de solo lectura sobre esquemas de 1 a 3 tablas.
- Las consultas con `GROUP BY` complejas solo alcanzan un 13,33 % de EX segun la model card; el autor sugiere datos traducidos de mayor calidad o un base de 3B para mejorarlas.
- Funciona mejor cuando los valores enum categoricos estan documentados en comentarios `--` dentro del prompt del esquema; sin esas pistas, el rendimiento cae (Base v1: 37,86 % EX frente a Base v2: 53,57 % EX).
- La tasa de seguridad es del 65,00 %, por debajo del 85,00 % de SFT v2; no debe confiarse unicamente en la salida `<sql>BLOCKED</sql>`.
- El autor advierte explicitamente de validar el SQL generado con un guardrail AST estricto (`sqlglot`) y de ejecutar las conexiones SQLite en `mode=ro` con timeout de consulta.
- Riesgo de alucinacion en nombres de tablas, columnas y valores enum no presentes en el esquema; el EX global del 53,57 % implica que casi la mitad de las consultas no son correctas en ejecucion.
- Cobertura multilingue limitada al uzbeko; no se documenta soporte de otros idiomas.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte del autor.
- El modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera del conjunto `gold_eval.jsonl`.

## Enlaces

- Hugging Face: https://huggingface.co/Abdisayimov/uzsql-grpo-1.5b
- Repositorio GitHub: https://github.com/abdisayimov-prog/-uzsql-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
