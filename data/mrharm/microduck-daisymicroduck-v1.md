# mrharm/microduck-daisymicroduck-v1

## Resumen

`mrharm/microduck-daisymicroduck-v1` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un fichero ONNX que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, pensado para ejecutarse en bucle continuo sobre el robot real ("perpetual policy"), cargándose en una ranura de política del daemon `robotctl`.

El modelo resuelve la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio de retos `microduck-challenges`, entrenada con el framework `mjlab-microduck 0.1.0` sobre 4096 entornos paralelos y hasta 5000 iteraciones, con checkpoint final en 4800 y semilla 5464. La observación se normaliza dentro del propio `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto sin preprocesado adicional.

Es relevante porque ejemplifica el flujo actual de despliegue de políticas RL en robótica de bajo coste: un artefacto ONNX autocontenido, un manifiesto con esquema versionado y un comando de carga en el robot. El autor la describe con humor como "Daisy is just a bad ninja", sin más detalle sobre el comportamiento aprendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de control entrenada con aprendizaje por refuerzo (red neuronal; topología no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política reactiva por paso, 50 Hz) |
| Tipos de cuantizacion | no disponible (artefacto ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Observaciones | 61 dimensiones, en bruto (normalizador incluido en el ONNX) |
| Acciones | 14 dimensiones |
| Frecuencia de control | 50 Hz |
| Modo de ejecución | perpetuo, hasta recibir orden de parada |

## Arquitectura y entrenamiento

La información disponible no describe la topología de la red (capas, tamaño de capas ocultas ni número de parámetros). Se sabe que es una política de refuerzo entrenada con `mjlab-microduck 0.1.0` (commit `1efd853be`) para la tarea `Mjlab-SockHeist6m-MicroDuck`, con 4096 entornos simulados en paralelo, un máximo de 5000 iteraciones y semilla 5464. El checkpoint publicado corresponde a la iteración 4800.

El entrenamiento se lanzó el 2026-12-16 a las 06:44:35 UTC desde el repositorio `pollen-robotics/microduck-challenges`, rama `main`, commit `1960b833d`, con registro en TensorBoard. El autor advierte explícitamente de que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Control locomotor del robot microduck mediante política reactiva a 50 Hz.
- Ejecución perpetua: la política corre de forma continua hasta que se le indica lo contrario.
- Normalización de observaciones integrada en el modelo ONNX, permitiendo alimentar observaciones en bruto.
- Compatibilidad con el sistema de ranuras de política del daemon `robotctl`.
- Empaquetado con `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Despliegue de una marcha en el robot microduck: cargar la política con `sudo robotctl policy load <slot> mrharm/microduck-daisymicroduck-v1` y dejarla correr de forma continua en la ranura indicada.
- Investigación en locomoción con RL: usar esta política como línea base o punto de partida para comparar con otras políticas entrenadas sobre las mismas tareas de `microduck-challenges`.
- Reproducción de experimentos: reentrenar con el comando documentado (4096 entornos, 5000 iteraciones, semilla 5464) para estudiar la variabilidad entre ejecuciones de entrenamiento RL.
- Integración en pipelines de robótica con `robotctl`: aprovechar el manifiesto de esquema 2 para gestionar versiones de políticas en distintas ranuras del daemon.
- Evaluación de artefactos ONNX en robótica: servir como ejemplo de política autocontenida con normalizador embebido para probar cadenas de despliegue.
- Docencia y prototipado: ilustrar el ciclo completo simulación-entrenamiento-despliegue en un robot cuadrúpedo de bajo coste con un único fichero ONNX y un manifiesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el artefacto es un ONNX de política, por lo que el modelo es presumiblemente muy pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible. La inferencia a 50 Hz de una política de control pequeña es compatible con CPU; no hay datos que confirmen requisitos específicos.
- Cabe en GPU de consumo: no disponible, aunque por el tamaño del artefacto es esperable que sí; no confirmado en la información.
- Opciones de despliegue: el daemon `robotctl` del robot microduck cargando `policy.onnx` desde una ranura de política; también es desplegable como ONNX en cualquier runtime compatible con ONNX (no documentado por el autor).
- Latencia y throughput estimados: 50 Hz de frecuencia de control según la model card; no se publican latencias medidas.

## Comparativa con modelos similares

No se han identificado políticas comparables en la información disponible. El repositorio `microduck-challenges` alberga otras políticas de la misma familia, pero no se dispone de sus especificaciones ni resultados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial, modificación o redistribución.
- Ausencia de métricas: no hay benchmarks, curvas de recompensa ni evaluación del comportamiento aprendido; el único comentario del autor es "Daisy is just a bad ninja".
- Arquitectura no documentada: se desconoce el número de parámetros y la topología de la red.
- Entrenamiento no bit-reproducible: el propio autor advierte de que repetir el entrenamiento no produce los mismos pesos.
- Política específica de una tarea y un robot: está entrenada para `Mjlab-SockHeist6m-MicroDuck` sobre microduck; no es transferible a otros robots ni tareas sin reentrenamiento.
- Sin datos sobre sesgos, alucinación ni comportamiento fuera de distribución en el robot real.
- Riesgo de seguridad física: al ser una política perpetua que mueve actuadores reales, debe supervisarse el despliegue en el robot.

## Enlaces

- Hugging Face: https://huggingface.co/mrharm/microduck-daisymicroduck-v1
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
