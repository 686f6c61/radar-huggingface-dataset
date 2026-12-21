# eternalaudrey/CellTrack-Repair-Qwen4-35B-A3B-DPO

## Resumen

CellTrack-Repair-Qwen4-35B-A3B-DPO es un modelo de vision-lenguaje desarrollado por el usuario eternalaudrey, obtenido mediante ajuste fino supervisado y optimizacion de preferencias (DPO a nivel de trayectoria) sobre el modelo base Qwen/Qwen4-35B-A3B de Qwen. Su proposito es la revision automatizada de seguimiento celular en peliculas de microscopia: el modelo inspecciona imagenes, sigue el movimiento y el linaje de las celulas, propone ediciones estructuradas sobre el tracking inicial y cierra un episodio de reparacion que un arnes externo aplica y puntua.

El modelo no funciona de forma aislada: requiere el arnes de reparacion de celltrack-bench, que expone herramientas de evidencia y aplica las ediciones propuestas. Se distribuye como shards de Safetensors fusionados junto con la configuracion y los artefactos de tokenizer/processor, e incluye la cabeza de prediccion multi-token de Qwen4.

Su relevancia es acotada pero clara: cubre una tarea cientifica concreta (correccion de errores de tracking en microscopia) con un protocolo de evaluacion reproducible y un conjunto de datos asociado, CellTrack-Repair-Bench, de 647 casos y 881 errores objetivo en siete colecciones de microscopia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`); vision-lenguaje con cabeza de prediccion multi-token |
| Parametros totales | 35B segun el nombre del modelo; no disponible el desglose verificado en la model card |
| Parametros activos | A3B segun el nombre del modelo (aproximadamente 3B activos); no disponible el desglose verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en Safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shards fusionados), configuracion y tokenizer/processor |

Nota: el recuento de parametros del repositorio no esta verificado; los valores de 35B y A3B proceden unicamente del identificador del modelo.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`), un modelo MoE de vision-lenguaje con pipeline `image-text-to-text`. El autor aplica primero un ajuste fino supervisado y despues una optimizacion de preferencias directa (DPO) a nivel de trayectoria, con los pesos resultantes fusionados en el modelo final. Se incluye la cabeza de prediccion multi-token propia de Qwen4 y los archivos de tokenizer y processor compatibles.

Los datos de DPO consisten en 3.170 pares de entrenamiento y 249 pares de validacion, con una epoca, tasa de aprendizaje 0,0001, beta 0,1, coeficiente RPO 0,2, LoRA de rango 8 y alpha 16,0. El conjunto de evaluacion asociado, CellTrack-Repair-Bench, contiene 647 casos con 881 errores de tracking objetivo repartidos en siete colecciones de microscopia, ademas de 110 peliculas reservadas. La evaluacion se realizo con razonamiento de bajo esfuerzo, temperatura 0, un presupuesto de 16 llamadas a herramientas por episodio y la opcion de reintento de razonamiento (`--think-retry 4000`).

## Capacidades

- Razonamiento visual sobre peliculas de microscopia: inspeccion de imagenes y seguimiento del movimiento y el linaje celular.
- Propuesta de ediciones estructuradas de tracking, que el arnes aplica y puntua.
- Uso de herramientas de evidencia mediante un bucle agentico con presupuesto de llamadas (hasta 16 por episodio en la evaluacion).
- Razonamiento multi-paso dentro de un episodio de reparacion, con opcion de reintento de razonamiento.
- Capacidad de vision-lenguaje heredada del modelo base Qwen4.
- Generacion de texto y codigo no evaluada especificamente en esta ficha; no disponible su rendimiento en esas tareas.
- Soporte multilingue: no disponible.

## Casos de uso

- Revision de tracking en microscopia de fluorescencia: el modelo inspecciona la pelicula, localiza errores de identidad o de linaje y propone ediciones que el arnes aplica; es adecuado porque el protocolo de evaluacion mide explicitamente la tasa de episodios limpios y de errores introducidos.
- Control de calidad en pipelines de analisis celular: antes de publicar resultados de un estudio, se ejecuta el modelo sobre el tracking inicial para eliminar errores flagrantes; su tasa de eliminacion de objetivos es del 66,4 % en el conjunto completo.
- Generacion de anotaciones candidatas para revision humana: las ediciones propuestas sirven como punto de partida para un revisor, dado que el modelo puede introducir nuevos errores (321 introducidos en 646 episodios).
- Evaluacion comparativa de algoritmos de tracking: el modelo sirve como referencia de reparacion frente a distintos trackers en las siete colecciones del benchmark.
- Investigacion en agentes con herramientas: el bucle de hasta 16 llamadas a herramientas y el reintento de razonamiento lo convierten en un banco de pruebas para agentes visuales de dominio cientifico.
- Reparacion de linajes celulares en estudios de division: el seguimiento de linaje permite corregir identificadores intercambiados entre celulas hijas, aunque el rendimiento depende del tipo celular y de la modalidad de microscopia.

## Benchmarks y rendimiento

Resultados en CellTrack-Repair-Bench (razonamiento de bajo esfuerzo, temperatura 0, presupuesto de 16 llamadas a herramientas, `--think-retry 4000`):

| Split | Episodios puntuados | Objetivos eliminados | Episodios limpios | Errores introducidos | Tasa de rechazo de ediciones | Segundos medios/episodio |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| In-distribution | 387 | 373/511 (73,0 %) | 231 (59,7 %) | 182 | 16,2 % | 26,5 |
| Zero-shot OOD | 259 | 211/369 (57,2 %) | 112 (43,2 %) | 139 | 18,7 % | 35,9 |
| Todos los casos | 646 | 584/880 (66,4 %) | 343 (53,1 %) | 321 | 17,2 % | 30,3 |

Un episodio limpio elimina todos los objetivos sin introducir nuevos errores de tracking. La tasa de rechazo de ediciones es la fraccion de llamadas `apply_edit` rechazadas por el arnes. Un episodio de Qwen4 carece de puntuacion valida almacenada, por lo que la tabla recoge 646 episodios y 880 objetivos puntuados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 113,7 GB en Safetensors sin cuantizar, lo que orienta sobre el orden de magnitud de los pesos en precision completa, pero no se ha verificado el recuento de parametros.
- GPU recomendadas: no disponible; el modelo base es de 35B con aproximadamente 3B activos segun el nombre, lo que sugiere despliegue en GPU de centro de datos, pero no hay datos confirmados.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: se documentan recetas de servicio y evaluacion para Qwen4 en el repositorio celltrack-bench (`experiments/agentic/qwen4`), junto con una guia de ejecucion agentica. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el benchmark reporta 26,5 s por episodio en distribucion y 35,9 s en fuera de distribucion, con 30,3 s de media; el tiempo depende del hardware y de la configuracion de servicio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un ajuste fino de Qwen/Qwen4-35B-A3B, por lo que la comparacion natural seria contra ese modelo base, pero no se han publicado resultados del base en CellTrack-Repair-Bench en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| CellTrack-Repair-Qwen4-35B-A3B-DPO | 35B (A3B segun nombre) | no disponible | 66,4 % de objetivos eliminados; 53,1 % de episodios limpios | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B segun nombre) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de vision-lenguaje para microscopia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento varia con el tipo celular, la modalidad de microscopia y la calidad del tracking inicial.
- Las ediciones predichas pueden introducir nuevos errores: 321 errores introducidos en 646 episodios puntuados, con una tasa de rechazo de ediciones del 17,2 %.
- La caida en fuera de distribucion es notable: 57,2 % de objetivos eliminados y 43,2 % de episodios limpios frente a 73,0 % y 59,7 % en distribucion.
- El modelo requiere el arnes de celltrack-bench y las herramientas de evidencia; no es util de forma aislada para la tarea de reparacion.
- Uso previsto restringido a investigacion cientifica sobre revision automatizada de tracking celular; no se documentan otros usos.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingue.
- Licencia Apache 2.0 heredada del modelo base; el benchmark asociado contiene colecciones bajo sus propios terminos.
- Un episodio de la evaluacion carece de puntuacion valida almacenada, lo que afecta ligeramente a las cifras agregadas.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- Riesgo de alucinacion en la identificacion de celulas y linajes no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eternalaudrey/CellTrack-Repair-Qwen4-35B-A3B-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion: https://huggingface.co/datasets/eternalaudrey/CellTrack-Repair-Bench
- Repositorio del arnes: https://github.com/audreyeternal/celltrack-bench
- Guia de ejecucion agentica: https://github.com/audreyeternal/celltrack-bench/blob/main/docs/running.md
- Recetas de servicio y evaluacion para Qwen4: https://github.com/audreyeternal/celltrack-bench/tree/main/experiments/agentic/qwen4
