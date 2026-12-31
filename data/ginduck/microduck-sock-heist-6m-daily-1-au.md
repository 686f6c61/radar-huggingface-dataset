# GinDuck/microduck-sock-heist-6m-daily-1-au

## Resumen

`microduck-sock-heist-6m-daily-1-au` es una politica de control por refuerzo (reinforcement learning) entrenada por el usuario GinDuck para el robot cuadrupedo de bajo coste microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador de locomocion que recibe una observacion de 61 dimensiones y emite 14 acciones a 50 Hz, disenado para ejecutarse de forma perpetua en el robot hasta que se le indique lo contrario.

La politica se ha entrenado en simulacion con el entorno `Mjlab-SockHeist6m-MicroDuck` del repositorio `microduck-challenges`, en su rama `daily-1`, partiendo de la base `mjlab-microduck 0.1.0`. El checkpoint publicado es el 470 de una ejecucion con semilla 3, con 4096 entornos paralelos y un maximo de 600 iteraciones de agente. Segun la model card, completa aproximadamente 6 metros en unos 10 segundos en la tarea de "sock heist".

Su relevancia es acotada pero clara para la comunidad de robotica open source: demuestra un flujo reproducible de entrenamiento de politicas para un cuadrupedo de bajo coste, con artefactos listos para desplegar en el robot mediante `robotctl` y un formato de manifiesto versionado (schema 2). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor la presenta como una entrada diaria de una serie de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control por reinforcement learning (arquitectura de red no especificada) |
| Parametros totales | No disponible (el nombre sugiere 6M, no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; observacion de 61 dimensiones por paso) |
| Tipos de cuantizacion | No disponible; exportacion a ONNX |
| Idiomas soportados | No aplica (modelo de robotica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de politicas de microduck) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (numero de capas, tipo de capas, funcion de activacion). Lo que si especifica es la interfaz: 61 dimensiones de observacion, 14 dimensiones de accion y frecuencia de control de 50 Hz. El normalizador de observaciones esta integrado en `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto sin preprocesado adicional.

El entrenamiento se realizo con el framework `mjlab` (version `mjlab-microduck 0.1.0 @ 1efd853be`) sobre el entorno `Mjlab-SockHeist6m-MicroDuck`, en la rama `daily-1` del repositorio `microduck-challenges` (commit `32c69bc64`). Se usaron 4096 entornos simulados en paralelo, un maximo de 600 iteraciones de agente y semilla 3, con registro en TensorBoard. El autor advierte explicitamente que el entrenamiento por RL en GPU no es bit-reproducible entre maquinas: repetir el mismo comando con la misma semilla produce una politica comparable, no los mismos pesos.

## Capacidades

- Generacion de una marcha (gait) perpetua para el cuadrupedo microduck: la politica se ejecuta de forma continua hasta que se le envia una orden de parada o se carga otra politica.
- Control en bucle cerrado a 50 Hz a partir de observaciones en bruto de 61 dimensiones.
- Ejecucion de la tarea de locomotion "sock heist" (desplazamiento de aproximadamente 6 m en unos 10 s segun la model card).
- Carga y sustitucion en caliente mediante el daemon `robotctl` (`robotctl policy load <slot> <repo>`), que permite ocupar un slot de politica del robot.
- Integracion con el ecosistema microduck: manifiesto de politica en schema 2 y exportacion a ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Locomocion base en el robot microduck: cargar la politica en un slot con `robotctl policy load` para que el cuadrupedo camine de forma autonoma y continua sin necesidad de un controlador externo.
- Comparativa de politicas en competiciones "Arena": el autor la presenta como entrada diaria de una serie de carreras y copas, de modo que sirve como baseline reproducible frente a otros checkpoints de la misma tarea.
- Investigacion en RL sim-a-real para robotica de bajo coste: el pipeline completo (entorno `Mjlab-SockHeist6m-MicroDuck`, 4096 entornos, 600 iteraciones) se puede reproducir con `uv sync` y `uv run train`, lo que permite estudiar el efecto de la semilla, el numero de iteraciones o el checkpoint.
- Punto de partida para fine-tuning o continuacion de entrenamiento: al estar publicados el commit del repositorio, el entorno y la configuracion de entrenamiento, se puede reanudar o modificar la politica para otras tareas de locomocion del microduck.
- Validacion de despliegue en hardware: el ONNX con normalizador integrado y el manifiesto schema 2 permiten comprobar el flujo completo de carga de politicas en el daemon antes de entrenar politicas propias.
- Docencia y divulgacion sobre RL aplicado a robots: un ejemplo pequeno, con comando de entrenamiento de una sola linea y artefactos de despliegue claros, adecuado para explicar el ciclo simulacion-entrenamiento-despliegue.
- Monitorizacion de carreras desde iPhone: la model card enlaza la app QuackPack (`https://www.imundo.ch/quackpack/`) para seguir las carreras y copas Arena, escenario en el que esta politica actua como participante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es cualitativa: aproximadamente 6 metros recorridos en unos 10 segundos en la tarea "sock heist", sin comparativa numerica con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser una politica de robotica exportada a ONNX con observacion de 61 dimensiones y 14 acciones, el coste de inferencia es minimo y cabe previsiblemente en CPU; no se publican cifras.
- GPU recomendadas: no aplica para inferencia en el robot; para reentrenar, la model card indica que se usaron 4096 entornos paralelos en GPU, sin especificar el modelo de GPU.
- Cabe en GPU consumer: no disponible (no se especifica hardware de entrenamiento ni de inferencia).
- Opciones de despliegue: el daemon `robotctl` del ecosistema microduck (`sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-au`); el artefacto `policy.onnx` puede ejecutarse con cualquier runtime ONNX.
- Latencia y throughput estimados: no disponibles; la frecuencia de control objetivo es de 50 Hz (periodo de 20 ms por paso).

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints de la serie `daily-1` ni de politicas comparables en la informacion proporcionada, por lo que no se puede construir una comparativa numerica. Como referencia cualitativa, la propia model card indica que esta politica es un checkpoint 470 entrenado "un poco mas" con una semilla nueva respecto a una version anterior de la serie sock-heist, sin cifras de mejora.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-daily-1-au | No disponible (el nombre sugiere 6M) | No aplica | ~6 m en ~10 s (cualitativo) | No disponible | Hugging Face, 0 descargas |
| Otros checkpoints de la serie daily-1 | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de reutilizarla en productos.
- Entrenamiento no bit-reproducible: el autor advierte que repetir el comando con la misma semilla produce una politica comparable, no los mismos pesos.
- Rendimiento reportado solo de forma cualitativa (~6 m en ~10 s); no hay benchmarks ni evaluaciones sistematicas publicadas.
- La arquitectura de la red no se documenta en la model card, lo que dificulta analizar capacidad, robustez o coste computacional.
- El modelo esta especializado en una unica tarea de locomocion ("sock heist") para un robot concreto (microduck); no es transferible a otras plataformas sin reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creacion indicada es 2026-12-31, por lo que se trata de un artefacto muy reciente y sin validacion externa conocida.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no es un modelo de lenguaje; esos riesgos no aplican.
- La dependencia del daemon `robotctl` y del manifiesto schema 2 implica que cambios de version en el daemon podrian afectar a la carga de la politica.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-au
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack para seguir carreras Arena: https://www.imundo.ch/quackpack/
