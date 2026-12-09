# GinDuck/microduck-sprint-2m-sprint-2-f

## Resumen

microduck-sprint-2m-sprint-2-f es un checkpoint de política de control para el robot cuadrúpedo microduck de Pollen Robotics, desarrollado por el usuario GinDuck. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo entrenada para que el robot ejecute una marcha (gait) de sprint de máxima velocidad, con el objetivo declarado de completar cada carrera en aproximadamente 1,2 segundos. Se distribuye como un fichero ONNX que se carga directamente en una ranura de política del daemon del robot.

El modelo se ha entrenado con el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio microduck-challenges (rama `race-2`, commit `b44f7ffc9`), sobre la base `mjlab-microduck 0.1.0`. La política es perpetua: una vez cargada, el robot ejecuta la marcha de forma continua hasta que se le indique lo contrario. La observación es de 61 dimensiones y la acción de 14 dimensiones, a una frecuencia de control de 50 Hz.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 34 descargas y sin métricas de rendimiento publicadas más allá de la duración de carrera declarada por el autor. Resulta útil como ejemplo de pipeline de RL aplicado a robótica de locomoción y como política reproducible (no bit a bit) mediante el comando de entrenamiento documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal de control; topología no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de control robótico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Normalizador de observacion | integrado en `policy.onnx` (se alimentan observaciones en crudo) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, función de activación). Lo que sí se documenta es el marco de entrenamiento: aprendizaje por refuerzo con simulación física, usando el stack `mjlab-microduck 0.1.0` sobre la tarea `Mjlab-Sprint2m-MicroDuck`. El entrenamiento se lanzó con 4096 entornos simulados en paralelo, un máximo de 3000 iteraciones del agente, semilla 1 y registro en TensorBoard, bajo el nombre de ejecución `sprint-2`. El checkpoint publicado corresponde a la iteración 1750.

El autor advierte explícitamente de que el proceso no es reproducible bit a bit entre máquinas: mismo código, mismo `uv.lock`, mismo comando y misma semilla producen una política comparable, pero no idéntica. La receta de entrenamiento es compartida con el usuario TheSauceman. La política incorpora el normalizador de observaciones dentro del propio grafo ONNX, de modo que el consumidor final alimenta observaciones sin preprocesar. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de control motor.

## Capacidades

- Locomoción cuadrúpeda: genera comandos de acción de 14 dimensiones para el microduck a 50 Hz a partir de observaciones de 61 dimensiones.
- Marcha de sprint: política perpetua orientada a velocidad punta, con una duración de carrera declarada de unos 1,2 segundos.
- Ejecución continua: la política se carga en una ranura y se ejecuta indefinidamente hasta recibir una orden de parada o sustitución.
- Integración con el daemon del robot mediante `robotctl policy load`.
- Autocontenida en inferencia: el normalizador de observaciones va embebido en el ONNX, lo que simplifica el despliegue.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en locomoción: servir como línea base de velocidad para comparar políticas de marcha del microduck en el entorno de simulación `Mjlab-Sprint2m-MicroDuck`.
- Competición robótica: participar en las carreras del ecosistema Microduck Arena, donde el objetivo es minimizar el tiempo de recorrido; la política está entrenada específicamente para ese escenario.
- Reproducción de experimentos de RL: reutilizar el comando de entrenamiento documentado (4096 entornos, 3000 iteraciones, semilla 1) para generar políticas comparables y estudiar la varianza entre ejecuciones.
- Docencia en robótica y RL: ejemplo completo y de pequeño tamaño de un pipeline que va del entrenamiento en simulación a un artefacto ONNX desplegable en hardware real.
- Pruebas de integración del daemon: validar el flujo de carga de políticas (`robotctl policy load`), el esquema 2 de `manifest.json` y el manejo de observaciones en crudo con normalizador embebido.
- Benchmarking de hardware de control: medir latencia de inferencia ONNX a 50 Hz en la electrónica del robot o en un equipo auxiliar, dado que el modelo es ligero y el bucle de control exige tiempo real estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es que la política completa cada carrera en aproximadamente 1,2 segundos. No se aportan métricas de recompensa, velocidad media, estabilidad, tasa de caídas ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único ONNX de política de control, por lo que la huella de memoria es muy reducida en comparación con modelos generativos.
- GPU recomendadas: no se especifican. Para el entrenamiento, el autor emplea 4096 entornos simulados en paralelo, lo que en la práctica requiere una GPU de datacenter (A100, H100 o similar); no se documenta el hardware exacto utilizado.
- GPU de consumo: la inferencia de una política de este tamaño es viable en GPU de consumo e incluso en CPU, aunque no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: ONNX Runtime como vía natural; en el robot, a través del daemon microduck con `robotctl policy load <slot> GinDuck/microduck-sprint-2m-sprint-2-f`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El requisito operativo es sostener inferencia a 50 Hz (20 ms por ciclo de control).

## Comparativa con modelos similares

No se dispone de datos de otras políticas del mismo entorno (por ejemplo, checkpoints de TheSauceman u otras entradas del leaderboard de Microduck Arena) en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-2m-sprint-2-f | no disponible | no aplica (obs. 61-D) | ~1,2 s por carrera (declarado) | no disponible | Hugging Face, 34 descargas |
| Políticas alternativas del Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de cualquier despliegue productivo.
- Ausencia total de métricas: no se publican recompensas, tasas de éxito ni evaluaciones de estabilidad, solo la duración de carrera declarada por el autor.
- Especialización estrecha: la política está entrenada para una tarea concreta (sprint en `Mjlab-Sprint2m-MicroDuck`) y no se espera que generalice a otros terrenos, comandos o morfologías sin reentrenamiento.
- Brecha simulación-real: no se documenta el grado de transferencia al robot físico (sim-to-real), un riesgo habitual en políticas entrenadas en simulación.
- No reproducibilidad bit a bit: el propio autor advierte que el mismo comando y semilla producen pesos distintos en máquinas diferentes, lo que complica la auditoría exacta del artefacto.
- Dependencia del daemon: el despliegue requiere el esquema 2 de `manifest.json` y una versión compatible de `robotctl`; el ONNX por sí solo no basta para operar el robot.
- Sin soporte de texto ni multilingüe: no aplica como modelo de lenguaje; no debe evaluarse con criterios de MMLU, HumanEval o GSM8K.
- Sin datos sobre sesgos: al no procesar lenguaje ni datos personales, el riesgo de sesgo social es bajo, pero no se ha auditado el comportamiento de la política en condiciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-f
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges (rama `race-2`, commit `b44f7ffc9`)
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
