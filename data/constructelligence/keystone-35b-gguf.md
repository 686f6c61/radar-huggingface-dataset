# constructelligence/Keystone-35B-GGUF

## Resumen

Keystone AEC 35B (v0.1 preview) es un modelo de lenguaje de pesos abiertos especializado en el sector de la construccion, desarrollado por Constructelligence. Se distribuye como cuantizacion GGUF de su modelo base Qwen/Qwen3.6-35B-A3B y esta orientado a tareas de estimacion de costes, planificacion (scheduling), contratos, control de costes y calculos de obra civil, incluyendo la lectura de archivos PDF, Excel, IFC y DXF.

El modelo destaca por su enfoque en ejecucion de codigo como herramienta: en lugar de calcular de memoria, escribe y ejecuta Python para realizar la aritmetica. Segun la model card, obtiene un 95% (80/84) en tareas expertas de construccion cuando se ejecuta a traves de su runtime abierto, frente al 81% (68/84) con un bucle de herramientas estandar. Esta pensado para ejecutarse en una sola maquina con aproximadamente 20 GB de GPU o memoria unificada, manteniendo los archivos de proyecto en local.

Con licencia Apache 2.0, soporte de tool calling y MCP, y un tamano de 34.660.610.688 parametros totales, es relevante ahora como alternativa open-weight y privada frente a modelos hospedados de bajo coste en tareas especializadas de AEC (arquitectura, ingenieria y construccion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.6-35B-A3B; la model card no detalla la arquitectura) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion del modelo base; niveles especificos no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo ni los datos de entrenamiento. Se sabe que es una cuantizacion GGUF del modelo base Qwen/Qwen3.6-35B-A3B, con relacion "quantized", y que el repo pesa 18,6 GB. El tag "imatrix" sugiere que la cuantizacion se realizo con informacion de matriz de importancia (imatrix), tecnica habitual para preservar calidad en cuantizaciones GGUF de llama.cpp.

La model card no especifica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacada en la model card es el uso de ejecucion de codigo (herramienta `run_python`) para realizar calculos en lugar de "adivinar" aritmetica, junto con un runtime abierto que reintenta respuestas cortadas a mitad de una llamada a herramienta, repara imports fallidos y saca al modelo de bucles de errores repetidos.

## Capacidades

- Generacion de texto conversacional orientada al dominio de construccion (AEC).
- Ejecucion de codigo: escribe y ejecuta Python (`run_python`) para realizar calculos aritmeticos.
- Soporte de tool calling y function calling.
- Soporte de MCP (Model Context Protocol) para clientes como Claude Desktop y Cursor.
- Lectura de archivos PDF, Excel, IFC y DXF: la model card reporta 45/48 en tareas frescas con archivos reales.
- Razonamiento multi-paso con hasta 12 turnos por tarea y envio de respuesta estructurada.
- Capacidades de vision: el modelo base acepta imagenes (anadiendo el archivo de vision), pero la precision en planos y dibujos como imagenes no se ha medido.
- Capacidades multilingues: solo ingles (`en`) segun los metadatos.

## Casos de uso

- Estimacion de costes y quantity surveying: el modelo puede auditar libros de estimacion en Excel y calcular partidas ejecutando Python, evitando errores aritmeticos de memoria. La model card reporta 12/12 en tareas de auditoria de estimaciones con el runtime.
- Gestion de costes y WIP / job cost: puede procesar registros de costes (cost ledgers) y libros de obra, con 12/12 en tareas de cost ledgers usando el runtime frente a 0/12 sin el.
- Planificacion y calendarios de obra: genera y valida calendarios de proyecto, con 11/12 en tareas de schedule calendars.
- Analisis de retrasos (delay analysis): evalua reclamaciones y retrasos en proyectos, con 11/12 en tareas de delay analysis con runtime.
- Bid leveling (nivelacion de ofertas): compara y normaliza ofertas de licitacion, con 11/12 en tareas de bid leveling.
- Movimiento de tierras (earthwork mass haul): calcula volumentes y transporte de tierras, con 12/12 en tareas de earthwork mass haul.
- Revision de modelos BIM (IFC): el modelo lee archivos IFC y responde preguntas de QA sobre el modelo, con 11/12 en tareas IFC.
- Lectura de planos DXF: extrae datos de dibujos de plantas, con 10/12 en tareas DXF.
- Atencion y consulta sobre especificaciones y RFI: lee PDFs de especificaciones, registros de RFI, ordenes de cambio y notificaciones, con 12/12 en tareas PDF.
- Integracion en clientes MCP: mediante el servidor keystone-aec-mcp, se puede usar en Claude Desktop, Cursor y otros clientes MCP para herramientas de archivo de una linea.

## Benchmarks y rendimiento

La model card reporta resultados en ConstructBench (benchmark propio de Constructelligence, tareas sinteticas). Todos los resultados son de una sola ejecucion por configuracion, temperatura 0, hasta 12 turnos por tarea.

### 84 tareas frescas (seed 20261216)

| Tipo de tarea | Bucle de herramientas estandar | Con runtime de Keystone |
|---|---|---|
| Cost ledgers | 0 / 12 | 12 / 12 |
| Pay applications | 12 / 12 | 12 / 12 |
| Earthwork mass haul | 12 / 12 | 12 / 12 |
| Schedule calendars | 11 / 12 | 11 / 12 |
| Bid leveling | 11 / 12 | 11 / 12 |
| Delay analysis | 10 / 12 | 11 / 12 |
| WIP / job cost | 12 / 12 | 11 / 12 |
| Total | 68 / 84 (81%) | 80 / 84 (95%) |

### Comparativa con otro modelo abierto de construccion (mismas 84 tareas frescas, ambos con runtime de Keystone)

| Modelo | Correctas | Sin respuesta enviada |
|---|---|---|
| Keystone AEC 35B | 80 / 84 | 3 |
| Flywheel construction 35B (archivo Q4_K_M) | 69 / 84 | 16 |

Keystone resolvio en solitario 14 tareas y Flywheel 3 (McNemar p = 0,013). La model card advierte de que el runtime se ajusto sobre fallos propios de Keystone, los archivos tienen cuantizaciones distintas, Flywheel se ejecuto con el tokenizador base de Qwen y las tareas son sinteticas propias.

### Comparativa con modelos hospedados (conjunto antiguo de 84 tareas, seed 20261015)

| Modelo | Resultado |
|---|---|
| Keystone AEC 35B | 78 / 84 (93%) |
| DeepSeek Flash | 98% |
| Claude Haiku 5.5 | 100% |

La model card indica que los modelos hospedados son de gama baja y que la brecha es de unos 5 puntos frente a DeepSeek Flash y 7 frente a Claude Haiku 5.5. El runtime se ajusto sobre fallos de este conjunto, por lo que el 78 se considera cota superior.

### Archivos: PDF, Excel, IFC, DXF (48 tareas frescas)

| Tipo de archivo | Keystone + runtime, tareas frescas | Tareas anteriores, antes del fix de acceso a archivos | Modelo pequeno 4B, tareas anteriores |
|---|---|---|---|
| PDF | 12 / 12 | 12 / 12 | 0 / 12 |
| Excel | 12 / 12 | 10 / 12 | 4 / 12 |
| IFC | 11 / 12 | 8 / 12 | 1 / 12 |
| DXF | 10 / 12 | 4 / 12 | 2 / 12 |
| Total | 45 / 48 (94%, IC 95% 83-98%) | 34 / 48 | 7 / 48 |

Los tres fallos fueron respuestas incorrectas (sumas de areas y longitudes de dibujos, y un conteo de resistencia al fuego), no respuestas ausentes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB de GPU o memoria unificada, segun la model card.
- GPU recomendadas: no disponibles de forma explicita; por el requisito de ~20 GB encajan GPUs con 24 GB o mas (por ejemplo, RTX 4090, A100, H100), aunque la model card no las nombra.
- Cabe en GPU de consumo: si, en GPUs con al menos 24 GB de VRAM (la model card indica ~20 GB); no se detalla compatibilidad con GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (formato GGUF), clientes MCP como Claude Desktop y Cursor mediante keystone-aec-mcp, y runtime propio de Keystone. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas propias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone AEC 35B | 34.660.610.688 | no disponible | 80/84 (95%) con runtime; 68/84 (81%) sin runtime | apache-2.0 | GGUF en Hugging Face |
| Flywheel construction 35B | no disponible | no disponible | 69/84 (82%) con runtime de Keystone | no disponible | Hugging Face (archivo Q4_K_M) |
| DeepSeek Flash (hospedado) | no disponible | no disponible | 98% en conjunto antiguo de 84 tareas | no disponible | hospedado |
| Claude Haiku 5.5 (hospedado) | no disponible | no disponible | 100% en conjunto antiguo de 84 tareas | no disponible | hospedado |

La model card indica que no se han comparado otros modelos abiertos de construccion aparte de Flywheel. Los datos de DeepSeek Flash y Claude Haiku 5.5 corresponden a un conjunto de tareas distinto (seed 20261015) y no se reejecutaron sobre el conjunto fresco.

## Limitaciones y advertencias

- Una sola ejecucion por configuracion, sobre tareas sinteticas del benchmark propio de Constructelligence; no hay validacion de terceros.
- Areas debiles: sumas de areas y longitudes a partir de dibujos, y planificacion de ruta critica en el conjunto antiguo (8/12 con el runtime).
- Vision: el modelo base acepta imagenes, pero la precision en planos y dibujos como imagenes no se ha medido.
- El runtime se ajusto sobre fallos propios de Keystone, lo que favorece a Keystone en la comparativa con Flywheel; los archivos comparados tienen cuantizaciones distintas.
- La ganancia del runtime (95% frente a 81%) solo aplica cuando el modelo se ejecuta a traves de el; los pesos solos, en un cliente propio, se comportan como la columna de bucle de herramientas estandar.
- El resultado de 93% en el conjunto antiguo es cota superior porque el runtime se ajusto sobre esos fallos; el numero mas limpio es el de tareas frescas (95%).
- Idioma: solo ingles (`en`) segun los metadatos; no se declara soporte de castellano.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B.
- Version v0.1 preview: el propio autor la etiqueta como vista previa, con posibles cambios.
- Riesgo de alucinacion: no se reporta una evaluacion especifica; el diseno mitiga errores aritmeticos mediante ejecucion de codigo, pero no elimina alucinaciones en interpretacion de documentos.
- La model card aparece truncada en la informacion proporcionada ("Check an..."), por lo que puede haber advertencias adicionales no recogidas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/constructelligence/Keystone-35B-GGUF
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Servidor MCP keystone-aec-mcp: https://github.com/constructelligence-lab/keystone-aec-mcp
- Modelo comparable Flywheel construction 35B: https://huggingface.co/flywheel-ai/construction
- Pagina de resultados (resultados y transcripciones): results/README.md (referenciada en la model card, sin URL absoluta disponible)
- Runtime de Keystone: runtime/README.md (referenciado en la model card, sin URL absoluta disponible)
