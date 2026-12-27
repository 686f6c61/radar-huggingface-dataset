# jamierytlewski/microduck-sprint-warm3

## Resumen

`microduck-sprint-warm3` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo se distribuye como un archivo ONNX (`policy.onnx`) acompañado de un `manifest.json` conforme al esquema 2 de microduck, y está pensado para cargarse directamente en un slot de política del robot mediante `robotctl`. El autor es el usuario de Hugging Face `jamierytlewski` y la tarea de entrenamiento se identifica como `Mjlab-Sprint2m-MicroDuck`.

Técnicamente no es un modelo de lenguaje ni un transformer generativo: es una política de locomoción reactiva, de tipo "perpétua", que se ejecuta a 50 Hz, recibe observaciones de 61 dimensiones y emite 14 acciones. Su relevancia radica en que ejemplifica el flujo moderno de entrenamiento sim-a-real en robótica con marcos como mjlab (basado en MuJoCo) e Isaac Lab, empaquetando el resultado en un artefacto ONNX listo para inferencia en el robot real sin normalización externa.

El repositorio tiene un tamaño de 0.0 GB reportado por Hugging Face, 0 descargas y 0 likes en el momento de la consulta, y no incluye información pública sobre licencia, idiomas ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para control robótico (tipo no detallado en la model card); se distribuye como grafo ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; bucle de control a 50 Hz |
| Tipos de cuantización | no disponible (artefacto ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Frecuencia de control | 50 Hz |
| Librería | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La model card no describe la topología interna de la red (capas, anchuras, activaciones ni si emplea memoria recurrente). Sí precisa que el normalizador de observaciones está embebido en `policy.onnx`, de modo que la política consume observaciones crudas sin preprocesado externo, y que el manifiesto sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento se realizó con el marco mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre el repositorio `jamierytlewski/microduck-challenges`, rama `main`, commit `8d06a72cd`, checkpoint `250`, semilla `1` y tarea `Mjlab-Sprint2m-MicroDuck`. El comando documentado usa 4096 entornos paralelos, un máximo de 750 iteraciones, logger de TensorBoard y nombre de ejecución `sprint-warm3`. El autor advierte explícitamente de que el entrenamiento no es bit-reproducible entre máquinas: repetir el pipeline con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos. No se documentan datos de entrenamiento, número de pasos, esquema de recompensas, dominio de aleatorización ni si hubo etapas de destilación o ajuste fino posteriores.

## Capacidades

- Locomoción cuadrúpeda perpetua: la política se ejecuta de forma continua hasta recibir una orden de parada, generando una marcha ("sprint") para el microduck.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 salidas de acción.
- Inferencia con observaciones crudas: el normalizador va incluido en el ONNX, lo que elimina la necesidad de replicar estadísticas de normalización en el cliente.
- Despliegue mediante `robotctl policy load <slot> jamierytlewski/microduck-sprint-warm3`.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck.
- No dispone de generación de texto, razonamiento simbólico, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Marcha por defecto del microduck: cargar la política en un slot y mantenerla activa como comportamiento base cuando no hay una tarea de nivel superior en ejecución, aprovechando su naturaleza perpetua.
- Base para políticas de nivel superior: usar esta marcha como primitiva de locomoción sobre la que un planificador externo envíe comandos de dirección o velocidad a 50 Hz.
- Validación del pipeline sim-a-real: reproducir el entrenamiento con el commit `8d06a72cd` y comparar la política resultante con este checkpoint para comprobar la estabilidad del flujo de trabajo.
- Pruebas de integración del daemon robotctl: verificar la carga de slots, la lectura del `manifest.json` con esquema 2 y la ejecución de políticas ONNX en el robot.
- Benchmark interno de locomoción: servir como referencia ("sprint-warm3", checkpoint 250, semilla 1) frente a otros checkpoints de la misma tarea `Mjlab-Sprint2m-MicroDuck`.
- Demostraciones de robótica en entornos de investigación: ejecutar una política entrenada en simulación sobre hardware real sin necesidad de infraestructura de inferencia adicional, al ser un único grafo ONNX.
- Evaluación comparativa de marcos de entrenamiento: contrastar mjlab con otros entornos (por ejemplo, Isaac Lab o MuJoCo puro) sobre la misma tarea y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, velocidad de desplazamiento, tasa de caídas, consumo ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un grafo ONNX con 61 entradas y 14 salidas, el tamaño del fichero debe ser reducido, pero el repositorio reporta 0.0 GB y no se publica el tamaño exacto de `policy.onnx`.
- GPU recomendadas: no disponible. Para entrenamiento, el comando documentado emplea 4096 entornos paralelos, lo que implica un acelerador de gama alta (no se especifica modelo).
- ¿Cabe en GPU de consumo? No disponible; por la dimensión de entrada y salida es esperable que la inferencia quepa en CPU, pero no hay datos que lo confirmen.
- Opciones de despliegue: carga directa en el robot mediante `robotctl policy load` con el runtime de microduck; ejecución del artefacto ONNX con cualquier runtime compatible con ONNX (no se documenta ninguno concreto).
- Latencia y throughput estimados: no disponible; el único dato temporal es la frecuencia de control de 50 Hz (periodo de 20 ms) a la que opera la política.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para el microduck ni sobre checkpoints alternativos de la misma tarea en el material proporcionado. La comparativa se limita a los datos del propio modelo.

| Modelo | Observación | Acciones | Frecuencia | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-sprint-warm3 | 61 | 14 | 50 Hz | ONNX + manifest | no disponible | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no hay autorización clara para uso comercial ni redistribución; conviene contactar con el autor antes de integrarlo en productos.
- Ausencia total de benchmarks: no hay evidencia publicada de robustez, tasa de éxito ni comportamiento ante perturbaciones.
- Entrenamiento no reproducible bit a bit: el propio autor advierte de que repetir el entrenamiento con la misma semilla produce pesos distintos, lo que dificulta la auditoría y la depuración.
- Arquitectura no documentada: se desconoce la topología de la red, el número de parámetros y si existe memoria interna, lo que limita el análisis de fallos.
- Naturaleza perpetua: la política "se ejecuta hasta que se le indique lo contrario", por lo que requiere mecanismos externos de parada y supervisión de seguridad en el robot real.
- Entrenamiento en simulación: no se documentan técnicas de aleatorización de dominio ni validación en hardware, por lo que el gap sim-a-real es un riesgo abierto.
- Metadatos incompletos: sin idiomas, sin licencia, sin tamaño de pesos y con 0 descargas y 0 likes, lo que sugiere un artefacto experimental de un único autor y sin validación comunitaria.
- Dependencia de versión: el manifiesto sigue el esquema 2 y el entrenamiento depende de una base concreta (`mjlab-microduck 0.1.0 @ 1efd853be`); cambios en el daemon o en la librería `microduck` pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamierytlewski/microduck-sprint-warm3
- Repositorio de microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento (microduck-challenges): https://github.com/jamierytlewski/microduck-challenges
- Commit de entrenamiento: https://github.com/jamierytlewski/microduck-challenges/tree/8d06a72cd
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
