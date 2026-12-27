# DenRakEiw/microduck-git-pull-force-v17zn-169009

## Resumen

`microduck-git-pull-force-v17zn-169009` es una política de control para el robot educativo microduck (Pollen Robotics), publicada por el usuario DenRakEiw. Se trata de un modelo de aprendizaje por refuerzo orientado a robótica, exportado en ONNX, que define una política perpetua de locomoción ("gait") con espacio de observación de 61 dimensiones y 14 acciones ejecutadas a 50 Hz.

El modelo deriva por ajuste fino de `jrubiosainz/microduck-tug-r195-5e76a3d2` y combina dos componentes en un mismo archivo: una red propia entrenada mediante self-play para los combates de "Tug of War" (cada "cup bout") y cinco "action tapes" fijas correspondientes a los bouts de rating de semillas 1 a 5, resultado de una cadena de búsquedas locales iterativas entre los autores jrubiosainz, alinalabaz y DenRakEiw. Las métricas reportadas son distancias en centímetros (por ejemplo, 169,009832 cm para la semilla principal, 169,071048 cm para la semilla 1 y 169,469362 cm para la semilla 4).

Su relevancia es acotada pero concreta: ilustra el estado del arte comunitario en políticas de RL para un robot de bajo coste, con una cadena de linaje explícita y trazada, y aporta una política perpetua lista para cargar en un slot mediante `robotctl`. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB en el momento de la consulta, y el propio autor advierte que es solo para simulación y no para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL (detalles de capas no disponibles); empaquetada con cinco action tapes fijas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2) |
| Espacio de observación | 61 dimensiones |
| Espacio de acciones | 14 acciones |
| Frecuencia de control | 50 Hz |
| Relación con modelo base | finetune de `jrubiosainz/microduck-tug-r195-5e76a3d2` |
| Librería | microduck |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna de la red (número de capas, dimensiones ocultas, tipo de capa). Lo que sí se documenta es que el primer componente es una red de "Cup" propia de Tug of War, entrenada por el autor mediante self-play y promediada a partir de sus propios checkpoints; juega todos los bouts de copa igual que en las versiones v16 a v17zm. El segundo componente son cinco action tapes de bouts de rating fijas, obtenidas por remezcla de tapes previas de la cadena de modelos de jrubiosainz y alinalabaz, refinadas mediante búsqueda local del autor.

No se indica el número de tokens o episodios de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO (no procede en este dominio). El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que se alimentan observaciones en bruto. El modelo base mencionado, `jrubiosainz/microduck-tug-r195-5e76a3d2`, no aporta su red a esta versión: el autor indica explícitamente que no se usa nada de las redes de esas entradas, solo se replica la trayectoria de bouts.

## Capacidades

- Control locomotor perpetuo del robot microduck a 50 Hz: la política se ejecuta de forma continua hasta que se le indique lo contrario.
- Mapeo de observaciones de 61 dimensiones a 14 acciones, con normalización incluida en el grafo ONNX.
- Ejecución de cinco bouts de rating deterministas (semillas 1 a 5) mediante action tapes fijas.
- Juego de bouts de copa mediante la red de self-play incluida.
- Carga directa en un slot de política del robot vía `robotctl`.
- Capacidades lingüísticas, de código, matemáticas, visión, tool calling o agentes: no disponibles; no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas de locomoción en simulación: cargar `policy.onnx` en el simulador de microduck y medir la distancia recorrida en los bouts de copa y de rating para comparar frente a checkpoints previos de la cadena (por ejemplo, `microduck-tug-r195-5e76a3d2` o `rating-v58`).
- Reproducción de resultados comunitarios de Tug of War: las cinco tapes fijas permiten reproducir exactamente los bouts de las semillas 1 a 5 con las distancias reportadas (169,071048 cm, 169,12693 cm, 168,82381 cm, 169,469362 cm y 168,55801 cm), lo que facilita la verificación de benchmarks de la comunidad.
- Como línea base en experimentos de self-play: la red de copa entrenada por self-play sirve de punto de partida para nuevos ciclos de búsqueda local o de entrenamiento, dado que el linaje de bouts está documentado paso a paso.
- Integración en pipelines de robotctl: el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zn-169009` permite desplegar la política en un slot en entornos de laboratorio con el robot microduck.
- Docencia e investigación en RL aplicado a robótica de bajo coste: el modelo ejemplifica un flujo completo de entrenamiento por self-play, exportación a ONNX y distribución vía Hugging Face con manifiesto versionado.
- Análisis de linaje y atribución en modelos colaborativos: la model card documenta la cadena de dependencias entre autores y versiones, útil para estudiar cómo se propaga la mejora incremental en proyectos comunitarios de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta distancias en centímetros para cada bout:

| Bout / semilla | Distancia (cm) | Origen del bout |
|---|---|---|
| Principal (cabecera) | 169,009832 | Red propia de copa + tapes remezcladas |
| Semilla 1 | 169,071048 | `alinalabaz/microduck-tug-rating-v58` (169,07101 cm), búsqueda de alinalabaz sobre `jrubiosainz/microduck-tug-r179-645fe756` |
| Semilla 2 | 169,12693 | `jrubiosainz/microduck-tug-r187-35f36e4a`, sin cambios |
| Semilla 3 | 168,82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d`, sin cambios |
| Semilla 4 | 169,469362 | `jrubiosainz/microduck-tug-r195-5e76a3d2`, sin cambios |
| Semilla 5 | 168,55801 | `jrubiosainz/microduck-tug-r195-5e76a3d2`, sin cambios |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se publican dimensiones de la red, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible; por el tipo de política (observación de 61 dimensiones, 14 acciones, 50 Hz) y su empaquetado en ONNX, es plausible su ejecución en CPU, pero el autor no lo confirma.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: `robotctl` (comando `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zn-169009`); al estar exportado en ONNX, es compatible con runtimes ONNX, aunque no se documentan integraciones concretas.
- Latencia y throughput estimados: no disponibles; la frecuencia de control objetivo es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / observación | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zn-169009` | Política RL (ONNX) | no disponible | 61-D obs., 14 acciones, 50 Hz | 169,009832 cm (principal); 168,55801–169,469362 cm en semillas 1–5 | no disponible | Hugging Face, 0 descargas |
| `jrubiosainz/microduck-tug-r195-5e76a3d2` | Política RL (modelo base) | no disponible | no disponible | 169,46936 cm (semilla 4); 168,55801 cm (semilla 5) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v58` | Política RL (bouts de rating) | no disponible | no disponible | 169,07101 cm (semilla 1) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r179-645fe756` | Política RL | no disponible | no disponible | 169,47068 cm (semilla 1); 169,46934 cm (semilla 4) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explícitamente: "Simulation only, not for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- El modelo se construye sobre bouts de otros autores (jrubiosainz, alinalabaz, GinDuck); el autor pide que cualquier autor que se oponga abra una discusión en la página del modelo.
- El repositorio presenta 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (27 de diciembre de 2026), por lo que no existe validación externa de su funcionamiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no es lingüístico; las limitaciones relevantes son de dominio (simulación, robot microduck, tarea de Tug of War).
- Las mejoras respecto a versiones previas son descritas por el autor como "muy ligeras" en varios bouts, con diferencias de centésimas de centímetro, por lo que la ganancia real frente a checkpoints anteriores puede ser marginal.
- El tamaño del repositorio figura como 0,0 GB, lo que puede indicar un empaquetado muy pequeño o una métrica redondeada; conviene verificar los archivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zn-169009
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r195-5e76a3d2
- Fuente de la semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v58
- Fuente de las semillas 4 y 5: https://huggingface.co/jrubiosainz/microduck-tug-r195-5e76a3d2
- Fuente de la semilla 2: https://huggingface.co/jrubiosainz/microduck-tug-r187-35f36e4a
- Fuente de la semilla 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
