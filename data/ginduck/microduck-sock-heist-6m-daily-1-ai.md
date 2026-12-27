# GinDuck/microduck-sock-heist-6m-daily-1-ai

## Resumen

microduck-sock-heist-6m-daily-1-ai es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, y está pensado como una política perpetua: una vez cargada en una ranura de política del robot, se ejecuta de forma continua sin necesidad de episodios discretos. Su tarea, denominada "sock-heist walker", consiste en desplazarse caminando aproximadamente 10 segundos para recorrer unos 6 metros.

Lo desarrolla el usuario GinDuck como una publicación diaria ("daily-1"), concretamente el checkpoint 350 de un entrenamiento con semilla 3 sobre el framework mjlab-microduck 0.1.0. Se distribuye como un archivo ONNX con el normalizador de observaciones ya integrado en `policy.onnx`, de modo que el consumidor puede alimentar observaciones en bruto directamente. El repositorio ocupa 0.0 GB, lo que indica un modelo de muy pequeño tamaño, adecuado para ejecutarse en el propio robot o en hardware embebido.

La relevancia de esta ficha es limitada por la escasa información publicada: no hay datos de benchmarks, licencia explícita ni idiomas, y el modelo no registra descargas ni likes en el momento de la consulta. Aun así, resulta un ejemplo representativo de una política de locomoción entrenada en simulación con 4096 entornos paralelos y exportada a ONNX para despliegue en robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (red no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (política de control a 50 Hz con observación de 61 dimensiones) |
| Tipos de cuantizacion | No disponible (distribución en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo en el entorno `Mjlab-SockHeist6m-MicroDuck`, definido en el repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`, commit `32c69bc64`. La base de simulación es `mjlab-microduck 0.1.0` en el commit `1efd853be`. La red neuronal concreta (capas, número de parámetros y activaciones) no se detalla en la información disponible.

El entrenamiento se lanzó el 2026-12-15T07:43:15Z con 4096 entornos paralelos (`--env.scene.num-envs 4096`), un máximo de 600 iteraciones del agente y semilla 3, registrando en TensorBoard con el nombre de ejecución `daily-1`. El resultado publicado corresponde al checkpoint 350, descrito por el autor como un avance sobre un entrenamiento previo con una nueva semilla, alcanzando unos 6 metros en aproximadamente 10 segundos. El autor advierte que el entrenamiento por refuerzo en GPU no es reproducible bit a bit: con el mismo código, `uv.lock`, comando y semilla se obtiene una política comparable, pero no los mismos pesos.

## Capacidades

- Locomoción bípeda de tipo caminar ("walker") con una política perpetua que se ejecuta de forma continua hasta recibir orden contraria.
- Control en tiempo real a 50 Hz con observaciones brutas de 61 dimensiones y 14 acciones.
- Integración directa en el robot microduck mediante la librería `microduck` y la herramienta `robotctl`.
- Normalización de observaciones embebida en el propio modelo ONNX, sin preprocesado externo.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, soporte multilingüe ni modo de razonamiento extendido; es exclusivamente una política de control motor.

## Casos de uso

- Despliegue en el robot microduck para ejecutar un patrón de marcha perpetuo: se carga en una ranura de política con `robotctl policy load` y el robot mantiene la marcha hasta que se le indique lo contrario.
- Demostraciones de locomoción en ferias y eventos: al ser una política ligera en ONNX, puede ejecutarse en el propio robot sin hardware adicional y mostrarse en tiempo real.
- Investigación en locomoción bípeda de bajo coste: sirve como referencia o punto de partida para comparar políticas entrenadas con distintas semillas, checkpoints o tareas del repositorio `microduck-challenges`.
- Competiciones y retos de robótica (Arena races y cups): el autor menciona el seguimiento de carreras y copas en su aplicación QuackPack, y esta política corresponde a una de las entradas diarias.
- Reproducción de experimentos de RL: el README incluye el comando exacto para reentrenar el modelo, útil para estudiar la variabilidad entre semillas y la reproducibilidad del entrenamiento.
- Registro y telemetría de políticas en robot: al distribuirse con `manifest.json` conforme al esquema 2, es posible cargarlo y llevar un control versionado de las políticas desplegadas en una flota de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento de la política es el descrito por el autor: aproximadamente 6 metros recorridos en unos 10 segundos en la tarea sock-heist con el checkpoint 350.

## Requisitos de hardware

- El repositorio ocupa 0.0 GB en Hugging Face, lo que sugiere un archivo de modelo muy pequeño que cabe holgadamente en el propio robot y en cualquier GPU consumer.
- El entrenamiento se ejecutó con 4096 entornos paralelos en GPU, por lo que para reproducirlo se requiere una GPU de capacidad suficiente para simulación masiva; no se especifica modelo concreto ni VRAM.
- Para inferencia en el robot no se requieren GPU dedicadas; el modelo ONNX está pensado para ejecutarse en la propia plataforma microduck.
- Opciones de despliegue: la librería `microduck` y la herramienta `robotctl` sobre el manifiesto de política del repositorio `pollen-robotics/microduck`; no se indican opciones específicas como vLLM, TGI o llama.cpp porque no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles, más allá de la frecuencia de control de 50 Hz propia del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-daily-1-ai | No disponible | No aplica (61-D obs, 50 Hz) | ~6 m en ~10 s (autor) | No disponible | Hugging Face, librería microduck |
| Otras políticas del repo `microduck-challenges` | No disponible | No aplica | No disponible | No disponible | Repositorio público de Pollen Robotics |
| Políticas de microduck en el hub de Hugging Face | No disponible | No aplica | No disponible | No disponible | Repositorio Hugging Face |

No se dispone de datos de modelos comparables concretos en la información proporcionada.

## Limitaciones y advertencias

- No se publica licencia, por lo que no puede asumirse permiso para uso comercial ni redistribución sin consultar al autor.
- No se especifican la arquitectura de la red ni el número de parámetros, lo que dificulta evaluar su complejidad o compararla con otras políticas.
- El rendimiento declarado (~6 m en ~10 s) procede únicamente del autor y no está respaldado por benchmarks independientes.
- El entrenamiento no es reproducible bit a bit entre máquinas; los pesos obtenidos al reentrenar serán comparables pero no idénticos.
- Al ser una política de control específica de una tarea, no generaliza a otras tareas, morfologías o robots distintos del microduck.
- No hay información sobre sesgos, robustez ante perturbaciones, sim-to-real ni rangos de operación seguros (por ejemplo, límites de par o velocidad).
- El modelo no gestiona lenguaje, visión ni razonamiento simbólico; cualquier expectativa en esos sentidos es incorrecta.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ai
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
