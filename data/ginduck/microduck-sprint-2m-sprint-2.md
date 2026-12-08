# GinDuck/microduck-sprint-2m-sprint-2

## Resumen

microduck-sprint-2m-sprint-2 es una política de control por refuerzo entrenada para el robot cuadrúpedo microduck de Pollen Robotics, un robot de sobremesa de bajo coste usado en investigación y docencia. El modelo no es un modelo de lenguaje: es una política de locomoción que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetada en formato ONNX para su ejecución directa en el robot o en simulación. La desarrolla el usuario GinDuck dentro del ecosistema de retos de microduck, y sigue una receta de entrenamiento compartida por otro autor de la comunidad (TheSauceman).

El objetivo declarado es la velocidad bruta: la política aprende a correr inclinándose hacia delante y completa cada carrera en aproximadamente 1,2 segundos. Es una política "perpetua", es decir, se ejecuta de forma continua hasta que el sistema la detiene, y se carga en una ranura de política del daemon del robot. Su relevancia es acotada pero clara: sirve como referencia reproducible (semilla, commit y comando documentados) para experimentos de aprendizaje por refuerzo en robótica de bajo coste, y como entrada en las clasificaciones de la Microduck Arena.

El repositorio es extremadamente pequeño (0,0 GB según Hugging Face), con 19 descargas y sin likes en el momento de la consulta. No hay información sobre licencia, idiomas ni publicación de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (reinforcement learning) exportada a ONNX; arquitectura de red no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje); ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye como `policy.onnx` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política se entrena con el stack mjlab-microduck (versión 0.1.0, commit 1efd853be), sobre el repositorio microduck-challenges, rama race-2, commit b44f7ffc9. El entrenamiento usa 4096 entornos paralelos, un máximo de 3000 iteraciones del agente y semilla 1, con registro en TensorBoard; el checkpoint publicado corresponde a la iteración 2999. La tarea se identifica como Mjlab-Sprint2m-MicroDuck y la receta procede de TheSauceman, según indica el autor.

El modelo opera a 50 Hz con 61 dimensiones de observación y 14 acciones. Un detalle técnico relevante es que el normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesar. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: misma semilla y mismo comando producen una política comparable, no idéntica. La arquitectura interna de la red (capas, activaciones, número de parámetros) no se detalla en la información disponible.

## Capacidades

- Locomoción cuadrúpeda de tipo sprint: la política genera una marcha orientada a velocidad máxima, con inclinación del cuerpo hacia delante.
- Control continuo a 50 Hz con 61 entradas de observación y 14 salidas de acción.
- Ejecución perpetua: mantiene la marcha hasta que el daemon del robot la detiene o carga otra política.
- Despliegue directo en hardware mediante `robotctl policy load <slot> GinDuck/microduck-sprint-2m-sprint-2`.
- Inferencia con observaciones en bruto gracias al normalizador embebido en el modelo ONNX.
- Integración con el sistema de ranuras (slots) de políticas del daemon de microduck mediante `manifest.json` en esquema 2.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo generativo de lenguaje.

## Casos de uso

- Investigación en locomoción de bajo coste: cargar la política en un microduck físico para medir velocidad y estabilidad en carrera recta, usando el comando `robotctl` documentado y comparando tiempos con otras políticas del mismo reto.
- Reproducción de experimentos de RL: clonar microduck-challenges en el commit b44f7ffc9, sincronizar con `uv sync` y relanzar el entrenamiento con la misma semilla para estudiar la varianza entre ejecuciones en distintas GPU.
- Benchmarking comunitario en la Microduck Arena: la política sirve como entrada en las clasificaciones de carreras, donde cada ejecución se visualiza como repetición 3D en la aplicación QuackPack.
- Docencia en robótica y aprendizaje por refuerzo: usar la receta y el manifiesto como ejemplo completo de un pipeline que va de simulación con miles de entornos paralelos a un artefacto ONNX desplegable en un robot de sobremesa.
- Pruebas de integración del daemon: validar el flujo de carga de políticas en ranuras y el consumo de `manifest.json` en esquema 2 con un artefacto real y pequeño.
- Base para ajuste fino o continuación del entrenamiento: partir del checkpoint 2999 o de la receta para explorar variantes de recompensa orientadas a velocidad, estabilidad o eficiencia energética.
- Comparación de estrategias de marcha: contrastar esta política de sprint con políticas de trote o paso disponibles en el ecosistema microduck para analizar el compromiso entre velocidad y robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado por el autor es que la política completa cada carrera en aproximadamente 1,2 segundos; no se especifica la distancia recorrida, la métrica exacta ni las condiciones de medida, por lo que no es comparable de forma rigurosa con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único `policy.onnx`, por lo que se espera un modelo de tamaño reducido, pero no se publica el número de parámetros ni el tamaño exacto del fichero.
- GPU recomendadas: no disponible para inferencia; para reentrenar, el comando documentado usa 4096 entornos paralelos, lo que en la práctica exige una GPU de datacenter (A100, H100 o similar), aunque el autor no especifica el hardware empleado.
- Cabe en GPU de consumo: no confirmado; por el tamaño del repositorio es plausible, pero no hay dato publicado.
- Opciones de despliegue: el runtime previsto es el daemon de microduck mediante `robotctl policy load`; el artefacto ONNX puede ejecutarse con ONNX Runtime en otros entornos, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles. La política está diseñada para operar a 50 Hz (periodo de 20 ms por paso de control), pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas / salidas | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-2m-sprint-2 (GinDuck) | Política RL para microduck, ONNX | 61 obs. / 14 acciones | 50 Hz | no disponible | Hugging Face, 19 descargas |
| Otras políticas del reto microduck-challenges | Políticas RL para microduck | No disponible | No disponible | no disponible | Repositorio de retos de Pollen Robotics |
| Políticas de locomoción para cuadrúpedos de investigación (p. ej. familias de control para Unitree, ANYmal) | Políticas RL o MPC | Variables según robot | Variable | Habitualmente no comercial o mixta | Repositorios académicos y de laboratorio |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona simbólicamente y no admite instrucciones en lenguaje natural.
- Especializada en una sola tarea (sprint en carrera recta); no se documenta robustez ante terrenos irregulares, obstáculos, empujones o cambios de superficie.
- Entrenamiento no bit-reproducible: replicar el comando y la semilla produce una política comparable, no idéntica, lo que complica la auditoría exacta de resultados.
- Sin licencia declarada: no hay autorización explícita para uso comercial ni para redistribución modificada; conviene contactar con el autor antes de integrarla en un producto.
- Sin datos de sesgos ni de robustez fuera de distribución; el comportamiento ante distribuciones de observación distintas de las del entrenamiento es desconocido.
- Riesgo de fallo físico: una política de sprint puede provocar caídas o impactos en el robot; deben tomarse precauciones en el entorno de pruebas.
- Documentación mínima: no se publican parámetros, arquitectura de red, composición del dataset de entrenamiento ni métricas detalladas más allá del tiempo de carrera aproximado.
- Trazabilidad limitada: el autor referencia un repositorio y un commit externos, pero no se incluyen artefactos de entrenamiento ni curvas de aprendizaje en el repositorio del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2
- Repositorio de retos de microduck: https://github.com/pollen-robotics/microduck-challenges
- Proyecto microduck de Pollen Robotics: https://github.com/pollen-robotics/microduck
- Aplicación QuackPack (Microduck Arena, iMundo): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas (referenciada por el autor): `docs/policy-manifest.md` en el repositorio del daemon de microduck (no se proporciona URL directa)
