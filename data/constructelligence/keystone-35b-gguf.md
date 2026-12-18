# constructelligence/Keystone-35B-GGUF

## Resumen

Keystone-35B-GGUF es una cuantizacion en formato GGUF del modelo Keystone AEC 35B (v0.1 preview), desarrollado por Constructelligence y afinado sobre el modelo base Qwen/Qwen3.6-35B-A3B. Esta orientado especificamente al sector de la construccion: estimacion de costes, planificacion de obra, gestion de contratos, control de costes, calculos civiles y lectura de documentos tecnicos como PDF, Excel, IFC y DXF. La arquitectura de partida es un transformer MoE (Qwen3.6-35B-A3B) con 34.660.610.688 parametros totales segun los metadatos del Hub.

La propuesta diferencial es que el modelo ejecuta codigo Python para realizar la aritmetica en lugar de aproximarla, y se distribuye con un runtime abierto (un proxy ligero que reintenta respuestas cortadas a mitad de una llamada a herramienta, repara imports fallidos y evita bucles de error). Segun la model card, alcanza un 95% (80/84) en tareas expertas de construccion con el runtime y un 81% (68/84) con un bucle de herramientas estandar, sobre un conjunto sintetico propio de Constructelligence.

Es relevante ahora porque ofrece pesos abiertos bajo licencia Apache 2.0, ejecucion local y privada (los ficheros de proyecto no salen de la maquina) y un consumo de memoria de aproximadamente 20 GB de GPU o memoria unificada, lo que permite desplegarlo en una sola maquina sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen/Qwen3.6-35B-A3B) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones derivadas del base; el repo incluye ficheros cuantizados, sin detalle de niveles en la informacion disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 34,7 mil millones de parametros totales. Sobre esa base, Constructelligence realiza un ajuste especifico para el dominio AEC (Architecture, Engineering and Construction) y publica la version cuantizada en GGUF para su uso con llama.cpp.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta que el modelo se evalua con ConstructBench, un conjunto de tareas sinteticas generadas por el propio autor, y que el modelo puede ejecutar Python mediante la herramienta `run_python` y enviar una respuesta estructurada en hasta 12 turnos por tarea con temperatura 0. El runtime incluido en el repositorio actua como proxy de reintento y reparacion de errores de herramienta; segun la model card, la mayor parte de la mejora con runtime proviene de las tareas de libros de costes, donde el modelo tendia a pegar la tabla completa en el codigo y se cortaba la respuesta.

## Capacidades

- Generacion de texto en ingles con enfoque en dominio de construccion.
- Razonamiento y calculo mediante ejecucion de codigo Python (`run_python`), en lugar de aritmetica aproximada.
- Soporte de tool calling y function calling dentro de un bucle de herramientas de hasta 12 turnos.
- Lectura y extraccion de datos de ficheros PDF (especificaciones, registros de RFI, ordenes de cambio, notificaciones), Excel (auditorias de estimaciones), IFC (QA de modelos BIM) y DXF (planos de planta).
- Capacidad de vision heredada del modelo base: acepta imagenes si se anade el fichero de vision, aunque la precision sobre planos y dibujos como imagen no ha sido medida.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo conversacional y compatibilidad con endpoints.

## Casos de uso

- Estimacion y presupuestacion de obra: el modelo lee libros de Excel de estimaciones, ejecuta Python para sumar partidas y auditar cantidades, y devuelve cifras verificables en lugar de aproximaciones. Es adecuado porque su evaluacion en tareas de Excel alcanza 12/12 en el conjunto fresco de 48 tareas.
- Control de costes y libros contables de proyecto: genera y reconcilia libros de costes (cost ledgers) con aritmetica ejecutada en codigo. La model card reporta 12/12 en tareas de cost ledgers con el runtime frente a 0/12 sin el.
- Gestion de certificaciones de pago (pay applications): prepara y valida certificaciones mensuales con 12/12 en el conjunto de evaluacion, integrandose en flujos de administracion de contrato.
- Analisis de retrasos y reclamaciones: procesa registros de RFI, ordenes de cambio y notificaciones en PDF para construir analisis de retraso (11/12 con runtime en el conjunto fresco).
- Planificacion y calendarios de obra: genera calendarios de cronograma y analisis de camino critico; el punto debil documentado es la planificacion de camino critico en el conjunto de tareas antiguo (8/12 con runtime).
- QA de modelos BIM: lee ficheros IFC para detectar cambios y comprobar coherencia del modelo (11/12 en tareas IFC frescas).
- Lectura de planos DXF: extrae areas, longitudes y recuentos de elementos desde dibujos DXF (10/12 en tareas DXF frescas; las tres fallas del conjunto completo fueron respuestas incorrectas en sumas de area y longitud y un recuento de resistencia al fuego).
- Nivelacion de ofertas (bid leveling): compara y normaliza ofertas de contratistas (11/12 en el conjunto fresco).
- Asistente local privado para oficina tecnica: al ejecutarse en local con unos 20 GB de memoria, los ficheros de proyecto no salen de la maquina, lo que encaja con requisitos de confidencialidad contractual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ConstructBench (tareas sinteticas del propio autor), temperatura 0 y hasta 12 turnos por tarea.

Conjunto de 84 tareas frescas (seed 20261216):

| Tipo de tarea | Bucle de herramientas simple | Con runtime de Keystone |
|---|---|---|
| Cost ledgers | 0 / 12 | 12 / 12 |
| Pay applications | 12 / 12 | 12 / 12 |
| Earthwork mass haul | 12 / 12 | 12 / 12 |
| Schedule calendars | 11 / 12 | 11 / 12 |
| Bid leveling | 11 / 12 | 11 / 12 |
| Delay analysis | 10 / 12 | 11 / 12 |
| WIP / job cost | 12 / 12 | 11 / 12 |
| Total | 68 / 84 (81%) | 80 / 84 (95%) |

Comparativa con otro modelo abierto de construccion sobre las mismas 84 tareas frescas, ambos con el runtime de Keystone:

| Modelo | Correctas | Sin respuesta enviada |
|---|---|---|
| Keystone AEC 35B | 80 / 84 | 3 |
| Flywheel construction 35B (fichero Q4_K_M) | 69 / 84 | 16 |

Keystone resolvio en solitario 14 tareas y Flywheel 3 (McNemar p = 0,013). La model card advierte de que el runtime se ajusto sobre fallos de Keystone, los ficheros estan cuantizados de forma distinta, Flywheel se ejecuto con el tokenizer base de Qwen y las tareas son sinteticas del propio autor.

Conjunto antiguo de 84 tareas (seed 20261015) frente a modelos alojados:

| Modelo | Resultado |
|---|---|
| Keystone AEC 35B + runtime | 78 / 84 (93%) |
| DeepSeek Flash | 98% |
| Claude Haiku 5.5 | 100% |

La model card indica que el runtime se ajusto sobre fallos de este conjunto, por lo que el 78 debe tratarse como cota superior, y que los modelos alojados no se reejecutaron sobre el seed fresco.

Ficheros (48 tareas frescas, 12 por tipo):

| Tipo de fichero | Keystone + runtime, tareas frescas | Tareas anteriores, antes del arreglo de acceso a ficheros | Modelo 4B, tareas anteriores |
|---|---|---|---|
| PDF | 12 / 12 | 12 / 12 | 0 / 12 |
| Excel | 12 / 12 | 10 / 12 | 4 / 12 |
| IFC | 11 / 12 | 8 / 12 | 1 / 12 |
| DXF | 10 / 12 | 4 / 12 | 2 / 12 |
| Total | 45 / 48 (94%, IC 95% 83-98%) | 34 / 48 | 7 / 48 |

## Requisitos de hardware

- Memoria: aproximadamente 20 GB de GPU o memoria unificada, segun la model card. El repositorio completo ocupa 18,6 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Con unos 20 GB de VRAM encajan tarjetas de gama alta con 24 GB o mas (por ejemplo, RTX 4090 o RTX 3090) y aceleradores de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB de VRAM, siempre que la cuantizacion elegida se mantenga dentro de ese presupuesto.
- Opciones de despliegue: llama.cpp (requiere una version reciente), runtime de Keystone incluido en el repositorio, y herramientas MCP para Claude Desktop y Cursor segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (84 tareas frescas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 35B | 34,66 B (MoE) | no disponible | 80 / 84 con runtime; 68 / 84 sin runtime | Apache 2.0 | Pesos abiertos en GGUF |
| Flywheel construction 35B | 35 B (mismo base Qwen) | no disponible | 69 / 84 con runtime de Keystone | no disponible | Pesos abiertos (fichero Q4_K_M) |
| DeepSeek Flash | no disponible | no disponible | 98% en el conjunto antiguo de 84 tareas | no disponible | Modelo alojado |
| Claude Haiku 5.5 | no disponible | no disponible | 100% en el conjunto antiguo de 84 tareas | no disponible | Modelo alojado |

La model card senala que no se han comparado otros modelos abiertos de construccion aparte de Flywheel.

## Limitaciones y advertencias

- Una sola ejecucion por configuracion sobre tareas sinteticas del propio autor; no hay validacion de terceros.
- Areas debiles documentadas: sumas de area y longitud a partir de planos, y planificacion de camino critico en el conjunto de tareas antiguo (8/12 con runtime).
- Precision no medida sobre planos y dibujos presentados como imagen, aunque el modelo base acepta imagenes.
- El modelo solo declara soporte de ingles; no hay datos de rendimiento en otros idiomas.
- Las cifras de benchmark dependen en gran medida del runtime de Keystone; los pesos por si solos, en un cliente propio, se comportan como la columna de bucle de herramientas simple (81% en tareas frescas).
- La comparativa con Flywheel esta sesgada a favor de Keystone porque el runtime se ajusto sobre sus fallos, los ficheros tienen cuantizaciones distintas y Flywheel se ejecuto con el tokenizer base de Qwen.
- El resultado de 78/84 en el conjunto antiguo es una cota superior por el ajuste del runtime sobre esos fallos.
- Riesgo de alucinacion y errores aritmeticos: la model card recomienda verificar cualquier cifra antes de usarla en un proyecto real y advierte de que el modelo no constituye asesoramiento de ingenieria, legal ni contractual.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se documentan restricciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/constructelligence/Keystone-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Modelo comparable Flywheel construction 35B: https://huggingface.co/flywheel-ai/construction
- Pagina de resultados y transcripciones (ruta del repo): results/README.md
- Runtime y quick start MCP (ruta del repo): runtime/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
