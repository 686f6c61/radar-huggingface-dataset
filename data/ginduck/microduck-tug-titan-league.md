# GinDuck/microduck-tug-titan-league

## Resumen

microduck-tug-titan-league es una política de control para el robot cuadrúpedo microduck, desarrollada por GinDuck y publicada en Hugging Face bajo la librería `microduck`. No se trata de un modelo de lenguaje, sino de una red neuronal entrenada por refuerzo (reinforcement learning) que ejecuta una tarea concreta de arrastre o tira y afloja (tug of war) sobre el robot. La política opera a 50 Hz, recibe observaciones de 61 dimensiones y emite 14 acciones de control, y se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio fichero.

El modelo se construye sobre titan-v1, la política de azukiq que ganó la primera copa de la Microduck Arena. GinDuck aplicó un paso de ajuste fino contra las políticas más fuertes de esa competición y después buscó pequeñas correcciones en la física propia de la Arena frente a las tres políticas más difíciles. El autor atribuye todo el crédito de la red base a azukiq y describe el resultado como una política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario, comportándose como una marcha cargada en una ranura de política del robot.

La relevancia del modelo es acotada pero clara dentro de su nicho: es un artefacto de competición para la comunidad de robótica de bajo coste que usa microduck, con instrucciones de reproducción completas (commit, semilla, checkpoint y comando de entrenamiento) y un pipeline de despliegue vía `robotctl`. No hay información sobre licencia, idiomas ni benchmarks estándar de IA, por lo que su evaluación debe hacerse en el contexto de la Arena y no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (entrenada por refuerzo); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje); observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye como ONNX |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tarea | `Mjlab-TugOfWar-MicroDuck` |
| Repo de entrenamiento | `pollen-robotics/microduck-challenges`, rama `tug-league`, commit `c8db3437c` |
| Checkpoint | 29 |
| Semilla | 1 |
| Base | `mjlab-microduck 0.1.0 @ 1efd853be` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de encoder, etc.). Se sabe que es una política de reinforcement learning entrenada con el entorno `Mjlab-TugOfWar-MicroDuck` del repositorio `microduck-challenges`, sobre la base `mjlab-microduck 0.1.0` en el commit `1efd853be`. El entrenamiento se ejecutó con 4096 entornos paralelos, un máximo de 100 iteraciones del agente, semilla 1 y registro en TensorBoard, según el comando de reproducción publicado.

El proceso de construcción tiene dos fases declaradas por el autor: primero, un paso de ajuste fino sobre titan-v1 (política de azukiq, campeona de la primera copa) contra las políticas más fuertes de esa competición; después, una búsqueda de pequeñas correcciones evaluadas contra la física propia de la Arena frente a las tres políticas más difíciles. El autor advierte que el entrenamiento por refuerzo en GPU no es reproducible bit a bit entre máquinas: repetir el proceso con el mismo código, `uv.lock`, comando y semilla produce una política comparable, no los mismos pesos. El normalizador de observaciones está integrado en `policy.onnx`, de modo que se alimenta con observaciones en bruto.

## Capacidades

- Control locomotor continuo del robot microduck para la tarea de tug of war, con política perpetua que se ejecuta hasta recibir una orden de parada.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el fichero ONNX, sin necesidad de preprocesado externo.
- Carga directa en una ranura de política del robot mediante `robotctl policy load`.
- Compatibilidad con el manifiesto de políticas microduck en su esquema 2.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es exclusivamente una política de control motor.

## Casos de uso

- Competición en la Microduck Arena: cargar la política en una ranura del robot y enfrentarla a otras políticas en la tarea de tug of war, aprovechando que fue ajustada específicamente contra las tres políticas más duras de la primera copa.
- Despliegue en robot físico para demostraciones de arrastre: el comando `sudo robotctl policy load <slot> GinDuck/microduck-tug-titan-league` la instala en el microduck y la política se ejecuta de forma continua a 50 Hz.
- Reproducción de experimentos de RL: el comando de entrenamiento publicado (4096 entornos, 100 iteraciones, semilla 1) permite regenerar una política comparable para estudiar la variabilidad del entrenamiento por refuerzo en GPU.
- Punto de partida para ajuste fino: al estar construida sobre titan-v1 y distribuirse como ONNX con normalizador integrado, sirve como base para experimentos posteriores de tuning contra otras políticas o variantes de la física de la Arena.
- Evaluación comparativa de políticas en simulador: el manifiesto en esquema 2 y el formato ONNX facilitan integrarla en pipelines de evaluación automatizada junto a otras políticas del ecosistema microduck.
- Docencia y divulgación en robótica de bajo coste: el par robot + política perpetua + app QuackPack (replays 3D de cada ejecución) permite mostrar el ciclo completo de entrenamiento por refuerzo y despliegue en hardware real sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas de recompensa, tasa de victorias ni comparaciones cuantitativas con otras políticas de la Arena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB y la política se ejecuta en el propio robot, por lo que la inferencia ocurre en el hardware del microduck, no en una GPU de servidor.
- GPU recomendadas: no aplica para inferencia en robot; para reentrenar, la model card indica entrenamiento con 4096 entornos paralelos y no especifica el hardware exacto utilizado.
- Cabe en GPU de consumo: no disponible; el despliegue previsto es en el controlador del robot con el runtime `microduck` y el fichero ONNX.
- Opciones de despliegue: `robotctl policy load` sobre el daemon de microduck; el fichero `policy.onnx` es portable a otros runtimes ONNX, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas para modelos de lenguaje, no aplicables aquí).
- Latencia y throughput: no disponibles; la política está diseñada para operar a 50 Hz, lo que fija un presupuesto de 20 ms por paso de control.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-titan-league (GinDuck) | titan-v1 de azukiq | Tug of war, 61-D obs, 14 acciones, 50 Hz | ONNX + manifest | no disponible | Hugging Face, 79 descargas |
| titan-v1 (azukiq) | no disponible | Tug of war; campeona de la primera copa | no disponible | no disponible | referenciada como base, sin ficha propia en la información disponible |
| Otras políticas de la Microduck Arena | no disponible | Tareas de la Arena | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo es una política de control específica para la tarea `Mjlab-TugOfWar-MicroDuck`; no es un modelo de lenguaje ni un modelo de propósito general y no puede reutilizarse fuera de su tarea sin reentrenamiento.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El autor atribuye la mayor parte del mérito a azukiq (titan-v1); el valor añadido de esta ficha es un ajuste fino y una búsqueda de correcciones, no un entrenamiento desde cero.
- El entrenamiento por refuerzo en GPU no es reproducible bit a bit: repetir el comando con la misma semilla produce una política comparable, no idéntica, lo que dificulta la auditoría exacta del comportamiento.
- El ajuste se realizó contra la física propia de la Arena y contra tres políticas concretas; puede degradarse frente a políticas no vistas o ante variaciones en la física del simulador o del robot real.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque no aplican a este tipo de modelo; el riesgo relevante es el sobreajuste a las condiciones de la competición.
- El repo tiene 0,0 GB declarados y 79 descargas, con 0 likes: la adopción es muy baja y no hay validación independiente del rendimiento fuera de la Arena.
- No se documentan requisitos de hardware, latencia real ni compatibilidad con runtimes distintos del daemon de microduck.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-titan-league
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (replays y clasificaciones de la Arena): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
