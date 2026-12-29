# alexhegit/microduck-roller-sprint

## Resumen

`microduck-roller-sprint` es una política de control para el robot caminante Microduck, publicada por el usuario alexhegit en Hugging Face. El modelo recibe 61 observaciones y produce 14 objetivos de posición articular a 50 Hz, lo que lo convierte en un controlador de locomoción en bucle cerrado para un robot de 14 articulaciones. Está entrenado con PPO sobre MuJoCo mediante el framework `microduck_rl_unilab` y exportado en formato ONNX para su ejecución en el entorno de la Microduck Arena.

El repositorio es un espejo de la política mantenida en `alexhegit/microduck-policies` con el nombre `roller-sprint-xl330-unilab-v1`; el archivo `policy.onnx` tiene el mismo SHA-256 que el ONNX de la política principal. La model card indica que las nuevas versiones se publican en el repositorio `microduck-policies` y que este repositorio se mantiene en línea para entradas existentes de la Arena.

Su relevancia radica en que documenta un flujo completo de entrenamiento de RL con PPO en MuJoCo sobre GPU AMD ROCm y su despliegue como política ONNX de bajo coste computacional, orientada a la competición `roller-sprint-2m` de la Microduck Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO sobre MuJoCo (arquitectura de red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de 61 observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política está entrenada con PPO (Proximal Policy Optimization) en el simulador MuJoCo usando el framework `microduck_rl_unilab`, y ejecutada en una GPU AMD ROCm según la model card. La interfaz observación-acción es fija: 61 observaciones de entrada y 14 objetivos de posición articular de salida, ejecutados a 50 Hz. La model card no detalla la topología de la red (capas, activaciones, número de parámetros) ni la composición del dataset de entrenamiento.

El artefacto distribuido es un único archivo ONNX (`policy.onnx`). La model card menciona que en la prueba local se obtuvieron 1.985 s y una tasa de éxito de 5/5, sin aportar más detalle sobre la métrica ni el protocolo de evaluación.

## Capacidades

- Control de locomoción para el robot caminante Microduck con 14 articulaciones (14 objetivos de posición articular a 50 Hz).
- Mapeo directo de 61 observaciones a 14 acciones en un único paso de inferencia, apto para control en bucle cerrado.
- Ejecución mediante ONNX Runtime (formato de pesos ONNX).
- Entrada prevista para la Microduck Arena, evento `roller-sprint-2m`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües: es una política de control robótico.

## Casos de uso

- Locomoción del robot Microduck en la Microduck Arena: la política está diseñada específicamente para el evento `roller-sprint-2m` y la interfaz de 61 observaciones / 14 acciones a 50 Hz encaja con el controlador del robot en el simulador.
- Evaluación comparativa de políticas en simulación: sirve como referencia de baseline para medir el rendimiento de otras políticas en la misma tarea `roller-sprint-2m`.
- Despliegue embebido con ONNX Runtime: el artefacto ONNX permite integrar la política en un bucle de control a 50 Hz sin dependencias de frameworks de entrenamiento.
- Reproducción del pipeline de entrenamiento con `microduck_rl_unilab`: la model card documenta PPO, MuJoCo y ROCm, lo que permite reproducir o extender el entrenamiento en hardware AMD.
- Investigación en RL aplicada a robótica de bajo número de grados de libertad: la política ilustra un flujo completo de simulación a exportación ONNX para un robot de 14 articulaciones.
- Integración en entornos de competición que acepten políticas ONNX: si el entorno de evaluación admite el formato ONNX de la Arena, la política puede cargarse sin conversión.

## Benchmarks y rendimiento

La model card indica un resultado local de «1.985 s, 5/5» para esta reenvío de la política `roller_v4` de ROCm, sin detallar la métrica ni el protocolo. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandarizados de robótica en la información disponible.

| Dato reportado | Valor |
|---|---|
| Tiempo local | 1.985 s |
| Éxito local | 5/5 |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no incluye los parámetros de la red ni el tamaño del archivo de pesos.
- GPU recomendadas: no disponibles; la model card indica que el entrenamiento se realizó en una GPU AMD ROCm, pero no identifica el modelo exacto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (formato de pesos ONNX); también puede ejecutarse en CPU con ONNX Runtime.
- Latencia y throughput: 50 Hz de frecuencia de control requerida por la interfaz; la model card reporta un tiempo local de 1.985 s sin especificar si corresponde a una ejecución completa de la tarea.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexhegit/microduck-roller-sprint` | Política robótica PPO/ONNX | no disponible | no aplica (61 observaciones/paso) | Apache 2.0 | Hugging Face (espejo) |
| `alexhegit/microduck-policies` (`roller-sprint-xl330-unilab-v1`) | Política robótica PPO/ONNX | no disponible | no aplica | no disponible | Hugging Face (versión mantenida) |
| Otras políticas de la Microduck Arena | Políticas robóticas | no disponible | no disponible | no disponible | Hugging Face Spaces |

## Limitaciones y advertencias

- Es un modelo de robótica, no un modelo de lenguaje: no genera texto, no soporta tool calling y no tiene capacidades multilingües.
- La model card no documenta la arquitectura de la red ni el número de parámetros, lo que impide estimar requisitos de VRAM o latencia.
- El repositorio es un espejo; las actualizaciones se publican en `alexhegit/microduck-policies`. Descargar de este repositorio puede no obtener la versión más reciente.
- El único dato de rendimiento es «1.985 s, 5/5» en local, sin protocolo de evaluación detallado ni comparación con otras políticas.
- La licencia Apache 2.0 permite uso comercial, pero la política está entrenada para una tarea y un robot concretos (Microduck, `roller-sprint-2m`); su transferencia a otro hardware o tarea no está garantizada.
- No se especifican sesgos, riesgos de alucinación ni restricciones de idioma más allá de la ausencia de capacidades de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-roller-sprint
- Repositorio de políticas mantenidas: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/roller-sprint-xl330-unilab-v1
- ONNX de la política principal: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/roller-sprint-xl330-unilab-v1/roller-sprint-xl330-unilab-v1.onnx
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
