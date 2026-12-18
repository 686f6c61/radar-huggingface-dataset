# alexhegit/microduck-heist-stopgo-rocm

## Resumen

`alexhegit/microduck-heist-stopgo-rocm` es una política de control para el robot caminante Microduck, publicada como resubmission para el evento `sock-heist-6m` de la Microduck Arena de Pollen Robotics. El modelo recibe 61 observaciones y produce 14 objetivos de posición articular a 50 Hz, lo que lo convierte en un controlador de bucle cerrado de baja latencia para un robot cuadrúpedo de pequeño tamaño.

Fue entrenado con PPO (Proximal Policy Optimization) sobre MuJoCo mediante el framework `microduck_rl_unilab`, ejecutando el entrenamiento en una GPU AMD con ROCm. La model card reporta un resultado local de 9,232 s con 5/5 en el evento, lo que sugiere una política capaz de completar la tarea de forma consistente en simulación.

Su relevancia es acotada pero específica: demuestra un flujo completo de entrenamiento de políticas de robótica en hardware AMD ROCm y su exportación a ONNX, un formato portable para despliegue en inferencia. No es un modelo de lenguaje ni un modelo fundacional, sino un controlador especializado de una tarea concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control para robótica (arquitectura de red no detallada en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 61 observaciones por paso, salida de 14 objetivos de posición articular |
| Tipos de cuantización | no disponible (pesos en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de control robótico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Frecuencia de control | 50 Hz |
| Algoritmo de entrenamiento | PPO sobre MuJoCo |
| Tarea / evento | `sock-heist-6m` en Microduck Arena |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensiones ocultas ni tipo de capa). Se trata de una política de robótica que mapea un vector de 61 observaciones a 14 objetivos de posición articular, ejecutada a 50 Hz. El formato de distribución es ONNX, lo que permite inferencia portable en distintos runtimes.

El entrenamiento se realizó con PPO en el simulador físico MuJoCo, usando el repositorio `microduck_rl_unilab` de rocPAI-Forge, sobre una GPU AMD con ROCm. La model card indica que es una resubmission para el recuento diario de ejecuciones, con un resultado local de 9,232 s y 5/5. No se documentan el número de pasos de entrenamiento, la composición del dataset de simulaciones ni detalles de recompensas o currículo.

## Capacidades

- Control de locomoción de un robot caminante Microduck a 50 Hz.
- Política de bucle cerrado: consume 61 observaciones y emite 14 objetivos de posición articular por paso.
- Ejecución de la tarea `sock-heist-6m` definida en la Microduck Arena.
- Exportación a ONNX para despliegue en runtimes de inferencia compatibles.
- No soporta generación de texto, razonamiento, código, visión, audio ni tool calling.
- No tiene capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Evaluación en la Microduck Arena: la política se sube al espacio de Pollen Robotics para competir en el evento `sock-heist-6m`, donde se mide el tiempo de ejecución y la tasa de éxito (5/5 en local).
- Benchmark de entrenamiento en ROCm: sirve como referencia reproducible para validar pipelines de PPO con MuJoCo sobre GPUs AMD, dado que el autor documenta el flujo completo.
- Control en simulación MuJoCo: se puede cargar en el simulador para reproducir el comportamiento y analizar la política antes de transferirla a hardware.
- Base para transferencia sim-to-real: al ser una política de posición articular a 50 Hz con salidas acotadas, es un punto de partida para pruebas en el robot físico Microduck, aunque no se documenta validación en hardware real.
- Integración en pipelines ONNX: el formato ONNX permite incrustar la política en un runtime de inferencia junto con el lazo de control del robot.
- Estudio comparativo de políticas: permite comparar el rendimiento de esta resubmission con otras políticas del mismo evento dentro de la arena.

## Benchmarks y rendimiento

La model card solo reporta un resultado local: 9,232 s y 5/5 en el evento `sock-heist-6m`. No se publican tablas de benchmarks comparativos ni métricas adicionales en la información disponible.

| Métrica | Valor |
|---|---|
| Tiempo local en `sock-heist-6m` | 9,232 s |
| Tasa de éxito local | 5/5 |
| Benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) | no aplica |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0,0 GB y los pesos están en ONNX, pero no se documenta el tamaño del fichero.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una GPU AMD con ROCm, sin especificar modelo.
- GPU de consumo: no disponible; por el tamaño reducido de la política (61 entradas, 14 salidas) es plausible que quepa en cualquier GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) y, para entrenamiento o simulación, MuJoCo con `microduck_rl_unilab`.
- Latencia y throughput: la política está diseñada para operar a 50 Hz (20 ms por paso); no se reportan mediciones de latencia real.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas del evento `sock-heist-6m` ni de modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto / E/S | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-heist-stopgo-rocm | no disponible | 61 obs / 14 salidas a 50 Hz | 9,232 s, 5/5 local | Apache 2.0 | Hugging Face |
| Otras políticas de Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una política especializada en una única tarea (`sock-heist-6m`) y un único robot (Microduck); no generaliza a otras tareas ni morfologías.
- No se documenta validación en hardware físico: el resultado de 9,232 s y 5/5 es local y en simulación.
- La arquitectura de la red no está descrita, lo que dificulta auditar el modelo o reproducir el entrenamiento.
- El tamaño del repositorio figura como 0,0 GB, lo que puede indicar que los pesos no están subidos o que el dato está redondeado; conviene verificar los ficheros antes de usarlo.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución; en robótica, esto se traduce en riesgo de fallos de control ante perturbaciones no vistas en entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de MuJoCo y del entorno de la Microduck Arena, cuyas condiciones deben revisarse por separado.
- El resultado 5/5 y el tiempo reportado son locales y no equivalentes a una evaluación oficial en la arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-heist-stopgo-rocm
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento (microduck_rl_unilab): https://github.com/rocPAI-Forge/microduck_rl_unilab
