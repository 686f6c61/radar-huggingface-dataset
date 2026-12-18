# levankhai/ppo-SnowballTarget

## Resumen

`levankhai/ppo-SnowballTarget` es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) sobre el entorno SnowballTarget de Unity ML-Agents. Lo publica el usuario levankhai como artefacto de un ejercicio práctico del curso de Deep RL de Hugging Face (unidad 5, hands-on), no como un modelo de lenguaje ni un sistema generativo.

El repositorio contiene el export en formato ONNX del agente, la configuración del entrenador y el recuento de pasos (51 304 pasos con semilla 42, ML-Agents 1.1.0). El tamaño del repo es de 0,0 GB, lo que indica que el artefacto es muy pequeño (política compacta para un entorno de control en 3D). El autor no declara ninguna métrica de evaluación separada.

Su relevancia es limitada fuera del ámbito educativo: sirve como ejemplo reproducible de un pipeline completo de entrenamiento y exportación de políticas RL con ML-Agents, y como referencia para integrar agentes entrenados en Unity mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para PPO (ML-Agents); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (export ONNX; cuantizacion no documentada) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (export de ML-Agents); se menciona tambien la configuracion del entrenador |
| Libreria | ml-agents (Unity ML-Agents 1.1.0) |
| Entorno | SnowballTarget (Unity) |
| Algoritmo | PPO |
| Pasos de entrenamiento | 51 304 (seed 42) |
| Pipeline HF | reinforcement-learning |

## Arquitectura y entrenamiento

El agente se entrena con PPO, el algoritmo de policy gradient implementado en Unity ML-Agents, sobre el entorno SnowballTarget. La model card indica que se usó ML-Agents 1.1.0 durante 51 304 pasos con semilla 42, y que el repositorio incluye el export ONNX, la configuración del entrenador y el recuento de pasos. No se detalla la topología de la red (número de capas, unidades, funciones de activación), ni la composición de observaciones y acciones del entorno, ni si hubo recompensas por defecto o modificadas.

No se documenta ningún proceso de ajuste adicional (RLHF, DPO, currículum de entrenamiento) ni innovaciones técnicas más allá del propio pipeline estándar de ML-Agents. El autor declara explícitamente que no reclama ninguna puntuación de evaluación separada, por lo que no hay evidencia publicada de convergencia ni de rendimiento final del agente.

## Capacidades

- Control de un agente dentro del entorno SnowballTarget de Unity mediante una política entrenada con PPO.
- Exportación a ONNX para inferencia fuera de ML-Agents (por ejemplo, con ONNX Runtime o Barracuda en Unity).
- Reproducibilidad parcial: se incluye la configuración del entrenador y la semilla (42) junto con el recuento de pasos.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling ni agentes multi-paso.
- No tiene capacidades multilingües ni de visión más allá de las observaciones que defina el entorno SnowballTarget.
- No se documenta modo de razonamiento, etiquetas think, audio ni otras capacidades especiales.

## Casos de uso

- Docencia y aprendizaje de RL: reproducir el ejercicio de la unidad 5 del curso de Deep RL de Hugging Face, comparando el resultado con el agente de referencia del curso.
- Integración en Unity: cargar el ONNX en un proyecto Unity con ML-Agents para observar el comportamiento del agente en el entorno SnowballTarget.
- Base para experimentos de PPO: usar la configuración del entrenador incluida como punto de partida para variar hiperparámetros (learning rate, batch size, número de pasos) y comparar curvas de recompensa.
- Validación de pipelines de exportación ONNX: comprobar que el flujo entrenamiento en ML-Agents → export ONNX → inferencia en runtime funciona de extremo a extremo.
- Benchmarking de infraestructura de RL: al ser un artefacto pequeño, sirve para medir tiempos de carga y latencia de inferencia en ONNX Runtime en distintos dispositivos.
- Estudio de reproducibilidad: analizar la variabilidad de PPO con una semilla fija (42) y 51 304 pasos frente a repeticiones con otras semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación de evaluación separada.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 0,0 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas para la inferencia; cualquier GPU con soporte ONNX Runtime (por ejemplo, GTX 1060 o superior) es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual y en la mayoría de integradas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), Unity Barracuda / Sentis, o el propio runtime de ML-Agents para continuar el entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| levankhai/ppo-SnowballTarget | Agente RL (PPO, ML-Agents) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Agente de referencia del curso Deep RL (unidad 5) | Agente RL (PPO, ML-Agents) | no disponible | no aplica | no disponible en esta ficha | no disponible | Curso Hugging Face |
| Otros agentes PPO de ML-Agents en Hugging Face | Agente RL (PPO, ML-Agents) | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos comparativos cuantitativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay métrica de evaluación publicada: se desconoce si el agente resuelve el entorno SnowballTarget o si la política ha convergido.
- Entrenamiento corto (51 304 pasos) y con una única semilla (42): no hay evidencia de robustez ni de generalización.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- El entorno SnowballTarget y el código de ML-Agents tienen sus propias licencias, que deben revisarse por separado.
- Dependencia de la versión de ML-Agents (1.1.0): cambios de versión pueden afectar la compatibilidad del ONNX o de la configuración del entrenador.
- No es un modelo de propósito general: cualquier uso fuera del entorno SnowballTarget requiere reentrenamiento o adaptación.
- Riesgo de sobreajuste al escenario concreto del curso; no hay datos sobre transferencia a variantes del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/levankhai/ppo-SnowballTarget
- Entorno SnowballTarget: https://github.com/huggingface/Snowball-Target
- Curso Deep RL (unidad 5, hands-on): https://huggingface.co/learn/deep-rl-course/en/unit5/hands-on
