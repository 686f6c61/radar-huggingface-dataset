# flintglass/PrismDuckDB-27B

## Resumen

PrismDuckDB-27B es un adaptador LoRA (PEFT) publicado por flintglass que especializa el modelo base Qwen/Qwen3.8-27B en la generacion de SQL analitico para DuckDB, cubriendo consultas OLAP, agregaciones, window functions y operaciones de ingenieria de datos. El adaptador se entrena sobre PrismDuckDB-Hard-Corpus, un corpus sintetico de 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado, generado con google/gemma-4-26b-a4b-it y verificado ejecutando cada consulta contra instancias reales de DuckDB, incluidas bases ocultas adversariales con NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas.

El problema que aborda es la brecha entre SQL sintacticamente plausible y SQL semanticamente correcto sobre esquemas analiticos complejos: segun la model card, el adaptador eleva el Pass@1 exacto (resultado visible y oculto) del 28,40% al 45,80% en el conjunto hard_test de 500 consultas, con una tasa de ejecucion limpia del 68,0% al 88,6% y una reduccion del 18,5% en tokens de salida medios (de 524,1 a 426,9). El repositorio del adaptador ocupa 0,7 GB y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales conocidas. Existe tambien una version GGUF Q4_K_M independiente de 15,59 GB para llama.cpp y Ollama.

Es relevante ahora porque demuestra un patron de especializacion barata (un adaptador de bajo rango sobre un modelo denso de 27B) que supera en la tarea objetivo a modelos mucho mayores como GPT-OSS-120B o DeepSeek-V3.2, con menor verbosidad de salida. La contrapartida es que el rendimiento solo esta validado dentro de la distribucion evaluada: esquemas analiticos en memoria, sin I/O externo a S3 o Parquet ni extensiones de DuckDB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA via PEFT |
| Parametros totales | 27B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador sin cuantizar en safetensors; version GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF Q4_K_M en flintglass/PrismDuckDB-27B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo acoplado a Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. El repositorio distribuido contiene unicamente los pesos del adaptador (0,7 GB en safetensors), por lo que en inferencia hay que cargar el modelo base completo y aplicar el adaptador con la libreria PEFT, o bien usar la version GGUF Q4_K_M ya fusionada de 15,59 GB.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismDuckDB-Hard-Corpus: 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado (hard_test). La generacion de datos fue sintetica, mediante google/gemma-4-26b-a4b-it, con verificacion en vivo de cada consulta contra DuckDB oficial, tanto en bases semilla visibles como en bases ocultas adversariales disenadas con NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas. La seleccion de checkpoint fue estricta, usando solo el conjunto de validacion, con best_epoch=1. No se informa del numero de tokens de entrenamiento, de la composicion detallada del dataset ni del uso de RLHF o DPO.

## Capacidades

- Generacion de SQL analitico para DuckDB: agregaciones, GROUP BY, window functions, CTEs y consultas OLAP sobre esquemas analiticos.
- Razonamiento sobre semantica de datos: manejo de NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas, condiciones presentes en el conjunto de evaluacion.
- Ejecucion limpia: la model card reporta una tasa de ejecucion limpia del 88,6% en hard_test, frente al 68,0% del modelo base identico.
- Concisión de salida: 426,9 tokens medios por consulta, un 18,5% menos que el modelo base, lo que reduce coste y latencia en pipelines por lotes.
- Capacidades heredadas del modelo base Qwen3.8-27B: generacion de texto, codigo y razonamiento general, aunque no se documentan en la model card del adaptador.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible (los idiomas figuran como no disponibles en los metadatos).
- Modo thinking y capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de consultas para dashboards de BI: el modelo traduce preguntas de negocio en SQL ejecutable sobre esquemas DuckDB en memoria. Su ventaja concreta es el 62,6% de Pass@1 en bases visibles frente al 42,8% del base identico, lo que reduce las consultas que llegan erroneas al analista.
- ETL y transformaciones analiticas en pipelines de datos: el adaptador puede proponer sentencias de agregacion y ventanas para capas de staging. La tasa de ejecucion limpia del 88,6% limita los fallos de sintaxis que obligarian a reintentar la generacion.
- Validacion automatica de SQL escrito por humanos: se puede pedir al modelo que reescriba o corrija una consulta que no devuelve el resultado esperado sobre una base de prueba, aprovechando que fue entrenado contrastando resultado visible y resultado oculto.
- Integracion en pipelines de CI/CD para pruebas de datos: generacion de consultas de comprobacion (assertions) sobre tablas con NULLs y duplicados, un escenario habitual en controles de calidad de datos y presente explicitamente en el corpus de entrenamiento.
- Extraccion de insights sobre ficheros locales en DuckDB: analisis ad hoc de datasets cargados en memoria donde el desarrollador quiere SQL sin levantar un cluster, con la cautela de que el I/O a Parquet y S3 queda fuera de la distribucion evaluada.
- Evaluacion comparativa de modelos de SQL: sirve como referencia de que un adaptador de bajo coste puede acercarse o superar a modelos de decenas de veces mas parametros en una tarea estrecha, util para equipos que deciden entre escalar el modelo base o especializarlo con LoRA.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor sobre hard_test (n=500), con el mismo protocolo para base y modelo entrenado:

| Modelo | All-DuckDB Pass@1 | Exec rate | Visible pass | Hidden pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismDuckDB-27B (27B dense) | 45,80% | 88,6% | 62,6% | 45,8% | 426,9 |
| Gemma-4-31B-IT | 37,40% | 78,4% | 54,2% | 37,4% | 586,5 |
| GPT-OSS-120B | 33,80% | 69,8% | 48,4% | 33,8% | 1.855,2 |
| DeepSeek-V3.2 | 33,20% | 72,2% | 45,6% | 33,2% | 502,5 |
| Qwen3.8-27B | 32,20% | 75,2% | 49,8% | 32,2% | 573,6 |
| Qwen/Qwen3.8-27B (base identico) | 28,40% | 68,0% | 42,8% | 28,4% | 524,1 |
| Qwen3.6-35B-A3B | 28,20% | 64,2% | 40,2% | 28,2% | 696,6 |

Deltas reportados frente al base identico: +17,40 puntos de Pass@1, +20,6 puntos de tasa de ejecucion limpia y reduccion del 18,5% en tokens de salida medios. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este adaptador.

## Requisitos de hardware

- Adaptador LoRA: 0,7 GB en safetensors; hay que cargar ademas el modelo base Qwen/Qwen3.8-27B en precision completa o cuantizado.
- Version GGUF Q4_K_M: 15,59 GB de pesos, lo que exige aproximadamente 16-18 GB de VRAM o memoria unificada para inferencia comoda con overhead de contexto.
- GPU recomendadas: para el base en BF16 completo, A100 80 GB o H100 80 GB; para la version Q4_K_M, una RTX 4090 de 24 GB o un Apple Silicon con 24-32 GB de memoria unificada.
- Consumer GPU: la version Q4_K_M cabe en RTX 4090 (24 GB) y con margen ajustado en RTX 3090 (24 GB). En tarjetas de 16 GB no cabe la version Q4_K_M completa de 15,59 GB junto con la KV cache.
- Opciones de despliegue: llama.cpp y Ollama con la version GGUF; PEFT con vLLM o TGI si se sirve el modelo base en BF16/FP8 y se aplica el adaptador. No se documentan recetas especificas de vLLM LoRA.
- Latencia y throughput: no disponibles. La model card solo reporta tokens de salida medios por consulta (426,9), dato que ayuda a estimar coste por peticion pero no es una medida de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en hard_test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDuckDB-27B | 27B denso (adaptador LoRA sobre Qwen3.8-27B) | No disponible | 45,80% | Apache-2.0 | HF: adaptador + GGUF |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | 28,40% | No disponible en la informacion | HF |
| Gemma-4-31B-IT | 31B | No disponible | 37,40% | No disponible en la informacion | HF |
| GPT-OSS-120B | 120B (segun nomenclatura) | No disponible | 33,80% | No disponible en la informacion | HF |
| DeepSeek-V3.2 | No disponible | No disponible | 33,20% | No disponible en la informacion | HF |
| Qwen3.6-35B-A3B | 35B totales, 3B activos (MoE) | No disponible | 28,20% | No disponible en la informacion | HF |

La comparativa solo es valida dentro de este benchmark sintetico de SQL para DuckDB y bajo el mismo protocolo del autor; no hay resultados de benchmarks generales que permitan situar al modelo en otras tareas frente a estos alternativas.

## Limitaciones y advertencias

- Sesgos y distribucion de entrenamiento: el corpus es 100% sintetico, generado por otro modelo y verificado con DuckDB. El rendimiento fuera de esa distribucion de esquemas no esta medido.
- Fuera de alcance: el I/O externo a S3 o Parquet y las extensiones de DuckDB quedan fuera de la evaluacion segun la propia model card, por lo que el uso real sobre lagos de datos puede degradar los resultados.
- Riesgo de alucinacion: como cualquier modelo de generacion de SQL, puede producir columnas o funciones inexistentes sobre esquemas que no haya visto; se recomienda ejecutar y validar las consultas antes de produccion.
- Multiples filas y ambiguedad: el conjunto de test incluye empates exactos, NULLs y duplicados, pero no se documenta el comportamiento del modelo con esquemas de cientos de tablas o con dialectos distintos de DuckDB.
- Idioma: los idiomas soportados figuran como no disponibles; no hay garantia de cobertura multilingue en las instrucciones que acompanan a la consulta.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B deberia verificarse por separado antes de despliegues productivos.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, con actualizacion apenas 47 segundos posterior a la creacion; es un artefacto muy reciente y sin validacion externa.
- Cargas de inferencia: al ser un adaptador PEFT, el operador debe gestionar dos artefactos (base y adaptador) o usar la version GGUF, con el riesgo de desalineacion de versiones entre transfor
