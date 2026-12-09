# GinDuck/microduck-sprint-2m-sprint-2-l

## Resumen

microduck-sprint-2m-sprint-2-l es un checkpoint de politica de control para el robot cuadrupedo de codigo abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo entrenada para que el robot camine erguido y complete un circuito de carrera (sprint) de forma perpetua, es decir, sin condicion de parada, ejecutandose como una marcha continua a 50 Hz. El autor del checkpoint es el usuario GinDuck, que lo publica como parte de su segunda tanda de entrenamientos (sprint-2), en este caso un checkpoint temprano (iteracion 250) de esa ejecucion.

El modelo resuelve un problema concreto de robotica: convertir una observacion de 61 dimensiones (estado de articulaciones, sensores inerciales y consignas de la tarea) en 14 acciones de control motor, todo dentro del ecosistema microduck, que usa un demonio de politicas con slots y un manifiesto de configuracion. Su relevancia es practica: cualquiera con un microduck puede cargarlo en un slot de politica mediante el comando `robotctl` y reproducir la marcha, y el autor documenta la receta de entrenamiento completa (commit, semilla, configuracion de entornos) para que otros puedan reentrenar una politica comparable.

La arquitectura subyacente es una red neuronal de politica entrenada con aprendizaje por refuerzo (el stack mjlab-microduck, sobre MuJoCo y con entrenamiento paralelo en GPU), exportada a ONNX para inferencia en el robot. Se desconoce el numero de parametros, la composicion exacta de la red y los datos de entrenamiento mas alla de lo que indica la model card. El repositorio es de 0.0 GB, lo que sugiere un artefacto muy ligero, coherente con una politica de control de baja dimension.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica de aprendizaje por refuerzo (stack mjlab-microduck), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) mas `manifest.json` (esquema 2 del manifiesto de politicas microduck) |

## Arquitectura y entrenamiento

La politica se entrena con el framework mjlab-microduck 0.1.0 (commit base 1efd853be) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, en la rama `race-2` del repositorio microduck-challenges (commit b44f7ffc9). El entrenamiento usa aprendizaje por refuerzo con 4096 entornos paralelos, un maximo de 3000 iteraciones del agente y semilla 1; este checkpoint corresponde a la iteracion 250, es decir, una fase temprana del entrenamiento. La observacion es de 61 dimensiones y la accion de 14 dimensiones, con frecuencia de control de 50 Hz. La politica es de tipo perpetuo: no tiene condicion de terminacion y se ejecuta hasta que se le indique lo contrario.

Un detalle tecnico relevante es que el normalizador de observaciones esta integrado dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones en crudo sin un paso de preprocesado separado. El manifiesto `manifest.json` sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del demonio. El autor advierte que el entrenamiento por refuerzo en GPU no es reproducible bit a bit entre maquinas: repetir la receta con el mismo codigo, `uv.lock`, comando y semilla produce una politica comparable, no los mismos pesos.

## Capacidades

- Control locomotor de un cuadrupedo microduck: convierte observaciones de 61 dimensiones en 14 acciones motoras a 50 Hz.
- Marcha erguida (upright) validada por el autor en cinco ejecuciones de prueba, completando el circuito en todas ellas.
- Politica perpetua: sin condicion de parada, pensada para ejecutarse de forma continua como una marcha cargada en un slot.
- Integracion con el demonio de politicas microduck mediante `robotctl policy load <slot>`.
- Normalizacion de observaciones incluida en el propio grafo ONNX, lo que simplifica la integracion en el robot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Demostracion de marcha en un microduck fisico: cargar la politica en un slot con `robotctl` y ejecutar la marcha erguida para validar el hardware y el calibrado de sensores.
- Participacion en la Microduck Arena: usar el checkpoint como entrada en las competiciones de carrera del ecosistema, ya que el autor lo probo completando el circuito en cinco de cinco intentos.
- Punto de partida para reentrenamiento: la receta documentada (commit, semilla, 4096 entornos, 3000 iteraciones) permite reproducir una politica comparable y ajustar hiperparametros.
- Comparacion de checkpoints: al ser una iteracion temprana (250) de la misma ejecucion sprint-2, sirve para estudiar la evolucion del rendimiento frente a checkpoints posteriores.
- Investigacion en aprendizaje por refuerzo aplicado a robotica: caso de estudio de entrenamiento masivo en paralelo con mjlab y exportacion a ONNX para despliegue en hardware real.
- Integracion en pipelines de robotica: el formato ONNX y el manifiesto estandar permiten incorporar la politica en herramientas de simulacion o en el demonio del robot sin conversiones adicionales.
- Docencia y prototipado: politica ligera (repositorio de 0.0 GB) adecuada para experimentos de control con cuadrupedos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es cualitativo: el autor indica que la politica completa el circuito en las cinco ejecuciones de prueba realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, lo que sugiere un modelo de muy pocos parametros que cabe holgadamente en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: no se especifican; por el tamano del artefacto, cualquier GPU consumer reciente seria suficiente.
- Cabe en GPU consumer: muy probablemente si, dado el tamano del repositorio, aunque no hay confirmacion explicita.
- Opciones de despliegue: el demonio microduck con `robotctl` (carga en slots); el artefacto ONNX puede ejecutarse con ONNX Runtime en el propio robot o en un host.
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es de 50 Hz.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros checkpoints de politica microduck con los que comparar parametros, contexto o rendimiento, mas alla de la mencion a la receta compartida por TheSauceman y a otros checkpoints de la misma ejecucion sprint-2.

## Limitaciones y advertencias

- Es una politica de control especifica para el microduck: no es reutilizable en otros robots ni como modelo de lenguaje.
- Checkpoint temprano (iteracion 250 de 3000): su robustez puede ser inferior a la de checkpoints posteriores de la misma ejecucion, aunque el autor reporta exito en cinco de cinco pruebas.
- Entrenamiento no reproducible bit a bit: reentrenar produce pesos distintos aunque el comportamiento sea comparable.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas no aplicables; no hay sesgos linguisticos ni riesgo de alucinacion en el sentido de los modelos de lenguaje.
- El rendimiento depende de la simulacion y del hardware real: diferencias de calibracion, friccion o sensores pueden degradar la marcha.
- No se documentan limitaciones de robustez ante perturbaciones, terrenos irregulares o fallos de sensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-l
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
