# Clevin10/microduck-fwd35

## Resumen

`microduck-fwd35` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un artefacto de robótica que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse en bucle indefinido ("perpetual policy") como marcha cargada en una ranura de política del daemon `robotctl`.

El modelo se publica en formato ONNX (`policy.onnx`) junto con un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. La normalización de observaciones está embebida en el propio ONNX, de modo que el robot puede alimentarlo con observaciones en bruto. El repositorio ocupa 0,0 GB, lo que indica un artefacto muy ligero, coherente con una política de control de dimensión reducida.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline completo de entrenamiento RL en simulación (mjlab) para un robot open source, con instrucciones exactas de reproducción (commit, semilla, checkpoint y comando). No hay información pública sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con aprendizaje por refuerzo (RL) en simulación (mjlab); arquitectura de red no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Libreria | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el entorno `Mjlab-Sprint2m-MicroDuck`, definido en el repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `49ceb36fc`). El entrenamiento partió de la base `mjlab-microduck 0.1.0 @ 1efd853be`, con semilla 1, checkpoint 1000 y un máximo de 3000 iteraciones del agente sobre 3072 entornos paralelos (`--env.scene.num-envs 3072`). El registro se realizó con TensorBoard bajo el nombre de ejecución `fwd35`.

El autor advierte explícitamente de que el entrenamiento RL en GPU no es reproducible bit a bit entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos. La normalización de observaciones está integrada en `policy.onnx`, por lo que el consumidor debe enviar observaciones sin preprocesar. No se documentan en la información disponible detalles sobre la topología de la red (capas, activaciones, número de parámetros) ni sobre técnicas como dominios aleatorizados o recompensas específicas.

## Capacidades

- Control locomotor continuo del robot microduck a 50 Hz mediante una política "perpetual" que se ejecuta hasta recibir orden de parada.
- Mapeo directo de observaciones de 61 dimensiones a 14 acciones, con normalización embebida en el modelo ONNX.
- Carga y ejecución en robot real mediante el daemon `robotctl` (`sudo robotctl policy load <slot> Clevin10/microduck-fwd35`).
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck (`manifest.json`).
- Reproducibilidad del procedimiento de entrenamiento mediante comando, commit, semilla y checkpoint documentados.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni multilingüismo: es un artefacto de robótica.

## Casos de uso

- Marcha por defecto en el robot microduck: cargar la política en una ranura con `robotctl policy load` y dejar que el robot camine de forma continua; es adecuada porque está entrenada específicamente para la tarea `Sprint2m` sobre la morfología y las acciones del microduck.
- Comparación de políticas en una misma ranura: al ser una política "perpetual" con manifiesto conforme al esquema 2, permite intercambiarla con otras políticas del mismo robot para evaluar marchas alternativas sin cambiar el pipeline de control.
- Reproducción de experimentos de RL en simulación: el comando documentado con `uv sync`, 3072 entornos y semilla 1 permite a un investigador regenerar una política comparable y estudiar la variabilidad entre máquinas.
- Docencia y formación en robótica con RL: el flujo completo (entorno mjlab, entrenamiento con TensorBoard, exportación a ONNX, despliegue con `robotctl`) sirve como ejemplo didáctico de extremo a extremo para un cuadrúpedo open source.
- Integración en pipelines de pruebas de control: al ser un ONNX ligero con normalización embebida, puede ejecutarse en un bucle de simulación o de hardware-in-the-loop sin dependencias de normalización externas.
- Base para ajuste fino o continuación de entrenamiento: el checkpoint 1000 y la configuración documentada permiten partir de este punto para experimentar con variantes de la tarea `Sprint2m-MicroDuck`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, distancia recorrida, estabilidad ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política tiene 61 entradas y 14 salidas, por lo que el consumo esperado es mínimo, pero no se documenta una cifra.
- GPU recomendadas: no disponible para inferencia; para reentrenar, la configuración usa 3072 entornos paralelos en GPU, sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del artefacto, aunque no se confirma en la información disponible.
- Opciones de despliegue: `robotctl` en el robot microduck; el artefacto ONNX puede cargarse con runtime ONNX estándar, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles; la política está diseñada para ejecutarse a 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck ni modelos comparables de la misma categoría con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Entrenamiento RL no reproducible bit a bit: los pesos exactos no se regeneran en otra máquina aunque se repita el comando y la semilla.
- Arquitectura de red y número de parámetros no documentados, lo que dificulta auditar el modelo o estimar su coste computacional.
- Es una política específica para la tarea `Sprint2m` y la morfología del microduck; no se garantiza transferencia a otros robots, tareas o condiciones.
- No hay métricas publicadas de robustez, estabilidad ni comportamiento ante perturbaciones.
- El pipeline es de robótica: no debe evaluarse como modelo de lenguaje ni usarse para tareas de texto, visión o razonamiento.
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo relevante es de fallo de control en el robot real, por lo que conviene validar en simulación antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clevin10/microduck-fwd35
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
