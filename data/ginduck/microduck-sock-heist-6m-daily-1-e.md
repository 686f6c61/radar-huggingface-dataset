# GinDuck/microduck-sock-heist-6m-daily-1-e

## Resumen

microduck-sock-heist-6m-daily-1-e es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics. Forma parte de la serie "daily" del autor GinDuck, en concreto el checkpoint 50 de un entrenamiento con semilla nueva orientado a la tarea "sock-heist" (caminar unos 6 metros en aproximadamente 10 segundos). El modelo se distribuye como un archivo ONNX con el normalizador de observaciones ya integrado, listo para cargarse en un slot de política del demonio `robotctl`.

Técnicamente es una política perpetua que opera a 50 Hz, con un espacio de observación de 61 dimensiones y 14 acciones. No es un modelo de lenguaje ni un sistema multimodal: es un controlador de locomoción entrenado con RL en el entorno de simulación `mjlab-microduck` (basado en MuJoCo/MJLab), dentro del repositorio de retos `microduck-challenges`. Su relevancia radica en que permite reproducir y desplegar en hardware real una política de marcha entrenada con un pipeline completamente abierto y versionado (commit, semilla, comando de entrenamiento).

El repositorio tiene un tamaño de 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es un artefacto experimental de una serie diaria de experimentos más que un modelo consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para RL (red neuronal; arquitectura interna no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva perpetua a 50 Hz; observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

El modelo es una política de refuerzo entrenada en el entorno `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`, commit `32c69bc64`. El entrenamiento se realizó con `mjlab-microduck 0.1.0` (commit `1efd853be`), 4096 entornos paralelos, 600 iteraciones máximas del agente, semilla 3 y registro en TensorBoard con nombre de ejecución `daily-1`. El checkpoint publicado es el 50, iniciado el 2026-12-15.

La política consume observaciones brutas de 61 dimensiones y produce 14 acciones a 50 Hz; el normalizador de observaciones está embebido en `policy.onnx`, por lo que el consumidor debe alimentar observaciones sin preprocesar. Se describe como una política "perpetua": se ejecuta de forma continua hasta que se le indique lo contrario, comportándose como una marcha cargada en un slot de política. El autor advierte que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción bípeda del robot microduck: marcha perpetua a 50 Hz para la tarea "sock-heist".
- Recorrido de aproximadamente 6 metros en unos 10 segundos según la descripción del autor.
- Control reactivo basado en observaciones de 61 dimensiones y 14 acciones.
- Carga directa en un slot de política mediante `robotctl policy load`.
- Normalización de observaciones integrada en el ONNX (entrada de observaciones brutas).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Despliegue en hardware microduck: cargar la política en un slot con `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-e` para que el robot ejecute la marcha de forma continua en pruebas de laboratorio.
- Evaluación comparativa de políticas: usar este checkpoint como referencia de la serie `daily-1` frente a otros checkpoints (por ejemplo, el checkpoint 50 con distinta semilla) para medir variabilidad de entrenamiento.
- Investigación en RL para robótica: reproducir el entrenamiento con el comando documentado (`uv run train Mjlab-SockHeist6m-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 600 --agent.seed 3 ...`) y estudiar el efecto de la semilla y las iteraciones en la calidad de la marcha.
- Competiciones y carreras de robots: la model card menciona carreras y copas de la Arena seguidas desde la app QuackPack, por lo que la política sirve como participante en dichos eventos.
- Validación de pipelines de simulación a realidad: comprobar que una política entrenada en `mjlab-microduck` se transfiere al robot físico a través del demonio `robotctl` y del manifiesto schema 2.
- Benchmarking de locomoción: medir distancia recorrida y tiempo (referencia: ~6 m en ~10 s) para comparar políticas de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cualitativa aportada por el autor es que la política recorre aproximadamente 6 metros en unos 10 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el modelo es un ONNX de política pequeña, pero no se documenta el tamaño exacto de parámetros ni de memoria.
- GPU recomendadas: no disponible para inferencia; para reentrenar se empleó RL en GPU con 4096 entornos paralelos y 600 iteraciones, sin especificar el modelo de GPU.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del artefacto, aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: ejecución en el robot mediante `robotctl` (demonio de microduck) cargando el ONNX en un slot de política; el ONNX también puede ejecutarse con cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: la política opera a 50 Hz (periodo de 20 ms por paso de control); no se documentan latencias medidas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia dentro de la misma familia, el autor menciona que este checkpoint es "un poco más entrenado con una semilla nueva" respecto a versiones anteriores de la serie `daily-1`, pero no se aportan métricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-daily-1-e | no disponible | no aplica (política a 50 Hz) | ~6 m en ~10 s (según autor) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints de la serie daily-1 | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay información sobre permisos de uso comercial o redistribución.
- El entrenamiento con RL en GPU no es bit-reproducible: la misma semilla y comando producen políticas comparables, no pesos idénticos.
- El modelo está especializado exclusivamente en la tarea `SockHeist6m-MicroDuck`; no generaliza a otras tareas de control ni a otros robots.
- No se documentan métricas de robustez, sesgos ni comportamiento fuera de distribución (por ejemplo, terrenos o perturbaciones distintas a las de simulación).
- El checkpoint es el 50 de un entrenamiento de 600 iteraciones máximas: no se indica si es el mejor checkpoint ni su rendimiento frente a otros checkpoints de la misma ejecución.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- Depende del ecosistema microduck (`robotctl`, manifiesto schema 2, librería `microduck`): no es un modelo portable a otros frameworks sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-e
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (mencionada en la model card): https://www.imundo.ch/quackpack/
