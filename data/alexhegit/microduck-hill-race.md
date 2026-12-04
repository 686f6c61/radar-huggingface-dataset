# alexhegit/microduck-hill-race

## Resumen

microduck-hill-race (identificador de repo `alexhegit/microduck-hill-race`, nombre interno `hill-race-rocm`) es una política de control para el robot caminante Microduck, desarrollada por el usuario alexhegit y publicada bajo licencia Apache 2.0. No es un modelo de lenguaje: es un controlador neuronal entrenado con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo, exportado en formato ONNX, que mapea 61 observaciones de estado a 14 objetivos de posición articular a 50 Hz.

El modelo resuelve una tarea concreta de locomoción: una marcha de carrera cuesta arriba (hill climb race gait) presentada al evento `hill-climb-1m5` de la Microduck Arena de Pollen Robotics. Según la model card, parte de una política previa (`sprint_race_straight`) reanudada durante 2000 iteraciones sobre una escena con inclinación gravitatoria de 8 grados, con comandos de velocidad remapeados desde el rango 0.15-1.0 de Arena al rango 1.2-1.8.

Es relevante en el contexto de robótica de bajo coste y aprendizaje por refuerzo aplicado: demuestra un flujo completo de entrenamiento en MuJoCo con PPO sobre GPU AMD con ROCm, y distribución del controlador como grafo ONNX ligero para su ejecución en el robot. El tamaño del repo es de 0.0 GB, lo que indica un artefacto de muy pocos megabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (entrenada con PPO sobre MuJoCo); topología de red no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada fija de 61 observaciones) |
| Tipos de cuantizacion | no disponible (artefacto exportado a ONNX) |
| Idiomas soportados | no aplica (modelo de control motor, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red (número de capas, unidades ocultas ni función de activación). Lo que sí especifica es la interfaz: 61 observaciones de entrada y 14 objetivos de posición articular de salida, ejecutados a 50 Hz. El entrenamiento se realizó con PPO sobre MuJoCo, usando el repositorio `microduck_rl_unilab` de rocPAI-Forge, y se ejecutó en una GPU AMD con ROCm.

El procedimiento de entrenamiento es un ajuste fino por reanudación: se partió de la política `sprint_race_straight` y se continuó durante 2000 iteraciones en una escena con inclinación de gravedad de 8 grados (Arena `hill-climb-1m5`), remapeando los comandos de velocidad del rango 0.15-1.0 de Arena al rango 1.2-1.8. El resultado reportado es un tiempo de 1.409 s con 5 de 5 éxitos. No se documentan detalles sobre composición del dataset (generado por simulación), recompensas, dominio de aleatorización ni uso de RLHF/DPO, que no aplican en este contexto.

## Capacidades

- Locomoción de carrera cuesta arriba para el robot Microduck en escenas con inclinación gravitatoria de 8 grados.
- Control motor de bucle cerrado a 50 Hz: consume 61 observaciones y emite 14 objetivos de posición articular.
- Seguimiento de comandos de velocidad en el rango 1.2-1.8 (remapeado desde el rango 0.15-1.0 de Arena).
- Ejecución de una marcha de sprint en línea recta heredada de la política base `sprint_race_straight`, adaptada a pendiente.
- Despliegue como grafo ONNX, apto para inferencia ligera en el propio robot o en un equipo acompañante.
- No soporta tool calling, agentes, razonamiento multi-step, multilingüismo, visión ni audio: es exclusivamente un controlador motor.

## Casos de uso

- Competición en Microduck Arena: la política se puede registrar directamente en el evento `hill-climb-1m5` de la Arena de Pollen Robotics, ya que su interfaz (61 observaciones, 14 articulaciones, 50 Hz) coincide con la del entorno de evaluación.
- Investigación en aprendizaje por refuerzo para locomoción: sirve como punto de partida para experimentos de ajuste fino con PPO sobre pendientes, reanudando desde estos pesos y variando la inclinación o los comandos de velocidad.
- Benchmark de entrenamiento en ROCm: útil como caso de referencia para medir el rendimiento de PPO sobre MuJoCo en GPUs AMD frente a CUDA, dado que la model card documenta explícitamente el stack ROCm.
- Base para currículos de transferencia sim-a-real: al ser una política ONNX compacta, se puede integrar en pipelines de validación en simulador antes de probar en el robot físico Microduck.
- Estudio de remapeo de comandos: el modelo documenta una transformación concreta del rango de velocidad de Arena (0.15-1.0) a 1.2-1.8, lo que lo hace útil para analizar cómo afecta el escalado de comandos a la estabilidad de la marcha.
- Docencia y prototipado de controladores: el artefacto ONNX de tamaño mínimo permite desplegarlo en entornos educativos con recursos limitados para ilustrar un pipeline completo de RL aplicado a robótica.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tiempo en `hill-climb-1m5` | 1.409 s |
| Tasa de exito | 5/5 |
| Iteraciones de ajuste fino | 2000 |
| Inclinacion de escena | 8 grados |
| Frecuencia de control | 50 Hz |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un controlador motor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0.0 GB y el artefacto es un grafo ONNX de política compacta, por lo que la huella de memoria es mínima (muy por debajo de 1 GB en cualquier caso razonable).
- GPU recomendadas: no se especifican; para inferencia a 50 Hz basta con CPU o una GPU integrada. Para reentrenamiento con PPO sobre MuJoCo, la model card indica que se usó una GPU AMD con ROCm.
- Cabe en cualquier GPU de consumo e incluso en ejecución solo-CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto), con integración en el stack de control del robot Microduck; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; el requisito funcional es sostener 50 Hz de frecuencia de control.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hill-race | Política de control (ONNX) | 61 obs / 14 articulaciones a 50 Hz | PPO + MuJoCo, ROCm | Apache 2.0 | Hugging Face |
| Política base `sprint_race_straight` | Política de control | Interfaz Microduck | PPO + MuJoCo | no disponible | Referenciada en la model card, sin enlace |
| Otras políticas de Microduck Arena | Políticas de control | Interfaz Microduck | PPO + MuJoCo | variable | Microduck Arena (Pollen Robotics) |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: solo funciona en el robot Microduck y en la tarea de carrera cuesta arriba con inclinación de 8 grados; no generaliza a otras morfologías ni tareas.
- Entrenado íntegramente en simulación (MuJoCo); no se documenta validación en el robot físico ni técnicas de transferencia sim-a-real, por lo que el rendimiento real puede degradarse.
- Sin información sobre sesgos, alucinación o limitaciones lingüísticas: no aplican, pero tampoco hay evaluación de robustez ante perturbaciones, cambios de fricción o terreno distinto al de entrenamiento.
- La topología de red, el número de parámetros y los detalles del dataset de entrenamiento no están documentados, lo que dificulta la reproducibilidad.
- Ajuste fino de solo 2000 iteraciones sobre una política previa: el margen de mejora o de sobreajuste a la escena concreta no está cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica con 0 descargas y 0 likes, sin validación externa.
- El campo de idiomas aparece como no disponible y la fecha de creación (2026-12-02) debe tomarse tal cual figura en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-hill-race
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento microduck_rl_unilab: https://github.com/rocPAI-Forge/microduck_rl_unilab
