# flintglass/PrismSQLite-9B

## Resumen

PrismSQLite-9B es un adaptador LoRA PEFT (Wave 61) desarrollado por flintglass y afinado sobre el modelo base Qwen/Qwen3.5-9B, orientado a tareas de SQLite 3.40+ como generacion de SQL, DDL, DML y triggers. Su propuesta diferencial es la verificacion por ejecucion: cada consulta del corpus de entrenamiento se ejecuto en vivo contra una base de datos visible y otra oculta adversarial en SQLite 3.40+ (con `PRAGMA foreign_keys = ON`, FTS5, JSON1, funciones de ventana, CTE recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y triggers).

El adaptador se entrena exclusivamente sobre el dataset sintetico `flintglass/PrismSQLite-Hard-Corpus` y se distribuye bajo licencia Apache-2.0. El repositorio contiene unicamente el adaptador LoRA (unos 0,2 GB en `adapter_model.safetensors`), no los pesos completos; para inferencia local independiente el autor ofrece una version GGUF `Q4_K_M` de 5,29 GB en `flintglass/PrismSQLite-9B-GGUF`.

Su relevancia actual radica en que demuestra que un ajuste LoRA especializado de 9B puede superar en tareas SQLite verificadas a modelos mucho mayores (hasta 120B) con un coste de inferencia y un numero de tokens de salida sensiblemente menor, lo que lo hace atractivo para pipelines de generacion de SQL en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B (modelo base); tamano del adaptador LoRA: 0,2 GB en disco |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` disponible en el repo `flintglass/PrismSQLite-9B-GGUF` (5,29 GB); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) aplicado sobre Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parametros. El adaptador se entrena sobre `flintglass/PrismSQLite-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` (Apache-2.0) y verificado en vivo con SQLite 3.40+ sobre dos bases de datos por tarea: una visible y otra oculta adversarial. El entrenamiento cubre SQL, DDL, DML y triggers, incluyendo FTS5, JSON1, funciones de ventana, CTE recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y triggers con `PRAGMA foreign_keys = ON`.

La seleccion de checkpoint se realizo estrictamente sobre el conjunto de `validation` (`best_epoch=1`), sin usar el conjunto de test para elegir el modelo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de consultas SQL para SQLite 3.40+ (SELECT, joins, subconsultas, funciones de ventana, CTE recursivas).
- Generacion de DDL y DML: creacion de tablas `STRICT`, indices, `UPSERT ... RETURNING`, triggers.
- Manejo de extensiones integradas de SQLite: FTS5 (busqueda full-text) y JSON1.
- Generacion de scripts de triggers con integridad referencial (`PRAGMA foreign_keys = ON`).
- Verificacion por ejecucion: el modelo se entrena con consultas que pasan tanto en una base visible como en una base oculta adversarial, lo que favorece SQL robusto frente a esquemas desconocidos.
- Reduccion del numero de tokens de salida (383,6 de media frente a 598,1 del base), lo que sugiere respuestas mas concisas.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de SQL en produccion para aplicaciones con SQLite: el modelo produce consultas y scripts DDL/DML verificados por ejecucion contra bases visibles y ocultas, lo que reduce el riesgo de SQL que falla cuando el esquema real difiere del esperado.
- Asistentes de migracion de esquemas: generacion de scripts `ALTER TABLE`, creacion de tablas `STRICT` e indices a partir de descripciones en lenguaje natural, con soporte de `PRAGMA foreign_keys = ON` para mantener integridad referencial.
- Implementacion de busqueda full-text: generacion de consultas FTS5 y triggers de sincronizacion entre tablas base y tablas virtuales FTS5, un caso frecuente en aplicaciones de notas, documentacion o catalogos.
- Procesamiento de datos JSON almacenados en SQLite: consultas con JSON1 para extraer, filtrar y transformar campos JSON dentro de columnas de texto, util en aplicaciones moviles y de escritorio que usan SQLite como almacen local.
- Automatizacion de informes y analitica ligera: generacion de consultas con funciones de ventana y CTE recursivas para calcular agregados, rankings y jerarquias sobre bases SQLite embebidas.
- Integracion en herramientas de desarrollo y CI/CD: el adaptador LoRA es ligero (0,2 GB) y puede cargarse sobre Qwen/Qwen3.5-9B para tareas de generacion y revision de SQL en pipelines de pruebas, con la version GGUF `Q4_K_M` para despliegue local con llama.cpp u Ollama.
- Educacion y soporte tecnico de SQLite: generacion de ejemplos de triggers, `UPSERT ... RETURNING` y consultas recursivas con explicaciones, aprovechando que el corpus cubre las caracteristicas modernas de SQLite 3.40+.

## Benchmarks y rendimiento

Resultados publicados por el autor en `hard_test` (n=500, comparacion entre el modelo base identico y el adaptador entrenado):

| Modelo | All-SQLite Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 67,00% | 100,0% | 67,6% | 67,0% | 452,4 |
| **flintglass/PrismSQLite-9B (9B Dense)** | **63,60%** | 100,0% | 64,2% | 63,6% | 383,6 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 57,80% | 100,0% | 58,6% | 57,8% | 568,1 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 52,20% | 100,0% | 52,4% | 52,2% | 699,3 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 51,20% | 100,0% | 51,6% | 51,2% | 612,0 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 48,40% | 100,0% | 49,2% | 48,4% | 642,9 |
| Identical Base (`Qwen/Qwen3.5-9B`) | 39,40% | 100,0% | 39,6% | 39,4% | 598,1 |

Mejoras del adaptador frente al base identico: +24,20 puntos en All-SQLite Pass@1 (39,40% a 63,60%), y una reduccion del 35,9% en tokens de salida medios (598,1 a 383,6). Los benchmarks son tareas SQLite 3.40+ autocontenidas en memoria, sin adjuntos en disco ni extensiones cargables.

## Requisitos de hardware

- Inferencia con el adaptador PEFT: requiere cargar Qwen/Qwen3.5-9B en precision completa o cuantizada y aplicar el adaptador LoRA; el adaptador en si ocupa 0,2 GB.
- Version GGUF `Q4_K_M` (5,29 GB): apta para GPU de consumo con al menos 8-12 GB de VRAM (por ejemplo, RTX 3090, RTX 4090) y para CPU con llama.cpp u Ollama, aunque el rendimiento en CPU no se documenta.
- GPU recomendadas para el modelo base en precision completa: A100, H100 o GPUs con 24 GB o mas de VRAM (RTX 4090, RTX 3090) segun cuantizacion.
- Opciones de despliegue: `llama.cpp` y Ollama con la version GGUF; `transformers` + `peft` para el adaptador LoRA (ejemplo en la model card con `AutoModelForCausalLM.from_pretrained` y `PeftModel.from_pretrained`). No se documenta soporte explicito de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa con modelos de la misma categoria (generacion de SQL para SQLite) segun los datos publicados por el autor:

| Modelo | Parametros | All-SQLite Pass@1 | Avg Tokens | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismSQLite-9B | 9B denso (LoRA) | 63,60% | 383,6 | Apache-2.0 | Adaptador PEFT y GGUF en Hugging Face |
| Qwen3.8-27B | 27B | 67,00% | 452,4 | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | 57,80% | 568,1 | no disponible | no disponible |
| GPT-OSS-120B | 120B | 52,20% | 699,3 | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | 51,20% | 612,0 | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | 48,40% | 642,9 | no disponible | no disponible |
| Qwen/Qwen3.5-9B (base) | 9B denso | 39,40% | 598,1 | no disponible | no disponible |

La longitud de contexto y el rendimiento en otros benchmarks no estan disponibles para ninguno de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy especializado: el adaptador esta afinado exclusivamente para SQLite 3.40+; su rendimiento fuera de tareas SQLite (lenguaje general, otros dialectos SQL como PostgreSQL o MySQL) no esta documentado y podria degradarse respecto al modelo base.
- Los benchmarks son tareas SQLite en memoria, sin adjuntos en disco ni extensiones cargables; el rendimiento en escenarios con archivos externos o extensiones no esta verificado.
- El corpus de entrenamiento es 100% sintetico (generado con `google/gemma-4-26b-a4b-it`), lo que puede introducir sesgos o patrones propios del generador y no cubrir la diversidad de esquemas y consultas del mundo real.
- Riesgo de alucinacion en esquemas y nombres de tablas/columnas: el modelo no tiene acceso a la base de datos en tiempo de inferencia; el autor mitiga esto con verificacion dual visible/oculta, pero no elimina el riesgo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen/Qwen3.5-9B y de la version GGUF deben verificarse por separado antes de desplegar en produccion.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; estos datos son necesarios para evaluar el modelo en escenarios multilingues o con prompts largos.
- El adaptador requiere cargar el modelo base completo para inferencia con PEFT; la version GGUF es la opcion practica para despliegues ligeros.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/PrismSQLite-9B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQLite-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
