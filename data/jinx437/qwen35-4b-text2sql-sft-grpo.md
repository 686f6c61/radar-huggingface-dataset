# Jinx437/qwen35-4b-text2sql-sft-grpo

## Resumen

`Jinx437/qwen35-4b-text2sql-sft-grpo` es un adaptador LoRA de 130 MB entrenado sobre el modelo base `Qwen/Qwen3.5-4B` para la tarea de generacion de consultas SQL a partir de lenguaje natural (Text-to-SQL) sobre bases de datos SQLite. Lo desarrolla el usuario Jinx437 y se publica bajo licencia Apache-2.0, heredada del modelo base.

El entrenamiento se realizo en dos fases con Unsloth: primero un ajuste supervisado (SFT) y despues una optimizacion de politica con recompensa verificada por ejecucion mediante GRPO (Group Relative Policy Optimization). El resultado es un adaptador que produce SQL valido y ejecutable sobre esquemas SQLite, con una precision de ejecucion del 82,8 % sobre un conjunto de evaluacion de 250 consultas.

Su relevancia radica en que demuestra un flujo completo de especializacion de un modelo de 4B parametros con tecnicas de bajo coste (LoRA + GRPO con verificacion de ejecucion) para una tarea vertical concreta, y ofrece una exportacion GGUF Q4_K_M para inferencia local, lo que lo hace desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | ~4B en el modelo base; adaptador LoRA de 130 MB (parametros exactos del adaptador no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | LoRA en safetensors (bf16/fp16); exportacion GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M en `Jinx437/qwen35-4b-text2sql-sft-grpo-gguf` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a `Qwen/Qwen3.5-4B`, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El adaptador se entrena con Unsloth, una libreria que reduce el consumo de memoria y acelera el ajuste fino de modelos grandes mediante kernels optimizados y tecnicas de ahorro de memoria.

El proceso de entrenamiento tiene dos etapas. La primera es un ajuste supervisado (SFT) sobre pares pregunta-SQL para SQLite, que eleva la precision de ejecucion del 0 % (linea base zero-shot bajo un extractor estricto de SQL crudo) al 81,2 %. La segunda etapa aplica GRPO con verificacion por ejecucion: se generan multiples candidatos por prompt, se ejecutan contra la base de datos y se usa la correccion de ejecucion como senal de recompensa relativa dentro del grupo. Esta etapa mejora la precision de ejecucion hasta el 82,8 % (+1,6 puntos porcentuales, +4 consultas correctas sobre 250). El autor advierte que la mejora de GRPO es modesta dada la muestra de 250 consultas y debe interpretarse como una senal positiva, no como un salto de benchmark.

## Capacidades

- Generacion de consultas SQL para SQLite a partir de descripciones en lenguaje natural.
- Produccion de SQL valido en el 99,6 % de los casos evaluados (formato estricto de SQL crudo).
- Razonamiento de ejecucion: el entrenamiento con GRPO verifica que las consultas se ejecuten correctamente, no solo que sintacticamente sean validas.
- Generacion de texto conversacional (heredada del modelo base Qwen3.5-4B).
- Soporte de tool calling y capacidades de agente: no disponible de forma especifica para este adaptador; dependen del modelo base.
- Capacidades multilingues: no disponibles; el adaptador esta orientado a la tarea Text-to-SQL en SQLite.
- Modo de razonamiento (etiquetas think): el modelo base puede emitir trazas de razonamiento; el autor recomienda alinear los flags de thinking del chat template con los usados en entrenamiento para evitar regresiones de formato.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite integrado en una aplicacion de escritorio o movil: el adaptador traduce preguntas del usuario en SQL ejecutable contra un esquema local, con precision de ejecucion del 82,8 % en la evaluacion del autor.
- Generacion de informes ad-hoc en herramientas de analitica: un analista escribe una pregunta en lenguaje natural y el modelo produce la consulta SQL que alimenta el panel o el export.
- Automatizacion de tareas de extraccion de datos en pipelines internos: el adaptador genera las consultas de lectura necesarias sobre bases SQLite de staging o prototipos, reduciendo el tiempo de escritura manual de SQL.
- Educacion y formacion en SQL: el modelo sirve como generador de consultas de referencia para comparar con la solucion del estudiante, dado que produce SQL valido en el 99,6 % de los casos.
- Prototipado rapido de interfaces de busqueda semantica sobre datos estructurados: el adaptador actua como capa de traduccion pregunta-a-SQL en demos y pruebas de concepto con SQLite.
- Evaluacion de tecnicas de RL con verificacion de ejecucion: el repositorio documenta un flujo reproducible de SFT + GRPO con Unsloth que sirve como referencia para especializar otros modelos de 4B en tareas verificables.

## Benchmarks y rendimiento

Evaluacion sobre 250 consultas SQLite retenidas (held-out), con extractor estricto de SQL crudo:

| Etapa | n | SQL valido (%) | Precision de ejecucion (%) | Correctas / Total |
|---|---|---|---|---|
| Base Qwen3.5-4B (zero-shot) | 250 | 0,0 % | 0,0 % | 0 / 250 |
| Etapa 1: SFT (LoRA) | 250 | 99,6 % | 81,2 % | 203 / 250 |
| Etapa 2: SFT + GRPO (LoRA) | 250 | 99,6 % | 82,8 % | 207 / 250 |

Notas del autor: el 0,0 % de la linea base refleja un desajuste de formato de salida (el modelo base emite trazas de razonamiento, bloques de codigo Markdown o texto conversacional) bajo el extractor estricto, no una incapacidad de escribir SQL. La ganancia de GRPO sobre SFT es de +1,6 puntos porcentuales (+4 consultas sobre 250) y debe tratarse como una senal positiva modesta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bf16 para el modelo base de 4B mas el adaptador; aproximadamente 3-4 GB con la exportacion GGUF Q4_K_M.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con mayor throughput; RTX 4090 o RTX 3090 para inferencia en bf16 de un solo modelo; GPUs consumer de 8 GB o mas con la version GGUF Q4_K_M.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M en GPUs de 8 GB o superiores; en bf16 requiere aproximadamente 8-9 GB, apto para RTX 4070 Ti, RTX 4080, RTX 4090 y similares.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), llama.cpp u Ollama con la exportacion GGUF Q4_K_M, vLLM y TGI con soporte de adaptadores LoRA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jinx437/qwen35-4b-text2sql-sft-grpo | ~4B (base) + LoRA | no disponible | Text-to-SQL SQLite (SFT + GRPO) | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas Text-to-SQL de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado en la informacion disponible es el modelo base `Qwen/Qwen3.5-4B`, del que este adaptador hereda arquitectura, licencia y capacidades generales. No se dispone de datos de otros modelos Text-to-SQL especializados para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma especifica; el adaptador hereda los sesgos del modelo base Qwen3.5-4B.
- Riesgo de alucinacion: el modelo puede generar SQL sintacticamente valido pero semanticamente incorrecto; la precision de ejecucion del 82,8 % implica que aproximadamente una de cada seis consultas evaluadas falla al ejecutarse.
- Limitaciones de contexto o idioma: no disponibles; el adaptador esta entrenado y evaluado exclusivamente sobre SQLite.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, heredada del modelo base; se recomienda verificar los terminos del modelo base Qwen3.5-4B.
- Alcance limitado a SQLite: el autor advierte que dialectos complejos de almacenes de datos (Postgres, Snowflake, BigQuery) y las garantias de seguridad de solo lectura deben gestionarse en la capa de aplicacion.
- Formato de salida: se debe usar el tokenizer y el chat template incluidos, con los flags de thinking alineados con los del entrenamiento, para evitar regresiones de formato.
- Muestra de evaluacion pequena (n = 250): la mejora de GRPO (+1,6 pp) no es estadisticamente concluyente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Jinx437/qwen35-4b-text2sql-sft-grpo
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/Jinx437/qwen35-4b-text2sql-sft-grpo-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
