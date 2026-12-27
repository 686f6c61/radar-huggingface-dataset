# ahrazzle/aletheia-homing-cx

## Resumen

Aletheia Homing-CX es un micromodelo de clasificacion de trayectorias desarrollado por Moissanite Labs / Foundation-0, disenado para monitorizar en tiempo real el flujo de logs de agentes o workers en ejecucion y emitir avisos tempranos cuando la trayectoria parece que va a fallar o estancarse. Con solo 20.481 parametros en INT8 (86,57 KiB de pesos), clasifica la ejecucion en cuatro estados de "homing": CONVERGING, ORBITING, DRIFTING y UNCERTAIN, a partir de ventanas de prefijo causal de hasta 20 pasos con 19 caracteristicas numericas de log.

Su relevancia practica radica en que funciona integramente en CPU usando solo la biblioteca estandar de Python (sin PyTorch, sin NumPy, sin GPU), con un kernel opcional en C11 que reduce la inferencia de una trayectoria completa de 20 pasos a 0,2021 ms en p50 (0,2096 ms en p99) sobre un Intel Core i9-11900H. Es un modelo de aviso advisory para pipelines de agentes, no de control: los guards deterministas de timeout y limite de turnos deben seguir siendo los unicos mecanismos que terminen una ejecucion.

La arquitectura es una GRU unica de 64 unidades que lee el log paso a paso y concatena su estado final con el estado medio del prefijo. Fue entrenada sobre 8.382 trayectorias de ejecucion anonimizadas con particion cronologica estricta (5.448 / 1.257 / 1.677 para train, validacion y test) y alcanza AUROC 0,7918 en t=20, por encima del baseline de regresion logistica (0,6741) y del heuristico (0,7304).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de 64 unidades sobre ventanas de prefijo causal (hasta 20 pasos x 19 caracteristicas) |
| Parametros totales | 20.481 (INT8, 86,57 KiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 20 pasos de log (ventana de prefijo causal) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (etiquetas de estado y documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto INT8 propio cargado con libreria custom; runtime en Python stdlib y kernel opcional C11 |

## Arquitectura y entrenamiento

El modelo procesa hasta T=20 ventanas de prefijo causal con 19 caracteristicas numericas por paso: `cum_bytes_log1p`, `delta_bytes_log1p`, deltas de eventos de tool/write/read/shell, unicidad de lineas, repeticion de bigramas, entropia de bytes, conteo de tokens de error, velocidad y burstiness. Cada caracteristica se estandariza con media y desviacion tipica calculadas solo en train y recortadas a [-6,0, +6,0]. La GRU de 64 unidades mantiene una memoria recurrente del log y su estado final se concatena con el estado promedio para que tanto el ultimo momento como la forma global del prefijo influyan en el veredicto. La probabilidad de fallo resultante se mapea a cuatro estados con umbrales fijados en validacion.

El entrenamiento se realizo sobre 8.382 trayectorias de ejecucion anonimizadas con particion estrictamente cronologica (train_max < val_min, val_max < test_min) y con los footers de estado terminal eliminados antes de la extraccion de caracteristicas, para evitar fugas de informacion sobre el desenlace. La seleccion de arquitectura se hizo solo con AUROC de validacion: la GRU de 64 unidades (AUROC medio en validacion 0,7259) se impuso a un integrador de fase en anillo SO(2) abladado de 6.370 parametros, con una mejora de +0,0662 en t=4 y +0,1000 en t=8 frente a nulles por caracteristica. El kernel C11 opcional, invocado mediante `ctypes`, es bit-identico a la ruta Python (diferencia maxima de 2,22e-16).

## Capacidades

- Clasificacion de trayectorias de ejecucion en cuatro estados: CONVERGING, ORBITING, DRIFTING y UNCERTAIN.
- Deteccion temprana de fallo o estancamiento sobre prefijos cortos (evaluado desde t=4 y t=8).
- Extraccion de caracteristicas causales de logs de agente: volumen de bytes, eventos de herramientas, repeticion, entropia, errores, velocidad y burstiness.
- Inferencia en CPU con la biblioteca estandar de Python en modo aislado (`python3 -I -S -B`), sin dependencias externas.
- Aceleracion opcional mediante kernel C11 portable cargado por `ctypes`.
- Verificacion de integridad previa al parseo con `SHA256SUMS` y apertura con `O_NOFOLLOW`.
- No soporta tool calling, generacion de texto, vision ni audio: es un clasificador binario/multiclase de scores de fallo, no un modelo generativo.

## Casos de uso

- Monitorizacion advisory de agentes en produccion: integrar el modelo en el bucle de observabilidad de un orquestador para etiquetar en tiempo real cada ejecucion como convergente, orbitante o a la deriva y disparar alertas antes de que el agente agote el presupuesto de turnos.
- Deteccion de bucles en workers de larga duracion: la caracteristica de repeticion de bigramas y unicidad de lineas permite identificar patrones de orbitacion en tareas de scraping, ETL o generacion iterativa de codigo.
- Enrutado de ejecuciones hacia revision humana: cuando la probabilidad de fallo supera un umbral calibrado, el sistema puede encolar la tarea para intervencion manual en lugar de dejar que consuma recursos.
- Telemetria de bajo coste en entornos sin GPU: al ejecutarse en Python stdlib con 86,57 KiB de pesos, cabe en contenedores minimos, funciones lambda o dispositivos edge donde no es viable desplegar un LLM monitor.
- Analisis post-mortem de logs historicos: procesar lotes de trayectorias archivadas para priorizar cuales revisar, usando los scores por prefijo para localizar el punto de divergencia.
- Benchmarking y auditoria de pipelines de agentes: comparar la tasa de estados DRIFTING entre versiones de prompts, herramientas o politicas de reintento para detectar regresiones operativas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC en t=20 | 0,7918 |
| PR-AUC en t=20 | 0,5831 |
| F1 en t=20 | 0,5469 |
| AUROC en t=8 | 0,7288 |
| PR-AUC en t=8 | 0,5243 |
| Baseline regresion logistica (t=20) | AUROC 0,6741 |
| Baseline heuristico (t=20) | AUROC 0,7304 |
| AUROC medio en validacion (GRU 64) | 0,7259 |
| Recall en timeouts de estancamiento no vistos | 0,000 (heuristico: 0,850) |
| Latencia trayectoria completa (20 pasos, C11) | 0,2021 ms p50 / 0,2096 ms p99 |
| Latencia paso unico (C11) | 0,0174 ms p50 / 0,0193 ms p99 |
| Diferencia maxima Python vs C11 | 2,22e-16 |

## Requisitos de hardware

- VRAM: 0 GB. El modelo es exclusivamente CPU y el artefacto de pesos ocupa 86,57 KiB en INT8.
- GPU recomendadas: ninguna; no requiere GPU. Referencia medida: Intel Core i9-11900H.
- Cabe en cualquier CPU consumer, incluso en nodos de bajo consumo o contenedores sin acelerador.
- Opciones de despliegue: Python 3 en modo aislado (`python3 -I -S -B`) con la libreria estandar; kernel C11 opcional `homing_cx.c` via `ctypes`. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo con formato GGUF/safetensors.
- Latencia: 0,2021 ms p50 y 0,2096 ms p99 para una trayectoria completa de 20 pasos; 0,0174 ms p50 y 0,0193 ms p99 por paso individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC (t=20) | Licencia | Runtime |
|---|---|---|---|---|---|
| Aletheia Homing-CX | 20.481 | 20 pasos x 19 features | 0,7918 | Apache 2.0 | Python stdlib / C11, CPU |
| Regresion logistica (baseline del propio autor) | no disponible | 20 pasos | 0,6741 | no disponible | no disponible |
| Heuristico de reglas (baseline del propio autor) | no aplica | 20 pasos | 0,7304 | no disponible | no disponible |
| Integrador de fase SO(2) abladado | 6.370 | 20 pasos | no disponible (inferior en validacion) | no disponible | no disponible |

No se dispone de comparativas con micromodelos de monitorizacion de trayectorias de terceros en la informacion proporcionada; los unicos puntos de referencia publicados son los baselines del propio autor.

## Limitaciones y advertencias

- No detecta timeouts de estancamiento no vistos: recall 0,000 frente a 0,850 de un heuristico simple. Ese modo de fallo exige un guard determinista adicional.
- El modelo es advisory, no de control: nunca debe ser el unico mecanismo que termine una ejecucion; los timeouts y limites de turnos deterministas deben permanecer activos.
- Calidad moderada: F1 de 0,5469 y PR-AUC de 0,5831 en t=20, lo que implica una tasa apreciable de falsos positivos y negativos en la senal de aviso.
- Solo soporta ingles en sus etiquetas y documentacion; las caracteristicas numericas son independientes del idioma, pero el modelo no ha sido validado con logs en otros idiomas.
- La ventana de contexto esta limitada a 20 pasos; ejecuciones mas largas deben agregarse o segmentarse antes de la inferencia.
- Sesgos conocidos no disponibles en la informacion proporcionada; los datos de entrenamiento son trayectorias anonimizadas de origen no detallado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; el modelo se distribuye tal cual, sin soporte.
- El modelo no es generativo: no puede explicar sus etiquetas en lenguaje natural ni sustituir a un LLM en tareas de razonamiento.
- Requiere verificar integridad (`SHA256SUMS`, `O_NOFOLLOW`) antes del parseo si se ejecuta en entornos no confiables, segun el propio protocolo del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-homing-cx
- Variante relacionada en Hugging Face: https://huggingface.co/ahrazzle/Aletheia-HomingCX-INT8-mlabs
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Repositorio GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Aletheia-HomingCX-INT8-mlabs/blob/main/LICENSE
