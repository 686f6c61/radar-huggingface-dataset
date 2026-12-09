# GinDuck/microduck-hill-climb-1m5-hill-2-e

## Resumen

microduck-hill-climb-1m5-hill-2-e es una política de control entrenada por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: se trata de un checkpoint de una política de locomoción que resuelve la tarea de subir una rampa de 1,5 metros manteniendo la trayectoria recta a la máxima velocidad posible. El autor del checkpoint es el usuario GinDuck y forma parte de la segunda tanda de entrenamientos de escalada ("hill-2") sobre la receta compartida por TheSauceman.

El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con una política de tipo perpetuo que se ejecuta de forma continua hasta que se le indica lo contrario. Cada episodio de subida se completa en aproximadamente 1,4 segundos. Se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio grafo, de modo que la política consume observaciones brutas sin preprocesado externo.

Su relevancia es acotada pero específica: sirve como ejemplo reproducible de un pipeline de reinforcement learning con MuJoCo/mjlab aplicado a robótica de bajo coste, y como política lista para cargar en un microduck real mediante el daemon `robotctl`. El repositorio es de tamaño despreciable (0,0 GB) y cuenta con 30 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal, detalles no disponibles) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tarea | Mjlab-HillClimb1m5-MicroDuck (subida de rampa de 1,5 m) |
| Checkpoint | 1750 |
| Semilla | 1 |

## Arquitectura y entrenamiento

La política se entrena con reinforcement learning en simulación mediante mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`), sobre el repositorio `microduck-challenges` en la rama `race-2`, commit `b44f7ffc9`. El entrenamiento arranca el 2 de noviembre de 2026 con semilla 1 y utiliza 4096 entornos paralelos durante un máximo de 3000 iteraciones, registrando métricas en TensorBoard bajo el nombre de ejecución `hill-2`. La tarea `Mjlab-HillClimb1m5-MicroDuck` recompensa la velocidad de ascenso y el mantenimiento de la línea recta sobre la rampa.

El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no idéntica. El artefacto exportado es un `policy.onnx` con el normalizador de observaciones integrado en el grafo, lo que simplifica el despliegue en el robot al eliminar la necesidad de replicar la normalización en el lado del cliente. No se detalla en la información disponible la topología exacta de la red (capas, activaciones, número de parámetros) ni la composición de las recompensas.

## Capacidades

- Locomoción de subida de rampa: la política asciende una pendiente de 1,5 metros manteniendo la trayectoria recta.
- Control a 50 Hz con observaciones de 61 dimensiones y acciones de 14 dimensiones, compatible con el hardware microduck.
- Política perpetua: se ejecuta de forma continua como un slot de política hasta que se le indica lo contrario, sin episodios discretos en el robot.
- Normalización de observaciones embebida en el ONNX, de modo que acepta observaciones brutas directamente.
- Despliegue mediante el daemon `robotctl` con el comando `policy load`.
- Reproducibilidad del pipeline de entrenamiento (código, `uv.lock`, comando y semilla documentados), aunque no de los pesos exactos.
- No soporta tool calling, agentes, multilingüismo, visión, audio ni modos de razonamiento: es una política de control motor, no un modelo generativo.

## Casos de uso

- Investigación en locomoción de bajo coste: cargar la política en un microduck físico para medir el rendimiento real de ascenso frente a la simulación y estudiar la brecha sim-a-real.
- Benchmark de recetas de RL: usar el checkpoint como referencia de la receta de TheSauceman en la tarea `Mjlab-HillClimb1m5-MicroDuck` y comparar variantes de recompensa o hiperparámetros.
- Reproducción de experimentos: repetir el comando documentado con la misma semilla para generar políticas comparables y analizar la varianza entre ejecuciones de entrenamiento.
- Docencia en robótica y RL: ejemplo completo y autocontenido de un pipeline que va del entrenamiento en mjlab al despliegue en hardware con `robotctl`.
- Competición Microduck Arena: la política está pensada para carreras de escalada y puede emplearse como participante en los leaderboards de la arena.
- Validación de infraestructura de despliegue: probar el daemon `robotctl`, el esquema 2 de manifiesto de políticas y la carga de slots con un artefacto ONNX real y pequeño.
- Pruebas de integración continua en robótica: verificar que el pipeline de exportación ONNX y el manifiesto se cargan correctamente en entornos simulados antes de desplegar en robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es que la política completa cada subida en aproximadamente 1,4 segundos, sin métricas de recompensa, tasa de éxito ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es de tamaño muy reducido, por lo que la inferencia ONNX cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; para el entrenamiento se usan 4096 entornos paralelos en mjlab, lo que en la práctica requiere una GPU de datacenter (A100, H100 o similar), aunque el autor no detalla el hardware empleado.
- Cabe en GPU consumer: sí, para inferencia; el entrenamiento con 4096 entornos probablemente no es viable en GPUs de gama consumer sin reducir `num-envs`.
- Opciones de despliegue: ONNX Runtime para inferencia; en el robot, el daemon `robotctl` con `policy load <slot> GinDuck/microduck-hill-climb-1m5-hill-2-e`. Para reentrenar, `uv` con el repositorio `microduck-challenges` y mjlab.
- Latencia y throughput: no disponibles; el control opera a 50 Hz, lo que fija un presupuesto de 20 ms por paso de control, pero no se publican medidas de latencia real.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables (por ejemplo, otros checkpoints de la misma tanda `hill-2` o de la receta de TheSauceman) con parámetros, contexto o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Especialización extrema: la política está entrenada únicamente para la tarea de subida de rampa de 1,5 m; no se espera que generalice a otras pendientes, terrenos o tareas.
- Sin datos de sim-a-real: no se publican métricas de éxito en hardware físico, solo el tiempo de episodio en simulación (aproximadamente 1,4 s).
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento no es bit a bit reproducible entre máquinas, por lo que los pesos exactos no se pueden regenerar.
- Sin información sobre sesgos, alucinación o idioma: no aplica al ser una política de control, pero tampoco hay documentación sobre robustez ante perturbaciones, empujones o fallos de sensores.
- Dependencia del ecosistema microduck: el manifiesto sigue el esquema 2 del daemon y el despliegue requiere `robotctl`; no es portable a otras plataformas sin adaptación.
- Madurez y comunidad: 30 descargas y 0 likes indican un artefacto de nicho con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2-e
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
