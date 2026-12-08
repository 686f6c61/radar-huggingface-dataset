# GinDuck/microduck-sock-heist-6m-continue-1-l

## Resumen

microduck-sock-heist-6m-continue-1-l es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta de manipulación y locomoción denominada "sock heist": el robot debe esquivar guardias y recoger un calcetín sin ser detectado, una tarea que el autor completa en aproximadamente 10 segundos en sus propias pruebas. Se publica como checkpoint de una ejecución de seguimiento del primer entrenamiento de esta tarea.

La política es de tipo perpetuo: se ejecuta de forma continua hasta que se le indique lo contrario, funcionando como una marcha (gait) que se carga en una ranura de política del demonio robotctl. El modelo opera a 50 Hz con una observación de 61 dimensiones y 14 acciones, y se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio fichero, de modo que acepta observaciones en bruto.

Es relevante para la comunidad de robótica de código abierto porque forma parte del ecosistema microduck-challenges de Pollen Robotics, un conjunto de tareas de RL reproducibles con mjlab. El checkpoint corresponde a la iteración 500 de un entrenamiento con 4096 entornos paralelos, semilla 1 y 1500 iteraciones máximas. No se dispone de información sobre parámetros totales, contexto o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (detalles de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con esquema 2 del manifiesto de políticas microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de politica | perpetua (se ejecuta hasta recibir orden de parada) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación mediante mjlab (versión mjlab-microduck 0.1.0, commit 1efd853be), el entorno de entrenamiento asociado al repositorio microduck-challenges de Pollen Robotics. El entrenamiento utiliza 4096 entornos paralelos, un máximo de 1500 iteraciones y semilla 1, con registro en TensorBoard bajo el nombre de ejecución continue-1. La tarea tiene el identificador Mjlab-SockHeist6m-MicroDuck y se ejecutó sobre la rama sock-continue en el commit 395d47056, partiendo del checkpoint 500.

El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con el mismo uv.lock y la misma semilla produce una política comparable, pero no idéntica. El normalizador de observaciones está integrado en policy.onnx, por lo que la política consume observaciones en bruto sin preprocesado externo. No se detalla en la información disponible la topología de la red (capas, tamaño de las mismas) ni el algoritmo de RL empleado.

## Capacidades

- Control locomotor y de manipulación del robot microduck para la tarea sock heist: acercarse al calcetín, esquivar guardias y recogerlo sin ser detectado.
- Política perpetua: mantiene la marcha de forma continua hasta que se le ordena lo contrario, sin horizonte de episodio fijo.
- Ejecución a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en el fichero ONNX, lo que simplifica el despliegue en el robot.
- Carga directa en una ranura de política del demonio robotctl mediante el comando robotctl policy load.
- Compatibilidad con el manifiesto de políticas microduck en su esquema 2.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso: es una política de control motor.

## Casos de uso

- Demostración de referencia de la tarea sock heist: sirve como política base para comparar nuevas ejecuciones de entrenamiento sobre la misma tarea en microduck-challenges, ya que el autor documenta el comando exacto de reproducción.
- Punto de partida para ajuste fino (continue): al ser un checkpoint de continuación (continue-1, iteración 500), puede emplearse como inicialización para entrenamientos posteriores de la misma tarea o de variantes.
- Validación del pipeline de despliegue microduck: permite probar de extremo a extremo la carga de políticas en robotctl, la integración del normalizador en ONNX y el manifiesto de esquema 2 en un robot real.
- Investigación en RL robótico reproducible: el repositorio microduck-challenges con uv.lock y semilla fija permite estudiar la variabilidad entre ejecuciones de entrenamiento con GPU.
- Benchmark interno de tareas de evasión y recogida: la política puede usarse como línea base para medir tiempos de finalización (el autor reporta unos 10 segundos) en configuraciones de escena equivalentes.
- Educación y divulgación en robótica de código abierto: el modelo y su comando de entrenamiento son un ejemplo compacto de un flujo completo de RL sim-a-real sobre un cuadrúpedo de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es cualitativo: la política completa la tarea sock heist en aproximadamente 10 segundos en sus propias pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el modelo se distribuye como ONNX, por lo que la inferencia es ligera, pero no se especifica el tamaño del fichero.
- GPU recomendadas: no disponible. Para el entrenamiento, el autor indica que se realizó con RL en GPU y 4096 entornos paralelos, lo que requiere una GPU de datacenter, pero no se detalla el modelo concreto.
- Cabe en GPU de consumo: probablemente sí para inferencia dado el tamaño del repositorio, pero no confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime para inferencia; en el robot, el demonio robotctl con el comando robotctl policy load. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (20 ms por paso de control); no se aportan más métricas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la misma tarea ni políticas comparables de microduck con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenamiento no reproducible bit a bit: repetir la ejecución con la misma semilla y el mismo uv.lock produce una política comparable, no idéntica.
- Especialización estrecha: la política está entrenada exclusivamente para la tarea sock heist; no se espera que generalice a otras tareas, escenas u objetivos.
- Sin información de licencia: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de usarla en producción.
- Sin información sobre sesgos, robustez ante cambios de iluminación, fricción o distribución de obstáculos; el rendimiento reportado (unos 10 segundos) procede de las pruebas del propio autor y no de una evaluación independiente.
- Dependencia del ecosistema microduck: el despliegue requiere el demonio robotctl, el esquema 2 del manifiesto de políticas y el robot microduck; no es un modelo de propósito general.
- Sin datos de benchmarks ni de evaluación estandarizada; el rendimiento en condiciones distintas a las del entrenamiento es desconocido.
- Advertencia sobre el contenido de la model card: incluye un enlace promocional a un sitio externo (quackpack) ajeno al modelo, que no debe interpretarse como parte de la documentación técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-1-l
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Enlace promocional incluido en la model card (no técnico): https://www.imundo.ch/quackpack/
