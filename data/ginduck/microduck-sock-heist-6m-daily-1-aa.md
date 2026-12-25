# GinDuck/microduck-sock-heist-6m-daily-1-aa

## Resumen

microduck-sock-heist-6m-daily-1-aa es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics. Se trata de un checkpoint (número 270) de la serie "daily-1" del autor GinDuck, correspondiente a la tarea "Sock Heist 6m", en la que el robot debe desplazarse caminando aproximadamente 6 metros en unos 10 segundos. No es un modelo de lenguaje: es una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, exportada en formato ONNX para su despliegue directo en el robot.

El modelo se publica bajo la librería microduck y el pipeline robotics, con el normalizador de observaciones integrado en el archivo `policy.onnx`, de modo que el robot puede alimentarlo con observaciones en bruto. Su relevancia radica en que forma parte de un ecosistema abierto de retos y competiciones de locomoción para el robot microduck, con reproducibilidad documentada mediante código, `uv.lock`, commit y semilla.

La información disponible es muy limitada: el repositorio ocupa 0.0 GB, no consta licencia explícita ni idiomas, y no se han publicado benchmarks numéricos de rendimiento más allá de la descripción cualitativa de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal para control robótico); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el entorno `Mjlab-SockHeist6m-MicroDuck`, perteneciente al repositorio `pollen-robotics/microduck-challenges` (rama `daily-1`, commit `32c69bc64`). La configuración de entrenamiento emplea `mjlab-microduck 0.1.0` (commit `1efd853be`), 4096 entornos paralelos, un máximo de 600 iteraciones del agente, semilla 3 y registro en TensorBoard bajo el nombre de ejecución `daily-1`. El entrenamiento comenzó el 15 de diciembre de 2026 y el checkpoint publicado es el 270.

La política es "perpetua": se ejecuta de forma continua hasta que se le indica lo contrario, funcionando como una marcha cargada en una ranura de política del robot. La observación tiene 61 dimensiones y la acción 14 dimensiones, con una frecuencia de control de 50 Hz. El normalizador de observaciones está integrado en el ONNX, por lo que se alimenta con observaciones sin procesar. El autor advierte que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción bípeda o caminar del robot microduck para recorrer aproximadamente 6 metros en unos 10 segundos.
- Control continuo a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecución perpetua como política de marcha cargada en una ranura del robot.
- Normalización de observaciones integrada en el archivo ONNX.
- Despliegue directo mediante el comando `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-aa`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: es exclusivamente una política de control motor.

## Casos de uso

- Competiciones de locomoción del robot microduck: la política está diseñada para participar en las carreras y copas de la Arena, recorriendo la distancia de 6 metros en el menor tiempo posible.
- Demostración de marcha en robótica educativa: permite cargar una política entrenada en una ranura y observar el comportamiento del robot sin necesidad de entrenar desde cero.
- Investigación en aprendizaje por refuerzo aplicado a robótica: sirve como checkpoint de referencia reproducible (código, commit, semilla y configuración documentados) para comparar políticas de la misma tarea.
- Punto de partida para fine-tuning o continuación del entrenamiento: el manifiesto y el código del reto permiten reanudar el entrenamiento con otra semilla o más iteraciones.
- Integración en pipelines de despliegue robótico: el formato ONNX con normalizador integrado simplifica la carga en el daemon del robot mediante `robotctl`.
- Evaluación comparativa de políticas: al publicarse checkpoints diarios de la misma tarea, permite medir el efecto de más entrenamiento o de nuevas semillas sobre el tiempo de recorrido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única referencia de rendimiento es cualitativa: el autor indica que la política completa aproximadamente 6 metros en unos 10 segundos ("about 10 s over 6 m"), sin datos de velocidad, consumo, estabilidad ni comparación numérica con otros checkpoints.

## Requisitos de hardware

- El modelo está pensado para ejecutarse en el propio robot microduck a través del daemon y `robotctl`; no se especifican requisitos de VRAM ni de GPU.
- El tamaño del repositorio es de 0.0 GB según Hugging Face, lo que sugiere un artefacto muy pequeño (política ONNX de control), aunque no se detalla el número de parámetros.
- No se indica compatibilidad con GPU de consumo, A100, H100 ni RTX 4090; al ser una política de control a 50 Hz, la inferencia es de baja carga.
- Opciones de despliegue documentadas: carga en una ranura de política del robot mediante `robotctl policy load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- No se proporcionan datos de latencia ni throughput más allá de la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La serie "daily-1" del propio autor (otros checkpoints de la misma tarea) sería el término de comparación natural, pero no se incluyen sus datos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-daily-1-aa | no disponible | no aplica | ~6 m en ~10 s (cualitativo) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints daily-1 de GinDuck | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No consta licencia explícita en el repositorio, lo que impide determinar si el uso comercial está permitido.
- El rendimiento solo se describe de forma cualitativa ("about 10 s over 6 m"); no hay métricas publicadas de éxito, estabilidad ni robustez ante perturbaciones.
- El entrenamiento no es bit-reproducible: la misma configuración y semilla generan políticas comparables, no idénticos pesos.
- La política es específica de la tarea "Sock Heist 6m" y del robot microduck; no es transferible a otros robots ni tareas sin reentrenamiento.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación externa.
- No se especifican sesgos, límites de idioma ni riesgos de alucinación porque no es un modelo de lenguaje; el riesgo relevante es el fallo de locomoción en condiciones no vistas durante el entrenamiento.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de licencia y de documentación adicional deben tenerse en cuenta antes de integrar la política en producción.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-aa
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
