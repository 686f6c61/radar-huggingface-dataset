# larsbackup/TIDE_planner_optim_states

## Resumen

TIDE_planner_optim_states es un repositorio de artefactos de entrenamiento publicado por el usuario larsbackup dentro del proyecto TIDE, un sistema de conduccion autonoma basado en un modelo de mundo de video (Wan2.1-T2V-1.3B continuado en preentrenamiento) mas cabezas de planificacion. Este repositorio concreto no contiene pesos de inferencia, sino los estados del optimizador AdamW (`optim.pt`) de 504 checkpoints pertenecientes a 188 ejecuciones de entrenamiento de cabezas de planificador.

Su relevancia es puramente operativa para reproducibilidad: permite reanudar o ramificar el entrenamiento de una cabeza de planificacion desde un checkpoint intermedio, algo que no es posible solo con los pesos (`heads.pt`) del repositorio hermano `TIDE_planner_heads`. Para inferencia no se necesita este repositorio; basta con los ficheros de cabezas.

El repositorio ocupa 50,5 GB y se publica como snapshot final tras el cierre del proyecto (4 de diciembre de 2026), con todas las ejecuciones completadas, incluidas las de menos etiquetas (`ip_lf*`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefactos de estado del optimizador; el proyecto asociado usa Wan2.1-T2V-1.3B como modelo de mundo de video) |
| Parametros totales | No disponible (depende de la cabeza de planificador y del modelo base Wan2.1-T2V-1.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | `optim.pt` (estados AdamW en PyTorch); los pesos de inferencia estan en `heads.pt` del repositorio `TIDE_planner_heads` |

## Arquitectura y entrenamiento

El contenido del repositorio son estados de optimizador AdamW (`optim.pt`) generados durante el entrenamiento de 188 ejecuciones de cabezas de planificacion, con 504 checkpoints en total. Cada ejecucion aparece con un numero variable de checkpoints (entre 1 y 6 segun la lista del README). El modelo base del proyecto TIDE es Wan2.1-T2V-1.3B, un modelo de generacion de video texto-a-video de 1,3 mil millones de parametros, sometido a preentrenamiento continuado para la tarea de conduccion, sobre el que se entrenan las cabezas de planificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de alineacion como RLHF o DPO. La nomenclatura de las ejecuciones sugiere distintos regimenes de entrenamiento (por ejemplo, prefijos `grpo_` para optimizacion de politica con recompensa, `ae_` para variantes de autoencoder o ajuste, `ip_` para planificacion interactiva, `gj_` para una familia de experimentos), pero el README no detalla los hiperparametros ni los datos; estos se encuentran en el fichero `state.json` de cada ejecucion, que reside en el repositorio `TIDE_planner_heads`.

La estructura de ficheros es `<run>/<step>/<file>`, correspondiente a `runs/<run>/ckpt/<step>/` en el servidor original. Para reanudar o ramificar con el codigo `tide` es necesario tanto `model.safetensors` como `optim.pt`, y se puede iniciar una rama con `--init_from runs/<trunk>/ckpt/<step>`. El repositorio incluye un `manifest.json` con bytes y hashes SHA-256 de cada fichero de pesos para verificar integridad.

## Capacidades

- No es un modelo de inferencia: no genera texto, codigo ni imagenes por si mismo.
- Permite reanudar el entrenamiento de cabezas de planificador desde cualquiera de los 504 checkpoints almacenados.
- Permite ramificar entrenamientos (`--init_from`) conservando el estado completo del optimizador AdamW.
- Sirve como archivo de reproducibilidad de 188 ejecuciones de experimentos del proyecto TIDE.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por si mismo.
- No incluye modo de pensamiento, vision ni audio como capacidades propias.

## Casos de uso

- Reproduccion de experimentos: un investigador puede descargar este repositorio junto con `TIDE_planner_heads` en un mismo directorio y reconstruir el estado exacto de entrenamiento de cualquiera de las 188 ejecuciones para verificar resultados publicados.
- Reanudacion de entrenamientos interrumpidos: si un entrenamiento de cabeza de planificador se detuvo en un paso intermedio, cargar `optim.pt` y `model.safetensors` del mismo `<run>/<step>/` permite continuar sin perder el estado de los momentos de AdamW.
- Ramificacion de experimentos: usando `--init_from runs/<trunk>/ckpt/<step>` se puede iniciar una nueva ejecucion desde un checkpoint concreto, comparando variantes de hiperparametros sin partir de cero.
- Analisis de dinamica de entrenamiento: los estados del optimizador a lo largo de 504 checkpoints permiten estudiar la evolucion de momentos y varianzas durante el ajuste de las cabezas de planificacion.
- Auditoria de integridad: el `manifest.json` con SHA-256 permite verificar que los ficheros descargados coinciden con los originales antes de reutilizarlos en produccion o investigacion.
- Archivado a largo plazo del proyecto TIDE: el snapshot final agrupa todas las ejecuciones completadas, incluidas las de menos etiquetas (`ip_lf*`), como referencia historica del proyecto.
- Comparativa de regimenes de entrenamiento: la nomenclatura de ejecuciones (familias `grpo_`, `ae_`, `ip_`, `gj_`, `un_`, `xr_`) facilita seleccionar checkpoints de distintos regimenes para estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Este repositorio contiene estados de optimizador, no un modelo evaluable; los resultados, si existen, corresponderian a los repositorios hermanos del proyecto TIDE.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos de inferencia.
- VRAM estimada para reanudar entrenamiento: no disponible en la informacion proporcionada; depende del modelo base (Wan2.1-T2V-1.3B) y de las cabezas de planificador, y tipicamente requiere GPU de centro de datos.
- GPU recomendadas: no disponible; para el modelo base Wan2.1-T2V-1.3B se suele requerir al menos una GPU con memoria suficiente para el modelo y los estados del optimizador, pero no se especifica en la informacion.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no aplica para inferencia (usar `heads.pt` del repositorio `TIDE_planner_heads`). Para entrenamiento se usa el codigo `tide` del proyecto.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 50,5 GB, por lo que se necesita espacio en disco equivalente mas el de los repositorios hermanos si se descargan conjuntamente.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo comparable a otros modelos de lenguaje o de vision; es un archivo de estados de optimizador de un proyecto de investigacion especifico. Como referencia del proyecto, el modelo base asociado es Wan2.1-T2V-1.3B (1,3 mil millones de parametros, generacion de video texto-a-video), pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: sin `heads.pt` y `model.safetensors` del repositorio `TIDE_planner_heads`, los ficheros `optim.pt` no producen predicciones.
- Licencia "other": no se especifican los terminos exactos; es necesario consultar la licencia del proyecto TIDE y de Wan2.1 antes de cualquier uso comercial.
- Los estados del optimizador estan ligados a la version exacta del codigo `tide` y a la configuracion de cada ejecucion; cargarlos con otra version puede fallar o producir resultados incorrectos.
- Los ficheros `state.json` contienen rutas absolutas del servidor original sustituidas por variables (`$TIDE_BIG`, `$WS`, `$DS`); es necesario definir esas variables o reescribir las rutas para reanudar.
- El repositorio ocupa 50,5 GB; la descarga completa puede ser costosa y no es necesaria si solo se quiere inferencia.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma porque no es un modelo generativo de texto.
- Las ejecuciones con menos etiquetas (`ip_lf*`) pueden tener un rendimiento inferior en la tarea de planificacion; el README indica que estan completas, pero no aporta metricas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/TIDE_planner_optim_states
- Repositorio de cabezas de planificador (necesario para inferencia y para `state.json`): https://huggingface.co/larsbackup/TIDE_planner_heads
- Repositorio de modelos de video preentrenados: https://huggingface.co/larsbackup/TIDE_wan_pretrain
- Repositorio de snapshots extra: https://huggingface.co/larsbackup/TIDE_wan_snapshots_extra
- Repositorios de estados de optimizador del modelo de video (partes 1 a 3): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part1 , https://huggingface.co/larsbackup/TIDE_wan_optim_states_part2 , https://huggingface.co/larsbackup/TIDE_wan_optim_states_part3
- Modelo base Wan2.1-T2V-1.3B: no se proporciona enlace en la informacion disponible.
