# flintglass/Gemma-4-26B-A4B-PrismDuckDB

## Resumen

`Gemma-4-26B-A4B-PrismDuckDB` es un adaptador LoRA (PEFT) de código abierto con licencia Apache-2.0 desarrollado por el usuario de Hugging Face `flintglass` (denominado "Wave 54"). Se ha obtenido mediante ajuste fino supervisado sobre el modelo base `google/gemma-4-26b-a4b-it`, un modelo de mezcla de expertos (MoE) de 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, y está especializado en la generación y corrección de consultas SQL analíticas para DuckDB.

El problema que aborda es la alta tasa de fallo de los modelos generalistas en consultas OLAP con casos límite: valores NULL, empates exactos en agregaciones, joins sin correspondencia, marcas temporales en los límites de un rango y claves duplicadas. El adaptador se ha entrenado sobre el corpus sintético `flintglass/PrismDuckDB-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validación y 500 de prueba retenida) y todas las consultas se validaron ejecutándolas en vivo en DuckDB contra bases de datos visibles y bases adversarias ocultas.

Su relevancia inmediata radica en que reduce la tasa de ejecución limpia del 68,0 % al 84,8 % y aumenta el Pass@1 estricto del 38,80 % al 48,20 % con respecto al modelo base, a la vez que recorta un 47,3 % el número medio de tokens de salida (de 1022,9 a 539,4). El repositorio publicado ocupa 0,1 GB y contiene únicamente el adaptador (`adapter_model.safetensors`); para inferencia autónoma con llama.cpp u Ollama el autor ofrece una versión GGUF Q4_K_M independiente de 15,64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, heredada del modelo base `google/gemma-4-26b-a4b-it`; el repositorio publica un adaptador LoRA PEFT |
| Parametros totales | 26.000 millones (modelo base); tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | 4.000 millones aproximadamente (modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (sin cuantizar); existe una publicacion GGUF independiente en Q4_K_M (15,64 GB) |
| Idiomas soportados | No disponibles (la model card no los declara; se hereda el soporte del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); GGUF Q4_K_M en el repositorio `flintglass/Gemma-4-26B-A4B-PrismDuckDB-GGUF` |

## Arquitectura y entrenamiento

El adaptador se apoya en el modelo base `google/gemma-4-26b-a4b-it`, un MoE de 26B parámetros totales y ~4B activos por token. El ajuste se realizó con PEFT (LoRA) sobre el corpus sintético `flintglass/PrismDuckDB-Hard-Corpus`, compuesto por 3.200 ejemplos de entrenamiento, 300 de validación y 500 de prueba retenida (`hard_test`). El corpus se generó con el propio modelo base y se filtró ejecutando cada consulta en vivo sobre DuckDB, tanto contra bases de datos semilla visibles como contra bases ocultas adversarias diseñadas para cubrir NULLs, empates exactos, joins sin coincidencia, marcas temporales en los límites y claves duplicadas.

La selección de checkpoint se hizo exclusivamente con el conjunto de validación (`best_epoch=2`), sin usar la partición de prueba. La model card no documenta la composición completa del dataset, la técnica de alineación (RLHF/DPO) ni hiperparámetros del LoRA (rango, alfa, módulos objetivo), por lo que esos detalles quedan como no disponibles. No se menciona ninguna innovación de arquitectura propia del adaptador; el cambio es puramente de especialización de dominio.

## Capacidades

- Generación de consultas SQL analíticas (OLAP) específicamente orientadas al dialecto y funciones de DuckDB.
- Razonamiento sobre esquemas relacionales y resolución de joins con tablas sin correspondencia (unmatched joins).
- Manejo explícito de casos límite: valores NULL, empates exactos en `ORDER BY`/agregaciones, claves duplicadas y filtros temporales en frontera.
- Mayor tasa de ejecución limpia (consultas que compilan y se ejecutan sin errores): 84,8 % en el conjunto `hard_test`.
- Reducción de verbosidad en la salida SQL (539,4 tokens medios frente a 1022,9 del modelo base).
- Soporte de función de adaptador LoRA mediante la librería PEFT, acoplable al modelo base sin reentrenamiento.
- Capacidades generales heredadas del modelo base (generación de texto, código, instrucciones de chat) y no verificadas de forma específica en esta ficha.
- Multilingüismo, llamada a herramientas, modo de razonamiento (etiquetas think), visión y audio: no documentados para este adaptador.

## Casos de uso

- Lima de migraciones SQL a DuckDB: el adaptador convierte consultas heredadas de otros motores a sintaxis y semántica DuckDB, con un Pass@1 del 48,20 % en consultas difíciles y una tasa de ejecución limpia del 84,8 %, lo que reduce las iteraciones manuales de depuración.
- Generación de consultas analíticas sobre Parquet o tablas en memoria en pipelines de BI: el modelo está entrenado con esquemas analíticos en memoria, escenario típico de exploración de datos con DuckDB antes de desplegar en producción.
- Asistente SQL en editores y libretas (notebooks): con una media de 539,4 tokens por consulta, encaja en flujos interactivos donde se quiere una respuesta concisa y directamente ejecutable.
- Detección y corrección de errores en consultas analíticas: la especialización en NULLs, empates y joins huérfanos lo hace adecuado para revisar consultas de analistas antes de pasarlas a producción.
- Evaluación de calidad de datos y auditorías: generación de consultas que verifican duplicados, claves huérfanas y marcas temporales fuera de rango en tablas analíticas.
- Integración en servicios internos de análisis de datos: con licencia Apache-2.0 y un adaptador de 0,1 GB, se puede servir sobre un único modelo base compartido por varios adaptadores LoRA en un servidor de inferencia (por ejemplo, vLLM con múltiples LoRA).
- Investigación sobre generación de SQL: el corpus y la métrica de ejecución contra bases ocultas adversarias sirven como referencia reproducible para comparar métodos de ajuste en tareas OLAP.

## Benchmarks y rendimiento

Datos disponibles en la model card (conjunto `hard_test`, n=500). La columna "Visible Pass" y "Hidden Pass" se refiere a las bases de datos semilla visibles y a las bases ocultas adversarias, respectivamente:

| Modelo | All-DuckDB Pass@1 | Tasa de ejecucion | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismDuckDB` (26B MoE / 4B activos) | 48,20 % | 84,8 % | 63,4 % | 48,2 % | 539,4 |
| `google/gemma-4-26b-a4b-it` (base identico) | 38,80 % | 68,0 % | 52,8 % | 38,8 % | 1022,9 |
| `google/gemma-4-31b-it` | 37,40 % | 78,4 % | 54,2 % | 37,4 % | 586,5 |
| `openai/gpt-oss-120b` | 33,80 % | 69,8 % | 48,4 % | 33,8 % | 1855,2 |
| `deepseek/deepseek-v3.2` | 33,20 % | 72,2 % | 45,6 % | 33,2 % | 502,5 |
| `qwen/qwen3.5-27b` | 32,20 % | 75,2 % | 49,8 % | 32,2 % | 573,6 |
| `qwen/qwen3.6-35b-a3b` | 28,20 % | 64,2 % | 40,2 % | 28,2 % | 696,6 |

No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- El repositorio publica únicamente el adaptador LoRA (0,1 GB); la VRAM real depende del modelo base `google/gemma-4-26b-a4b-it` cargado en memoria junto con el adaptador.
- Modelo base de 26B parámetros en precisión BF16: VRAM estimada de 52 GB o más, lo que requiere dos aceleradores profesionales (por ejemplo, 2×A100 40 GB, 2×L40S, o un H100 80 GB y superiores) o cuantización.
- Al ser un MoE con ~4B parámetros activos por token, el coste de cómputo por token es inferior al de un modelo denso de 26B; el cuello de botella es la memoria, no el cálculo.
- Con la versión GGUF Q4_K_M publicada (15,64 GB) puede ejecutarse en una GPU consumidora de 24 GB (RTX 4090, RTX 3090) con holgura para el contexto, o incluso en dos GPUs de 12 GB con reparto por capas.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base), llama.cpp y Ollama (usando la publicación GGUF), y servidores de inferencia que soportan múltiples adaptadores LoRA (vLLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (All-DuckDB) | Ejecucion limpia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Gemma-4-26B-A4B-PrismDuckDB` | 26B MoE (4B activos) | No disponible | 48,20 % | 84,8 % | Apache-2.0 | Adaptador PEFT y GGUF Q4_K_M |
| `google/gemma-4-26b-a4b-it` (base) | 26B MoE (4B activos) | No disponible | 38,80 % | 68,0 % | Apache-2.0 (segun la model card) | Modelo base publicado en Hugging Face |
| `google/gemma-4-31b-it` | 31B denso | No disponible | 37,40 % | 78,4 % | Apache-2.0 (segun la model card) | Modelo base publicado en Hugging Face |
| `openai/gpt-oss-120b` | 120B (MoE) | No disponible | 33,80 % | 69,8 % | Apache-2.0 (segun la model card) | Pesos abiertos publicados en Hugging Face |

La comparativa cubre solo la tarea OLAP de los benchmarks del autor; no hay datos comparativos generalistas para este adaptador.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste fino sobre el modelo base, hereda los sesgos de este.
- Riesgo de alucinación: relevante en generación de SQL. El modelo puede producir consultas sintácticamente válidas pero semánticamente incorrectas; el propio benchmark muestra un Pass@1 del 48,20 % incluso con la validación en vivo, lo que implica que aproximadamente la mitad de las consultas difíciles no pasa la verificación exacta.
- Alcance acotado: la tarea cubre consultas analíticas sobre esquemas en memoria; la model card advierte explícitamente de que el I/O externo a S3/Parquet y las extensiones de DuckDB quedan fuera de la distribución evaluada.
- Corpus sintético: el entrenamiento y la evaluación son totalmente sintéticos, generados por el modelo base, por lo que puede existir un sesgo de estilo o de patrones de consulta respecto a consultas reales de producción.
- Licencia: Apache-2.0, con uso comercial permitido según la model card; hay que verificar igualmente los términos del modelo base `google/gemma-4-26b-a4b-it` antes de usarlo en producción.
- Idiomas y contexto: no documentados para el adaptador, lo que impide afirmar nada sobre su comportamiento fuera del inglés o con ventanas largas.
- Advertencia de madurez: repositorio recién publicado (0 descargas, 0 likes en el momento de la consulta) y sin documentación de hiperparámetros de entrenamiento ni del corpus completo; la trazabilidad es limitada.
- El adaptador no incluye los pesos del modelo base; hay que descargar `google/gemma-4-26b-a4b-it` de forma separada, con el coste de almacenamiento y cómputo asociado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDuckDB
- Versión GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDuckDB-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
