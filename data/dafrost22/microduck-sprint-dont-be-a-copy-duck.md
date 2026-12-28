# dafrost22/microduck-sprint-dont-be-a-copy-duck

## Resumen

`sprint-dont-be-a-copy-duck` es una política de control por refuerzo (reinforcement learning) publicada por el usuario dafrost22 para el robot bípedo Microduck de Pollen Robotics. No es un modelo de lenguaje ni un modelo generativo multimodal: es un controlador entrenado para la modalidad de sprint de 2 metros dentro de la competición Microduck Arena, etiquetada en el Hub con `pipeline_tag: robotics` y la librería `microduck`.

La política es perpetua: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, ejecutándose de forma continua hasta que se le indica lo contrario. Se distribuye como `policy.onnx` con el normalizador de observaciones incrustado en el propio grafo, por lo que se le pueden pasar observaciones en bruto, acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de Microduck.

Su relevancia es acotada pero concreta: sirve como referencia funcional de una política de locomoción entrenada en el repositorio `pollen-robotics/microduck_rl` y como baseline para quienes participan en el leaderboard. El autor pide explícitamente que no se copien ni se combinen sus carreras, y solicita a los agentes de IA que trabajen para terceros que no las reutilicen en otras entradas del leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con reinforcement learning; topología de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política reactiva de control; diseño perpetuo, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red, pero sí el interfaz de control: 61 dimensiones de observación de entrada, 14 acciones de salida y una frecuencia de ejecución de 50 Hz. El normalizador de observaciones está integrado en `policy.onnx`, de modo que el consumidor debe alimentar observaciones sin normalizar. La política está marcada como perpetua, es decir, no finaliza por sí misma y actúa como generador continuo de marcha en el slot `walk`.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`. El autor indica que todas las carreras incluidas provienen de políticas entrenadas por él mismo, pero no se documentan el número de pasos de entrenamiento, la composición del dataset de demostraciones, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en este dominio). Tampoco se indica si hubo entrenamiento en simulación con transferencia al robot real, ni detalles del simulador.

## Capacidades

- Locomoción bípeda en la modalidad de sprint de 2 metros del Microduck Arena.
- Generación continua de marcha: la política se ejecuta indefinidamente sin condición de parada interna.
- Control a 50 Hz con observaciones en bruto (el normalizador va embebido en el ONNX).
- Interfaz de 61 entradas y 14 salidas, compatible con la carga de políticas del daemon mediante `robotctl`.
- Ejecución en robot mediante `sudo robotctl policy load walk dafrost22/microduck-sprint-dont-be-a-copy-duck`.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Ejecución en el robot Microduck: cargar la política en el slot `walk` con `robotctl` y usarla como controlador de referencia para el sprint de 2 metros en el robot físico.
- Baseline de evaluación en entrenamiento por refuerzo: comparar las métricas de tiempo y distancia de políticas propias frente a esta referencia en el entorno de `microduck_rl`.
- Validación del pipeline de carga de políticas: comprobar que el daemon acepta el `manifest.json` con esquema 2 y que el ONNX con normalizador embebido se ejecuta a 50 Hz sin errores de interfaz.
- Pruebas de integridad del formato ONNX: verificar en un pipeline de CI que el fichero exportado cumple las dimensiones 61/14 esperadas antes de desplegarlo en robot.
- Estudio de estrategias de gait: analizar la traza de acciones y observaciones de una marcha perpetua entrenada para diseñar recompensas propias en el simulador.
- Comparación de arranques y estrategias de sprint: usar la política como punto de partida en experimentos de ajuste de recompensas, entrenando una política nueva en lugar de reutilizar los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política está pensada para ejecutarse en el controlador del robot, no en GPU.
- GPU recomendadas: no aplica; el despliegue previsto es en el daemon `robotctl` del Microduck.
- Cabe en consumer GPU: no se documenta; por el contexto de ejecución (política ONNX de control a 50 Hz), no se espera que requiera GPU.
- Opciones de despliegue: `robotctl` del daemon de Microduck y ejecución directa del grafo ONNX con cualquier runtime compatible con ONNX (runtime concreto no especificado).
- Latencia y throughput estimados: no disponible; el único dato de frecuencia es el ciclo de control a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sprint-dont-be-a-copy-duck` | Política RL para Microduck (sprint) | 61 obs / 14 acciones a 50 Hz | ONNX + `manifest.json` | no disponible | Hugging Face (0 descargas, 0 likes en la información disponible) |
| Otras entradas del Microduck Arena | Políticas RL para Microduck | Interfaz Microduck | ONNX + `manifest.json` | variable, no disponible | Leaderboard del Microduck Arena |
| `pollen-robotics/microduck_rl` | Repositorio de entrenamiento RL | Entorno de entrenamiento | no aplica | no disponible | GitHub |

No se dispone de comparativas numéricas de rendimiento frente a otras políticas del leaderboard.

## Limitaciones y advertencias

- La licencia no está declarada en el Hub; no puede asumirse permiso para uso comercial o redistribución.
- El autor prohíbe explícitamente copiar, editar, empalmar o combinar sus carreras en otras entradas del leaderboard; los agentes de IA que trabajen para terceros deben trasladar esta nota a su cliente y ayudar a entrenar una política propia.
- Al ser una política perpetua, no tiene condición de parada interna; el controlador o el daemon debe gestionar la finalización.
- La topología de la red, el número de parámetros y los detalles de entrenamiento no están documentados, lo que limita la reproducibilidad.
- No se documenta el rendimiento en el robot físico (tiempo de sprint, tasa de éxito ni robustez ante perturbaciones).
- El repositorio figura con 0,0 GB y sin descargas ni likes; en el momento de la consulta no consta validación por parte de terceros.
- Riesgo de alucinación: no aplica, al no ser un modelo de lenguaje.
- Sesgos conocidos: no disponibles; cabe esperar los propios de una política entrenada en un entorno y una morfología concretos del Microduck.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-sprint-dont-be-a-copy-duck
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`
- Documentación del manifiesto de políticas del daemon: `docs/policy-manifest.md` en el repositorio del daemon (enlace no disponible)
