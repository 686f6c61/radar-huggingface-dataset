# flintglass/Inkling-2-Mini-PrismSQL-GGUF

## Resumen

Inkling-2-Mini-PrismSQL es un modelo especializado en text-to-SQL desarrollado por Flintglass Labs, distribuido bajo licencia Apache 2.0. Se trata de un transformer con arquitectura MoE (mixture of experts) y diseno "looped", con 26.070.385.152 parametros totales (aproximadamente 26,4B segun la model card). Su proposito es convertir lenguaje natural en consultas SQL correctas y ejecutables, con especial enfasis en bases de datos SQLite y en consultas de complejidad creciente.

La relevancia del modelo radica en su enfoque en la precision de ejecucion mas que en la generacion de SQL superficial: la model card reporta un 81,00% de exactitud de ejecucion global y una mejora de +4,81 puntos en "High-Accuracy Macro Complexity Accuracy" (66,00%), sin regresion en ninguna de las 7 categorias de complejidad SQL evaluadas. Ademas, reduce el numero de tokens de salida un 58% (de 266 a 113), lo que abarata la inferencia en produccion.

Este repositorio concreto contiene las cuantizaciones GGUF oficiales para llama.cpp del modelo base `flintglass/Inkling-2-Mini-PrismSQL`, lo que permite ejecutarlo en GPUs de consumo y en Apple Silicon. Incluye tambien el proyector de vision (`mmproj`) del modelo Inkling-2-Mini, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con diseno "looped" (segun model card) |
| Parametros totales | 26.070.385.152 (aprox. 26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); BF16 en el modelo base |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 y LoRA en el modelo base |

## Arquitectura y entrenamiento

La model card describe el modelo como un MoE "looped-transformer" de aproximadamente 26,4B parametros. No se detalla el numero de expertos, los parametros activos por token, el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se especifica si hubo RLHF, DPO o un proceso de ajuste supervisado concreto, aunque el sufijo "PrismSQL" y la referencia a pesos LoRA en el modelo base indican un ajuste fino especializado sobre un modelo Inkling-2-Mini preentrenado.

El elemento tecnico mas destacable es la optimizacion para eficiencia en la salida: la model card reporta una reduccion del 58% en tokens generados (de 266 a 113) manteniendo y mejorando la exactitud de ejecucion. Tambien se preserva el proyector de vision `mmproj` del modelo Inkling-2-Mini, lo que apunta a que el modelo base conserva capacidad multimodal, aunque la especializacion text-to-SQL es el foco principal.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural, con foco en SQLite.
- Cobertura de 7 categorias de complejidad SQL, incluyendo window functions, joins simples y multi-join.
- Razonamiento multi-paso para descomponer preguntas complejas en consultas SQL.
- Capacidad multilingue (etiquetas `en` y `multilingual`), aunque el entrenamiento principal parece orientado al ingles.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente: no confirmadas explicitamente.
- Vision: el repositorio incluye el proyector `mmproj` del modelo base, lo que sugiere capacidad de entrada de imagenes, aunque no se documenta su uso para text-to-SQL.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de analitica de datos: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQL ejecutables sobre SQLite, adecuado para herramientas de BI embebidas donde el usuario final no conoce SQL.
- Generacion de SQL en produccion con coste controlado: la reduccion del 58% en tokens de salida (266 a 113) disminuye la latencia y el coste por consulta en pipelines de alta frecuencia.
- Consultas analiticas complejas: su mejora de +13,6 puntos en window functions (50,0%) y +6,5 en joins simples lo hace util para informes que requieren funciones de ventana y agregaciones avanzadas.
- Integracion en agentes de datos: al generar SQL mas conciso, encaja mejor en bucles de agente con presupuesto de tokens limitado, aunque el soporte de tool calling no esta confirmado.
- Despliegue local y privado: las cuantizaciones Q4_K_M (~17,5 GB) permiten ejecutarlo en una GPU de 24 GB o en Apple Silicon, lo que facilita escenarios con datos sensibles que no pueden salir de la infraestructura propia.
- Evaluacion y benchmarking de text-to-SQL: el modelo base incluye una tabla de evaluacion de 1.000 consultas ejecutadas en SQLite, util como referencia para comparar otros sistemas.
- Educacion y formacion en SQL: puede generar consultas de ejemplo y explicar su estructura para entornos de aprendizaje.

## Benchmarks y rendimiento

Datos reportados en la model card (modelo base):

| Metrica | Resultado |
|---|---|
| Exactitud de ejecucion global | 81,00% |
| High-Accuracy Macro Complexity Accuracy | 66,00% (+4,81 pts) |
| Window functions | 50,0% (+13,6 pts) |
| Single join | +6,5 pts |
| Multi-join | +5,9 pts |
| Regresion por categoria | 0 (sin regresion en las 7 categorias) |
| Tokens de salida medios | 113 (frente a 266, -58%) |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~17,5 GB; Q6_K ~23,5 GB; Q8_0 ~27,8 GB (segun la model card).
- GPU recomendadas: una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) ejecuta Q4_K_M y Q6_K; Q8_0 requiere 32 GB o mas (A100 40GB, H100).
- Cabe en GPU de consumo: si, Q4_K_M en GPUs de 24 GB y en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (etiqueta `ollama`), y cualquier runtime compatible con GGUF. El ejemplo oficial usa `llama-server -hf ... --jinja --ctx-size 16384`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de text-to-SQL ni con alternativas de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: como modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto; la exactitud de ejecucion reportada es del 81,00%, por lo que aproximadamente 1 de cada 5 consultas puede fallar.
- Limitaciones de contexto o idioma: el contexto maximo no esta documentado; el ejemplo usa 16.384 tokens. El entrenamiento parece centrado en ingles, por lo que el rendimiento en castellano no esta verificado.
- Especializacion estrecha: esta optimizado para SQLite; su comportamiento en otros dialectos SQL (PostgreSQL, MySQL, etc.) no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `flintglass/Inkling-2-Mini-PrismSQL` y de cualquier componente heredado.
- Caveat para produccion: no se confirma soporte de tool calling ni de agentes; validar siempre el SQL generado contra el esquema real antes de ejecutarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL
- llama.cpp: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
