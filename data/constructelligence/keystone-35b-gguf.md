# constructelligence/Keystone-35B-GGUF

## Resumen

Keystone AEC 35B es un modelo de pesos abiertos especializado en el sector de la construccion (AEC: arquitectura, ingenieria y construccion), derivado de Qwen/Qwen3.6-35B-A3B mediante cuantizacion y ajuste de comportamiento. Lo desarrolla Constructelligence y se distribuye en formato GGUF bajo licencia Apache 2.0. Su objetivo es cubrir tareas de estimacion de costes, planificacion, contratos, control de costes y calculos civiles, incluyendo la lectura de ficheros PDF, Excel, IFC (BIM) y DXF (planos).

La propuesta diferencial del modelo es que escribe y ejecuta codigo Python a traves de una herramienta (`run_python`) en lugar de realizar aritmetica de forma especulativa, y opera mediante un bucle de tool calling potenciado por un runtime propio (un proxy ligero en `runtime/`). Segun la model card, alcanza 80/84 (95 %) en un conjunto de 84 tareas expertas de construccion ejecutado a traves del runtime, y 68/84 (81 %) con un bucle de herramientas simple. Pesos de 34.660.610.688 parametros, tamanos de repositorio de 18,6 GB y ejecucion local en aproximadamente 20 GB de VRAM o memoria unificada.

Es relevante ahora porque demuestra que un modelo abierto de tamano medio, ejecutable en una sola maquina, puede competir en tareas verticales concretas con modelos hospedados de bajo coste, manteniendo los ficheros de proyecto en local y publicando trasncripciones y semillas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.6-35B-A3B (modelo base MoE segun la informacion disponible); no se detalla la arquitectura interna en la ficha |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion tipo imatrix (el repo contiene una cuantizacion publicada; no se enumeran variantes Q4/Q5/Q8 en la informacion proporcionada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de Qwen/Qwen3.6-35B-A3B (relacion `quantized` respecto al base model). La model card no detalla la arquitectura interna del modelo base, por lo que no consta si se trata de un transformer denso o de mezcla de expertos, ni el numero de parametros activos. La cuantizacion publicada emplea en su tag `imatrix` y el formato GGUF, orientado a ejecucion en llama.cpp.

Respecto al entrenamiento y ajuste, la informacion disponible indica un proceso de especializacion vertical en construccion, acompanado de un runtime especifico (`runtime/`) que actua como proxy: reintenta respuestas cortadas a mitad de una llamada a herramienta, repara importaciones fallidas y saca al modelo de bucles de error. El propio autor advierte de que este runtime se ajusto sobre los fallos del modelo en los conjuntos de evaluacion, por lo que las cifras obtenidas a traves del runtime son un limite superior. No se han publicado el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o ajuste por refuerzo.

## Capacidades

- Generacion de texto conversacional orientada a dominios de construccion: presupuestos, estimaciones, certificaciones de pago y control de costes.
- Ejecucion de codigo Python mediante la herramienta `run_python` para realizar calculos aritmeticos de forma verificable.
- Tool calling y function calling, con un bucle de hasta 12 turnos por tarea en las evaluaciones.
- Lectura y procesamiento de ficheros PDF (pliegos, RFI, ordenes de cambio), Excel (auditorias de presupuestos), IFC (control de calidad de modelos BIM) y DXF (planos de planta).
- Razonamiento multi-paso en tareas de gestion de obra: calendarios de obra, trazabilidad de movimientos de tierras, analisis de retrasos y nivelacion de ofertas.
- Integracion con clientes MCP mediante el servidor `keystone-aec-mcp` para Claude Desktop y Cursor.
- Capacidad multilingue: solo ingles segun el metadato de idiomas.

## Casos de uso

- Estimacion de costes y presupuestos: el modelo lee las unidades de obra y genera el libro de costes ejecutando Python para los totales, evitando errores de suma manual.
- Certificaciones de pago: procesa los importes ejecutados y produce la certificacion estructurada; en las evaluaciones resuelve 12/12 tareas de este tipo.
- Auditoria de libros de presupuesto en Excel: abre el libro, audita partidas y devuelve cifras o listas de cambios (12/12 en tareas de tipo Excel).
- Movimiento de tierras y calculos civiles: calcula volumentes y trazabilidad de mass haul mediante codigo ejecutado, no estimaciones aproximadas.
- Control de calendarios de obra y camino critico: genera y valida calendarios de proyecto y analiza retrasos frente a un plan base.
- Nivelacion de ofertas (bid leveling): compara multiples ofertas de proveedoores de forma estructurada y consistente.
- Control de calidad de modelos BIM: recorre un fichero IFC y detecta cambios o inconsistencias (11/12 en tareas IFC).
- Lectura de planos DXF: extrae superficies, longitudes y recuentos a partir de dibujos de planta.
- Automatizacion mediante MCP: integrado en Claude Desktop o Cursor para consultar documentacion de proyecto sin salir del flujo de trabajo del ingeniero.

## Benchmarks y rendimiento

Los resultados son propios de Constructelligence sobre ConstructBench, con una ejecucion por configuracion, temperatura 0 y hasta 12 turnos por tarea.

### 84 tareas nuevas (semilla 20261216)

| Tipo de tarea | Bucle simple de herramientas | Con el runtime de Keystone |
|---|---|---|
| Libros de costes | 0 / 12 | 12 / 12 |
| Certificaciones de pago | 12 / 12 | 12 / 12 |
| Movimiento de tierras | 12 / 12 | 12 / 12 |
| Calendarios de obra | 11 / 12 | 11 / 12 |
| Nivelacion de ofertas | 11 / 12 | 11 / 12 |
| Analisis de retrasos | 10 / 12 | 11 / 12 |
| WIP / coste de obra | 12 / 12 | 11 / 12 |
| **Total** | **68 / 84 (81 %)** | **80 / 84 (95 %)** |

### Comparativa con otro modelo abierto de construccion (mismas 84 tareas)

| Modelo, ambos con el runtime de Keystone | Correctas | Sin respuesta enviada |
|---|---|---|
| Keystone AEC 35B | 80 / 84 | 3 |
| Flywheel construction 35B (fichero Q4_K_M) | 69 / 84 | 16 |

Keystone resolvio en solitario 14 tareas que Flywheel no resolvio, y Flywheel 3 que Keystone no resolvio (McNemar p = 0,013). El propio autor advierte de sesgos: el runtime se ajusto sobre fallos de Keystone, los ficheros tienen cuantizaciones distintas, Flywheel se ejecuto con el tokenizador base de Qwen y las tareas son sinteticas del propio fabricante.

### Comparativa con modelos hospedados (conjunto antiguo de 84 tareas, semilla 20261015)

| Modelo | Correctas |
|---|---|
| Keystone AEC 35B | 78 / 84 (93 %) |
| DeepSeek Flash | 98 / 84 (98 %) |
| Claude Haiku 5.5 | 84 / 84 (100 %) |

La brecha es de aproximadamente 5 puntos frente a DeepSeek Flash y 7 frente a Claude Haiku 5.5; el autor senala que el runtime se ajusto sobre los fallos de este conjunto, por lo que el 78 debe tratarse como limite superior, y que los modelos hospedados eran de gama baja y no se volvieron a ejecutar sobre la semilla nueva.

### Ficheros: PDF, Excel, IFC y DXF (48 tareas nuevas)

| Tipo de fichero | Keystone AEC 35B + runtime, tareas nuevas | Tareas anteriores, antes de la correccion de acceso a ficheros | Modelo pequeno 4B, tareas anteriores |
|---|---|---|---|
| PDF (pliegos, registros RFI, ordenes de cambio, notificaciones) | 12 / 12 | 12 / 12 | 0 / 12 |
| Excel (auditorias de presupuesto) | 12 / 12 | 10 / 12 | 4 / 12 |
| IFC (control de calidad de BIM) | 11 / 12 | 8 / 12 | 1 / 12 |
| DXF (planos de planta) | 10 / 12 | 4 / 12 | 2 / 12 |
| **Total** | **45 / 48** (94 %, IC 95 % 83-98 %) | **34 / 48** | **7 / 48** |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 20 GB segun la model card, para la cuantizacion publicada.
- GPU recomendadas: no se enumeran modelos concretos en la informacion disponible; el autor indica ejecucion en una sola maquina con unos 20 GB de GPU o memoria unificada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; cabria en GPU de consumo de 24 GB, aunque el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (formato GGUF), clientes MCP como Claude Desktop y Cursor mediante `keystone-aec-mcp`, y el runtime propio incluido en el repositorio. No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible; las evaluaciones limitan a 12 turnos por tarea con temperatura 0, sin cifras publicadas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en ConstructBench (84 tareas nuevas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 35B | 34.660.610.688 | no disponible | 80 / 84 con runtime; 68 / 84 en bucle simple | Apache 2.0 | GGUF en Hugging Face |
| Flywheel construction 35B | no disponible (mismo base Qwen/Qwen3.6-35B-A3B) | no disponible | 69 / 84 con el runtime de Keystone | no disponible | fichero Q4_K_M en Hugging Face |
| DeepSeek Flash (hospedado) | no disponible | no disponible | 98 / 84 en el conjunto antiguo (98 %) | propietaria | API |
| Claude Haiku 5.5 (hospedado) | no disponible | no disponible | 84 / 84 en el conjunto antiguo (100 %) | propietaria | API |

Otras alternativas abiertas de la misma categoria no se han comparado segun la informacion disponible.

## Limitaciones y advertencias

- Sesgo de evaluacion: el runtime se ajusto sobre los conjuntos de fallos del propio modelo, por lo que las cifras con runtime son un limite superior; el resultado mas limpio es el de 84 tareas nuevas.
- Un unico ejecucion por configuracion, con temperatura 0 y tareas sinteticas generadas por el mismo fabricante. No hay evaluacion sobre datos reales de proyectos.
- La correccion de acceso a ficheros del runtime se desarrollo despues de los 48 fallos anteriores; al repetir esas tareas se obtuvo 48/48, cifra que el autor descarta por no ser independiente.
- Tres errores en las tareas de ficheros fueron respuestas incorrectas (sumas de area y longitud a partir de planos, y un recuento de resistencia al fuego), no ausencias de respuesta.
- Solo ingles como idioma soportado: no hay soporte de castellano declarado.
- El rendimiento en tareas generalistas (no de construccion) no esta evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: mitigado parcialmente mediante ejecucion de Python, pero sin garantias formales.
- Licencia Apache 2.0: permite uso comercial sin royalties, con obligacion de conservar avisos de licencia y patente.
- El modelo se presenta como version v0.1 preview, sin proceso documentado de estabilidad ni de soporte a largo plazo.
- Restricciones de hardware: requiere unos 20 GB de memoria para inferencia, lo que excluye la mayoria de portatiles sin GPU dedicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pagina de resultados y transcripciones: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Servidor MCP: https://github.com/constructelligence-lab/keystone-aec-mcp
- Modelo comparable Flywheel: https://huggingface.co/flywheel-ai/construction
