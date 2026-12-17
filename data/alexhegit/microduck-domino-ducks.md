# alexhegit/microduck-domino-ducks

## Resumen

`alexhegit/microduck-domino-ducks` es una política de control para robots caminantes de la familia Microduck, publicada por el usuario alexhegit como participación en el evento `got-a-talent` de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje, sino una política neuronal entrenada con aprendizaje por refuerzo (PPO) sobre el simulador MuJoCo que produce objetivos de posición articular a 50 Hz a partir de 61 observaciones.

La política implementa una coreografía concreta: una "ola" de caídas en la fila delantera, un pato que se sienta y se levanta al ritmo de cada ola, y dos patos que se embisten y se derriban mutuamente antes del final. El modelo se distribuye en formato ONNX, con licencia Apache 2.0, y fue entrenado en una GPU AMD con ROCm usando el framework `microduck_rl_unilab`.

Es relevante como ejemplo reproducible de entrenamiento de políticas robóticas en hardware no NVIDIA y como demostración de control de locomoción y comportamiento coordinado multi-robot en simulación, aunque su alcance es muy específico y no está pensado como modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (entrenada con PPO); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; entrada de 61 observaciones por paso) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

Datos adicionales de la model card: 61 observaciones de entrada, 14 objetivos de posición articular de salida, frecuencia de control de 50 Hz, pipeline `robotics`, etiquetas `microduck-policy`, `robotics` y `onnx`. Tamaño del repositorio: 0.0 GB según Hugging Face.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la política (capas, dimensiones, tipo de red). Se sabe que es una política entrenada con PPO (Proximal Policy Optimization) sobre MuJoCo mediante el repositorio `microduck_rl_unilab`, y que el entrenamiento se ejecutó en una GPU AMD con ROCm. La política mapea 61 observaciones a 14 objetivos de posición articular y se ejecuta a 50 Hz.

El comportamiento aprendido es una secuencia coreografiada: caída en ola de la fila delantera, un pato que se sienta y se levanta con cada ola, y dos patos que se embisten y se derriban antes del final. No se dispone de información sobre número de tokens (no aplica), composición del dataset (no aplica) ni detalles de recompensas o currículo de entrenamiento.

## Capacidades

- Control de locomoción y poses para robots caminantes Microduck.
- Generación de objetivos de posición articular a 50 Hz a partir de 61 observaciones.
- Ejecución de una coreografía multi-robot coordinada (ola, sentarse/levantarse, embestida y caída).
- Inferencia en formato ONNX, apta para despliegue ligero.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües (no aplica).

## Casos de uso

- Demostración en la Microduck Arena: la política está pensada para el evento `got-a-talent`, donde se evalúa el comportamiento coreografiado de los robots en el simulador.
- Investigación en aprendizaje por refuerzo robótico: sirve como referencia reproducible de entrenamiento PPO en MuJoCo con GPU AMD ROCm.
- Control multi-robot coordinado: el comportamiento de embestida y caída mutua entre dos patos es un ejemplo de política que coordina varios agentes en una tarea sincronizada.
- Benchmark de portabilidad a ROCm: útil para validar pipelines de entrenamiento de RL en hardware AMD frente a NVIDIA.
- Despliegue embebido con ONNX: el formato ONNX permite integrar la política en runtimes ligeros (ONNX Runtime) para control en tiempo real a 50 Hz.
- Educación y divulgación: la coreografía de "patos dominó" es un caso vistoso para explicar RL y simulación robótica en talleres y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política es de tamaño reducido, por lo que previsiblemente cabe en CPU.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una GPU AMD con ROCm, pero no se especifica el modelo.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del artefacto (ONNX, repo de 0.0 GB) es razonable esperar que quepa en cualquier GPU de consumo o incluso en CPU, aunque no está confirmado.
- Opciones de despliegue: ONNX Runtime (formato de pesos ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz por requisito del entorno.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia contextual, la Microduck Arena de Pollen Robotics aloja otras políticas `microduck-policy` participantes en el mismo evento, pero no se han facilitado datos de sus especificaciones ni rendimiento.

## Limitaciones y advertencias

- Alcance muy específico: la política está entrenada para una coreografía concreta en el entorno Microduck/MuJoCo y no es un modelo general.
- Arquitectura interna no documentada: no se especifican capas, parámetros ni detalles de la red, lo que dificulta su análisis y reproducción.
- Sin benchmarks publicados: no hay métricas de rendimiento ni comparativas verificables.
- Dependencia del simulador: el comportamiento está aprendido en MuJoCo; la transferencia al robot físico no está documentada.
- Sin datos de sesgos ni alucinación (no aplica a una política de control).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-domino-ducks
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento `microduck_rl_unilab`: https://github.com/rocPAI-Forge/microduck_rl_unilab
