# constructelligence/Keystone-AEC-35B-GGUF

## Resumen

Keystone AEC 35B es un modelo de lenguaje de pesos abiertos especializado en el sector AEC (arquitectura, ingeniería y construcción), desarrollado por Constructelligence. Se distribuye como cuantización GGUF de Qwen/Qwen3.6-35B-A3B, un modelo base Mixture of Experts de ~35B parámetros totales (34.660.610.688 según metadatos del Hub) con unos 3B parámetros activos, y está afinado para tareas de presupuestación, planificación, contratos, control de costes y cálculos civiles.

Su rasgo diferencial es que combina el modelo con un runtime abierto que le permite ejecutar Python para hacer la aritmética en lugar de estimarla, y leer ficheros PDF, Excel, IFC y DXF. Según la model card, alcanza 80/84 (95%) en 84 tareas expertas de construcción con el runtime y 68/84 (81%) con un bucle de herramientas estándar, y 45/48 (94%) en tareas de lectura de ficheros. Todo el material de evaluación (semillas, transcripciones, comparativas) es público.

Con licencia Apache 2.0 y un peso de repositorio de 18,6 GB, está pensado para ejecutarse en local con unos 20 GB de VRAM o memoria unificada, lo que lo sitúa en el rango de una estación de trabajo con GPU de gama alta para consumo o una GPU de centro de datos pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen/Qwen3.6-35B-A3B; detalles internos del base no disponibles en la informacion proporcionada |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B segun la denominacion "35B-A3B" del modelo base (cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (tag `imatrix`); niveles concretos de cuantizacion no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura Mixture of Experts de ~35B parámetros totales y ~3B activos. Sobre esa base, Constructelligence aplica un ajuste específico para el dominio de construcción, con soporte de tool calling, ejecución de código Python y lectura de ficheros técnicos. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovación técnica destacable no está en la arquitectura del transformer, sino en el ecosistema que lo acompaña: un runtime proxy (carpeta `runtime/` del repositorio) que reintenta respuestas cortadas a mitad de una llamada a herramienta, repara imports fallidos y evita bucles de error, además de un servidor MCP (`keystone-aec-mcp`) que expone herramientas de manejo de ficheros a clientes como Claude Desktop o Cursor. El autor advierte explícitamente de que la puntuación de 95% corresponde al modelo ejecutado a través de ese runtime; los pesos por sí solos, en un cliente propio, se comportan como la columna de bucle de herramientas estándar (81%).

## Capacidades

- Generación de texto conversacional orientada a gestión de obra y oficina técnica.
- Presupuestación, estimación de costes, control de costes y elaboración de libros de costes (cost ledgers).
- Certificaciones de obra (pay applications), nivelación de ofertas (bid leveling) y análisis de retrasos.
- Planificación y calendarios de obra, incluido movimiento de tierras (earthwork mass haul).
- Análisis de WIP y costes de proyecto.
- Cálculos civiles y aritmética fiable mediante ejecución de Python (`run_python`) hasta 12 turnos por tarea.
- Lectura de ficheros PDF, Excel, IFC (BIM) y DXF (planos).
- Soporte de tool calling / function calling y de agentes con razonamiento de varios pasos.
- Integración con MCP para clientes de escritorio.
- Idioma: ingles únicamente.

## Casos de uso

- Presupuestación automatizada: el modelo genera y ejecuta scripts de Python para calcular partidas y totales a partir de un pliego en PDF o de un libro de estimación en Excel, evitando errores de aritmética manual.
- Auditoría de estimaciones: carga un workbook de Excel y comprueba totales, partidas y coherencias; en las pruebas del autor resolvió 12/12 tareas de auditoría.
- Control de costes y WIP: procesa libros de costes y certificaciones de obra para cuadrar importes y detectar desviaciones, un caso donde el runtime aporta la mayor mejora (de 0/12 a 12/12 según la model card).
- QA de modelos BIM (IFC): inspecciona un modelo IFC y responde consultas de cambios, conteos y comprobaciones; obtuvo 11/12 en tareas de este tipo.
- Lectura de planos DXF: extrae superficies, longitudes y conteos (por ejemplo, clasificaciones de resistencia al fuego) desde dibujos de planta; 10/12 en las pruebas del autor.
- Análisis de retrasos y nivelación de ofertas: compara calendarios y ofertas de contratistas mediante tool calling, con capacidad de razonamiento en varios pasos.
- Asistente privado en entorno MCP: desplegado sobre Claude Desktop o Cursor con `keystone-aec-mcp`, permite consultar los ficheros de proyecto sin que salgan de la máquina, un requisito habitual en expedientes contractuales.

## Benchmarks y rendimiento

Tareas expertas de ConstructBench (84 tareas frescas, semilla 20261216, temperatura 0, hasta 12 turnos):

| Tipo de tarea | Bucle de herramientas estandar | Con runtime de Keystone |
|---|---|---|
| Libros de costes (cost ledgers) | 0 / 12 | 12 / 12 |
| Certificaciones de obra | 12 / 12 | 12 / 12 |
| Movimiento de tierras | 12 / 12 | 12 / 12 |
| Calendarios de planificacion | 11 / 12 | 11 / 12 |
| Nivelacion de ofertas | 11 / 12 | 11 / 12 |
| Analisis de retrasos | 10 / 12 | 11 / 12 |
| WIP / coste de proyecto | 12 / 12 | 11 / 12 |
| **Total** | **68 / 84 (81%)** | **80 / 84 (95%)** |

Comparativa con otro modelo abierto de construccion (mismas 84 tareas, ambos con el runtime de Keystone):

| Modelo | Correctas | Sin respuesta enviada |
|---|---|---|
| Keystone AEC 35B | 80 / 84 | 3 |
| Flywheel construction 35B (fichero Q4_K_M) | 69 / 84 | 16 |

Segun el autor, Keystone resolvió en solitario 14 tareas que Flywheel no resolvió, y Flywheel resolvió 3 que Keystone no resolvió (McNemar p = 0,013). El autor advierte de que el runtime se ajustó sobre fallos de Keystone, los ficheros tienen cuantizaciones distintas y las tareas son sintéticas y propias.

Comparativa con modelos alojados (conjunto antiguo de 84 tareas, semilla 20261015):

| Modelo | Correctas |
|---|---|
| Claude Haiku 5.5 | 100% |
| DeepSeek Flash | 98% |
| Keystone AEC 35B | 93% (78 / 84) |

El autor indica que estos modelos alojados eran de gama baja y que no se volvieron a ejecutar sobre la semilla nueva; además, el runtime se ajustó con fallos de este conjunto, por lo que el 78 debe tratarse como cota superior.

Tareas de ficheros (PDF, Excel, IFC, DXF; 48 tareas frescas):

| Tipo de fichero | Keystone + runtime (frescas) | Tareas anteriores antes del arreglo | Modelo 4B, tareas anteriores |
|---|---|---|---|
| PDF | 12 / 12 | 12 / 12 | 0 / 12 |
| Excel | 12 / 12 | 10 / 12 | 4 / 12 |
| IFC | 11 / 12 | 8 / 12 | 1 / 12 |
| DXF | 10 / 12 | 4 / 12 | 2 / 12 |
| **Total** | **45 / 48 (94%, IC 95% 83-98%)** | **34 / 48** | **7 / 48** |

## Requisitos de hardware

- El autor indica que el modelo funciona en una sola maquina con unos 20 GB de GPU o memoria unificada.
- El repositorio GGUF ocupa 18,6 GB, por lo que la cuantizacion publicada cabe en GPUs de 24 GB (RTX 4090, RTX 3090, L4 de 24 GB) y en sistemas con memoria unificada de 24 GB o mas (Apple Silicon de gama alta).
- GPU de centro de datos: cabe holgadamente en A100 40/80 GB y H100; tambien en A10G/L40S de 24 GB.
- Opciones de despliegue: llama.cpp (libreria nativa del repositorio) y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` del Hub indica compatibilidad con inference endpoints. El autor proporciona ademas un runtime proxy y un servidor MCP.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para el modelo base de 35B en precision completa (no esta versión GGUF) haria falta mucho mas VRAM; la distribucion publicada es exclusivamente cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tareas propias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 35B (GGUF) | ~35B totales, ~3B activos | No disponible | 80/84 (95%) con runtime; 68/84 sin el | Apache 2.0 | Hugging Face (GGUF) |
| Flywheel construction 35B | ~35B (misma base Qwen3.6-35B-A3B) | No disponible | 69/84 (82%) con runtime de Keystone; 16 sin respuesta | No disponible | Hugging Face (Q4_K_M) |
| Qwen3.6-35B-A3B (base) | ~35B totales, ~3B activos | No disponible | No medido en tareas de construccion | Segun modelo base (no disponible) | Hugging Face |
| Modelo 4B de referencia del autor | ~4B | No disponible | 7/48 en tareas de ficheros (tareas anteriores) | No disponible | No disponible |

Advertencia del autor sobre la comparativa con Flywheel: los modelos usan cuantizaciones diferentes, Flywheel se ejecuto con el tokenizador base de Qwen y las tareas son sinteticas de Constructelligence; el autor afirma no conocer otros modelos abiertos de construccion comparados.

## Limitaciones y advertencias

- Version v0.1 preview: cambios de comportamiento y de resultados esperables en futuras iteraciones.
- El 95% reportado depende del runtime incluido; sin el, en un cliente propio, el rendimiento equivale al 81%. No presentar la cifra de 95% como resultado de los pesos en solitario.
- Las tareas de benchmark son sinteticas y generadas por Constructelligence; la comparativa con Flywheel favorece a Keystone porque el runtime se ajusto sobre sus propios fallos.
- Idiomas: solo ingles. No se documenta soporte de castellano.
- No se documenta la longitud de contexto; no asumir ventanas largas sin verificar en el fichero GGUF.
- Riesgo de alucinacion: la mitigacion del autor es delegar el calculo a Python, pero las respuestas de conteo o interpretacion de planos DXF fallaron en 2 de 12 tareas; conviene validar extracciones de area, longitud y conteos.
- Los fallos en tareas de ficheros del conjunto nuevo fueron respuestas incorrectas (sumas de areas y longitudes, un conteo de resistencia al fuego), no ausencias.
- Los resultados con modelos alojados corresponden a gamas bajas y conjuntos antiguos; no extrapolar a modelos frontera actuales.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero conviene revisar las condiciones del modelo base Qwen.
- Al leer ficheros de empresa con datos sensibles, el modelo es local y privado por diseno; el envio de ficheros a clientes MCP externos (Claude Desktop, Cursor) reintroduce exposicion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Pagina de resultados y transcripciones: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Dataset de evaluacion ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Servidor MCP keystone-aec-mcp: https://github.com/constructelligence-lab/keystone-aec-mcp
- Documentacion del runtime y arranque rapido MCP: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/runtime/README.md
- Modelo comparado Flywheel construction 35B: https://huggingface.co/flywheel-ai/construction
- Modelo base Qwen/Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
