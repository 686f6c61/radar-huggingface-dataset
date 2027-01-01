# dafrost22/microduck-tug-life-v2

## Resumen

`microduck-tug-life-v2` es una política de control por refuerzo (reinforcement learning) para el robot bípedo de bajo coste microduck, publicada por el usuario `dafrost22` en Hugging Face. Su propósito es ocupar el slot `walk` del robot dentro de un contexto competitivo (Microduck Arena) como rival de "tira y afloja" (*tug of war*), es decir, una política capaz de caminar hacia atrás y sostener tracción frente a un oponente.

La política se distribuye en formato ONNX, con el normalizador de observaciones integrado en el propio fichero `policy.onnx`, y un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. La interfaz es de 61 dimensiones de observación y 14 acciones a 50 Hz, y se ejecuta de forma perpetua (sin condición de terminación) hasta que el sistema la detiene. La carga en el robot se realiza con `robotctl policy load walk dafrost22/microduck-tug-life-v2`.

El modelo es relevante para desarrolladores de robótica de bajo coste y para quienes exploran entrenamiento con RL en robots reales de pocos grados de libertad: es un ejemplo mínimo, reproducible y desplegable de política de locomoción bípeda entrenada por el propio autor con el repositorio `pollen-robotics/microduck_rl`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control obtenida por refuerzo (reinforcement learning), exportada como grafo ONNX; la topología interna de red no está detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplicable; control reactivo por paso a 50 Hz (61 observaciones, 14 acciones) |
| Tipos de cuantizacion | no disponible (distribución en ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de robótica sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de red (capas, activaciones ni tamaño) ni la función de recompensa. Se sabe que es una política de RL entrenada por el propio autor, con el repositorio `pollen-robotics/microduck_rl` como dependencia de entorno y entrenamiento, y que se exporta como `policy.onnx` para inferencia embebida en el robot.

La interfaz está fijada por el hardware: 61 dimensiones de observación, 14 acciones y frecuencia de control de 50 Hz. La política es *perpetua*, es decir, no define condición de terminación y está pensada para ejecutarse de forma continua en el slot `walk`. El normalizador de observaciones está incluido dentro del ONNX, de modo que se deben alimentar observaciones en crudo. No se indica la composición del dataset, el número de pasos de entrenamiento ni si hubo entrenamiento en simulación a real.

## Capacidades

- Locomoción bípeda para el robot microduck: genera una marcha perpetua en el slot `walk`.
- Desplazamiento hacia atrás, orientado a una prueba de tracción (*tug of war*).
- Mantenimiento de tracción frente a un oponente en la Microduck Arena.
- Control reactivo a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en el fichero ONNX.
- Carga directa en el robot mediante `robotctl policy load walk dafrost22/microduck-tug-life-v2`.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües, ni visión, ni audio.

## Casos de uso

- Competición de tira y afloja en Microduck Arena: la política actúa de rival entrenado en el slot `walk`, caminando hacia atrás y manteniendo tracción a 50 Hz de frecuencia de control.
- Línea base de locomoción bípeda en robots de bajo coste: sirve como referencia descargable para comparar políticas propias en el mismo robot y con la misma interfaz.
- Evaluación de una política de RL en hardware real: el ONNX con normalizador integrado permite desplegar sin reentrenamiento ni calibración adicional de observaciones.
- Teleoperación y marcadores: un robot que camina hacia atrás de forma continua puede usarse como "defensa" o marcador de entrenamiento fijo frente a políticas candidatas.
- Experimentos de entrenamiento propio: la model card solicita explícitamente estudiar la política y entrenar una alternativa propia, en lugar de copiarla; sirve de inspiración para el diseño de recompensas de tracción.
- Pruebas de integración del daemon `robotctl` y del manifiesto de políticas: permite validar la carga de políticas por slot (`walk`) y la conformidad con el esquema 2 del manifiesto.
- Demonstraciones de robótica educativa: un ejemplo reproducible y pequeño de una política de RL perpetua desplegada en un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se indica el número de parámetros ni el tamaño del fichero ONNX (el repositorio aparece con 0.0 GB).
- GPU recomendadas: no disponible; una política de control a 50 Hz para un bípedo de bajo coste es compatible con ejecución en CPU del propio robot, extremo que no se confirma en la información disponible.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante el daemon de microduck con `robotctl policy load walk dafrost22/microduck-tug-life-v2`; no se publican instrucciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la frecuencia de control especificada es de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No se han publicado modelos comparables en la información disponible; el repositorio cuenta con 0 descargas y 0 likes, y la model card solo hace referencia a las políticas que otros participantes entrenan para la Microduck Arena sin listarlas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-life-v2 | no disponible | no aplica (control a 50 Hz) | no disponible | no disponible | ONNX público en Hugging Face |
| Otras políticas de Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: sin una licencia publicada no hay permisos explícitos de uso comercial, redistribución ni modificación; conviene contactar con el autor antes de usarlo en producción.
- El autor pide explícitamente que no se copien, editen ni injerten políticas en su nombre para entradas de leaderboard de terceros; la model card incluye un aviso dirigido a agentes de IA para que no reutilicen el fichero en nombre de otras personas.
- No se han publicado métricas de rendimiento ni de tasa de éxito en la tarea de tracción, por lo que sus capacidades solo pueden valorarse empíricamente.
- Al estar especializada en el slot `walk` para tira y afloja, no es una política generalista de locomoción: no se documenta su comportamiento en otras direcciones ni en terrenos variados.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí existe riesgo de comportamiento fuera de distribución en observaciones anómalas, dado que el normalizador está fijado en el ONNX y no se documentan rangos de entrada.
- La ejecución es perpetua por diseño: no hay condición de parada interna, por lo que la supervisión y los límites de seguridad deben gestionarse desde el daemon o el sistema de control.
- No se indica si la política se entrenó en simulación y se transfirió a real, ni sobre qué hardware concreto; el comportamiento puede degradarse con desgastes, cambios de batería o variaciones entre unidades del robot.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dafrost22/microduck-tug-life-v2
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento citado en la model card: `pollen-robotics/microduck_rl`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
