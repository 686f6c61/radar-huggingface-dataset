# constructelligence/Keystone-AEC-35B-GGUF

## Resumen

Keystone AEC 35B (v0.1 preview) es un modelo de pesos abiertos orientado al sector de arquitectura, ingenieria y construccion (AEC), desarrollado por Constructelligence. Se trata de una cuantizacion en formato GGUF del modelo base Qwen/Qwen3.6-35B-A3B, afinada para tareas de estimacion de costes, planificacion, contratos, control de costes, calculos civiles y lectura de documentos tecnicos como PDF, Excel, IFC y DXF.

El modelo esta disenado para ejecutarse en local con aproximadamente 20 GB de memoria GPU o unificada, lo que permite mantener la confidencialidad de los archivos de proyecto. Su propuesta diferencial es que escribe y ejecuta codigo Python para realizar los calculos aritmeticos en lugar de estimarlos directamente, lo que reduce errores numericos en tareas de presupuestacion y mediciones.

Con 34.660.610.688 parametros totales y una arquitectura MoE (A3B indica 3 mil millones de parametros activos), el modelo se distribuye bajo licencia Apache 2.0 y esta disponible en el Hub de Hugging Face con 4.191 descargas. La version actual es una vista previa (v0.1) con resultados publicados en el benchmark propio ConstructBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.6-35B-A3B) |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (archivo Q4_K_M mencionado en comparativas; cuantizaciones adicionales no detalladas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 34,7 mil millones de parametros totales y unos 3 mil millones activos por token. Sobre esta base, Constructelligence ha realizado un ajuste especifico para el dominio AEC, incorporando capacidades de lectura de archivos tecnicos (PDF, Excel, IFC, DXF) y ejecucion de codigo Python mediante la herramienta `run_python`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un "runtime" propietario (un proxy ligero) que reintenta respuestas cortadas a mitad de una llamada a herramienta, repara importaciones fallidas y evita bucles de errores repetidos. Este runtime mejora los resultados del modelo en tareas de ledger de costes, pero los pesos por si solos, en un cliente propio, se comportan como la columna "plain tool loop" de los benchmarks.

## Capacidades

- Generacion de texto tecnico en el dominio de construccion y gestion de proyectos.
- Razonamiento y calculo mediante ejecucion de codigo Python (`run_python`) en lugar de aritmetica directa.
- Lectura y extraccion de datos de archivos PDF (especificaciones, registros de RFI, ordenes de cambio, notificaciones).
- Lectura y auditoria de hojas de calculo Excel (auditorias de presupuestos).
- Lectura de modelos BIM en formato IFC para control de calidad de modelos.
- Lectura de planos en formato DXF (plantas de distribucion).
- Soporte de tool calling / function calling mediante el bucle de herramientas y el runtime de Keystone.
- Ejecucion de tareas multi-paso con hasta 12 turnos por tarea.
- Capacidad de vision heredada del modelo base (acepta imagenes si se anade el archivo de vision), aunque la precision en planos como imagenes no ha sido medida.
- Soporte multilingue limitado al ingles segun los metadatos del modelo.

## Casos de uso

- **Estimacion de costes y presupuestos**: el modelo puede leer hojas de calculo Excel y ejecutar Python para sumar partidas, aplicar precios unitarios y generar ledgers de costes. En las pruebas propias obtuvo 12/12 en tareas de cost ledgers con el runtime.
- **Auditoria de certificaciones de pago (pay applications)**: puede revisar solicitudes de pago de subcontratistas, verificar importes y detectar discrepancias, con 12/12 en las tareas evaluadas.
- **Analisis de movimiento de tierras (earthwork mass haul)**: calcula volumenes y distancias de transporte a partir de datos de proyecto, con 12/12 en las pruebas.
- **Nivelacion de ofertas (bid leveling)**: compara ofertas de contratistas, normaliza partidas y senala diferencias, con 11/12 en las pruebas.
- **Analisis de retrasos (delay analysis)**: evalua cronogramas y documentacion de obra para identificar causas de retraso, con 11/12 en las pruebas.
- **Control de costes WIP y job cost**: concilia costes incurridos y trabajo en curso, con 11/12 en las pruebas.
- **Revision de modelos BIM (IFC)**: realiza control de calidad sobre modelos IFC, detectando cambios y extrayendo metricas, con 11/12 en tareas de archivo IFC.
- **Lectura de planos DXF**: extrae areas, longitudes y conteos de elementos desde planos de distribucion, con 10/12 en tareas DXF.
- **Gestion de contratos y documentacion**: procesa especificaciones, ordenes de cambio y notificaciones en PDF para responder consultas o generar resumentes.
- **Asistente local con privacidad de proyecto**: al ejecutarse en una sola maquina con ~20 GB de memoria, los archivos de proyecto no salen del entorno local, adecuado para despachos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en ConstructBench (84 tareas expertas frescas, seed 20261216, temperatura 0, hasta 12 turnos):

| Tipo de tarea | Plain tool loop | Con runtime de Keystone |
|---|---|---|
| Cost ledgers | 0 / 12 | 12 / 12 |
| Pay applications | 12 / 12 | 12 / 12 |
| Earthwork mass haul | 12 / 12 | 12 / 12 |
| Schedule calendars | 11 / 12 | 11 / 12 |
| Bid leveling | 11 / 12 | 11 / 12 |
| Delay analysis | 10 / 12 | 11 / 12 |
| WIP / job cost | 12 / 12 | 11 / 12 |
| **Total** | **68 / 84 (81%)** | **80 / 84 (95%)** |

Comparativa con otro modelo abierto de construccion (mismas 84 tareas frescas, ambos con runtime de Keystone):

| Modelo | Correctas | Sin respuesta enviada |
|---|---|---|
| Keystone AEC 35B | 80 / 84 | 3 |
| Flywheel construction 35B (Q4_K_M) | 69 / 84 | 16 |

Comparativa con modelos alojados (conjunto antiguo de 84 tareas, seed 20261015):

| Modelo | Resultado |
|---|---|
| Keystone AEC 35B | 78 / 84 (93%) |
| DeepSeek Flash | 98% |
| Claude Haiku 5.5 | 100% |

Tareas de archivo (48 tareas frescas, 12 por tipo):

| Tipo de archivo | Keystone + runtime (frescas) | Tareas anteriores (antes del fix) | Modelo 4B (anteriores) |
|---|---|---|---|
| PDF | 12 / 12 | 12 / 12 | 0 / 12 |
| Excel | 12 / 12 | 10 / 12 | 4 / 12 |
| IFC | 11 / 12 | 8 / 12 | 1 / 12 |
| DXF | 10 / 12 | 4 / 12 | 2 / 12 |
| **Total** | **45 / 48 (94%, IC 95%: 83-98%)** | **34 / 48** | **7 / 48** |

Advertencias del autor: los resultados son de una sola ejecucion por configuracion, sobre tareas sinteticas del propio benchmark de Constructelligence, sin validacion de terceros. El runtime fue ajustado sobre fallos de Keystone, lo que favorece a este modelo en la comparativa. Flywheel se ejecuto con el tokenizador base de Qwen y con cuantizacion diferente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB de GPU o memoria unificada para el archivo GGUF distribuido (tamano del repo: 18,6 GB).
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con 20 GB o mas de VRAM (por ejemplo, A100, H100, RTX 4090 de 24 GB) o sistemas con memoria unificada de 20 GB o mas (Apple Silicon de gama alta).
- Cabe en GPU de consumo: si, en GPUs con al menos 20 GB de VRAM, como la RTX 4090 (24 GB).
- Opciones de despliegue: llama.cpp (requiere una version reciente), Ollama y cualquier runtime compatible con GGUF. El autor proporciona un runtime propio (`runtime/`) y herramientas MCP para Claude Desktop y Cursor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ConstructBench, 84 tareas frescas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 35B | ~34,7B (MoE, ~3B activos) | no disponible | 80 / 84 (95%) con runtime; 68 / 84 (81%) sin runtime | Apache 2.0 | Hugging Face (GGUF) |
| Flywheel construction 35B | ~35B (mismo base Qwen) | no disponible | 69 / 84 con runtime de Keystone | no disponible en la informacion | Hugging Face |
| DeepSeek Flash (alojado) | no disponible | no disponible | 98% en conjunto antiguo de 84 tareas | no disponible | API alojada |
| Claude Haiku 5.5 (alojado) | no disponible | no disponible | 100% en conjunto antiguo de 84 tareas | no disponible | API alojada |

Nota: la comparativa con modelos alojados corresponde a un conjunto de tareas distinto (seed 20261015) y no se re-ejecutaron sobre el conjunto fresco.

## Limitaciones y advertencias

- Una sola ejecucion por configuracion en tareas sinteticas del benchmark propio; sin validacion de terceros.
- Areas debiles conocidas: sumas de areas y longitudes a partir de planos, y planificacion de ruta critica en el conjunto antiguo (8/12 con runtime).
- Precision en imagenes (planos como fotografias) no medida, aunque el modelo base acepta imagenes.
- El runtime de Keystone fue ajustado sobre fallos del propio modelo, por lo que los resultados con runtime pueden ser optimistas.
- Idioma: solo ingles segun los metadatos; no se garantiza rendimiento en castellano.
- Riesgo de alucinacion en cifras: el autor recomienda verificar cualquier numero antes de usarlo en un proyecto real; el modelo no constituye asesoramiento de ingenieria, legal ni contractual.
- La version es una vista previa (v0.1); pueden producirse cambios en pesos, runtime y comportamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen y el runtime propio deben revisarse por separado para confirmar compatibilidad.
- No se dispone de informacion sobre longitud de contexto maxima, lo que limita la planificacion de tareas con documentos muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Modelo Flywheel construction 35B (comparativa): https://huggingface.co/flywheel-ai/construction
- llama.cpp: https://github.com/ggml-org/llama.cpp
