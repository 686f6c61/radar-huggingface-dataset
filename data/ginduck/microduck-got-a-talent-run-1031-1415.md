# GinDuck/microduck-got-a-talent-run-1031-1415

## Resumen

`GinDuck/microduck-got-a-talent-run-1031-1415` es una política de control robótico entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de sobremesa Microduck de Pollen Robotics. No es un modelo de lenguaje: es una red neuronal que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetada como `policy.onnx` con el normalizador de observaciones integrado. Se publica como entrada de competición para el evento MicroDuck Got a Talent alojado en la arena de Hugging Face de Pollen Robotics.

El autor (GinDuck) entrenó la política con el framework mjlab (versión 0.1.0), sobre la tarea `Mjlab-GotATalent-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, en el commit `dc73b9237`, con checkpoint 2750, semilla 1 y 4096 entornos paralelos durante 3000 iteraciones máximas. El resultado es una política perpetua que permite al robot sentarse, levantarse y seguir comandos de cabeza (pitch de cuello, pitch, yaw y roll de cabeza), no una coreografía cerrada.

Es relevante como ejemplo de flujo completo de entrenamiento RL en simulación para robótica de bajo coste, con artefactos reproducibles (manifiesto de política, comando de entrenamiento, semilla y commit fijados) y despliegue vía ONNX en el daemon del robot. La "actuación" del vídeo de previsualización no reside en la red, sino en un `timeline.json` que la Arena reproduce por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política para control robótico, exportada a ONNX (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible (la previsualización usa el modelo 3D de Microduck bajo CC BY-NC-SA 4.0; no es una política oficial de Pollen Robotics) |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación mediante mjlab (basado en MuJoCo), con 4096 entornos paralelos y un máximo de 3000 iteraciones, semilla 1, checkpoint final 2750. La tarea es `Mjlab-GotATalent-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges` en la rama `main`, commit `dc73b9237`. El espacio de observación es de 61 dimensiones y el de acciones de 14 dimensiones, ejecutadas a 50 Hz. El normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo.

El entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo `uv.lock`, semilla y commit produce una política comparable, no los mismos pesos. La coreografía mostrada en el vídeo (tres patos bailando y haciendo una reverencia) proviene de un archivo `timeline.json` que la Arena reproduce en tiempo real sin re-simular; según el autor, el software del robot no reproduce ese timeline. La red en el robot actúa como política perpetua de postura y control de cabeza.

## Capacidades

- Control de postura: sentarse y levantarse mediante la señal de twist `vx` (1 = sentarse, 0 = levantarse).
- Seguimiento de comandos de cabeza en cuatro grados de libertad: pitch de cuello, pitch de cabeza, yaw de cabeza y roll de cabeza, en radianes respecto a la pose por defecto.
- Política perpetua a 50 Hz con observación de 61 dimensiones y acción de 14 dimensiones.
- Inferencia vía ONNX con normalización integrada (admite observaciones en crudo).
- No camina: la ranura `walk` no está implementada como locomoción.
- No procesa lenguaje natural, no tiene tool calling, ni capacidades multimodales, ni agentes multi-paso.

## Casos de uso

- Demostración educativa de RL en robótica: usar la política y el comando de entrenamiento documentado para explicar el ciclo completo simulación → exportación ONNX → despliegue en el daemon del robot.
- Control de postura en el Microduck: cargar la política en una ranura distinta de `walk` para que el robot se siente y se levante y obedezca comandos de cabeza en demostraciones de laboratorio.
- Base para fine-tuning o comparación de semillas: el repositorio `microduck-challenges` permite reentrenar con otras semillas y comparar políticas resultantes frente a esta entrada de competición.
- Reproducción de la competición: replicar el pipeline del evento MicroDuck Got a Talent (task_id, commit, seed) para validar la infraestructura de la arena.
- Pruebas de integración del daemon: verificar la carga de manifiestos de política (esquema 2), el reinicio de ranuras con `robotctl policy reset` y el consumo de ONNX con normalizador embebido.
- Material de referencia para investigación en control de bajo coste: ejemplo de política de 14 acciones y 61 observaciones entrenada con mjlab, útil para calibrar expectativas de rendimiento en simulación frente a realidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, tasas de éxito ni comparaciones cuantitativas; solo indica que la política se ha ejecutado únicamente en simulación y nunca en un pato real.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y se trata de una política ONNX de dimensiones reducidas (61 observaciones, 14 acciones), por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles; para inferencia en el robot no se requiere GPU. Para reentrenar con 4096 entornos paralelos se necesita una GPU de datacenter (el autor no especifica el hardware usado).
- Cabe en GPU de consumo: sí, para inferencia; el entrenamiento con 4096 entornos paralelos excede con probabilidad la memoria de una GPU de consumo, aunque no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime mediante el daemon del robot (`sudo robotctl policy load <slot> GinDuck/microduck-got-a-talent-run-1031-1415`), y mjlab para reentrenamiento.
- Latencia y throughput: la política se ejecuta a 50 Hz (periodo de 20 ms por paso); no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas Microduck comparables con parámetros, contexto y licencia documentados.

## Limitaciones y advertencias

- Solo probada en simulación: el autor indica explícitamente que nunca se ha ejecutado en un pato real y que no es una política oficial de Pollen Robotics.
- No camina: la señal `vx` actúa como bandera de sentarse/levantarse, por lo que cargarla en la ranura `walk` haría que empujar el stick hacia delante significara "sentarse"; el autor desaconseja cargarla ahí y, si se hace, solo en el suelo y bajo responsabilidad del usuario.
- La coreografía del vídeo no está en la red: depende de `timeline.json` reproducido por la Arena, no del software del robot.
- Licencia no disponible para el modelo; el modelo 3D de Microduck usado en la previsualización está bajo CC BY-NC-SA 4.0 (no comercial, compartir igual), lo que puede condicionar la reutilización del vídeo.
- Reproducibilidad limitada: el mismo comando y semilla producen pesos distintos entre máquinas.
- Sin datos de robustez ante perturbaciones, terreno irregular o fallos de hardware; sin métricas de rendimiento publicadas.
- No apta para tareas de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-got-a-talent-run-1031-1415
- Arena de la competición MicroDuck Got a Talent: https://pollen-robotics-microduck-arena.hf.space/
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- App QuackPack de iMundo: https://www.imundo.ch/quackpack/
