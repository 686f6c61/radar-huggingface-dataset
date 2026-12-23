# constructelligence/Keystone-AEC-27B-GGUF

## Resumen

Keystone AEC 27B es un modelo de lenguaje y vision de 27.320.697.856 parametros, derivado de Qwen/Qwen3.8-27B mediante una cuantizacion de 4 bits calibrada especificamente con texto del sector de la construccion (527 KB de corpus AEC). Lo desarrolla constructelligence y se distribuye en formato GGUF bajo licencia Apache 2.0, con un proyector de vision F16 separado para leer planos, dibujos y fotos de obra. Su propuesta central es que el modelo no "adivine" respuestas de presupuestos o planificacion: escribe y ejecuta codigo Python sobre ficheros PDF, Excel, IFC y DXF reales.

Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas (AEC: arquitectura, ingenieria y construccion) con un enfoque verificable: cada tarea, semilla y transcripcion de evaluacion es publica, y el modelo se ejecuta en local con unos 20 GB de VRAM o memoria unificada, de modo que los ficheros de proyecto no salen de la maquina. Es la variante densa de la familia, complementaria a Keystone AEC 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con proyector de vision multimodal |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (4 bits, calibrada con texto de construccion); proyector de vision en F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Otros datos del repositorio: tamano total 16,5 GB; fichero de modelo `Keystone-AEC-27B-v0.1-IQ4_XS.gguf` de 15,5 GB y `Keystone-AEC-27B-v0.1-mmproj-F16.gguf` de 0,9 GB; pipeline `image-text-to-text`; 2.505 descargas; creado el 2026-12-17 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de Qwen/Qwen3.8-27B y no se ha reentrenado desde cero: la adaptacion al dominio consiste en una cuantizacion de 4 bits (IQ4_XS) con asignacion de precision calibrada mediante 527 KB de texto de construccion, es decir, los pesos mas sensibles al dominio reciben mayor precision. El repositorio incluye el script, el checksum y los detalles de construccion. No se dispone de datos sobre el numero de tokens de preentrenamiento ni sobre si hubo RLHF o DPO, ya que el autor no los publica.

La innovacion tecnica destacable no esta en la arquitectura sino en el entorno de ejecucion: un proxy compatible con la API de OpenAI que reintenta llamadas a herramientas cortadas, repara imports y rompe bucles de error; helpers en `aec_tools.py` para IFC, DXF y Excel (areas de dibujo con unidades y comprobador de ediciones); y un servidor MCP (`keystone_mcp.py`) que limita el acceso a una carpeta elegida por el usuario. El modelo dispone de la herramienta `run_python` y puede enviar una respuesta estructurada, con hasta 12 turnos por tarea.

## Capacidades

- Generacion de texto y razonamiento tecnico en el dominio de construccion, ingenieria civil, gestion de obra y control de costes.
- Ejecucion de codigo Python (`run_python`) para hacer aritmetica de presupuestos, cubicaciones y calendarios en lugar de estimar de memoria.
- Lectura de ficheros PDF (especificaciones, registros de RFI, ordenes de cambio), Excel (auditorias de presupuesto), IFC (control de calidad de modelos BIM) y DXF (planos de planta).
- Vision: conteo de simbolos, zonas de gruas y otras tareas sobre imagenes; el proyector F16 se entrega aparte.
- Soporte de tool calling y function calling, integrable en agentes multi-paso.
- Integracion con clientes MCP como Claude Desktop y Cursor mediante el servidor incluido.
- Capacidades conversacionales multi-turno.
- Multilingue: solo ingles declarado en la model card.

## Casos de uso

- Auditoria de presupuestos en Excel: el modelo abre la hoja, ejecuta Python para recalcular partidas y detecta discrepancias entre cantidades y precios unitarios; en la evaluacion del autor resolvio 12 de 12 tareas de este tipo.
- Control de calidad de modelos BIM (IFC): comprueba coherencia de elementos, unidades y propiedades sobre el fichero IFC antes de la coordinacion entre disciplinas; resolvio 12 de 12 tareas.
- Revision de planos DXF: extrae y valida areas, capas y elementos de planos de planta con helpers que respetan unidades; resolvio 11 de 12 tareas.
- Gestion documental de obra: procesa especificaciones tecnicas, registros de RFI y ordenes de cambio en PDF para responder consultas contractuales con trazabilidad; resolvio 11 de 12 tareas.
- Estimacion y cubicacion asistida: combina lectura de planos y ejecucion de codigo para calcular cantidades de material, evitando errores aritmeticos del modelo.
- Agente local para despachos de ingenieria: despliegue en una sola maquina con unos 20 GB de memoria, de modo que los ficheros confidenciales de proyecto no salen del equipo.
- Integracion en IDE y asistentes: a traves del servidor MCP, Claude Desktop o Cursor pueden consultar IFC, DXF, Excel y PDF de una carpeta designada.
- Inspeccion de imagenes de obra: conteo de simbolos y delimitacion de zonas de grua a partir de fotografias o planos renderizados (tarea donde el modelo rinde de forma desigual).

## Benchmarks y rendimiento

Resultados publicados por el autor en ConstructBench (temperatura 0, una ejecucion por tarea, hasta 12 turnos, con el runtime de Keystone).

Tareas expertas (84 tareas nuevas, semilla 20261216):

| Modelo | Correctas |
|---|---|
| Keystone AEC 27B (esta build) | 84 / 84 (72 + 12 en segunda ejecucion) |
| Keystone AEC 35B | 80 / 84 |
| Qwen3.8-27B estandar | 80 / 84 |
| Flywheel construccion 35B | 69 / 84 |

Ficheros (48 tareas nuevas, semilla 20261217):

| Tipo de fichero | Keystone AEC 27B | Qwen3.8-27B estandar | Keystone AEC 35B |
|---|---|---|---|
| PDF | 11 / 12 | 9 / 12 | 12 / 12 |
| Excel | 12 / 12 | 10 / 12 | 12 / 12 |
| IFC | 12 / 12 | 12 / 12 | 11 / 12 |
| DXF | 11 / 12 | 11 / 12 | 10 / 12 |
| Total | 46 / 48 | 42 / 48 | 45 / 48 |

Imagenes (42 tareas nuevas, semilla 20261218; medidas sobre el fichero estandar de Qwen3.8-27B con el mismo proyector, no sobre esta build calibrada):

| Tarea | Keystone AEC 35B | Qwen3.8-27B |
|---|---|---|
| Conteo de simbolos | 1 / 6 | 5 / 6 |
| Zonas de grua | 0 / 6 | 4 / 6 |
| Planos de planta, escaleras, planificacion de rutas | 0 / 18 | 0 / 18 |
| Otras tareas de imagen | 6 / 12 | 6 / 12 |
| Total imagenes | 7 / 42 | 15 / 42 |

El propio autor advierte de que las diferencias con 84 tareas no son estadisticamente significativas (McNemar p = 0,125 frente al 35B; p = 0,22 frente al fichero estandar en ficheros) y que esta build es unos 1 GB mayor que la estandar, por lo que la mejora no puede atribuirse solo a la calibracion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas.

## Requisitos de hardware

- VRAM estimada: unos 20 GB de GPU o memoria unificada para el conjunto modelo (15,5 GB) mas proyector de vision (0,9 GB) y margen de contexto.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para ejecucion comoda; en GPUs de 16 GB no cabe la build IQ4_XS completa con vision.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y equipos Apple con memoria unificada de 24 GB o mas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), runtime propio compatible con la API de OpenAI incluido en el repositorio, servidor MCP para Claude Desktop y Cursor. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ConstructBench expertas | Licencia | Formato |
|---|---|---|---|---|---|
| Keystone AEC 27B (esta build) | 27,3 B | no disponible | 84 / 84 | Apache 2.0 | GGUF |
| Keystone AEC 35B | no disponible | no disponible | 80 / 84 | Apache 2.0 | GGUF |
| Qwen3.8-27B estandar | 27,3 B | no disponible | 80 / 84 | no disponible | safetensors / GGUF |
| Flywheel construccion 35B | 35 B (aprox.) | no disponible | 69 / 84 | no disponible | no disponible |

En ficheros, esta build (46/48) supera al 35B (45/48) y al Qwen estandar (42/48); en imagenes, el 35B queda muy por detras (7/42 frente a 15/42 del Qwen estandar), aunque esas cifras no corresponden a esta build calibrada.

## Limitaciones y advertencias

- La lectura de planos de planta como imagen es el punto debil: ni el Qwen estandar ni el 35B resolvieron ninguna de las 18 tareas de planos, escaleras y planificacion de rutas.
- Las mejoras frente al modelo base y frente al 35B no son estadisticamente significativas con el tamano de evaluacion publicado (84 y 48 tareas).
- La evaluacion de imagenes no se ha repetido sobre esta build calibrada, por lo que su rendimiento visual real es desconocido.
- Solo soporta ingles; no hay datos de rendimiento en castellano.
- Es una version v0.1 preview: el autor no garantiza estabilidad de API ni de resultados en produccion.
- Riesgo de alucinacion en cifras y normativa si el modelo responde sin ejecutar codigo; el diseno mitiga esto con `run_python`, pero depende de que el agente invoque la herramienta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene condiciones propias que conviene verificar antes de redistribuir.
- El servidor MCP esta limitado a una carpeta designada, pero concede lectura de ficheros: revisar permisos antes de exponerlo a clientes externos.
- No hay informacion sobre sesgos, contexto maximo efectivo ni comportamiento con ficheros corruptos o muy grandes.

## Enlaces

- Hugging Face: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- Modelo hermano (35B): https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Pagina de resultados: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Servidor MCP: https://github.com/constructelligence-lab/keystone-aec-mcp
