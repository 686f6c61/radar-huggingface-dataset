# GinDuck/microduck-roller-sprint-2m-roller-2-zb

## Resumen

roller-sprint-2m-roller-2-zb es un checkpoint de politica de control para el robot cuadrupedo microduck de Pollen Robotics, entrenado mediante aprendizaje por refuerzo en simulacion. Lo publica el usuario GinDuck en Hugging Face y forma parte de su segunda tanda de experimentos con patas sobre ruedas (rollers), en la que ajusto la receta de entrenamiento para priorizar la velocidad. Segun la model card, la politica permanece sobre sus ruedas y cruzo la linea de meta en las cinco pruebas realizadas por el autor.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una politica de control continua que recibe una observacion de 61 dimensiones y emite 14 acciones a 50 Hz. Se distribuye como un grafo ONNX con la normalizacion de observaciones integrada en el propio fichero, de modo que el robot puede alimentarlo directamente con observaciones en crudo. La politica es de tipo perpetuo: una vez cargada en una ranura de politica del daemon robotctl, se ejecuta de forma continua hasta que se le indique lo contrario.

Su relevancia es acotada y muy especifica: sirve como ejemplo reproducible de un pipeline de RL para robotica de bajo coste (entorno mjlab, 2048 entornos paralelos, 6000 iteraciones maximas) y como artefacto listo para desplegar en un microduck fisico. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control por aprendizaje por refuerzo (entorno mjlab-microduck 0.1.0); topologia de red no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2 del microduck policy manifest) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Checkpoint | 3250 |
| Semilla | 1 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (numero de capas, anchura, tipo de capa). Lo que si se documenta es el marco de entrenamiento: la politica se entrena en el entorno `Mjlab-RollerSprint2m-MicroDuck` del repositorio microduck-challenges (rama `race-2`, commit `b44f7ffc9`), sobre la base `mjlab-microduck 0.1.0` en el commit `1efd853be`. El entrenamiento comienza el 2026-11-02T16:41:43Z y utiliza 2048 entornos simulados en paralelo con un maximo de 6000 iteraciones y semilla 1.

El pipeline es reproducible a nivel de receta, pero no bit a bit: el autor advierte explicitamente que volver a entrenar con el mismo codigo, el mismo `uv.lock`, el mismo comando y la misma semilla produce una politica comparable, no los mismos pesos, porque el RL sobre GPU no es determinista entre maquinas. La normalizacion de observaciones esta embebida en `policy.onnx`, lo que elimina la necesidad de preprocesar las observaciones en el lado del robot y reduce el riesgo de desajustes entre entrenamiento y despliegue.

## Capacidades

- Control locomotor continuo de un cuadrupedo microduck equipado con ruedas (rollers) a 50 Hz.
- Locomocion de tipo sprint orientada a velocidad, segun la receta de la segunda tanda de experimentos del autor.
- Estabilidad sobre las ruedas: el autor reporta que la politica se mantiene erguida y completa el recorrido en las cinco pruebas realizadas.
- Politica perpetua: se ejecuta de forma indefinida hasta que el daemon la descarga o la sustituye.
- Consumo directo de observaciones en crudo gracias a la normalizacion integrada en el grafo ONNX.
- Integracion con el daemon robotctl mediante carga en una ranura de politica.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Carreras y competiciones de robots microduck: la politica esta entrenada especificamente para la tarea RollerSprint2m, de modo que puede cargarse en un microduck con rollers para disputar pruebas de velocidad en linea recta con un comportamiento de sprint estable.
- Demostracion de despliegue de RL sim-a-real en robotica de bajo coste: sirve como artefacto de referencia para validar la cadena entrenamiento en mjlab, exportacion a ONNX y carga en robotctl sobre hardware real.
- Benchmark interno de recetas de entrenamiento: al estar documentados commit, semilla, numero de entornos e iteraciones, permite comparar variantes de hiperparametros contra una linea base conocida.
- Docencia y talleres de aprendizaje por refuerzo: el comando de reproduccion completo con `uv sync` y `uv run train` facilita que estudiantes reproduzcan el pipeline y analicen la variabilidad entre ejecuciones.
- Pruebas de integracion del daemon robotctl: la politica perpetua y el manifiesto en schema 2 permiten ejercitar la carga, el cambio de ranura y la descarga de politicas en un entorno controlado.
- Base para fine-tuning de tareas derivadas: al partir de una politica que ya se mantiene sobre las ruedas, se puede continuar el entrenamiento hacia variantes como giros, slalom o terrenos ligeramente irregulares, aunque la model card no documenta ese flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento cualitativo es la afirmacion del autor de que la politica cruzo la linea de meta en las cinco pruebas realizadas y que permanece sobre sus ruedas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y una politica de 61 observaciones y 14 acciones es de tamano muy reducido, por lo que la inferencia ONNX deberia ejecutarse en CPU sin problema.
- GPU recomendadas: no aplica para inferencia en el robot; para reentrenar, el comando documentado usa 2048 entornos paralelos, lo que requiere una GPU de datacenter (A100 o H100) o, como minimo, una GPU de consumo con suficiente memoria, aunque la model card no especifica el hardware empleado.
- Cabe en GPU de consumo: si, para inferencia; el cuello de botella es el entrenamiento, no el despliegue.
- Opciones de despliegue: ONNX Runtime a traves del daemon robotctl (`sudo robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-zb`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| roller-sprint-2m-roller-2-zb | Politica RL para microduck con rollers | no disponible | no aplica (obs. de 61 dim.) | 5/5 pruebas completadas segun el autor | no disponible | Hugging Face (GinDuck) |
| Otras politicas del mismo autor (GinDuck) | Politicas RL para microduck | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Politicas del repositorio microduck-challenges | Politicas RL de referencia | no disponible | no aplica | no disponible | no disponible | GitHub (pollen-robotics) |

No se dispone de datos publicados de benchmarks ni de especificaciones de parametros que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- El alcance es muy estrecho: la politica esta entrenada para una tarea concreta (sprint de 2 metros con rollers) y no se garantiza su comportamiento en otras configuraciones del robot, sin rollers o en terrenos distintos.
- La validacion es empirica y limitada: cinco pruebas del propio autor, sin metricas publicadas de velocidad, tiempo de vuelta ni tasa de exito agregada.
- No es reproducible bit a bit: el propio autor advierte que el RL sobre GPU produce pesos distintos entre maquinas, lo que complica la auditoria exacta del artefacto.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no es un modelo de lenguaje; esos criterios no aplican.
- El repositorio no registra descargas ni likes, de modo que no existe validacion por parte de la comunidad.
- La fecha de creacion y actualizacion (2026-12-08) es posterior a la fecha de entrenamiento documentada (2026-11-02), lo que es coherente con un checkpoint publicado semanas despues, pero no se documenta si hubo iteraciones intermedias no publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-zb
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges (rama `race-2`, commit `b44f7ffc9`): https://github.com/pollen-robotics/microduck-challenges
- Documentacion del manifiesto de politicas (`docs/policy-manifest.md` en el repositorio del daemon): no disponible como enlace directo en la informacion proporcionada
- Aplicacion QuackPack (seguimiento de carreras y copas Arena): https://www.imundo.ch/quackpack/
