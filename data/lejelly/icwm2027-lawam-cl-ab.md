# lejelly/icwm2027-lawam-cl-ab

## Resumen

`lejelly/icwm2027-lawam-cl-ab` es un conjunto de checkpoints experimentales derivados de `jialei02/lawam-pretrain-lerobot`, un modelo de politica robotica tipo vision-language-action (VLA) construido sobre la familia LaWAM. El autor lo publica como material de investigacion para estudiar aprendizaje continuo: entrena secuencialmente las tareas 1 a 5 de los benchmarks LIBERO-Goal y LIBERO-Object, con 1.000 actualizaciones por tarea, tres semillas distintas (43, 44 y 45) y varios regimenes de perdida (solo accion, destilacion de accion latente, prediccion latente y una variante con caracteristicas predichas inyectadas en el experto de accion).

No es un modelo de proposito general sino un artefacto de investigacion que permite comparar experimentalmente condiciones de continuacion (`off`, `d`, `onpd`, `onpd_in`) y medir olvido catastrófico tarea a tarea. Su relevancia es metodologica: ofrece 100 puntos temporales almacenados por tarea aprendida, lo que permite reconstruir trayectorias de aprendizaje y deterioro sin reentrenar. El repositorio pesa 221,2 GB y contiene tensores en fp32 que se superponen sobre el modelo base (revision `bc450905`), lo que simplifica la reproduccion pero exige cargar primero el modelo preentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica robotica VLA tipo LaWAM (base: jialei02/lawam-pretrain-lerobot); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints almacenados en fp32) |
| Idiomas soportados | No disponible (modelo de accion robotica) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`stage<k>.safetensors`), mas `processor_*`, `policy_config` y `action_stats.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `jialei02/lawam-pretrain-lerobot`, de la que no se publica descripcion estructural en la informacion disponible. Los checkpoints incluidos son tensores entrenados en fp32 que deben sobrescribirse sobre la revision `bc450905` del base; el resto de pesos queda sin cambios.

El entrenamiento consiste en un procedimiento de aprendizaje continuo sobre LIBERO-Goal y LIBERO-Object: tareas 1 a 5 en orden, 1.000 actualizaciones por tarea, 100 puntos temporales almacenados por tarea y semillas 43, 44 y 45. Se evaluan cuatro condiciones de perdida: `off` (solo perdida de accion), `d` (accion mas 0,1 x destilacion de accion latente, con el world model congelado en su estado preentrenado), `onpd` (accion mas 0,1 x perdida de prediccion latente mas 0,1 x destilacion) y `onpd_in` (las mismas perdidas pero pasando tambien las caracteristicas predichas al experto de accion). Existe ademas `seed43_repeat`, un segundo entrenamiento de la semilla 43 en Goal, tareas 1 a 3, para estimar variabilidad. Los datos de entrenamiento provienen del dataset `jialei02/libero_merged_no_noops_20hz`.

## Capacidades

- Ejecucion de politicas de manipulacion robotica sobre tareas LIBERO-Goal y LIBERO-Object.
- Aprendizaje continuo secuencial con evaluacion por tarea y por condicion de perdida.
- Uso de un world model (latent prediction) y destilacion de accion latente como perdidas auxiliares.
- Inyeccion de caracteristicas predichas en el experto de accion (condicion `onpd_in`).
- Reproducibilidad experimental con tres semillas y un repeat de la semilla 43.
- Preprocesado y postprocesado proporcionados (`processor_*`, `action_stats.json`).
- Generacion de texto, codigo, vision general, tool calling y agentes: no disponible en la informacion; el artefacto esta orientado a control robotico.

## Casos de uso

- Estudio de olvido catastrofico: comparar el rendimiento en las tareas 1 a 5 antes y despues de cada `stage<k>` permite cuantificar cuanto se degrada una tarea antigua al entrar en una nueva, por semilla y condicion.
- Ablacion de perdidas auxiliares: las condiciones `off`, `d`, `onpd` y `onpd_in` estan disenadas para aislar el efecto de la destilacion latente y de la prediccion latente, asi que sirven como base directa de una tabla comparativa en un paper.
- Analisis de trayectorias de aprendizaje: los 100 puntos temporales por tarea permiten trazar curvas de recompensa o error frente a actualizaciones sin volver a entrenar.
- Validacion de metodos de replay o regularizacion: al fijar exactamente el mismo presupuesto (1.000 actualizaciones por tarea, mismas semillas), cualquier metodo nuevo puede compararse contra estos checkpoints como linea base.
- Investigacion sobre world models en robotica: la variante `d` congela el world model, mientras que `onpd` y `onpd_in` lo coentrenan, lo que permite estudiar el papel del modelo de mundo en la retencion de habilidades.
- Replicacion de experimentos VLA: al superponer los tensores sobre la revision `bc450905` del base, un laboratorio puede montar el pipeline completo (LIBERO-Goal y LIBERO-Object) con muy pocos pasos de integracion.
- Evaluacion de robustez entre semillas: `seed43_repeat` frente a `seed43` permite acotar la variacion atribuible solo a la inicializacion en Goal, tareas 1 a 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo (LIBERO-Goal y LIBERO-Object, tareas 1 a 5, 1.000 actualizaciones por tarea) pero no reporta tasas de exito ni metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 221,2 GB y almacena checkpoints redundantes de multiples semillas, condiciones y stages en fp32, de modo que el peso del modelo individual no se deduce de ese dato.
- GPU recomendadas: no disponible en la informacion. El modelo base y los entrenamientos LIBERO se ejecutan habitualemente en GPU de datacenter, pero no se especifica hardware concreto.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se proporcionan modelos comparables con datos verificables en la informacion.

## Limitaciones y advertencias

- Los checkpoints no son autonomos: exigen cargar primero `jialei02/lawam-pretrain-lerobot` en la revision `bc450905` y sobreescribir tensores; usarlos aisladamente produce resultados invalidos.
- Ambito reducido a LIBERO-Goal y LIBERO-Object (tareas 1 a 5, Goal hasta la tarea 3 en `seed43_repeat`); no hay evidencia de generalizacion fuera de esas suites.
- Repositorio de 221,2 GB con duplicacion de stages y condiciones, lo que complica el almacenamiento y la descarga en entornos limitados.
- Sin metricas publicadas de exito ni de olvido: cualquier afirmacion de rendimiento requiere evaluacion propia.
- No hay informacion sobre sesgos, idiomas, limites de contexto ni modo de fallo del sistema de accion.
- Licencia MIT permite uso comercial del artefacto, pero debe respetarse la licencia y las condiciones del modelo base y del dataset `jialei02/libero_merged_no_noops_20hz`.
- Uso en produccion desaconsejado dado que es un artefacto experimental de aprendizaje continuo, no un modelo validado para despliegue.
- Descargas y likes a cero en el momento de la consulta y actualizacion reciente (diciembre de 2026): puede ser un artefacto en evolucion.

## Enlaces

- Hugging Face: https://huggingface.co/lejelly/icwm2027-lawam-cl-ab
- Modelo base: https://huggingface.co/jialei02/lawam-pretrain-lerobot
- Dataset: https://huggingface.co/datasets/jialei02/libero_merged_no_noops_20hz
