# briskVLA/student_8L_spread_ffn_fused_shallow_pi_v2

## Resumen

briskVLA/student_8L_spread_ffn_fused_shallow_pi_v2 es un checkpoint de destilacion del modelo de robotica SmolVLA, desarrollado por el autor briskVLA (vinculado a Carnegie Mellon University segun la URL del run de Weights & Biases). Se trata de un modelo de vision-lenguaje-accion (VLA) de tipo "student" que reduce la profundidad del transformer experto del modelo profesor lerobot/smolvla_libero, conservando solo 8 capas de las originales mediante un esquema de seleccion de capas y fusion de FFN. El objetivo es obtener un experto de accion mas ligero y rapido para tareas de manipulacion robotica en el benchmark LIBERO.

El modelo se distribuye con la libreria lerobot y formato safetensors, con 436 millones de parametros totales en el repositorio, de los cuales 84,51 millones corresponden al experto de accion reducido. La arquitectura sigue el paradigma SmolVLA: un backbone de vision-lenguaje combinado con un experto de accion que genera trayectorias de accion en forma de chunks. Es relevante para quienes despliegan politicas roboticas en hardware con recursos limitados, ya que la reduccion de profundidad del experto disminuye el coste computacional de inferencia.

La informacion publica es escasa: no hay model card extendida, no se declaran idiomas soportados ni licencia, y el repositorio no tiene descargas ni likes. La ficha se limita por tanto a los datos tecnicos disponibles en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion) con experto de accion reducido a 8 capas |
| Parametros totales | 436.313.056 |
| Parametros activos | no disponible (no es MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Rol | student (destilado del profesor lerobot/smolvla_libero) |
| Capas del experto | 8L, indices [0, 1, 4, 5, 8, 9, 12, 13] |
| Layout canonico | spread |
| Ancho FFN del experto | 4096 |
| Parametros del experto | 84,51M |
| Pasos de entrenamiento | 5000, batch 8 |
| Pesos de perdida | velocity=1.0, hidden=0.1, output=0.0, gt=1.0 |
| Mapa de capas ocultas | same_depth |
| Mejor val chunk_mse_teacher | 0,1527 (paso 5000) |
| Val chunk_mse_gt en el mejor punto | 0,2023 |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte del profesor lerobot/smolvla_libero (commit a24f1f380461) y aplica una reduccion de profundidad sobre el experto de accion: de las capas originales se conservan ocho, en los indices [0, 1, 4, 5, 8, 9, 12, 13], con un layout canonico "spread" y fusion de FFN (ffn-fusion). El ancho de la FFN del experto se fija en 4096 y el experto resultante suma 84,51 millones de parametros. El mapeo de estados ocultos entre profesor y student es "same_depth", lo que indica que la destilacion se realiza capa a capa sobre las capas conservadas.

El entrenamiento consistio en 5000 pasos con batch de tamano 8, con una funcion de perdida ponderada: velocidad (velocity) con peso 1.0, estados ocultos (hidden) con peso 0.1, salida (output) con peso 0.0 y ground truth (gt) con peso 1.0. El mejor valor de validacion de chunk_mse_teacher fue 0,1527 en el paso 5000, con un chunk_mse_gt de 0,2023 en ese mismo punto. No se detalla la composicion del dataset de destilacion ni el numero de tokens o episodios utilizados, mas alla de que el benchmark de referencia es LIBERO.

## Capacidades

- Generacion de acciones roboticas en formato de chunks para tareas de manipulacion en LIBERO.
- Control de politicas de vision-lenguaje-accion a partir de observaciones visuales e instrucciones en lenguaje natural (heredado de SmolVLA).
- Destilacion adicional: el checkpoint puede usarse como fuente para comprimir aun mas (por ejemplo, de 8L a 4L) mediante las herramientas del proyecto briskvla.
- Evaluacion con distintos horizontes de accion (K=10 y K=1) segun el script de evaluacion proporcionado.
- Medicion de latencia de inferencia mediante el script latency.py del proyecto.
- No se declaran capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito; se trata de un modelo especializado en robotica.

## Casos de uso

- Manipulacion robotica en el benchmark LIBERO: el modelo se evalua directamente con el script run_eval.sh sobre las tareas de LIBERO, lo que permite reproducir resultados y comparar con el profesor.
- Despliegue en robots con recursos limitados: al reducir el experto de accion a 8 capas y 84,51M de parametros, el coste de inferencia baja respecto al profesor, lo que facilita su ejecucion en hardware embebido o GPUs de gama media.
- Investigacion en destilacion de modelos VLA: sirve como punto de partida para experimentos de compresion adicional (8L a 4L) con build_student.py, util para estudiar el equilibrio entre precision y eficiencia.
- Fine-tuning sobre nuevos dominios roboticos: el checkpoint puede continuar entrenandose con distill_student.py para adaptarlo a tareas o entornos distintos de LIBERO.
- Analisis de latencia en produccion: el script latency.py permite medir el tiempo de inferencia por chunk de accion, dato necesario para decidir si el modelo cumple los requisitos de control en tiempo real.
- Evaluacion comparativa de horizontes de accion: al soportar K=10 y K=1, permite estudiar el compromiso entre frecuencia de replanificacion y estabilidad de la politica en tareas de pick-and-place.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| chunk_mse_teacher (validacion, mejor) | 0,1527 (paso 5000) |
| chunk_mse_gt (validacion, mejor) | 0,2023 (paso 5000) |

No se han publicado resultados de benchmarks de exito en tareas LIBERO (success rate) en la informacion disponible. Los unicos datos numericos son las perdidas de validacion frente al profesor y frente al ground truth.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 436M de parametros totales y pesos en safetensors de 0,9 GB, la inferencia en precision completa requeriria del orden de 2-3 GB de VRAM, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles. Por tamano, el modelo cabria en GPUs consumer como RTX 3060/4060 en adelante, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo (0,9 GB), aunque no confirmado.
- Opciones de despliegue: libreria lerobot (segun library_name); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor proporciona un script latency.py para medirlos, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| student_8L_spread_ffn_fused_shallow_pi_v2 | 436M totales (84,51M experto) | no disponible | chunk_mse_teacher 0,1527 | no disponible | Hugging Face (0 descargas) |
| lerobot/smolvla_libero (profesor) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| SmolVLA (modelo base de Lerobot) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la unica referencia solida es el profesor lerobot/smolvla_libero, del que este checkpoint es una version reducida.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; es un riesgo para produccion.
- No se declaran idiomas soportados; el modelo esta especializado en instrucciones para LIBERO y no se garantiza generalizacion multilingue.
- Al ser un student destilado de 8 capas, es esperable una perdida de precision respecto al profesor; el chunk_mse_gt de 0,2023 frente al de teacher de 0,1527 sugiere cierta brecha de rendimiento.
- No hay resultados publicados de tasa de exito en LIBERO, solo perdidas de validacion, por lo que no se puede afirmar su rendimiento real en tareas.
- El repositorio no tiene descargas ni likes y la model card es minima; la madurez y el soporte de la comunidad son practicamente nulos.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado para este checkpoint.
- Es un modelo de robotica, no un modelo de lenguaje general; no debe usarse para generacion de texto, codigo o conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/briskVLA/student_8L_spread_ffn_fused_shallow_pi_v2
- Modelo base (profesor): https://huggingface.co/lerobot/smolvla_libero
- Run de entrenamiento en W&B: https://wandb.ai/djonnala-carnegie-mellon-university/briskVLA/runs/d599c48d
