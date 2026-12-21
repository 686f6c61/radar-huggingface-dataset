# constructelligence/Keystone-AEC-35B-GGUF

## Resumen

Keystone AEC 35B es un modelo de lenguaje de pesos abiertos especializado en el sector AEC (arquitectura, ingenieria y construccion), desarrollado por Constructelligence. Se distribuye como cuantizacion GGUF del modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, lo que permite ejecutarlo en una sola maquina con unos 20 GB de memoria de GPU o unificada.

El modelo esta orientado a tareas de estimacion de costes, planificacion (scheduling), contratos, control de costes, calculos civiles y lectura de archivos PDF, Excel, IFC y DXF. Su propuesta diferencial es que escribe y ejecuta codigo Python (herramienta `run_python`) para realizar los calculos en lugar de aproximarlos, con soporte de tool calling y de MCP (Model Context Protocol), lo que permite integrarlo en clientes como Claude Desktop o Cursor.

Su relevancia actual radica en que ofrece una alternativa local y privada (los archivos de proyecto no salen de la maquina) a modelos hosted de bajo coste, con un rendimiento reportado del 95% (80/84) en tareas expertas de construccion cuando se ejecuta con su runtime abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), modelo base Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (aprox. 35B) |
| Parametros activos | no disponible (el sufijo A3B del modelo base sugiere ~3B activos, sin dato explicito en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones derivadas de llama.cpp; la ficha no detalla los niveles exactos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

Keystone AEC 35B es una cuantizacion GGUF del modelo Qwen/Qwen3.6-35B-A3B, que emplea una arquitectura Mixture of Experts: de los aproximadamente 35.000 millones de parametros totales solo se activa una fraccion por token (el sufijo A3B indica unos 3.000 millones activos). Esta sparsity es la que permite que el modelo quepa en unos 20 GB de memoria de GPU o unificada pese a su tamano total.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se documenta la especializacion del modelo en el dominio AEC y el uso de un runtime propio (`runtime/`) que actua como proxy para reintentar respuestas cortadas a mitad de una llamada a herramienta, reparar imports que fallan y sacar al modelo de bucles de errores repetidos. Tambien se menciona el uso de `imatrix` (matriz de importancia) en el proceso de cuantizacion, segun las etiquetas del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, orientada al dominio de construccion.
- Razonamiento y calculo mediante ejecucion de codigo Python (`run_python`), en lugar de estimar cifras de memoria.
- Tool calling y function calling, con integracion via MCP para clientes como Claude Desktop y Cursor (repositorio `keystone-aec-mcp`).
- Razonamiento multi-paso: hasta 12 turnos por tarea con temperatura 0 en las evaluaciones reportadas.
- Lectura y analisis de archivos PDF (especificaciones, registros RFI, ordenes de cambio, notificaciones), Excel (auditorias de estimaciones), IFC (QA de modelos BIM) y DXF (planos de planta).
- Capacidades de vision: el modelo base acepta imagenes (anadiendo el archivo de vision), aunque la precision sobre planos y dibujos como imagenes no ha sido medida.
- Tareas de dominio: libros de costes (cost ledgers), certificaciones de pago (pay applications), movimiento de tierras (earthwork mass haul), calendarios de planificacion, nivelacion de ofertas (bid leveling), analisis de retrasos (delay analysis) y WIP/job cost.

## Casos de uso

- Estimacion de costes y libros de costes (cost ledgers): el modelo escribe y ejecuta Python para agregar partidas y totalizar en lugar de calcular de memoria; en las evaluaciones pasa de 0/12 en bucle de herramientas simple a 12/12 con el runtime, lo que indica que el flujo con ejecucion de codigo es el adecuado para este caso.
- Certificaciones de pago (pay applications): gestiona calculos de retenciones, porcentajes de avance y montos acumulados, con 12/12 en las tareas evaluadas; adecuado para automatizar la revision de solicitudes de pago en un flujo interno.
- Movimiento de tierras (earthwork mass haul): calcula volumenes y distancias de transporte; 12/12 en las tareas evaluadas, lo que lo hace util para comprobaciones rapidas de cubicaciones.
- Auditoria de estimaciones en Excel: lee libros de trabajo reales y extrae cifras o lista cambios (12/12 en tareas frescas de Excel), por lo que puede integrarse en revisiones de presupuestos antes de adjudicar.
- QA de modelos BIM en IFC: inspecciona modelos IFC y responde preguntas sobre elementos o cambios (11/12 en tareas frescas), util para validaciones previas a la coordinacion de disciplinas.
- Lectura de planos DXF: extrae informacion de planos de planta (10/12 en tareas frescas), adecuado como primera pasada de comprobacion de areas y longitudes, con verificacion humana posterior.
- Analisis de retrasos y planificacion (delay analysis, schedule calendars): 11/12 en ambas categorias con el runtime; puede apoyar la revision de calendarios y la identificacion de la ruta critica, aunque esta ultima es un area debil reconocida.
- Asistente conversacional para contratos y RFI: lee PDF de especificaciones, registros RFI y ordenes de cambio (12/12 en tareas frescas de PDF) y responde consultas en ingles sobre su contenido.
- Integracion en agentes locales via MCP: al exponerse como servidor MCP, puede conectarse a Claude Desktop o Cursor para consultar archivos de proyecto sin enviar datos a la nube.

## Benchmarks y rendimiento

ConstructBench, 84 tareas expertas frescas (seed 20261216), temperatura 0, hasta 12 turnos por tarea:

| Tipo de tarea | Bucle de herramientas simple | Con el runtime de Keystone |
|---|---|---|
| Cost ledgers | 0 / 12 | 12 / 12 |
| Pay applications | 12 / 12 | 12 / 12 |
| Earthwork mass haul | 12 / 12 | 12 / 12 |
| Schedule calendars | 11 / 12 | 11 / 12 |
| Bid leveling | 11 / 12 | 11 / 12 |
| Delay analysis | 10 / 12 | 11 / 12 |
| WIP / job cost | 12 / 12 | 11 / 12 |
| **Total** | **68 / 84 (81%)** | **80 / 84 (95%)** |

Comparativa con otro modelo abierto de construccion (mismas 84 tareas, ambos con el runtime de Keystone):

| Modelo | Correctas | Sin respuesta enviada |
|---|---|---|
| Keystone AEC 35B | 80 / 84 | 3 |
| Flywheel construction 35B (su archivo Q4_K_M) | 69 / 84 | 16 |

Comparativa con modelos hosted (conjunto antiguo de 84 tareas, seed 20261015):

| Modelo | Resultado |
|---|---|
| Keystone AEC 35B + runtime | 78 / 84 (93%) |
| DeepSeek Flash | 98% |
| Claude Haiku 5.5 | 100% |

Tareas de archivos (48 tareas frescas, 12 por tipo):

| Tipo de archivo | Keystone + runtime (frescas) | Tareas antiguas (antes del fix) | Modelo 4B (tareas antiguas) |
|---|---|---|---|
| PDF | 12 / 12 | 12 / 12 | 0 / 12 |
| Excel | 12 / 12 | 10 / 12 | 4 / 12 |
| IFC | 11 / 12 | 8 / 12 | 1 / 12 |
| DXF | 10 / 12 | 4 / 12 | 2 / 12 |
| **Total** | **45 / 48 (94%, IC 95% 83-98%)** | **34 / 48** | **7 / 48** |

Nota: la comparativa con Flywheel es favorable a Keystone porque el runtime se ajusto sobre fallos de Keystone, los archivos estan cuantizados de forma distinta, Flywheel se ejecuto con el tokenizador base de Qwen y las tareas son sinteticas del propio autor.

## Requisitos de hardware

- Memoria: aproximadamente 20 GB de GPU o memoria unificada para ejecutar el modelo cuantizado (dato de la model card).
- Tamano del repositorio: 18,6 GB, coherente con el requisito de memoria indicado.
- GPU recomendadas: no se especifican modelos concretos. Por el requisito de ~20 GB, encajan GPUs de 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, A5000, L40S) y, en ambito profesional, A100 o H100 con holgura.
- GPU de consumo: cabe en GPUs de 24 GB como la RTX 4090 o la RTX 3090; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas no detalladas en la ficha.
- Opciones de despliegue: llama.cpp (formato GGUF), clientes MCP como Claude Desktop y Cursor mediante `keystone-aec-mcp`, y el runtime propio (`runtime/`) como proxy. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (84 tareas frescas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 35B | ~35B totales (MoE) | no disponible | 80 / 84 con runtime; 68 / 84 sin runtime | Apache 2.0 | GGUF en Hugging Face |
| Flywheel construction 35B | ~35B (mismo base Qwen) | no disponible | 69 / 84 con runtime de Keystone | no disponible en la ficha | Q4_K_M en Hugging Face |
| DeepSeek Flash | no disponible | no disponible | 98% (conjunto antiguo de 84 tareas) | no disponible | hosted |
| Claude Haiku 5.5 | no disponible | no disponible | 100% (conjunto antiguo de 84 tareas) | no disponible | hosted |

## Limitaciones y advertencias

- Una sola ejecucion por configuracion sobre tareas sinteticas del propio benchmark de Constructelligence; no hay validacion de terceros.
- Areas mas debiles: sumas de areas y longitudes a partir de dibujos, y planificacion de ruta critica en el conjunto antiguo de tareas (8/12 con el runtime).
- Vision: el modelo base acepta imagenes, pero la precision sobre planos y dibujos como imagenes no se ha medido.
- El rendimiento de 95% (80/84) solo aplica si se ejecuta a traves del runtime de Keystone; los pesos solos, en un cliente propio, se comportan como la columna de bucle de herramientas simple (81%, 68/84).
- El runtime se ajusto sobre fallos del propio modelo, lo que favorece sus resultados frente a otros modelos comparados.
- Idioma: solo ingles; no se declara soporte multilingue.
- Los modelos hosted de bajo coste (DeepSeek Flash, Claude Haiku 5.5) superan al modelo en 5 y 7 puntos respectivamente en el conjunto antiguo de tareas; esa diferencia es el coste de ejecutar en local.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B.
- Riesgo de alucinacion en cifras si el modelo no ejecuta codigo; el diseno del modelo mitiga esto mediante `run_python`, por lo que conviene forzar el uso de la herramienta en produccion.
- La ficha no documenta la longitud de contexto, los niveles de cuantizacion disponibles ni el proceso de entrenamiento, lo que limita la evaluacion completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- MCP para Claude Desktop y Cursor: https://github.com/constructelligence-lab/keystone-aec-mcp
- Modelo comparable Flywheel construction 35B: https://huggingface.co/flywheel-ai/construction
