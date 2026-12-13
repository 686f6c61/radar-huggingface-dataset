# Dinamus/thr3shr

## Resumen

THR3SHR es un proyecto publicado en Hugging Face por el usuario Dinamus que, mas que un modelo de aprendizaje automatico en sentido estricto, constituye una aplicacion completa de etiquetado y clasificacion de imagenes orientada al dominio anime. El repositorio combina un backend FastAPI, una interfaz React empaquetada como aplicacion de escritorio y un conjunto de pesos ONNX de terceros (ML-Danbooru y los taggers WD14) que se descargan desde el Hub en el primer uso. El objetivo es procesar volcados masivos de medios (imagenes, GIF y video) y clasificarlos en carpetas de destino mediante etiquetado automatico, revision humana y migracion de ficheros.

La relevancia del proyecto radica en su enfoque de flujo de trabajo completo: no se limita a inferencia, sino que anade gestion de vocabulario de etiquetas (`tags.csv`), umbrales de confianza configurables, una cola de revision con vistas de lista y rejilla, y trazabilidad por ejecucion (cada run almacena el `tagger_model` utilizado). La licencia del software es MIT, mientras que los materiales creativos y la documentacion curada quedan bajo CC BY 4.0.

No se dispone de informacion sobre arquitectura propia, numero de parametros ni longitud de contexto, ya que el modelo no entrena pesos nuevos: la inferencia se delega en los taggers de terceros (SwinV2_v3, EVA02_Large y ML-Danbooru), ejecutados mediante `dghs-imgutils` y ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (orquesta taggers ONNX de terceros: WD14 SwinV2_v3, WD14 EVA02_Large, ML-Danbooru) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tarea de vision, no de texto) |
| Tipos de cuantizacion | No disponible (pesos ONNX distribuidos por los repositorios de origen) |
| Idiomas soportados | No disponible (etiquetas en ingles propias del vocabulario Danbooru) |
| Licencia | MIT (software); CC BY 4.0 para materiales creativos y documentacion curada |
| Formato de pesos | ONNX (no incluidos en el arbol git; se descargan al cache del Hub en el primer uso) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor. La inferencia se apoya en `dghs-imgutils`, que expone tres backends de etiquetado seleccionables desde la configuracion: `wd_swinv2_v3` (valor por defecto y linea base de precision recomendada), `wd_eva02_large` (tagger WD mas grande y lento) y `ml_danbooru` (ruta original de ML-Danbooru, invocada con `threshold=0.0` y `size=448`). Los pesos ONNX se descargan desde Hugging Face Hub y se ejecutan mediante ONNX Runtime, con sesion serializada bajo un lock y un limite por defecto de dos workers de inferencia.

La capa de aplicacion anade logica de clasificacion propia: se puntua el vocabulario completo, pero la asignacion de carpeta solo considera las etiquetas seleccionadas por el usuario que mapean a `tags.csv`. Se aplica un suelo de ruido `max(0.15, confidence_threshold * 0.5)` y un umbral de confianza por defecto de 0.6; por debajo del suelo no se propone etiqueta primaria y por debajo del umbral la sugerencia pasa a secundaria. El payload de revision incluye siempre el top-5 global de etiquetas para diagnosticar asignaciones erroneas. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion y etiquetado de imagenes en el dominio anime mediante taggers WD14 y ML-Danbooru.
- Etiquetado de GIF y video como parte del flujo de volcado de medios.
- Deteccion de estilo y discriminacion entre imagenes reales y anime (benchmarks de style detector y real-life vs anime).
- Filtro de contenido SFW y modo de obras doujin.
- Revision humana asistida: aprobacion, rechazo, marcado como revisado y edicion de etiqueta final.
- Migracion de ficheros a carpetas de destino en modo copia o movimiento.
- Busqueda y filtrado por ruta y por etiqueta en la cola de revision.
- Interfaz con barra de salto Ctrl+K, dock de ejecucion en vivo con progreso y ETA, y multiples paletas de color.
- Soporte de app de escritorio y diseno responsive con barra de pestanas inferior en movil.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes multi-paso.

## Casos de uso

- Curacion de bibliotecas anime personales: el flujo escanea un volcado de imagenes, asigna etiquetas con WD14 SwinV2_v3 y propone carpetas de destino segun las etiquetas seleccionadas, reduciendo el trabajo manual de organizacion.
- Limpieza de datasets para entrenamiento: permite separar imagenes reales de anime y filtrar contenido no deseado antes de incorporar material a un pipeline de entrenamiento, con trazabilidad del tagger usado por ejecucion.
- Archivado de capturas y GIF: el soporte de video y GIF permite etiquetar y mover clips a carpetas tematicas, algo que los taggers de imagen estaticos no cubren por si solos.
- Control de calidad con revision por lotes: la vista dividida con atajos J/K, A, R y V y la barra fija de aprobacion/rechazo en lote permiten revisar cientos de elementos con intervencion minima.
- Diagnostico de errores de clasificacion: el panel de depuracion del clasificador con benchmarks de recall, falsos positivos, detector de estilo y SFW permite ajustar umbrales antes de lanzar ejecuciones grandes.
- Despliegue local en estacion de trabajo: el backend FastAPI en el puerto 8000 con comprobacion de salud en `/health` y la opcion `force_cpu_inference` permiten ejecutarlo sin GPU dedicada.
- Integracion en herramientas internas: al exponer una API HTTP, el backend puede invocarse desde scripts de automatizacion que necesiten etiquetar lotes y consultar el estado de una ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona la existencia de benchmarks internos de recall de etiquetas, falsos positivos, detector de estilo, real-life vs anime y SFW, accesibles desde la pagina de depuracion del clasificador, pero no se proporcionan valores concretos.

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos ONNX de los taggers WD14 y ML-Danbooru no se especifican en la informacion proporcionada.
- GPU recomendadas: no disponibles. La aplicacion soporta ejecucion en GPU via ONNX Runtime y permite forzar CPU con `force_cpu_inference`.
- Cabe en GPU de consumo: previsiblemente si, dado que los taggers WD14 son modelos de vision de tamano moderado, pero no se confirma con datos de la model card.
- Opciones de despliegue: backend FastAPI con Uvicorn (`uvicorn app.main:app --host 127.0.0.1 --port 8000`), interfaz React servida como SPA y empaquetado como aplicacion de escritorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de carga.
- Latencia y throughput: no disponibles. La configuracion recomienda mantener `max_inference_workers` bajo (por defecto 2) porque la sesion de ONNX Runtime se serializa bajo un lock.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelos incluidos | Interfaz | Licencia | Estado |
|---|---|---|---|---|---|
| THR3SHR | Aplicacion de etiquetado y migracion | WD14 SwinV2_v3, WD14 EVA02_Large, ML-Danbooru | FastAPI + React + escritorio | MIT (software), CC BY 4.0 (materiales) | Publico en Hugging Face |
| dghs-imgutils | Libreria de inferencia | WD14 y ML-Danbooru | API Python | No disponible | Dependencia de THR3SHR |
| WD14 taggers (SmilingWolf) | Modelos de etiquetado | Variantes SwinV2, EVA02, ViT | Pesos ONNX y scripts | No disponible | Repositorios de origen de los pesos |
| ML-Danbooru | Modelo de etiquetado | Modelo propio | Pesos ONNX | No disponible | Repositorio de origen |

La comparativa se limita a las dependencias y origenes citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- El repositorio no incluye pesos propios: depende de la descarga de modelos de terceros desde el Hub, con el riesgo de cambios o retirada de esos repositorios.
- El vocabulario de etiquetas esta en ingles y orientado a Danbooru; la cobertura fuera del dominio anime es limitada.
- Los umbrales por defecto (confianza 0.6, suelo de ruido 0.15, umbral general WD 0.35) pueden producir asignaciones erroneas en dominios alejados del entrenamiento de los taggers.
- La sesion de ONNX Runtime se serializa bajo un lock, lo que limita el paralelismo real y puede aumentar la latencia con muchos workers.
- Riesgo de falsos positivos y de ruido en etiquetas poco frecuentes; la model card recomienda revisar el top-5 global para diagnosticar fallos.
- La licencia MIT cubre el software, pero los pesos de terceros pueden tener condiciones distintas; no se detallan en la informacion disponible.
- No se especifican sesgos conocidos ni evaluaciones de robustez fuera del dominio anime.
- El proyecto esta en version 1.0.0 y su madurez en produccion no esta documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dinamus/thr3shr
- Dependencia de inferencia `dghs-imgutils`: https://github.com/deepghs/imgutils
- Taggers WD14 de SmilingWolf: https://huggingface.co/SmilingWolf
- ML-Danbooru: https://huggingface.co/DeepGHS
- Ficheros de referencia en el repositorio: `CHANGELOG.md`, `LICENSE`, `CREATIVE_COMMONS.md`, `ATTRIBUTION.md`, `tags.csv`
