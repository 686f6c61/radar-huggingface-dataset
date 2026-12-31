# GinDuck/microduck-sock-heist-6m-daily-1-as

## Resumen

microduck-sock-heist-6m-daily-1-as es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve la tarea "sock-heist" (desplazarse unos 6 metros), ejecutándose a 50 Hz con una observación de 61 dimensiones y 14 acciones de control. Se distribuye como un archivo ONNX con el normalizador de observaciones ya integrado, listo para cargarse directamente en un slot de política del daemon robotctl.

Es un modelo de nicho dentro del ecosistema microduck, orientado a la competición "Arena" y a la experimentación en locomoción con RL. Su relevancia radica en que demuestra el flujo completo de entrenamiento con mjlab (simulación física basada en MuJoCo) y despliegue en hardware real, con reproducibilidad documentada mediante commit, semilla y configuración exactos. El checkpoint 450 corresponde a una ejecución "daily-1" con semilla 3 que completa aproximadamente 6 metros en unos 10 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal para control robótico, detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control, observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (schema 2) |

## Arquitectura y entrenamiento

El modelo es una política de control continuo entrenada con aprendizaje por refuerzo en el entorno `Mjlab-SockHeist6m-MicroDuck`, del repositorio microduck-challenges de Pollen Robotics. La observación tiene 61 dimensiones y produce 14 acciones a 50 Hz, con el normalizador de observaciones embebido en el ONNX para aceptar observaciones crudas. El entrenamiento se realizó con mjlab-microduck 0.1.0 (commit 1efd853be) sobre 4096 entornos paralelos, 600 iteraciones máximas y semilla 3.

El checkpoint 450 se entrenó a partir del 15 de diciembre de 2026 y corresponde a la rama `daily-1` (commit 32c69bc64). El autor indica que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo `uv.lock` y semilla produce una política comparable, no los mismos pesos. No se documentan detalles de la arquitectura de red, función de recompensa ni composición del dataset (al ser RL en simulación, no hay dataset supervisado).

## Capacidades

- Política de locomoción perpetua: se ejecuta de forma continua hasta recibir una orden de parada, generando una marcha estable.
- Control a 50 Hz con observación de 61 dimensiones y 14 acciones, adaptado a la cinemática del microduck.
- Desplazamiento de aproximadamente 6 metros en unos 10 segundos en la tarea sock-heist.
- Integración directa con el daemon robotctl mediante carga en un slot de política.
- Normalización de observaciones incluida en el propio archivo ONNX.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento simbólico.

## Casos de uso

- Competición Arena de microduck: la política se carga en un slot y compite en carreras de 6 metros, donde el checkpoint 450 ofrece un tiempo de unos 10 segundos con una marcha estable.
- Investigación en locomoción con RL: sirve como punto de partida reproducible para comparar semillas, checkpoints e hiperparámetros dentro del entorno Mjlab-SockHeist6m-MicroDuck.
- Validación de pipelines sim-a-real: permite verificar el flujo completo de entrenamiento en mjlab y despliegue en hardware real mediante robotctl sin reentrenar el normalizador.
- Demostración educativa de RL para robótica: el repositorio microduck-challenges y el comando de entrenamiento documentado facilitan reproducir el experimento en un curso o taller.
- Benchmark interno de políticas: al ser una política perpetua con métrica clara (tiempo sobre 6 metros), se usa como línea base frente a nuevos checkpoints de la rama daily.
- Integración en la app QuackPack: el autor enlaza la app para seguir carreras y copas en iPhone, por lo que la política alimenta experiencias de visualización de competiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es el del autor: aproximadamente 10 segundos para recorrer 6 metros en la tarea sock-heist con el checkpoint 450.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0.0 GB y no se detallan parámetros; por la naturaleza de política de control, la huella es mínima).
- GPU recomendadas: no disponibles; la inferencia de una política de control a 50 Hz puede ejecutarse en CPU, aunque no se especifica.
- Cabe en GPU consumer: previsiblemente sí por el tamaño reducido del ONNX, aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: daemon robotctl (`sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-as`) y runtime ONNX.
- Latencia y throughput estimados: no disponibles; la política está diseñada para operar a 50 Hz.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables en la información proporcionada. Dentro del propio ecosistema microduck existirían otros checkpoints de la rama daily, pero no se documentan sus métricas ni características en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-daily-1-as | no disponible | no aplica | ~10 s sobre 6 m (autor) | no disponible | Hugging Face |
| Alternativas microduck daily | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Tarea muy específica: la política está entrenada exclusivamente para sock-heist sobre 6 metros; no generaliza a otras tareas de locomoción.
- Entrenamiento no bit-reproducible: repetir el comando con la misma semilla produce pesos distintos, lo que complica la auditoría exacta.
- Sin documentación de arquitectura de red ni de parámetros: dificulta el análisis técnico y la estimación de recursos.
- Dependencia del ecosistema microduck y del daemon robotctl: no es un modelo de propósito general y requiere el hardware y software específicos.
- Riesgo de alucinación no aplica (no es un modelo generativo de lenguaje), pero sí existe riesgo de fallo de locomoción fuera de las condiciones de simulación entrenadas.
- Sin datos de sesgos, idiomas ni benchmarks públicos.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-as
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack: https://www.imundo.ch/quackpack/
