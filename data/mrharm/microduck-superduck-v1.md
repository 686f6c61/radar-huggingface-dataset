# mrharm/microduck-superduck-v1

## Resumen

`microduck-superduck-v1` es una política de control por refuerzo (reinforcement learning) entrenada para el robot bípedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un policy de locomoción que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el objetivo de ejecutar una marcha perpetua (perpetual policy) hasta que se le indique lo contrario. Se publica en formato ONNX con el normalizador de observaciones ya integrado en el propio archivo `policy.onnx`, de modo que el consumidor puede alimentar observaciones en bruto.

La tarea de entrenamiento es `Mjlab-TugOfWar-MicroDuck` dentro del repositorio `microduck-challenges` de Pollen Robotics, con checkpoint 250, semilla 3646 y 2048 entornos paralelos durante 5000 iteraciones máximas. El modelo se carga en una ranura de política del robot mediante el comando `robotctl policy load <slot> mrharm/microduck-superduck-v1` y su `manifest.json` sigue el esquema 2 del manifiesto de políticas de microduck.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de pipeline completo de RL para robótica en simulación (mjlab) con despliegue directo en hardware real mediante ONNX, sin dependencias de inferencia pesadas. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para control robótico (detalles de red no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | No disponible (pesos en ONNX) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de microduck) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el entorno `Mjlab-TugOfWar-MicroDuck`, perteneciente al repositorio `microduck-challenges` de Pollen Robotics (rama `main`, commit `781998f17`). El entrenamiento partió de la base `mjlab-microduck 0.1.0 @ 1efd853be`, con semilla 3646, 2048 entornos paralelos, un máximo de 5000 iteraciones y registro en TensorBoard bajo el nombre de ejecución `run-1215-2100`. El checkpoint publicado es el 250. La arquitectura concreta de la red neuronal (número de capas, dimensiones ocultas, tipo de política) no se detalla en la información disponible.

El modelo se presenta como una política perpetua: una marcha que se ejecuta de forma continua hasta que se le indique lo contrario, cargada en una ranura de política del robot. El normalizador de observaciones está embebido en `policy.onnx`, por lo que el consumidor debe pasar observaciones sin normalizar. El autor advierte explícitamente de que el entrenamiento no es bit-reproducible entre máquinas: misma semilla, mismo `uv.lock` y mismo comando producen una política comparable, no los mismos pesos.

## Capacidades

- Control de locomoción del robot bípedo microduck con 61 dimensiones de observación y 14 acciones a 50 Hz.
- Ejecución de una marcha perpetua continua hasta recibir una orden de parada o cambio.
- Normalización de observaciones integrada en el archivo ONNX, lo que simplifica la integración en el daemon del robot.
- Carga directa en una ranura de política mediante `robotctl policy load`.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Demostración de marcha continua en el robot microduck: cargar la política en una ranura con `robotctl policy load <slot> mrharm/microduck-superduck-v1` y dejar que el robot ejecute la marcha perpetua hasta recibir una orden de parada.
- Investigación en RL para robótica: usar el modelo como referencia reproducible del pipeline `microduck-challenges` con el comando de entrenamiento documentado, comparando políticas propias contra esta línea base.
- Evaluación de políticas en simulación (mjlab): emplear el checkpoint 250 como punto de partida para medir el rendimiento de la tarea `Mjlab-TugOfWar-MicroDuck` antes de entrenar variantes.
- Integración en el daemon del robot: el normalizador embebido en `policy.onnx` permite alimentar observaciones en bruto, reduciendo el código de preprocesado en el cliente.
- Docencia y divulgación: ejemplo compacto de extremo a extremo de RL en simulación con despliegue en hardware real vía ONNX.
- Pruebas de infraestructura de políticas: validar el esquema 2 del manifiesto y el flujo de carga de ranuras del daemon con una política conocida y de tamaño reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y los pesos se distribuyen en ONNX, por lo que la huella es muy reducida.
- GPU recomendadas: no disponible; la inferencia a 50 Hz con 61 observaciones y 14 acciones es compatible con CPU y con GPUs de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, sin datos oficiales de consumo de memoria.
- Opciones de despliegue: runtime ONNX y el daemon `robotctl` de microduck; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No disponible: no se han encontrado en la información proporcionada otras políticas publicadas para microduck con las que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en productos.
- El entrenamiento no es bit-reproducible entre máquinas; los pesos publicados no se pueden regenerar exactamente.
- La política está entrenada para una tarea concreta (`Mjlab-TugOfWar-MicroDuck`) y un robot concreto (microduck); no hay garantías de transferencia a otras tareas o plataformas.
- No se documenta la arquitectura de la red ni el número de parámetros, lo que dificulta auditar su comportamiento.
- Al ser una política de RL entrenada en simulación, puede presentar brechas de sim-to-real no cuantificadas en la información disponible.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia pública de validación por terceros.
- No aplica el riesgo de alucinación de modelos de lenguaje, pero sí el riesgo de fallos de control en hardware real; deben tomarse precauciones físicas al ejecutarla en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrharm/microduck-superduck-v1
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
