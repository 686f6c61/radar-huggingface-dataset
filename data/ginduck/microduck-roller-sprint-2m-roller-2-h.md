# GinDuck/microduck-roller-sprint-2m-roller-2-h

## Resumen

`microduck-roller-sprint-2m-roller-2-h` es una politica de control entrenada por refuerzo (reinforcement learning) para el robot cuadrupedo de bajo coste microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es una politica de locomocion que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, pensada para ejecutarse sobre ruedas (rollers) en lugar de patas. El autor, GinDuck, la publica como un checkpoint de su segunda tanda de experimentos de "roller", en este caso orientada a velocidad pura y no a patinaje.

El modelo es relevante dentro del ecosistema microduck porque demuestra un flujo de trabajo reproducible de entrenamiento con RL en simulacion (mjlab) y despliegue directo en hardware mediante el daemon `robotctl`. Se distribuye en formato ONNX con el normalizador de observaciones embebido, lo que simplifica la integracion: se alimentan observaciones crudas y el propio grafo aplica la normalizacion.

La informacion disponible es muy limitada: el repositorio ocupa 0,0 GB, tiene 28 descargas y no publica licencia, idiomas ni resultados de benchmarks. La ficha se completa con los datos tecnicos que si aparecen en la model card y se marcan explicitamente como no disponibles los que faltan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control entrenada por reinforcement learning (no se especifica la red; checkpoint de mjlab-microduck 0.1.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; ventana de observacion de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del policy manifest de microduck) |

## Arquitectura y entrenamiento

La model card no detalla la topologia de la red neuronal de la politica. Lo que si se documenta es el pipeline de entrenamiento: tarea `Mjlab-RollerSprint2m-MicroDuck`, repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`, checkpoint 4500, semilla 1 y base `mjlab-microduck 0.1.0 @ 1efd853be`. El entrenamiento se lanzo el 2026-11-02 y se ejecuto con 2048 entornos paralelos, un maximo de 6000 iteraciones y logging a TensorBoard.

El autor advierte que el entrenamiento no es bit-reproducible entre maquinas: repetir el comando con el mismo `uv.lock`, codigo y semilla produce una politica comparable, pero no los mismos pesos. La receta de entrenamiento procede de TheSauceman, segun indica la propia model card. La politica es perpetua (se ejecuta hasta que se le indique lo contrario) y esta disenada como un gait cargado en un slot de politica del robot.

## Capacidades

- Locomocion sobre ruedas (rollers) del microduck a 50 Hz, con 61 dimensiones de observacion y 14 acciones.
- Politica perpetua: se ejecuta de forma continua hasta que se detiene o se sustituye.
- Orientada a velocidad: segun el autor, completa cada carrera en aproximadamente 1,5 segundos, abandonando el patinaje de checkpoints anteriores.
- Normalizacion de observaciones integrada en el grafo ONNX, de modo que acepta observaciones crudas.
- Despliegue directo en robot mediante `robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-h`.
- Compatible con el schema 2 del policy manifest de microduck.

## Casos de uso

- Carreras y competiciones en la Microduck Arena: la politica esta entrenada especificamente para sprints sobre rollers y puede cargarse en un slot para competir en pruebas de velocidad.
- Demostraciones de RL en robotica de bajo coste: sirve como ejemplo reproducible de un pipeline completo simulacion a hardware con mjlab y `robotctl`.
- Benchmarking de politicas de locomocion: al ser un checkpoint publico con receta y commit documentados, permite comparar variantes de entrenamiento sobre la misma tarea.
- Investigacion en control continuo: util para estudiar el comportamiento de politicas perpetuas a 50 Hz con 61 observaciones y 14 acciones.
- Educacion y talleres: el flujo `uv sync` + `uv run train` documentado facilita que estudiantes reproduzcan el entrenamiento en sus propias maquinas.
- Pruebas de integracion del daemon: el modelo permite validar la carga de politicas, el formato de manifest y la inferencia ONNX en el robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es cualitativo y aportado por el autor: cada carrera se completa en aproximadamente 1,5 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB y no se publican parametros, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tipo de politica (observacion de 61 dimensiones y 14 acciones) es probable que la inferencia sea ligera, pero no hay datos que lo confirmen.
- Opciones de despliegue: inferencia ONNX en el robot mediante el daemon `robotctl` (comando documentado en la model card).
- Latencia y throughput: no disponibles; la politica opera a 50 Hz en el robot, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros checkpoints de microduck ni datos comparativos de parametros, contexto o rendimiento frente a alternativas.

## Limitaciones y advertencias

- No se especifica licencia; no puede asumirse uso comercial sin consultar al autor.
- No hay informacion sobre sesgos, robustez ni comportamiento fuera de la tarea de sprint sobre rollers.
- La politica esta entrenada para una tarea concreta (`Mjlab-RollerSprint2m-MicroDuck`) y un hardware concreto (microduck sobre rollers); no se garantiza su transferencia a otras configuraciones.
- El entrenamiento no es bit-reproducible: los pesos no pueden regenerarse de forma identica en otra maquina.
- No se publican parametros, arquitectura de red ni requisitos de hardware, lo que dificulta evaluar su coste de despliegue.
- El repositorio es practicamente vacio en terminos de tamano (0,0 GB) y tiene muy poca traccion (28 descargas, 0 likes), por lo que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-h
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
