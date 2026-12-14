# flintglass/Gemma-4-E4B-PrismSQL-DuckDB

## Resumen

Gemma-4-E4B-PrismSQL-DuckDB es un ajuste fino por LoRA SFT (r=64) del modelo instructivo google/gemma-4-e4b-it, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Su especialidad es la generacion de SQL analitico (OLAP) para DuckDB a partir de lenguaje natural, un nicho donde los modelos generalistas suelen fallar por desconocer las particularidades dialectales del motor y los casos limite de datos analiticos (NULLs, empates, denominadores cero, particiones vacias).

El modelo se entrena exclusivamente sobre el corpus sintetico flintglass/PrismSQL-DuckDB-Hard-Corpus, verificado mediante ejecucion dual sobre dos instantaneas de DuckDB (una muestra visible y otra base oculta con casos limite). Esto lo diferencia de los ajustes puramente supervisados por texto: cada ejemplo de entrenamiento esta validado por su resultado de ejecucion real, no solo por coincidencia textual.

Es relevante ahora porque demuestra que un modelo pequeno (la familia E4B de Gemma 4) puede superar a su base en tareas de text-to-SQL analitico con una mejora de +12,40 puntos en Pass@1 de ejecucion dual (41,60% frente a 29,20%), acercandose a modelos mucho mayores como Qwen3.8-27B o GPT-OSS-120B en este benchmark especifico, y con un coste de despliegue muy inferior. La arquitectura, el numero exacto de parametros y la longitud de contexto no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, variante E4B) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA con rango 64 sobre google/gemma-4-e4b-it. No se especifica en la informacion disponible el tipo de arquitectura interna del modelo base (transformer denso, MoE u otra variante), ni el numero de tokens de entrenamiento, ni si se aplicaron fases de RLHF o DPO posteriores al SFT. El checkpoint publicado corresponde a la epoca 3, seleccionado estrictamente sobre el conjunto validation.jsonl (300 tareas), donde alcanzo un mejor Pass@1 de ejecucion dual de 43,67%.

La innovacion tecnica principal reside en el pipeline de datos: el corpus PrismSQL-DuckDB-Hard-Corpus es 100% sintetico y se genera mediante un oraculo de ejecucion dual con dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). Cada tarea se valida ejecutandola contra dos instantaneas de DuckDB: una muestra visible y una base oculta con casos limite (NULLs, empates, denominadores cero, particiones vacias, fechas en los limites). El entrenamiento cubre 14 dominios analiticos y la evaluacion emplea 4 dominios no vistos, lo que mide la generalizacion a esquemas y consultas nuevos. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de SQL analitico (OLAP) para el motor DuckDB a partir de instrucciones en lenguaje natural.
- Razonamiento sobre esquemas analiticos y construccion de consultas con agregaciones, ventanas, particiones y joins.
- Manejo de casos limite analiticos: NULLs, empates en rankings, divisiones por cero, particiones vacias y fechas en los limites.
- Generacion de texto conversacional (pipeline text-generation) en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de consultas OLAP en produccion sobre DuckDB: el modelo traduce preguntas de negocio en SQL analitico verificado por ejecucion, adecuado para pipelines de informes donde el dialecto DuckDB y los casos limite son frecuentes.
- Asistentes de analitica de autoservicio: un usuario formula una pregunta en lenguaje natural y el modelo devuelve una consulta ejecutable contra un almacen DuckDB, reduciendo la dependencia de analistas para consultas repetitivas.
- Integracion en herramientas BI y notebooks: puede incrustarse como motor de text-to-SQL en cuadernos o plataformas que ya trabajen con DuckDB, aprovechando su BF16 y las cuantizaciones GGUF para distintos entornos.
- Validacion y generacion de tests de consultas: el corpus de entrenamiento esta verificado por ejecucion dual, por lo que el modelo es util para proponer consultas de referencia y casos limite en suites de pruebas de datos.
- Migracion y refactorizacion de SQL hacia DuckDB: dado su conocimiento del dialecto y de los casos limite, sirve para reescribir consultas provenientes de otros motores hacia sintaxis DuckDB.
- Educacion y formacion en SQL analitico: genera ejemplos de consultas OLAP con ventanas y agregaciones sobre dominios sinteticos, util para material didactico.
- Prototipado rapido de pipelines de datos: al ser un modelo pequeno con licencia Apache-2.0, permite iterar localmente sin costes de API antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion sobre PrismSQL-DuckDB-Hard (hard_test, n = 500 tareas / 1.000 instantaneas DuckDB, 4 dominios no vistos), con temperatura 0,0 y max_tokens 512, contra ejecucion real en DuckDB visible y oculta:

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismSQL-DuckDB (Ep 3) | 41,60% | 61,20% | 55,60% | 233,2 |
| google/gemma-4-e4b-it (base sin ajustar) | 29,20% | 44,40% | 52,40% | 281,2 |
| Gemma-4-31B-IT | 64,60% | 74,20% | 86,20% | 223,2 |
| Qwen3.8-27B | 56,00% | 65,60% | 84,20% | 237,4 |
| GPT-OSS-120B | 53,40% | 60,80% | 71,20% | 326,3 |
| DeepSeek-V3.2 | 52,20% | 63,00% | 82,00% | 238,9 |
| Qwen3.6-35B-A3B | 46,80% | 54,60% | 77,80% | 257,9 |

El ajuste mejora al base en +12,40 puntos de Pass@1 de ejecucion dual, +16,80 puntos en Exact sobre la muestra, +3,20 puntos en tasa de SQL valido y reduce el numero medio de tokens generados un 17,1%. Los baselines de modelos mayores se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano del repo (15,9 GB, que incluye pesos BF16 y posiblemente otros artefactos).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real del modelo base, no confirmado.
- Opciones de despliegue: al publicarse pesos BF16 en safetensors y existir un repositorio GGUF separado, es desplegable con frameworks que soporten safetensors (por ejemplo, transformers, vLLM o TGI) y con llama.cpp u Ollama a traves de la version GGUF. No se detallan configuraciones concretas.
- Latencia y throughput estimados: no disponibles; solo se conoce el consumo medio de tokens de salida en la evaluacion (233,2 tokens por tarea).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DB Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-E4B-PrismSQL-DuckDB | no disponible | no disponible | 41,60% | Apache-2.0 | Hugging Face |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | 29,20% | no indicada en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | 35B (A3B activos) | no disponible | 46,80% | no indicada en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 56,00% | no indicada en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 64,60% | no indicada en la informacion | Hugging Face |

La comparativa se limita a los datos del benchmark PrismSQL-DuckDB-Hard; no hay informacion sobre el rendimiento de estos modelos en otras tareas ni sobre sus terminos de licencia en la documentacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a SQL analitico para DuckDB; su rendimiento en otros dialectos (PostgreSQL, MySQL, BigQuery) o en tareas generales no esta documentado y podria degradarse respecto al base.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Datos sinteticos: todo el corpus de entrenamiento es sintetico y generado por un pipeline de dos modelos; puede no cubrir la variabilidad de esquemas y datos reales, con riesgo de sobreajuste a los 14 dominios de entrenamiento.
- Tasa de SQL valido del 55,60%: casi la mitad de las consultas generadas no son validas o no pasan la ejecucion, por lo que en produccion es imprescindible validar y ejecutar las consultas en un entorno aislado antes de usarlas.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar columnas, tablas o funciones inexistentes en el esquema real.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-e4b-it, que no se detallan en la model card.
- Advertencia de evaluacion: los baselines de modelos mayores se evaluaron zero-shot sin ajuste, por lo que la comparacion no mide el potencial de esos modelos tras un ajuste equivalente.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL-DuckDB
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL-DuckDB-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
