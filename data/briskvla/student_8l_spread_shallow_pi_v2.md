# briskVLA/student_8L_spread_shallow_pi_v2

## Resumen

BriskVLA student_8L_spread_shallow_pi_v2 es un checkpoint de un modelo de vision-lenguaje-accion (VLA) para robotica, desarrollado por briskVLA como parte de un proceso de destilacion a partir del modelo SmolVLA de LeRobot. Concretamente, se trata de un modelo "student" de profundidad reducida que conserva solo 8 capas del expert FFN (las capas [0, 1, 4, 5, 8, 9, 12, 13]) del profesor original, lo que reduce el coste computacional de inferencia en entornos de control robotico.

El modelo esta pensado para tareas de manipulacion en el benchmark LIBERO, donde se evalua su capacidad para generar trayectorias de accion a partir de observaciones visuales e instrucciones en lenguaje natural. Su relevancia radica en que demuestra que es posible comprimir un VLA de referencia manteniendo un rendimiento razonable en terminos de error de prediccion de velocidad y chunks de accion, lo que facilita el despliegue en hardware mas modesto.

Con aproximadamente 401 millones de parametros totales y un repositorio de 0,8 GB, se distribuye en formato safetensors bajo la libreria lerobot. La model card documenta un proceso de entrenamiento de 5000 pasos con batch de 8 y una mejor validacion de chunk_mse_teacher de 0,1647, pero no ofrece informacion sobre licencia, idiomas ni resultados de benchmarks de exito en tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (transformer con expert FFN reducido a 8 capas) |
| Parametros totales | 400.923.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Parametros del expert | 49,12M |
| Capas del expert | 8L ([0, 1, 4, 5, 8, 9, 12, 13]) |
| Modelo base | lerobot/smolvla_libero |
| Rol | student (destilado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, un VLA que combina un codificador visual, un modelo de lenguaje y un modulo de accion (action expert) que genera trayectorias de control. En esta variante "student", el expert FFN se ha reducido a 8 capas seleccionadas del profesor (capas 0, 1, 4, 5, 8, 9, 12 y 13), con un ancho de FFN por defecto de 2048. El expert resultante tiene 49,12 millones de parametros, mientras que el total del checkpoint alcanza los 400,9 millones.

El entrenamiento se realizo mediante destilacion desde el profesor lerobot/smolvla_libero (commit a24f1f380461) durante 5000 pasos con batch de 8. La funcion de perdida combina pesos de velocity=1.0, hidden=0.1, output=0.0 y gt=1.0, con un mapa de capas ocultas "same_depth". El mejor checkpoint se alcanzo en el paso 5000, con un chunk_mse_teacher de 0,1647 y un chunk_mse_gt de 0,2152. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones motoras para robotica de manipulacion a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de brazo robotico en tareas del benchmark LIBERO.
- Prediccion de chunks de accion (secuencias de acciones) evaluada con metricas K=10 y K=1.
- Destilacion adicional posible: el checkpoint puede usarse como fuente para comprimir aun mas (por ejemplo, de 8L a 4L) mediante las herramientas del repositorio.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de manipulacion robotica en LIBERO: el modelo se puede ejecutar con el script run_eval.sh para medir tasas de exito en tareas de manipulacion con K=10 y K=1, lo que permite comparar la calidad del student frente al teacher.
- Destilacion progresiva de VLAs: al ser un checkpoint intermedio de 8 capas, sirve como punto de partida para generar variantes de 4 capas mediante build_student.py, facilitando pipelines de compresion iterativa.
- Medicion de latencia en inferencia robotica: el script latency.py permite cuantificar el coste computacional del modelo, util para decidir si cumple requisitos de tiempo real en un bucle de control.
- Investigacion en compresion de modelos VLA: el checkpoint documenta metricas de error de chunk (teacher y ground truth), lo que lo convierte en referencia para estudiar el trade-off entre profundidad y fidelidad de accion.
- Prototipado de politicas de robotica en laboratorio: con 400M de parametros y 0,8 GB, puede cargarse en estaciones de trabajo con GPU consumer para experimentos de investigacion.
- Fine-tuning sobre tareas especificas: al estar basado en SmolVLA y usar la libreria lerobot, puede adaptarse a nuevos entornos de manipulacion mediante el script distill_student.py.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| chunk_mse_teacher (mejor, paso 5000) | 0,1647 |
| chunk_mse_gt (mejor, paso 5000) | 0,2152 |
| Pasos de entrenamiento | 5000 |
| Batch | 8 |

No se han publicado resultados de benchmarks de exito en tareas (success rate) en la informacion disponible. Las metricas anteriores son errores de prediccion de chunk, no tasas de exito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 400,9M de parametros en fp32 el peso ronda 1,6 GB, y en fp16 aproximadamente 0,8 GB, mas overhead de activaciones y codificador visual.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU consumer con 8-16 GB de VRAM deberia ser suficiente para inferencia.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint (0,8 GB en repositorio), aunque no se confirma en la model card.
- Opciones de despliegue: libreria lerobot; scripts propios del repositorio (run_eval.sh, latency.py). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor proporciona un script para medirlos pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| briskVLA/student_8L_spread_shallow_pi_v2 | 400,9M (expert 49,12M) | no disponible | student destilado | no disponible | Hugging Face |
| lerobot/smolvla_libero (teacher) | no disponible | no disponible | teacher | no disponible | Hugging Face |
| Otras variantes BriskVLA (4L, etc.) | no disponible | no disponible | student | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre el student y el teacher mas alla de las metricas de error de chunk reportadas para el student.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; es un riesgo para produccion.
- No se publican tasas de exito en LIBERO, solo errores de chunk; el rendimiento real en tareas no esta validado en la model card.
- Al ser un student de profundidad reducida (8 capas frente al profesor completo), es esperable una perdida de fidelidad respecto al teacher, reflejada en el chunk_mse_teacher de 0,1647.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma.
- Modelo de investigacion con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.
- El checkpoint esta especializado en LIBERO; su generalizacion a otros entornos roboticos no esta documentada.
- No se especifican requisitos de hardware ni latencias, lo que dificulta evaluar su viabilidad en bucles de control en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/briskVLA/student_8L_spread_shallow_pi_v2
- Modelo base (teacher): https://huggingface.co/lerobot/smolvla_libero
- Run de entrenamiento en W&B: https://wandb.ai/djonnala-carnegie-mellon-university/briskVLA/runs/70d67da3
