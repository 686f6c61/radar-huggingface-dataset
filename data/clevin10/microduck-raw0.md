# Clevin10/microduck-raw0

## Resumen

Clevin10/microduck-raw0 es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo no es un modelo de lenguaje, sino una política neuronal de locomoción que recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, pensada para ejecutarse de forma continua ("perpetual") hasta recibir una orden de parada. Se distribuye como un fichero ONNX con el normalizador de observaciones integrado en el propio grafo.

El modelo se entrenó con el framework mjlab (versión 0.1.0) sobre la tarea Mjlab-Sprint2m-MicroDuck dentro del repositorio microduck-challenges. El checkpoint publicado corresponde a la iteración 1000 de un entrenamiento con 3072 entornos paralelos, semilla 1 y un máximo configurado de 3000 iteraciones. Su relevancia radica en que permite desplegar una marcha funcional en el robot con un único comando (`robotctl policy load`), sin necesidad de reentrenar ni de calibrar manualmente el normalizador de observaciones.

El repositorio tiene un tamaño de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y no incluye información sobre licencia ni idiomas. La model card documenta el procedimiento de reproducción del entrenamiento, aunque advierte de que el aprendizaje por refuerzo en GPU no es reproducible bit a bit entre máquinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control para robótica (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2 del manifiesto de políticas microduck) |

Especificaciones adicionales de la política:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Comportamiento | Política perpetua (se ejecuta hasta recibir orden de parada) |
| Normalizador | Integrado en `policy.onnx` (se alimentan observaciones en bruto) |
| Tarea de entrenamiento | `Mjlab-Sprint2m-MicroDuck` |
| Framework de entrenamiento | mjlab-microduck 0.1.0 (commit 1efd853be) |
| Checkpoint | 1000 |
| Semilla | 1 |
| Entornos paralelos | 3072 |
| Iteraciones máximas configuradas | 3000 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de capas, funciones de activación ni número de parámetros). Lo que sí se especifica es la interfaz de la política: 61 entradas de observación y 14 salidas de acción a 50 Hz, con el normalizador de observaciones embebido en el fichero ONNX para que el consumidor pueda pasar observaciones sin preprocesar.

El entrenamiento se realizó con aprendizaje por refuerzo en el framework mjlab (mjlab-microduck 0.1.0, commit 1efd853be) sobre el repositorio `pollen-robotics/microduck-challenges`, rama `main`, commit `4b8068eb9`. La tarea es `Mjlab-Sprint2m-MicroDuck`, con 3072 entornos paralelos, semilla 1 y un límite de 3000 iteraciones; el checkpoint publicado es el 1000. El comando de reproducción documentado es `uv run train Mjlab-Sprint2m-MicroDuck --env.scene.num-envs 3072 --agent.max-iterations 3000 --agent.seed 1 --agent.logger tensorboard --agent.run-name raw0`. La model card advierte explícitamente de que repetir el entrenamiento con el mismo código, `uv.lock`, comando y semilla produce una política comparable, pero no los mismos pesos, porque el aprendizaje por refuerzo en GPU no es reproducible bit a bit entre máquinas.

## Capacidades

- Locomoción continua del robot microduck: la política es perpetua y se ejecuta hasta que se le indica lo contrario, funcionando como una marcha cargada en una ranura de política.
- Control en bucle cerrado a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en el modelo ONNX, lo que simplifica la integración en el daemon del robot.
- Despliegue directo mediante `sudo robotctl policy load <slot> Clevin10/microduck-raw0`.
- Compatibilidad con el esquema 2 del manifiesto de políticas microduck (`docs/policy-manifest.md` en el repositorio del daemon).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es exclusivamente una política de control motor.

## Casos de uso

- Marcha por defecto en el robot microduck: cargar la política en una ranura con `robotctl policy load` para que el robot camine de forma continua en laboratorio o en demos, aprovechando que la política es perpetua y no requiere reenvío de instrucciones.
- Investigación en locomoción con RL: usar esta política como línea base (checkpoint 1000, semilla 1) para comparar con políticas entrenadas con más iteraciones o hiperparámetros distintos dentro de `microduck-challenges`.
- Reproducción de experimentos: seguir el comando documentado con `uv sync` y `uv run train` para generar políticas comparables y estudiar la variabilidad entre ejecuciones de RL en GPU.
- Integración en el daemon del robot: al incluir el normalizador dentro de `policy.onnx` y seguir el esquema 2 del manifiesto, la política se puede cargar sin escribir código de preprocesado específico.
- Evaluación de robustez de marchas: ejecutar la política en el simulador mjlab o en el robot físico para medir estabilidad, velocidad y consumo antes de desplegar políticas más entrenadas.
- Docencia y prototipado en robótica: ejemplo completo y reproducible de un pipeline de RL (entorno, entrenamiento con 3072 entornos paralelos, exportación a ONNX y despliegue en robot) para cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, velocidad de marcha, tasa de caídas ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM para inferencia: no disponible; al ser una política de control de 61 entradas y 14 salidas en formato ONNX, el requisito de memoria es previsiblemente muy bajo, pero no se publica una cifra.
- GPU recomendadas: no disponible. La inferencia en el robot probablemente se ejecuta en CPU mediante ONNX Runtime, aunque la model card no lo confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el despliegue documentado es mediante el daemon del robot con `robotctl policy load`; el artefacto es `policy.onnx`, ejecutable con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponible; la única referencia temporal es la frecuencia de control de 50 Hz.
- Hardware de entrenamiento: no disponible; el entrenamiento usó 3072 entornos paralelos y el autor advierte de no reproducibilidad bit a bit en GPU, pero no especifica el modelo de GPU.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables en la documentación proporcionada. La model card únicamente referencia el repositorio `pollen-robotics/microduck-challenges` como origen del entrenamiento, sin listar otras políticas publicadas para el mismo robot.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clevin10/microduck-raw0 | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se especifica licencia: no hay autorización explícita para uso comercial ni para redistribución de los pesos.
- No se documenta la arquitectura interna ni el número de parámetros, lo que dificulta auditar el modelo o estimar su coste computacional.
- El checkpoint corresponde a la iteración 1000 de un máximo configurado de 3000: la política puede estar por debajo de su convergencia y no representa necesariamente el mejor rendimiento alcanzable en la tarea.
- El entrenamiento no es reproducible bit a bit: los pesos publicados no se pueden regenerar de forma idéntica, solo obtener una política comparable.
- La política es perpetua y no tiene mecanismo de parada propio documentado; la parada depende del daemon del robot.
- No hay métricas publicadas de robustez, tasa de caída, velocidad ni comportamiento ante perturbaciones, por lo que no se puede evaluar su idoneidad para producción sin pruebas adicionales.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB, lo que sugiere que el artefacto puede no estar completamente subido o que la información de tamaño no es fiable.
- No se declaran sesgos ni limitaciones idiomáticas porque el modelo no procesa lenguaje; las limitaciones relevantes son de control motor y de dominio (robot microduck).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clevin10/microduck-raw0
- Repositorio microduck (robot): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges (entrenamiento): https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
