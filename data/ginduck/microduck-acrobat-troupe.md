# GinDuck/microduck-acrobat-troupe

## Resumen

microduck-acrobat-troupe es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics, un cuadrúpedo de pequeño tamaño. El modelo no es un modelo de lenguaje: se trata de un artefacto de inferencia que produce acciones motoras (14 dimensiones) a partir de observaciones del robot (61 dimensiones) a una frecuencia de 50 Hz. Su autor es el usuario GinDuck y se distribuye en formato ONNX para su ejecución directa en el daemon del robot.

La política es de tipo "perpetuo": una vez cargada en una ranura de política del robot, se ejecuta de forma continua hasta que se le indique lo contrario. La tarea entrenada, denominada internamente `Mjlab-GotATalent-MicroDuck`, consiste en una coreografía de ocho microducks en línea con apertura de roll, ondas de patada, dominó de giros y reverencia, acompañada de melodía y bajo. El entrenamiento se realizó con el framework mjlab sobre el repositorio microduck-challenges de Pollen Robotics.

El interés de esta ficha es limitado para el público habitual de modelos de IA generativa: no hay pesos de red neuronal de lenguaje, ni tokenizador, ni capacidades de texto. Se documenta aquí como ejemplo de política de RL embodied publicada en Hugging Face bajo el pipeline `robotics`, con un tamaño de repositorio de 0.0 GB y sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con aprendizaje por refuerzo (mjlab); red neuronal no especificada en detalle |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (exportado a ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto JSON (`manifest.json`, esquema 2) |

## Arquitectura y entrenamiento

La política se entrenó con el framework mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre el repositorio `pollen-robotics/microduck-challenges`, en la rama `main`, commit `dc73b9237`, checkpoint 5 y semilla 1. El entrenamiento se lanzó el 2026-10-31T13:18:19Z con 4096 entornos paralelos y un máximo de 3000 iteraciones del agente, registrando en TensorBoard con el nombre de ejecución `run-1031-1415`. La tarea interna es `Mjlab-GotATalent-MicroDuck`.

El modelo consume observaciones crudas de 61 dimensiones y emite 14 acciones a 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones sin preprocesar. El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no idéntica. No se detalla en la información disponible la topología de la red, el número de parámetros ni la composición del dataset de entrenamiento (que en RL procede de la simulación, no de un corpus de texto).

## Capacidades

- Generación de acciones motoras continuas para el robot microduck (14 dimensiones de acción).
- Ejecución de una coreografía perpetua de grupo: apertura de roll, ondas de patada de derecha a izquierda y vuelta, dominó de giros desde el centro hacia fuera, onda de patada rápida y reverencia.
- Sincronización con melodía y bajo según la descripción del autor (no se detalla el mecanismo).
- Ejecución autónoma continua hasta recibir una orden de parada o sustitución de política.
- Carga en una ranura de política del daemon del robot mediante `robotctl`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Demostración de coreografía robótica en ferias y eventos: cargar la política en una ranura del microduck y dejar que los ocho robots ejecuten la secuencia de forma continua para exhibición pública.
- Investigación en control embodied: usar la política como referencia de comportamiento entrenado con mjlab para comparar con otras políticas del mismo repositorio de retos.
- Pruebas de integración del daemon: validar la carga de políticas desde Hugging Face mediante `robotctl policy load <slot> GinDuck/microduck-acrobat-troupe` y comprobar el pipeline de manifiestos de esquema 2.
- Reproducción de experimentos de RL: clonar el repositorio de retos en el commit indicado, sincronizar con `uv` y relanzar el entrenamiento con la misma semilla para obtener una política comparable.
- Educación en robótica y RL: ilustrar el ciclo completo de entrenamiento en simulación, exportación a ONNX y despliegue en hardware real con un robot de bajo coste.
- Benchmark interno de políticas: servir como una de las políticas de referencia del conjunto de retos microduck para medir tiempos de carga, estabilidad de ejecución y comportamiento en bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, éxito de tarea, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el modelo se ejecuta como política ONNX de tamaño reducido, presumiblemente en CPU del propio robot.
- GPU recomendadas: no aplica para inferencia en el robot; para reentrenar se usó un entorno con 4096 entornos simulados en paralelo, sin especificar GPU.
- Cabe en GPU consumer: no disponible; el despliegue previsto es en el hardware del microduck, no en GPU.
- Opciones de despliegue: daemon del robot microduck mediante `robotctl policy load`; ejecución del ONNX con el runtime integrado en el daemon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; la política opera a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-acrobat-troupe | Política RL para microduck | no disponible | no aplica (obs. 61-D) | no disponible | Hugging Face, 0 descargas |
| Otras políticas del repositorio microduck-challenges | Políticas RL para microduck | no disponible | no aplica | según autor | Repositorio público de Pollen Robotics |
| Políticas de locomotion para cuadrúpedos (p. ej. MuJoCo Playground, Isaac Lab) | Políticas RL | no disponible | no aplica | variable | Repositorios públicos |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni responde a prompts; cualquier uso fuera del control del microduck no está soportado.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de un despliegue comercial.
- El entrenamiento no es reproducible bit a bit: los pesos obtenidos al repetir el comando pueden diferir de los publicados.
- El comportamiento está acoplado a la tarea y al robot concretos (61-D de observación, 14 acciones, 50 Hz); no se garantiza transferencia a otro hardware o configuración.
- Riesgo de degradación si el entorno físico difiere del simulado (iluminación, fricción, calibración de motores), no cuantificado en la información disponible.
- No hay métricas publicadas de robustez, éxito de tarea ni seguridad; la ejecución perpetua implica que el robot sigue actuando hasta que se le indique lo contrario.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-acrobat-troupe
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (referenciada en la model card): `docs/policy-manifest.md` en el repositorio del daemon
- QuackPack (app de seguimiento de carreras y copas): https://www.imundo.ch/quackpack/
