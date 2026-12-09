# GinDuck/microduck-sock-heist-6m-continue-2-j

## Resumen

microduck-sock-heist-6m-continue-2-j es una política de control entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje ni un modelo generativo multimodal: es una política de comportamiento (policy) que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, empaquetada como un grafo ONNX autocontenido que incluye el normalizador de observaciones. El autor, GinDuck, la publica como checkpoint de su segunda tanda de entrenamiento de la tarea "sock heist", en la que el robot debe sortear guardias y coger un calcetín sin ser detectado, completando el episodio en unos 10 segundos.

La relevancia de esta ficha es acotada y muy específica: se trata de un artefacto de investigación en robótica con aprendizaje por refuerzo, alojado en Hugging Face bajo la librería `microduck`, con pipeline `robotics` y formato ONNX. Con 28 descargas y 0 likes, es un checkpoint de trabajo más que un modelo de referencia. El repositorio ocupa 0.0 GB según la plataforma, lo que indica un tamaño muy reducido, coherente con una política de red neuronal pequeña para un robot de bajo coste.

La información publicada no incluye arquitectura de red, número de parámetros, licencia ni idiomas soportados, por lo que muchos campos de esta ficha se marcan como no disponibles. Lo que sí está documentado con precisión es el protocolo de entrenamiento (tarea, repositorio, commit, semilla, checkpoint) y el procedimiento de despliegue en el robot mediante `robotctl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de reinforcement learning exportada a ONNX; red neuronal de control) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control; observación de 61 dimensiones por paso, 50 Hz) |
| Tipos de cuantizacion | No disponible (el artefacto distribuido es `policy.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica, sin entrada/salida de texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación mediante `mjlab-microduck 0.1.0` (commit base `1efd853be`), sobre la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `sock-continue-2`, commit `10ba3a426`. El entrenamiento usó 4096 entornos paralelos, hasta 1000 iteraciones del agente, semilla 1 y logging en TensorBoard, con nombre de ejecución `continue-2`. El checkpoint publicado corresponde al paso 200 y el entrenamiento se inició el 2026-11-01.

La arquitectura interna de la red no se detalla en la model card; lo que sí se especifica es la interfaz: observación de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. La política es "perpetua": se ejecuta de forma continua hasta que se le indique lo contrario, comportándose como una marcha cargada en una ranura de política del daemon del robot. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: misma semilla y mismo código producen una política comparable, no idéntica.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck a 50 Hz con 14 acciones de actuación.
- Ejecución de una tarea de evasión y recogida de objeto ("sock heist"): sortear guardias y coger un calcetín sin ser detectado.
- Política perpetua: no tiene condición de terminación interna; corre hasta que el operador la detiene o la sustituye.
- Interfaz de observación en crudo: el normalizador va embebido en el ONNX, lo que simplifica la integración con el daemon.
- Carga y despliegue mediante `robotctl policy load <slot> <repo>` en el robot físico.
- Sin capacidades de texto, código, visión, tool calling, agentes conversacionales ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como checkpoint de referencia para estudiar la tarea `Mjlab-SockHeist6m-MicroDuck` y comparar políticas en la rama `sock-continue-2`.
- Reproducción de experimentos: el autor documenta comando exacto, `uv.lock`, commit y semilla, lo que permite reentrenar y obtener una política comparable para validar metodología.
- Demostraciones de evasión y navegación: el comportamiento de sortear guardias y recoger un objeto en unos 10 segundos es útil para vídeos de divulgación y demostraciones del robot microduck.
- Evaluación de pipelines de simulación a realidad: permite probar la transferencia de una política entrenada con 4096 entornos en `mjlab` al robot físico vía `robotctl`.
- Benchmark interno de políticas: al ser un checkpoint concreto (paso 200, semilla 1), se puede usar como punto de comparación frente a otros checkpoints de la misma tanda.
- Integración en la Microduck Arena: el ecosistema QuackPack muestra ejecuciones y clasificaciones, por lo que la política puede visualizarse como replay 3D y compararse con otras en el leaderboard.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una métrica cualitativa: el episodio de "sock heist" se completa en aproximadamente 10 segundos, sin datos de tasa de éxito, recompensa media ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, lo que sugiere una política de muy pocos parámetros y una huella mínima.
- GPU recomendadas: no aplica para inferencia en el robot; el entrenamiento se realizó con GPU (4096 entornos paralelos) pero no se especifica el modelo.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño reducido del artefacto, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime en el daemon del robot microduck mediante `robotctl policy load`; el manifiesto `manifest.json` sigue el esquema 2 de `docs/policy-manifest.md` del repositorio del daemon.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso); no se publican latencias medidas del grafo ONNX.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de cualquier uso fuera de investigación.
- Ausencia de métricas: no se publican tasas de éxito ni curvas de recompensa, por lo que no se puede evaluar la robustez de la política más allá de la descripción cualitativa del autor.
- Entrenamiento no reproducible bit a bit: misma semilla y código generan pesos distintos; no debe tratarse como un artefacto determinista.
- Comportamiento perpetuo: la política no termina por sí sola; requiere supervisión y un mecanismo externo de parada.
- Especialización extrema: solo sirve para la tarea y el robot microduck; no es reutilizable como modelo general.
- Sin información sobre sesgos, alucinación o idiomas: no aplica al no ser un modelo de lenguaje, pero tampoco se documentan limitaciones de generalización sim-to-real.
- Checkpoint intermedio (paso 200 de hasta 1000 iteraciones): puede estar por debajo del rendimiento final de la tanda de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-j
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack: https://www.imundo.ch/quackpack/
