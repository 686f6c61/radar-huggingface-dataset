# GALLERVICH/parallelDriveEval

## Resumen

parallelDriveEval es un paquete de evaluacion de codigo abierto (no un modelo de lenguaje) publicado por el usuario GALLERVICH en Hugging Face. Su funcion es ejecutar evaluaciones en bucle cerrado sobre seis planificadores de conduccion autonoma (Wayformer, AutoBot, CdDrive, FlowPlanner, PLUTO y CaRL) utilizando escenarios de nuPlan, con la particularidad de que tanto la inferencia de los modelos como el calculo de las metricas oficiales se realizan en GPU mediante kernels CUDA propios.

El paquete resuelve un problema de ingenieria concreto: la evaluacion cerrada de planificadores en nuPlan suele ser lenta y propensa a cuellos de botella en CPU, ademas de requerir preparar manualmente caches de mapas, observaciones y geometria de scoring. parallelDriveEval unifica el punto de entrada, automatiza la preparacion y reutilizacion de caches, y paraleliza la ejecucion de varios modelos en varias GPU con procesos independientes por modelo.

Es relevante para equipos de investigacion en conduccion autonoma que necesiten comparar planificadores de forma reproducible bajo las ocho metricas oficiales de nuPlan (colisiones sin responsabilidad, cumplimiento de area transitable, progreso, direccion, TTC, limite de velocidad y confort). El repositorio pesa aproximadamente 0,1 GB y se distribuye como un archivo ZIP con el codigo, no como pesos de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de evaluacion, no modelo neuronal); integra seis planificadores: Wayformer, AutoBot, CdDrive, FlowPlanner, PLUTO y CaRL |
| Parametros totales | No disponible (depende de cada planificador integrado) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (los escenarios nuPlan se definen por ventanas de observacion historica configurables) |
| Tipos de cuantizacion | No disponible (el paquete carga pesos en precision nativa de cada modelo; no documenta cuantizacion) |
| Idiomas soportados | Chino (zh) en la documentacion; el codigo y las interfaces son en Python |
| Licencia | No disponible |
| Formato de pesos | Checkpoints nativos por modelo: `.ckpt` (Wayformer, AutoBot, CdDrive, FlowPlanner, PLUTO) y `.pth` (CaRL) |

## Arquitectura y entrenamiento

parallelDriveEval no entrena ningun modelo. Es un orquestador de evaluacion que envuelve implementaciones existentes de seis planificadores de conduccion autonoma y las ejecuta sobre el devkit de nuPlan (version fijada al commit `e9241677997dd86bfc0bcd44817ab04fe631405b`). La cadena de ejecucion documentada es: carga de pesos y configuracion, preparacion de caches (escenas, observaciones historicas, mapas estaticos y geometria de scoring), procesamiento de entradas en GPU, inferencia del modelo en GPU, seleccion de trayectoria o mapeo de acciones, control, dinamica PDE nuPlan y scoring GPU con las reglas oficiales.

La innovacion tecnica principal es la reimplementacion en CUDA del scoring oficial de nuPlan, etiquetado como `ParallelDriveEval.CUDA`, que sustituye al scorer nativo (reservado para tests de regresion internos). El paquete tambien implementa un sistema de caches por identidad de modelo (`head-cache/<model>/<identity>/`) que se invalida automaticamente cuando cambian pesos, configuracion, escenas, mapas o la propia implementacion. Para Wayformer y AutoBot se ejecuta una precalentamiento en bucle cerrado con los pesos reales para determinar la region de consulta de mapa antes de preparar la geometria estatica. El soporte de simulacion usa MetaDrive y ScenarioNet desde codigo vendorizado, y requiere compilar kernels CUDA en tiempo de ejecucion.

## Capacidades

- Evaluacion en bucle cerrado de seis planificadores de conduccion autonoma bajo un unico comando.
- Calculo en GPU de las ocho metricas oficiales de nuPlan: `no_ego_at_fault_collisions`, `drivable_area_compliance`, `ego_is_making_progress`, `driving_direction_compliance`, `ego_progress_along_expert_route`, `time_to_collision_within_bound`, `speed_limit_compliance` y `ego_is_comfortable`.
- Agregacion del score total por escena con la formula oficial: `100 × C × D × M × H × (5P + 5T + 4V + 2K) / 16`.
- Preparacion y reutilizacion automatica de caches de pesos, observaciones, mapas y geometria de scoring.
- Ejecucion paralela multi-GPU con asignacion de modelos a tarjetas y procesos independientes por modelo.
- Soporte de lotes configurable mediante `--batch-size`.
- Generacion de informes estructurados: `campaign.json`, `summary.json`, `evaluation.json`, `execution.json`, `scores.csv` y `scores-summary.json`.
- Integracion con MetaDrive para tipos de escena y simulacion, y con nuPlan devkit para datos crudos.
- No incluye capacidades de generacion de texto, vision general, tool calling ni agentes conversacionales.

## Casos de uso

- Comparacion de planificadores en investigacion: un laboratorio puede lanzar los seis modelos sobre el mismo conjunto de escenas nuPlan con una sola orden y obtener una tabla comparativa de las ocho metricas oficiales, lo que facilita la reproducibilidad entre publicaciones.
- Aceleracion de iteraciones de desarrollo: al reutilizar caches de mapas y geometria, un equipo que ajusta hiperparametros de un planificador puede repetir la evaluacion sin volver a preparar los datos estaticos, reduciendo el tiempo por ciclo.
- Evaluacion multi-GPU en servidores: con `--devices 0,1,2` el paquete distribuye los modelos entre tarjetas y ejecuta cada uno en su propio proceso, lo que permite aprovechar estaciones con varias GPU sin gestion manual de colas.
- Validacion de regresiones antes de publicar: el scorer nativo de nuPlan se conserva para tests de regresion internos, de modo que un equipo puede verificar que su implementacion CUDA reproduce los resultados oficiales antes de usarla en produccion.
- Benchmarking de nuevos checkpoints: al cambiar un archivo de pesos en `paths.json`, el sistema detecta la nueva identidad, invalida la cache correspondiente y relanza la evaluacion con la misma orden, lo que simplifica comparar versiones de un mismo planificador.
- Analisis de seguridad por metrica: los informes por escena (`evaluation.json`) permiten aislar fallos concretos de TTC, colisiones o cumplimiento de direccion, utiles para diagnosticar por que un planificador falla en escenarios especificos.
- Integracion en pipelines de investigacion: los resultados en `scores.csv` y `scores-summary.json` se pueden consumir desde herramientas de analisis o dashboards para seguir la evolucion de metricas entre experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el flujo de evaluacion y las metricas que calcula, pero no incluye puntuaciones numericas de los seis planificadores ni comparaciones de rendimiento.

## Requisitos de hardware

- Plataforma: Linux x86_64 con GPU NVIDIA; Python 3.9.
- Entorno validado: PyTorch 2.6.0 con CUDA 12.4.
- VRAM estimada para inferencia: no disponible (depende del planificador y del tamano de lote; el paquete no documenta cifras).
- GPU recomendadas: no disponible; la documentacion solo exige GPU NVIDIA compatible con CUDA 12.4 y permite seleccionar tarjetas con `--devices`.
- Compatibilidad con GPU de consumo: no confirmada; no se documenta soporte en RTX 4090 u otras tarjetas consumer.
- Dependencias criticas: `torch-scatter==2.1.2`, `torch-geometric==2.6.1`, `natten==0.17.5` (compilado contra el PyTorch/CUDA instalado, requerido por PLUTO), `gym==0.17.2`, `nvidia-cuda-nvrtc-cu12==12.1.105` y compilacion de kernels CUDA en tiempo de ejecucion.
- Despliegue: ejecucion directa con `python head_models.py run`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este paquete.
- Latencia y throughput: no disponibles; los informes incluyen tiempos por etapa (`entry-timing.json`, `summary.json`), pero no se publican cifras de referencia.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelos integrados | Scoring | Paralelismo multi-GPU | Licencia |
|---|---|---|---|---|---|
| parallelDriveEval | Paquete de evaluacion cerrada | Wayformer, AutoBot, CdDrive, FlowPlanner, PLUTO, CaRL | Reglas oficiales nuPlan en CUDA | Si, por modelo y dispositivo | No disponible |
| nuPlan devkit (oficial) | Devkit de datos y evaluacion | No incluye planificadores | Scorer oficial en CPU/Python | No documentado | Licencia de nuPlan (no verificada aqui) |
| MetaDrive | Simulador | No incluye planificadores | Metricas propias de simulacion | No documentado | No verificada aqui |

No se dispone de datos de rendimiento comparativo entre estas herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un planificador: es un paquete de evaluacion; no debe presentarse como modelo generativo.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si se permite uso comercial o redistribution.
- La documentacion esta en chino; no hay traduccion oficial, lo que puede dificultar su adopcion por equipos no sinohablantes.
- Requiere compilar kernels CUDA y NATTEN contra la version exacta de PyTorch y CUDA, lo que hace fragil la instalacion y dependiente del entorno.
- Depende de una version fijada del devkit de nuPlan y de los datos de nuPlan, cuyo acceso y licencia son externos al paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion independiente.
- No se publican resultados de benchmarks ni comparaciones con el scorer oficial, por lo que la equivalencia numerica de la implementacion CUDA no esta verificada externamente.
- El rendimiento y los requisitos de VRAM no estan documentados; la viabilidad en GPU de consumo es incierta.
- Riesgo de alucinacion: no aplica al no ser un modelo generativo; el riesgo equivalente es que la reimplementacion CUDA del scoring difiera del scorer oficial, algo que solo se mitiga con los tests de regresion internos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GALLERVICH/parallelDriveEval
- Paquete v2 (ZIP): https://huggingface.co/GALLERVICH/parallelDriveEval/resolve/main/parallelDriveEval-v2.zip?download=true
- Checksum SHA256: https://huggingface.co/GALLERVICH/parallelDriveEval/resolve/main/parallelDriveEval-v2.zip.sha256
- Registro de validacion: https://huggingface.co/GALLERVICH/parallelDriveEval/blob/main/VALIDATION.json
- nuPlan devkit: https://github.com/motional/nuplan-devkit
