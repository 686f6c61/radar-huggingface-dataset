# GinDuck/microduck-sock-heist-6m-daily-1-av

## Resumen

`microduck-sock-heist-6m-daily-1-av` es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea locomotora concreta —denominada por el autor "sock-heist", consistente en desplazarse aproximadamente 6 metros en unos 10 segundos— y se publica como un checkpoint de una serie de entrenamiento diaria (`daily-1`, iteración 480, semilla 3) ejecutada el 15 de diciembre de 2026 sobre el framework `mjlab-microduck` 0.1.0.

Técnicamente no es un modelo lingüístico sino una política de control perpetua: recibe observaciones de 61 dimensiones a 50 Hz y emite 14 acciones a la misma frecuencia, ejecutándose de forma continua hasta que se le indique lo contrario. Se distribuye en formato ONNX con el normalizador de observaciones ya integrado en el propio grafo (`policy.onnx`), acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

Su relevancia es acotada pero representativa de una tendencia creciente: la publicación abierta de políticas robóticas entrenadas en simulación con pipelines reproducibles (código, `uv.lock`, comando de entrenamiento y semilla documentados) y desplegables directamente sobre hardware real mediante `robotctl`. Es, además, una muestra de los denominados modelos "micro" orientados a competiciones y retos comunitarios más que a aplicaciones generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por aprendizaje por refuerzo (detalles de red no disponibles) |
| Parametros totales | no disponible (tamaño del repo: 0,0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones a 50 Hz, política perpetua |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador de observaciones integrado; `manifest.json` esquema 2 |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo en simulación física, integrada en el ecosistema `mjlab-microduck` (versión 0.1.0, commit `1efd853be`). El entorno de entrenamiento corresponde a la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`, en el commit `32c69bc64`. La política opera como un bucle perpetuo: consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, es decir, 20 milisegundos por paso de control.

El entrenamiento se ejecutó con 4096 entornos paralelos, un máximo de 600 iteraciones del agente y la semilla 3, con registro en TensorBoard bajo el nombre de ejecución `daily-1`. El checkpoint publicado es el 480, descrito por el autor como un entrenamiento ligeramente prolongado con una semilla nueva que alcanza unos 6 metros en aproximadamente 10 segundos. El autor advierte explícitamente de que el entrenamiento no es reproducible bit a bit entre máquinas: el mismo código, `uv.lock`, comando y semilla producen una política comparable, no idéntica. No se han publicado detalles sobre la topología de red, el algoritmo de RL ni los hiperparámetros de recompensa.

## Capacidades

- Locomoción bípeda perpetua: se ejecuta de forma continua hasta recibir una orden de parada, sin horizonte temporal fijo.
- Control en tiempo real a 50 Hz con 61 entradas de observación y 14 salidas de acción.
- Desplazamiento de aproximadamente 6 metros en unos 10 segundos en la tarea "sock-heist".
- Normalización de observaciones embebida en el ONNX: acepta observaciones en bruto sin preprocesado externo.
- Despliegue directo sobre el robot mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-av`.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2).
- Sin capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso: no aplica.

## Casos de uso

- Carreras y competiciones comunitarias de microduck: la política está pensada para participar en las "Arena race and cup" del proyecto, cargándose en un slot de política del robot para disputar pruebas de velocidad de 6 metros.
- Benchmarking de pipelines de RL robótico: sirve como referencia reproducible para comparar variantes de entrenamiento (semillas, iteraciones, número de entornos) dentro de `microduck-challenges`.
- Validación de sim-to-real en robótica de bajo coste: permite comprobar cómo una política entrenada en `mjlab` se transfiere al hardware físico mediante `robotctl`, un paso crítico en robótica de código abierto.
- Docencia y experimentación en aprendizaje por refuerzo: la tarea, el comando de `uv run train` y los datos de semilla y checkpoint permiten reproducir el flujo completo en un entorno educativo.
- Desarrollo de agentes de locomoción continua: el carácter perpetuo de la política ilustra el patrón de "gait cargado en un slot" frente a políticas episódicas, útil como base para tareas de seguimiento más largas.
- Integración en prototipos de robótica móvil bípeda: al distribuirse en ONNX con normalización integrada, puede cargarse en runtimes ONNX embebidos sin dependencias de Python si el robot lo permite.
- Comunicación y demostraciones: el modelo se acompaña de la app QuackPack para iPhone, orientada a seguir las carreras del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es el reportado por el autor en la model card: aproximadamente 6 metros recorridos en unos 10 segundos en la tarea sock-heist, con el checkpoint 480.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo de muy pocos parámetros, pero no se especifica la memoria necesaria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible por falta de datos; por el formato (ONNX) y el tamaño aparente, el entrenamiento se realizó en GPU con 4096 entornos paralelos, pero no se indica el modelo concreto.
- Entrenamiento: requiere una GPU compatible con el stack `mjlab` para ejecutar `uv run train Mjlab-SockHeist6m-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 600 --agent.seed 3`.
- Opciones de despliegue: carga en el robot mediante `robotctl`; el artefacto `policy.onnx` puede ejecutarse en cualquier runtime compatible con ONNX.
- Latencia y throughput: el bucle de control opera a 50 Hz (20 ms por paso), que es el requisito de tiempo real impuesto por el robot, no una medición de latencia del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GinDuck/microduck-sock-heist-6m-daily-1-av` | Política RL para microduck (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face (0 descargas, 0 likes) |
| `MJLab` (alternativas) | Políticas RL para robots bípedos en muJoCo | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la serie `daily-1` del mismo autor | Políticas RL para microduck | 61 / 14 | 50 Hz | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada para construir una comparativa cuantitativa más allá de la serie del mismo autor.

## Limitaciones y advertencias

- Licencia no disponible: no es posible determinar si se autoriza el uso comercial ni la redistribución de la política.
- Reproducibilidad: el autor indica que el entrenamiento no es bit-reproducible entre máquinas; reproducir el comando produce una política comparable, no los mismos pesos.
- Tarea muy específica: la política está entrenada para un único entorno (`Mjlab-SockHeist6m-MicroDuck`) y puede no GENERALIZAR a otros terrenos, cargas o tareas.
- Sin documentación de red: se desconoce la arquitectura interna, por lo que no es posible analizar robustez, sesgos ni estabilidad fuera de la distribución de entrenamiento.
- Dependencia del ecosistema: el despliegue está acoplado a `robotctl` y al manifiesto de políticas de microduck (esquema 2), lo que limita su portabilidad.
- Sin datos de idiomas, cuantización ni benchmarks: cualquier afirmación sobre rendimiento fuera del dato de 6 m en ~10 s carece de respaldo.
- Modelo de investigación y competición: no hay evidencia de validación en producción ni de soporte a largo plazo; el proyecto se publica como reto comunitario.
- Riesgo de alucinación: no aplica al no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-av
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
