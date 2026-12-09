# GinDuck/microduck-sprint-2m-sprint-2-j

## Resumen

microduck-sprint-2m-sprint-2-j es una politica de control entrenada mediante aprendizaje por refuerzo para el robot cuadrupedo microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que mapea una observacion de 61 dimensiones a 14 acciones de actuacion a 50 Hz, empaquetado como grafo ONNX y gestionado por la libreria `microduck`. Lo publica el usuario GinDuck como checkpoint de una de sus ejecuciones de entrenamiento para el reto de carrera (sprint) de la comunidad microduck.

El modelo corresponde a un checkpoint temprano (iteracion 750) de un entrenamiento con 4096 entornos paralelos y semilla 1, sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges` (rama `race-2`). Segun el autor, la politica mantiene el robot en pie y completa el recorrido de sprint en las cinco pruebas realizadas, usando una receta de recompensa compartida por otro miembro de la comunidad (TheSauceman).

Su relevancia es acotada y muy especifica: sirve como ejemplo reproducible de un pipeline de RL con mjlab para un robot de bajo coste, y como politica lista para cargar en un slot del daemon del robot. El repositorio es practicamente vacio en tamano (0.0 GB reportados) y tiene un uso muy bajo (27 descargas, 0 likes), por lo que debe tratarse como un artefacto experimental de comunidad y no como un componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para RL (arquitectura interna no disponible; empaquetada como grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; observacion de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de politicas microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de politica | perpetua (se ejecuta de forma continua hasta recibir orden de parada) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia interna de la red (numero de capas, anchura, tipo de activacion). Lo que si se documenta es el entorno de entrenamiento: la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges`, rama `race-2`, commit `b44f7ffc9`, sobre la base `mjlab-microduck 0.1.0` en el commit `1efd853be`. El entrenamiento se ejecuto con 4096 entornos paralelos, un maximo de 3000 iteraciones, semilla 1 y registro en TensorBoard, arrancando el 2 de noviembre de 2026. Este checkpoint corresponde a la iteracion 750.

El autor advierte explicitamente que el entrenamiento no es reproducible bit a bit entre maquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una politica comparable, no los mismos pesos. La normalizacion de observaciones esta integrada dentro de `policy.onnx`, de modo que el robot debe alimentar observaciones en crudo. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que por otra parte no aplican a un controlador de robot.

## Capacidades

- Locomocion cuadrupeda: genera una marcha (gait) que mantiene el robot erguido y avanza hasta completar el recorrido de sprint.
- Politica perpetua: se ejecuta de forma continua a 50 Hz hasta que se le indique lo contrario, sin horizonte de episodio fijo.
- Consumo de observaciones en crudo: la normalizacion esta embebida en el ONNX, lo que simplifica la integracion en el daemon.
- Carga mediante `robotctl`: se instala en un slot de politica del robot con un unico comando.
- Reproducibilidad del pipeline: el autor documenta comando, commit, semilla y version de dependencias para reentrenar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un controlador motor, no un modelo generativo.

## Casos de uso

- Demostracion de locomocion en microduck: cargar la politica en un slot y ejecutar el sprint en el robot real para validar que la marcha se mantiene erguida durante todo el recorrido.
- Punto de partida para fine-tuning o continuacion del entrenamiento: al estar documentados commit, semilla e hiperparametros, sirve como baseline para experimentar con nuevas recetas de recompensa en la tarea `Mjlab-Sprint2m-MicroDuck`.
- Evaluacion comparativa de politicas: al ser un checkpoint intermedio (iteracion 750) de una misma ejecucion, permite estudiar la evolucion del comportamiento frente a checkpoints posteriores del mismo run.
- Docencia y divulgacion en robotica de bajo coste: ejemplo completo y reproducible de un ciclo RL (entrenamiento en simulacion con mjlab, exportacion a ONNX, despliegue en hardware) sobre una plataforma accesible.
- Pruebas de integracion del daemon: util para verificar el flujo `robotctl policy load`, el esquema 2 de `manifest.json` y la inyeccion de observaciones en crudo en `policy.onnx`.
- Referencia para la comunidad del reto de carrera: permite a otros participantes comparar su propia politica contra una que, segun el autor, completa el circuito en cinco de cinco intentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es cualitativo y aportado por el autor: la politica completa el recorrido en las cinco pruebas realizadas. No se reportan tiempos, velocidades, distancia recorrida, tasa de caidas ni metricas de recompensa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se distribuye como ONNX y el tamano del repositorio se reporta como 0.0 GB, lo que sugiere un grafo muy pequeno, pero no se confirma la cifra exacta de parametros.
- GPU recomendadas: no aplica para inferencia en robot; el controlador se ejecuta a 50 Hz sobre la CPU del propio microduck mediante el daemon.
- GPU para reentrenamiento: el autor uso 4096 entornos paralelos, lo que en la practica requiere una GPU de datacenter (A100 o H100) o un nodo con varias GPU; no se especifica el hardware exacto empleado.
- Compatibilidad con GPU de consumo: no confirmada para entrenamiento con 4096 entornos; para inferencia no es necesaria GPU dedicada.
- Opciones de despliegue: daemon microduck con `robotctl policy load <slot>` y runtime ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso); no se publican mediciones de latencia del grafo ONNX ni del tiempo de inferencia en la CPU del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-sprint-2m-sprint-2-j (GinDuck) | Politica RL para microduck | no disponible | no aplica | completa el sprint en 5/5 pruebas (autor) | no disponible | Hugging Face, 27 descargas |
| Otros checkpoints de la misma ejecucion (GinDuck) | Politica RL para microduck | no disponible | no aplica | no disponible | no disponible | presumiblemente en el mismo perfil del autor |
| Politicas de la comunidad microduck-challenges | Politica RL para microduck | no disponible | no aplica | no disponible | no disponible | repositorio `pollen-robotics/microduck-challenges` |

No se dispone de datos publicos de benchmarks ni de especificaciones detalladas de las alternativas que permitan una comparacion cuantitativa fiable. La comparativa queda limitada a la categoria y al origen de cada artefacto.

## Limitaciones y advertencias

- Alcance muy restringido: es un controlador especifico para el microduck y la tarea de sprint; no es reutilizable en otros robots ni en otras tareas sin reentrenar.
- Checkpoint temprano: corresponde a la iteracion 750 de un entrenamiento de hasta 3000, por lo que el autor lo presenta como una version anterior dentro de la misma ejecucion; no hay garantia de que sea el mejor checkpoint del run.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial, redistribucion o modificacion; hay que contactar con el autor antes de cualquier uso fuera del ambito personal o de investigacion.
- Reproducibilidad limitada: el propio autor advierte que el reentrenamiento no es bit a bit reproducible entre maquinas, lo que complica la auditoria exacta de los pesos.
- Validacion empirica minima: el unico resultado reportado es cualitativo (5 de 5 pruebas superadas) y no se aportan tiempos, distancias, tasas de exito en simulacion ni condiciones de las pruebas.
- Dependencia de la receta de recompensa de terceros: la marcha se apoya en una receta compartida por TheSauceman, de modo que cambios en el entorno o en la recompensa pueden alterar el comportamiento.
- Sin documentacion de robustez: no se describe el comportamiento ante perturbaciones, terrenos irregulares, empujes o fallos de sensores; no debe asumirse estabilidad fuera del circuito de sprint.
- Advertencia de seguridad fisica: al ejecutarse en un robot real, una politica que falla puede provocar caidas o danos; conviene probarla primero en simulacion y con protecciones mecanicas.
- Trazabilidad de fechas: las fechas de creacion y actualizacion del repositorio (noviembre de 2026) son posteriores a la fecha actual de referencia habitual, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-j
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicacion QuackPack (leaderboards y repeticiones 3D): https://www.imundo.ch/quackpack/
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (ruta citada en la model card, sin URL directa disponible)
- Paper, blog o demo adicionales: no disponible
