# GinDuck/microduck-roller-sprint-2m-roller-2-e

## Resumen

roller-sprint-2m-roller-2-e es un checkpoint de política de control para el robot cuadrúpedo de bajo coste microduck, desarrollado por el usuario GinDuck dentro de la iniciativa comunitaria microduck-challenges de Pollen Robotics. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo que produce directamente comandos motores a partir de observaciones del estado del robot, empaquetada en formato ONNX para su ejecución en el propio robot.

El modelo implementa una marcha de tipo sprint sobre ruedas (rollers), entrenada con el recetario Mjlab-RollerSprint2m-MicroDuck y publicada como segundo checkpoint de la segunda tanda de experimentos del autor. Según la model card, completa cada carrera en aproximadamente 1,5 segundos y está diseñada como política perpetua: se ejecuta de forma continua hasta recibir una orden de parada.

La relevancia es acotada pero concreta: demuestra el flujo completo de entrenamiento con RL masivo en GPU (2048 entornos en paralelo, 6000 iteraciones) y despliegue en hardware real mediante el daemon robotctl, con la normalización de observaciones embebida en el propio grafo ONNX. La información pública disponible es escasa: no hay datos de benchmarks, licencia declarada ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (red neuronal exportada a ONNX); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (pesos en ONNX, presumiblemente FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json con esquema 2 del manifiesto de políticas microduck |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Plataforma | microduck sobre rollers |
| Tarea de entrenamiento | Mjlab-RollerSprint2m-MicroDuck |
| Checkpoint | 5000 |
| Semilla | 1 |
| Entornos paralelos | 2048 |
| Iteraciones maximas | 6000 |

## Arquitectura y entrenamiento

La política se entrena con mjlab-microduck 0.1.0 (commit 1efd853be), el entorno de simulación basado en MuJoCo/MJX del ecosistema microduck, dentro del repositorio microduck-challenges (rama race-2, commit b44f7ffc9). El entrenamiento emplea aprendizaje por refuerzo con simulación masivamente paralela: 2048 entornos simultáneos, hasta 6000 iteraciones y semilla 1, con registro en TensorBoard bajo el nombre de ejecución roller-2. La receta concreta procede de un autor identificado como TheSauceman.

El resultado se exporta a ONNX con la normalización de observaciones integrada en el grafo, de modo que el robot puede alimentar observaciones crudas sin preprocesado externo. La model card advierte que el entrenamiento no es reproducible bit a bit entre máquinas: con el mismo código, uv.lock, comando y semilla se obtiene una política comparable pero no idéntica. No se especifican la arquitectura interna de la red (capas, activaciones), el número de parámetros ni el volumen total de pasos de simulación.

## Capacidades

- Locomoción sobre ruedas: ejecuta una marcha de sprint que recorre el circuito en aproximadamente 1,5 segundos por carrera.
- Política perpetua: mantiene la marcha de forma continua hasta que se le indica lo contrario, sin episodios acotados.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, adaptado a la cinemática del microduck sobre rollers.
- Despliegue directo en robot mediante robotctl policy load, cargando la política en una ranura de política del daemon.
- Inferencia autocontenida: la normalización de observaciones está embebida en policy.onnx, por lo que acepta observaciones sin tratar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Carreras y competiciones de la Microduck Arena: la política está entrenada específicamente para la tarea RollerSprint2m y puede cargarse en el robot para competir en las pruebas cronometradas de la arena.
- Benchmarking de recetas de RL: sirve como referencia reproducible (mismo commit, misma semilla, mismo comando) para comparar variantes de recompensa, dominio aleatorizado o hiperparámetros en el entorno mjlab-microduck.
- Validación de pipelines sim-to-real: al ejecutarse con observaciones crudas gracias a la normalización embebida, permite comprobar la transferencia de una política entrenada en simulación al microduck físico sobre rollers.
- Demostraciones educativas de RL aplicado a robótica: el flujo completo (clonar microduck-challenges, uv sync, uv run train) es reproducible y sirve para ilustrar entrenamiento paralelo con 2048 entornos.
- Base para ajuste fino de marchas: el checkpoint 5000 puede tomarse como punto de partida para entrenar variantes de velocidad, estabilidad o consumo energético sobre la misma plataforma.
- Pruebas de integración del daemon robotctl: útil para verificar el ciclo de carga de políticas en ranuras, la compatibilidad del manifiesto esquema 2 y el comportamiento del robot con políticas perpetuas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado es que la política completa cada carrera en aproximadamente 1,5 segundos, sin especificar la longitud del circuito ni las condiciones de medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB (redondeado), lo que sugiere un modelo muy pequeño que probablemente cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas para entrenamiento: no especificadas; el entrenamiento usa 2048 entornos paralelos, lo que en la práctica requiere una GPU de datacenter (A100, H100 o similar) o una consumer de gama alta con suficiente memoria.
- GPU consumer: la inferencia debería caber en cualquier GPU consumer moderna e incluso ejecutarse en CPU, dado el reducido tamaño del artefacto; no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime para inferencia genérica y el daemon robotctl con el manifiesto de políticas microduck para ejecución en el robot.
- Latencia y throughput: no disponibles; el control opera a 50 Hz (20 ms por paso), lo que fija el presupuesto temporal de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas publicadas para el microduck con las que comparar parámetros, contexto o licencia de forma rigurosa.

## Limitaciones y advertencias

- Ámbito muy restringido: es una política de control específica para el microduck sobre rollers y la tarea RollerSprint2m; no es reutilizable fuera de esa plataforma.
- Licencia no declarada: no hay licencia indicada en la información disponible, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- Sin datos de arquitectura ni de parámetros: no se puede evaluar el coste computacional ni auditar la red a partir de la model card.
- No reproducibilidad bit a bit: el propio autor advierte que reentrenar con la misma semilla produce pesos distintos, lo que complica la verificación exacta de resultados.
- Riesgo de sim-to-real: no se documentan métricas de transferencia al robot físico ni condiciones de dominio aleatorizado; el rendimiento en hardware real puede diferir del simulado.
- Política perpetua sin parada autónoma: al ejecutarse hasta recibir una orden, requiere supervisión y mecanismos de parada en el despliegue.
- Sin información sobre sesgos ni alucinación: no aplica en el sentido habitual, pero tampoco hay evaluación de fallos en condiciones fuera de distribución.
- Popularidad mínima (31 descargas, 0 likes) y fecha de creación futura respecto a los estándares habituales: tratar con cautela como referencia de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-e
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (docs/policy-manifest.md en el repositorio del daemon): https://github.com/pollen-robotics/microduck
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
