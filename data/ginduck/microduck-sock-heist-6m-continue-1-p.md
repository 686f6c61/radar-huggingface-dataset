# GinDuck/microduck-sock-heist-6m-continue-1-p

## Resumen

microduck-sock-heist-6m-continue-1-p es una politica de aprendizaje por refuerzo entrenada para el robot cuadrupedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta de manipulacion locomotora: acercarse a un calcetin, esquivar a los guardias y agarrarlo sin ser detectado en menos de 14 segundos, segun las pruebas del propio autor. Se distribuye como un archivo ONNX con la normalizacion de observaciones integrada, listo para cargarse en una ranura de politica del demonio de control del robot.

Tecnicamente se trata de una politica de control continuo, no de un modelo de lenguaje: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, funcionando de forma perpetua hasta que se le indica lo contrario. El checkpoint corresponde a la iteracion 100 de un entrenamiento con 4096 entornos paralelos, 1500 iteraciones maximas y semilla 1, sobre el simulador mjlab en su version 0.1.0.

Su relevancia es acotada pero clara para la comunidad de robotica open source: demuestra el flujo completo de entrenamiento y despliegue de politicas con el stack microduck, incluye instrucciones de reproduccion exactas (commit, uv.lock y comando) y empaqueta todo en un formato ONNX portable. No es un modelo de proposito general ni compite con LLM; es un artefacto de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (simulada con mjlab 0.1.0); arquitectura de red no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye como ONNX (probablemente FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) mas `manifest.json` con esquema 2 del manifiesto de politicas microduck |

## Arquitectura y entrenamiento

La model card no detalla la topologia de la red neuronal (capas, activaciones, tamano). Lo que si especifica es el marco de entrenamiento: aprendizaje por refuerzo en simulacion con mjlab, tarea `Mjlab-SockHeist6m-MicroDuck`, 4096 entornos paralelos, hasta 1500 iteraciones del agente y semilla 1. El checkpoint publicado es el numero 100 del run `continue-1`, sobre la rama `sock-continue` del repositorio microduck-challenges, commit `395d47056`.

Una innovacion practica destacable es que el normalizador de observaciones esta embebido dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones crudas sin preprocesado externo. La politica es de tipo perpetuo: se ejecuta como un gait continuo cargado en una ranura de politica hasta que se le ordena parar. El autor advierte que el entrenamiento no es reproducible bit a bit entre maquinas, aunque repetir el comando con la misma semilla produce una politica comparable.

## Capacidades

- Control locomotor continuo del cuadrupedo microduck a 50 Hz con 14 acciones de salida.
- Ejecucion de una tarea compuesta: navegar hacia un objetivo (calcetin), evitar guardias y completar el agarre en menos de 14 segundos en las pruebas del autor.
- Politica perpetua: mantiene el comportamiento indefinidamente hasta recibir una orden de parada.
- Integracion directa con el demonio de control del robot mediante `robotctl policy load`.
- Normalizacion de observaciones integrada en el ONNX, sin necesidad de pipeline de preprocesado adicional.
- Reproducibilidad documentada: commit, `uv.lock`, comando y semilla publicados para reentrenar una politica equivalente.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: sirve como referencia reproducible de un entrenamiento completo con mjlab, 4096 entornos y un comando documentado, util para comparar hiperparametros o semillas.
- Demostracion de tareas compuestas en cuadrupedos de bajo coste: el modelo ilustra como una sola politica puede encadenar navegacion, evasion y agarre, un escenario habitual en competiciones de robotica.
- Benchmark interno del stack microduck: al cargarse con `robotctl policy load`, permite validar el demonio de control, el esquema 2 de manifiestos y el pipeline de despliegue ONNX de extremo a extremo.
- Base para fine-tuning con refuerzo: al ser un checkpoint intermedio (iteracion 100), puede servir como punto de partida para continuar el entrenamiento en variantes de la tarea, como el propio autor hizo en el run `continue-1`.
- Educacion y divulgacion: el flujo completo (clonar repositorio, `uv sync`, `uv run train`) es replicable en una maquina con GPU, lo que lo hace adecuado para talleres y cursos de RL aplicado.
- Pruebas de simulacion a realidad: permite evaluar la transferencia sim-a-real de una politica entrenada en mjlab sobre hardware microduck real, midiendo tiempos de ejecucion y tasa de exito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es cualitativo y proviene del autor: la politica completa la tarea en menos de 14 segundos en sus propias pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeno que cabe holgadamente en cualquier GPU consumer y probablemente tambien en CPU.
- GPU recomendadas: no disponible para inferencia; para reentrenar se requiere una GPU capaz de simular 4096 entornos en paralelo (el autor no especifica el modelo utilizado).
- Cabe en GPU consumer: muy probablemente si, dado el tamano del artefacto, aunque no hay confirmacion explicita.
- Opciones de despliegue: ONNX Runtime mediante el demonio microduck (`robotctl policy load <slot> ...`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 50 Hz de frecuencia de control segun la model card; no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras politicas comparables para microduck ni datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta especificada, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Es una politica especifica para una tarea y un robot concretos (microduck, tarea SockHeist6m); no es generalizable a otros cuadrupedos ni a otras tareas sin reentrenamiento.
- El entrenamiento no es reproducible bit a bit: los pesos exactos no pueden regenerarse, solo una politica de comportamiento comparable.
- El rendimiento declarado (menos de 14 segundos) procede de pruebas del propio autor y no ha sido validado de forma independiente.
- Al ser un checkpoint intermedio (iteracion 100 de un maximo de 1500), puede presentar un comportamiento menos pulido que un modelo entrenado hasta convergencia.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de distribucion en escenarios no vistos durante el entrenamiento.
- Depende del ecosistema microduck (demonio `robotctl`, esquema 2 de manifiestos); no es portable a otros stacks de robotica sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-1-p
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Enlace externo citado en la model card (QuackPack): https://www.imundo.ch/quackpack/
