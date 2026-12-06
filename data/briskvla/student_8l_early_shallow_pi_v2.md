# briskVLA/student_8L_early_shallow_pi_v2

## Resumen

BriskVLA `student_8L_early_shallow_pi_v2` es un checkpoint de tipo student destilado a partir del modelo de robotica `lerobot/smolvla_libero`, desarrollado por el autor briskVLA. Se trata de una version reducida en profundidad del SmolVLA original, en la que el llamado "action expert" conserva unicamente 8 capas (de ahi el sufijo `8L`) con un layout canonico `early`, es decir, las capas retenidas son las primeras del bloque `[0..7]`. El objetivo es obtener un modelo de control visuomotor mas ligero que mantenga el comportamiento del teacher sobre el benchmark LIBERO.

El modelo pertenece a la familia SmolVLA, un enfoque de vision-language-action (VLA) orientado a manipulacion robotica de bajo coste computacional. Con 400,9 millones de parametros totales y un repo de 0,8 GB en safetensors, esta pensado para inferencia en entornos con recursos limitados, incluida la robotica de sobremesa. La destilacion se realizo durante 5000 pasos con batch 8, alcanzando un `chunk_mse_teacher` de 0,3131 en validacion.

Es relevante ahora porque ejemplifica una linea de trabajo activa: comprimir modelos VLA para despliegue real en robots, reduciendo profundidad del action expert sin reentrenar desde cero. El checkpoint forma parte de un pipeline reproducible (scripts de evaluacion, medicion de latencia y destilacion adicional) publicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), action expert reducido a 8 capas |
| Parametros totales | 400.923.616 |
| Parametros activos | no disponible (no es MoE) |
| Parametros del action expert | 49,12 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_libero (commit a24f1f380461) |
| Rol | student (destilado del teacher smolvla_libero) |
| Layout canonico | early (capas [0,1,2,3,4,5,6,7]) |
| Ancho FFN del expert | default (2048) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un checkpoint de destilacion de SmolVLA, una arquitectura VLA que combina un backbone vision-lenguaje con un "action expert" que genera trayectorias de accion por chunks. En esta variante, el action expert se ha reducido a 8 capas seleccionadas con layout `early` (las ocho primeras del bloque original), manteniendo el ancho FFN por defecto de 2048. El hidden map utilizado es `same_depth`, lo que alinea las representaciones intermedias del student con las del teacher capa a capa.

El entrenamiento consistio en 5000 pasos con batch de 8, usando pesos de perdida `velocity=1.0`, `hidden=0.1`, `output=0.0` y `gt=1.0`. Es decir, se combina una perdida de velocidad de accion, una perdida sobre estados ocultos intermedios y una perdida directa contra ground truth, sin perdida explicita sobre la salida final. El mejor `chunk_mse_teacher` en validacion fue 0,3131 en el paso 5000, con un `chunk_mse_gt` de 0,3715 en ese mismo punto. El run de entrenamiento esta registrado en W&B con el identificador `74b753d6`. No se especifican en la informacion disponible el volumen de datos de entrenamiento ni la composicion del dataset mas alla del benchmark LIBERO.

## Capacidades

- Control visuomotor para manipulacion robotica: genera chunks de acciones a partir de observaciones visuales e instrucciones, siguiendo el paradigma SmolVLA.
- Evaluacion sobre el benchmark LIBERO, con soporte para horizontes de ejecucion K=10 y K=1 segun los scripts del autor.
- Destilacion incremental: el checkpoint puede usarse como fuente para comprimir aun mas (por ejemplo, de 8L a 4L) mediante el script `build_student.py`.
- Medicion de latencia integrada mediante el script `latency.py` del repositorio del autor.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Manipulacion robotica en laboratorio sobre LIBERO: el modelo se evalua directamente con `run_eval.sh` sobre las tareas del benchmark, sirviendo como baseline ligero para experimentos de destilacion.
- Robotica de sobremesa con recursos limitados: con 400,9 M de parametros y 0,8 GB de pesos, es candidato a desplegarse en estaciones con GPU consumer para tareas de pick-and-place.
- Investigacion en compresion de modelos VLA: el checkpoint sirve como punto de partida para destilar a 4 capas con `distill_student.py` y `build_student.py`, permitiendo estudiar la relacion entre profundidad del action expert y rendimiento.
- Analisis de latencia en tiempo real: el script `latency.py` permite medir el coste de inferencia por chunk de accion, util para decidir si el modelo cumple los requisitos de control a la frecuencia necesaria.
- Estudio de alineacion student-teacher: la metrica `chunk_mse_teacher` permite comparar variantes de layout (early, alternate, fuse) y cuantificar cuanto se aleja el student del teacher original.
- Prototipado de pipelines de evaluacion: el modelo encaja en flujos automatizados de CI para validar cambios en el codigo de entrenamiento o en la configuracion del action expert.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Best val `chunk_mse_teacher` | 0,3131 (step 5000) |
| Val `chunk_mse_gt` en el mejor punto | 0,3715 |
| Pasos de entrenamiento | 5000 |
| Batch | 8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, tasas de exito en LIBERO) en la informacion disponible. Los unicos datos numericos son las perdidas de destilacion anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (400,9 M parametros); en fp16/bf16, unos 0,8 GB.
- Al tratarse de un modelo VLA, el consumo real depende tambien del backbone vision-lenguaje del que hereda SmolVLA; la cifra anterior cubre solo el action expert y los pesos listados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer tipo RTX 3060/4060/4090, pero no se confirma.
- Opciones de despliegue: libreria `lerobot` (indicada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor proporciona un script (`latency.py`) para medirlos, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| briskVLA/student_8L_early_shallow_pi_v2 | 400,9 M | no disponible | VLA / LIBERO | no disponible | Hugging Face |
| lerobot/smolvla_libero (teacher) | no disponible | no disponible | VLA / LIBERO | no disponible | Hugging Face |
| Otras variantes BriskVLA (4L, alternate, fuse) | no disponible | no disponible | VLA / LIBERO | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparacion con modelos VLA de otros autores no esta disponible.

## Limitaciones y advertencias

- Modelo de investigacion: no se documenta licencia, por lo que el uso comercial queda sin autorizacion explicita hasta confirmacion del autor.
- Es un student destilado: su comportamiento puede divergir del teacher, con un `chunk_mse_teacher` de 0,3131 que indica error residual no despreciable.
- Entrenado especificamente sobre LIBERO; no hay evidencia de generalizacion a otros entornos, robots o tareas fuera del benchmark.
- Sin informacion sobre sesgos, idiomas o datos de entrenamiento; no apto para despliegue en produccion sin evaluacion propia.
- Riesgo de alucinacion y de acciones inseguras en robotica real: no se documentan mecanismos de seguridad ni validacion fisica.
- Cero descargas y cero likes en el momento de la consulta: sin validacion externa por parte de la comunidad.
- Idiomas y contexto no disponibles, lo que impide evaluar su idoneidad para instrucciones en castellano u otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/briskVLA/student_8L_early_shallow_pi_v2
- Modelo base (teacher): https://huggingface.co/lerobot/smolvla_libero
- Run de entrenamiento en W&B: https://wandb.ai/djonnala-carnegie-mellon-university/briskVLA/runs/74b753d6
