# flintglass/GPT-OSS-20B-PrismSQL

## Resumen

GPT-OSS-20B-PrismSQL es un ajuste fino del modelo abierto `openai/gpt-oss-20b` desarrollado por el usuario flintglass, especializado en la tarea de text-to-SQL sobre SQLite. El modelo parte de la arquitectura Mixture-of-Experts (MoE) de GPT-OSS, con 20.914.757.184 parametros totales y aproximadamente 3,6 mil millones de parametros activos por token, y ha sido entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con ejecucion real contra bases de datos SQLite en memoria.

El objetivo del ajuste es mejorar la precision en la generacion de consultas SQL correctas ejecutables, especialmente en consultas complejas con joins, subconsultas y agregaciones, y al mismo tiempo reducir la longitud de la salida. Segun la model card, el modelo alcanza un 82,20 % de precision de ejecucion global en SQLite sobre 1.000 esquemas retenidos, frente al 80,30 % del modelo base, con una reduccion del 36 % en tokens de salida.

El modelo se distribuye bajo licencia Apache-2.0, esta pensado principalmente para ingles y se ofrece como parte del stack de agentes y RAG de Flintglass, con cuantizaciones GGUF disponibles en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (21B aprox.) |
| Parametros activos | 3,6B aprox. (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF `Q4_K_M` y `Q5_K_M` en repositorio separado |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-20b`, con 21B parametros totales y 3,6B activos. Segun la model card, los pesos se dequantizaron de MXFP4 a BF16 nativo y se fusionaron los 336 tensores LoRA del modelo base. El ajuste se realizo con el algoritmo PPO-Clipped GRPO en modo puramente on-policy, con `r=32`, `alpha=32`, 40 pasos y `K=8` rollouts por prompt.

La innovacion principal es el uso de una recompensa verificable basada en la ejecucion real de las consultas generadas contra una base de datos SQLite en memoria, poblada con el DDL del esquema y filas de muestra, comparando el conjunto de resultados normalizado con el SQL de referencia. El entrenamiento se realizo estrictamente sobre datasets Apache-2.0: `flintglass/PrismSQL-Hard-Corpus` y/o `gretelai/synthetic_text_to_sql`. La model card advierte que el conjunto de test de PrismSQL-Hard comparte el mismo pipeline de generacion sintetica que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente).

## Capacidades

- Generacion de consultas SQLite a partir de esquema y pregunta en lenguaje natural.
- Razonamiento multi-paso orientado a construir consultas con joins, subconsultas, agregaciones y operaciones de conjuntos.
- Modo de razonamiento configurable mediante `reasoning_effort` (por ejemplo, `low`) en la plantilla de chat.
- Salidas mas concisas que el modelo base (42,1 tokens de media frente a 65,6).
- Soporte de plantilla de chat conversacional mediante `apply_chat_template`.
- Capacidades multilingues limitadas al ingles segun la model card.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Asistentes de analitica conversacional: el modelo traduce preguntas de negocio en consultas SQLite ejecutables sobre esquemas dados, con verificacion de ejecucion que reduce errores sintacticos y semanticos.
- Generacion de SQL en pipelines de datos: se puede integrar en flujos que reciben un DDL y una pregunta y devuelven una consulta lista para ejecutar, aprovechando la reduccion de tokens de salida para abaratar la inferencia.
- Herramientas de BI embebidas: al ser un MoE de 3,6B activos, permite desplegar un generador de SQL local en entornos con recursos moderados.
- Educacion y formacion en SQL: genera consultas de referencia para preguntas sobre esquemas didacticos, incluyendo joins y subconsultas.
- Agentes RAG sobre bases de datos: el modelo puede actuar como componente de text-to-SQL dentro de un agente que consulta una base SQLite y sintetiza respuestas.
- Automatizacion de informes: genera consultas de agregacion (por ejemplo, rankings por pais o ingresos) a partir de descripciones en lenguaje natural.
- Migracion y validacion de esquemas: util para producir consultas de comprobacion sobre esquemas nuevos durante pruebas.

## Benchmarks y rendimiento

Resultados de ejecucion verificada en SQLite sobre 1.000 esquemas retenidos (segun la model card):

| Categoria SQL | Tareas | Base `gpt-oss-20b` | PrismSQL | Delta |
|---|---:|---:|---:|---:|
| Precision global de ejecucion | 1.000 | 80,30 % | 82,20 % | +1,90 pts |
| SQL complejo (no basico) | 459 | 70,15 % | 73,64 % | +3,49 pts |
| Media macro de complejidad (7 cat.) | 1.000 | 60,87 % | 63,89 % | +3,02 pts |
| SQL basico | 541 | 88,91 % | 89,46 % | +0,55 pts |
| Agregacion | 224 | 72,32 % | 74,55 % | +2,23 pts |
| Join simple | 140 | 76,43 % | 81,43 % | +5,00 pts |
| Subconsultas | 49 | 67,35 % | 73,47 % | +6,12 pts |
| Multiples joins | 17 | 47,06 % | 58,82 % | +11,76 pts |
| Operaciones de conjuntos | 7 | 28,57 % | 28,57 % | 0,00 pts |
| Funciones de ventana | 22 | 45,45 % | 40,91 % | -4,54 pts |
| Tokens de salida medios | 1.000 | 65,6 | 42,1 | -36 % |

La model card cita ademas baselines de `leaderboard.json` en PrismSQL-Hard: GPT-OSS-120B 92,61 %, Qwen3.8-27B 91,91 %, Gemma-4-31B-IT 91,49 %, Qwen3.6-35B-A3B 90,38 % y DeepSeek-V3.2 89,68 %. No se detalla la metodologia exacta de esos baselines mas alla de la referencia.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 42 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 48 GB.
- Cuantizacion GGUF `Q4_K_M` y `Q5_K_M` disponible en `flintglass/GPT-OSS-20B-PrismSQL-GGUF` para reducir requisitos.
- GPU recomendadas en BF16: A100 80 GB, H100 80 GB o multiples GPU con `device_map="auto"`.
- En GPU de consumo: probable con cuantizacion Q4/Q5 en GPUs de 24 GB (RTX 4090, RTX 3090) usando llama.cpp u Ollama, aunque el dato exacto de VRAM por cuantizacion no esta disponible en la informacion proporcionada.
- Opciones de despliegue: `transformers` (documentado en la model card), llama.cpp/Ollama mediante GGUF, y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles; la model card solo indica una reduccion del 36 % en tokens de salida (1,56x mas rapido) respecto al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismSQL | 21B totales / 3,6B activos | no disponible | 82,20 % ejecucion SQLite | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| openai/gpt-oss-20b (base) | 21B totales / 3,6B activos | no disponible | 80,30 % ejecucion SQLite | Apache-2.0 | Hugging Face |
| GPT-OSS-120B | 120B aprox. | no disponible | 92,61 % en PrismSQL-Hard (baseline citado) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B aprox. | no disponible | 91,91 % en PrismSQL-Hard (baseline citado) | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de evaluacion PrismSQL-Hard comparte pipeline de generacion sintetica con el entrenamiento; no es un test OOD humano independiente, por lo que la precision puede sobreestimar el rendimiento en dominios reales.
- El modelo solo declara soporte de ingles.
- Rendimiento inferior al base en funciones de ventana (40,91 % frente a 45,45 %) y sin mejora en operaciones de conjuntos.
- Riesgo de alucinacion de columnas, tablas o sintaxis SQL no presente en el esquema proporcionado; se recomienda validacion por ejecucion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se debe verificar el cumplimiento de las condiciones del modelo base y de los datasets de entrenamiento.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- El numero de descargas (279) y likes (0) es bajo, lo que limita la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Dataset PrismSQL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
