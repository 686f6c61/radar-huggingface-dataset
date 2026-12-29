# flintglass/PrismDuckDB-35B-A3B

## Resumen

`flintglass/PrismDuckDB-35B-A3B` es un adaptador LoRA de tipo PEFT sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, especializado en generacion de SQL analitico para DuckDB en escenarios OLAP e ingenieria de datos. Lo publica el autor `flintglass` dentro de su serie de adaptadores discretos por dominio ("Wave 54") y lo entrena exclusivamente con el corpus sintetico `flintglass/PrismDuckDB-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado).

La propuesta es relevante porque ataca un problema muy concreto: las consultas analiticas que un LLM generico produce a menudo fallan al ejecutarse en DuckDB por NULLs, empates exactos, joins sin coincidencia, timestamps en frontera o claves duplicadas. El adaptador sube el Pass@1 de ejecucion en el `hard_test` del 30,40% al 43,20% (+12,80 puntos), reduce un 22,4% los tokens de salida (de 616,3 a 478,0) y mejora la tasa de ejecucion limpia del 63,0% al 87,6%, segun las metricas publicadas por el autor.

El repo pesa 2,2 GB y contiene solo el adaptador (`adapter_model.safetensors`), no los pesos completos; para inferencia local autonoma con `llama.cpp` u Ollama existe una version GGUF cuantizada en `Q4_K_M` de 20,25 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) heredada de `Qwen/Qwen3.6-35B-A3B`, con adaptador PEFT LoRA |
| Parametros totales | 35B (heredados del base); adaptador LoRA de tamano no disponible |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` publicado en el repo hermano (`20,25 GB`); otros formatos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT LoRA adapter, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo reutiliza el transformer MoE `Qwen/Qwen3.6-35B-A3B` conservando sus pesos congelados y aplicando un adaptador LoRA afinado sobre ellos. El adaptador se publica como artefacto PEFT (`library_name: peft`), por lo que la inferencia exige cargar primero el modelo base y despues el adaptador. No se detalla el rango LoRA, los modulos objetivo, la semilla ni la hiperparametrizacion; solo se indica que la seleccion de checkpoint se hizo estrictamente por validacion (`best_epoch=2`).

El entrenamiento se realizo unicamente sobre `flintglass/PrismDuckDB-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` en el que cada consulta fue verificada ejecutandola en DuckDB contra bases de datos semilla visibles y bases ocultas adversariales diseñadas con NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas. No se menciona empleo de RLHF (aunque la model card indica que se empleo RLHF/DPO; no disponible), DPO ni datos humanos adicionales. Tampoco se especifica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de SQL analitico para DuckDB, con enfasis en consultas OLAP y agregaciones complejas.
- Resolucion de casos dificiles de SQL: NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas.
- Reduccion de tokens de salida respecto al modelo base (-22,4%), lo que se traduce en respuestas mas concisas.
- Ejecucion limpia de consultas en DuckDB en un 87,6% de los casos del `hard_test` (frente a 63,0% del base).
- Capacidades heredadas del base `Qwen/Qwen3.6-35B-A3B` (generacion de texto general, razonamiento, codigo) no documentadas especificamente en esta model card.
- No se documentan tool calling, function calling, capacidades de agente, modo "thinking" ni soporte multilingue explicito.

## Casos de uso

- Generacion asistida de SQL para analitica ad hoc: el adaptador produce consultas DuckDB mas fiables en esquemas con NULLs y empates, reduciendo iteraciones de depuracion en notebooks y herramientas tipo BI.
- Migracion de consultas a DuckDB: se le pueden pasar consultas SQL de otros dialectos y pedir su version equivalente en DuckDB, con mejor tasa de ejecucion limpia que el modelo base.
- Data engineering en pipelines ELT: integrado como generador de transformaciones SQL entre capas raw y curated, donde la tasa de ejecucion limpia del 87,6% reduce rupturas en CI.
- Construccion de dashboards con DuckDB-WASM o MotherDuck: el modelo propone consultas agregadas concisas (478 tokens de media) adecuadas para incrustar en aplicaciones de analitica.
- Documentacion automatica de esquemas: a partir de DDL y metadatos, generar consultas de ejemplo y explicaciones para catálogos de datos internos.
- Evaluacion y testado de modelos SQL: el `hard_test` publicado (500 consultas con bases adversariales) sirve como suite reproducible para comparar adaptadores en tareas DuckDB.
- Copiloto de analisis en entornos con requisitos de licencia permisiva: al ser Apache-2.0 y entrenar con corpus sintetico propio, encaja donde no se pueden usar modelos con licencias restrictivas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `hard_test` (`n=500`, mismas bases para todos los modelos):

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/PrismDuckDB-35B-A3B` | 43,20% | 87,6% | 61,2% | 43,2% | 478,0 |
| Gemma-4-31B-IT | 37,40% | 78,4% | 54,2% | 37,4% | 586,5 |
| GPT-OSS-120B | 33,80% | 69,8% | 48,4% | 33,8% | 1855,2 |
| DeepSeek-V3.2 | 33,20% | 72,2% | 45,6% | 33,2% | 502,5 |
| Qwen3.8-27B | 32,20% | 75,2% | 49,8% | 32,2% | 573,6 |
| Base identico (`Qwen/Qwen3.6-35B-A3B`) | 30,40% | 63,0% | 41,0% | 30,4% | 616,3 |
| Qwen3.6-35B-A3B | 28,20% | 64,2% | 40,2% | 28,2% | 696,6 |

Delta frente al base identico: +12,80 puntos de Pass@1, +24,6 puntos de exec rate y -22,4% de tokens de media. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repo solo contiene el adaptador (2,2 GB), por lo que la inferencia requiere cargar el modelo base `Qwen/Qwen3.6-35B-A3B` completo, o bien usar la version GGUF `Q4_K_M` de 20,25 GB.
- VRAM estimada para el modelo base a precision nativa: no disponible; con cuantizacion `Q4_K_M` el fichero ocupa 20,25 GB, lo que exige al menos ~24 GB de VRAM o mezcla VRAM/RAM.
- GPU recomendadas: no disponible informacion especifica; por tamano de pesos cuantizados, las Series RTX 4090 (24 GB), RTX 5090 o GPUs de datacenter tipo A100/H100 con 40-80 GB son las opciones coherentes.
- Cabe en GPU consumer (RTX 4090 24 GB) si se usa el GGUF `Q4_K_M`; no cabe en GPUs de 12-16 GB sin cuantizacion adicional.
- Opciones de despliegue: `transformers` + `peft` (cargando base y adaptador LoRA), `llama.cpp` y Ollama con el GGUF cuantizado del repo hermano. vLLM y TGI no estan documentados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismDuckDB-35B-A3B` | 35B MoE (A3B) + LoRA | no disponible | 43,20% | Apache-2.0 | HF (adaptador + GGUF) |
| Gemma-4-31B-IT | 31B denso | no disponible | 37,40% | no disponible en la informacion | HF |
| Qwen3.6-35B-A3B (base) | 35B MoE (A3B) | no disponible | 30,40% | no disponible en la informacion | HF |
| GPT-OSS-120B | 120B | no disponible | 33,80% | no disponible en la informacion | HF / OpenAI |
| DeepSeek-V3.2 | no disponible | no disponible | 33,20% | no disponible en la informacion | HF / DeepSeek |

La comparativa se limita al benchmark SQL de DuckDB publicado por el autor; no hay datos comparativos en tareas generales (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- Todo el rendimiento publicado corresponde a un benchmark autoconstruido por el autor sobre esquemas analiticos en memoria; no se ha validado en tareas generales ni en SQL de otros dialectos (PostgreSQL, Snowflake, Spark).
- Las bases de datos de evaluacion son esquemas analiticos en memoria; I/O sobre S3/Parquet y extensiones de DuckDB quedan fuera de la distribucion evaluada, segun disclosure del propio autor.
- El corpus de entrenamiento es 100% sintetico (generado con `google/gemma-4-26b-a4b-it`). No se ha documentado validacion con datos reales de produccion, lo que introduce sesgos de dominio y de distribucion desconocidos.
- No hay datos sobre alucinaciones, sesgos sociales ni comportamiento fuera de SQL; deben asumirse los riesgos tipicos del base.
- Idioma: la model card no documenta los idiomas soportados. El adaptador se ha entrenado sobre consultas SQL, que son agnosticas al idioma salvo por los comentarios y alias.
- Licencia: Apache-2.0 declarada, pero la model card indica que el adaptador se entrena exclusivamente sobre el corpus sintetico propio; conviene revisar la licencia efectiva del modelo base `Qwen/Qwen3.6-35B-A3B` antes de uso comercial.
- No se indica longitud de contexto, rangos LoRA, hiperparametros de entrenamiento ni el numero exacto de tokens de entrenamiento.
- El adaptador requiere cargar tambien el modelo base; no es un modelo autonomo. En despliegues con `llama.cpp` hay que usar el GGUF publicado, que no lleva los mismos pesos que el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDuckDB-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Version GGUF `Q4_K_M` autonoma: https://huggingface.co/flintglass/PrismDuckDB-35B-A3B-GGUF
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada.
