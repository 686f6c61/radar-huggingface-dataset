# GinDuck/microduck-roller-sprint-2m-roller-2-zd

## Resumen

roller-sprint-2m-roller-2-zd es un checkpoint de política de control obtenido mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics, ejecutándose sobre ruedas (rollers). Lo desarrolla el usuario GinDuck dentro del ecosistema de retos microduck-challenges, y se publica como una política perpetua: una marcha que se carga en una ranura de política del robot y se ejecuta de forma continua hasta que se detiene explícitamente. El modelo resuelve una tarea concreta de locomoción sobre ruedas con el objetivo de maximizar velocidad manteniendo estabilidad.

Técnicamente no es un modelo de lenguaje: es un artefacto de reinforcement learning exportado a ONNX, con observaciones de 61 dimensiones, 14 acciones y una frecuencia de control de 50 Hz. El autor indica que la política completó la línea de meta en las cinco pruebas realizadas y que permanece sobre sus ruedas. El repositorio tiene un tamaño de 0.0 GB y cero descargas, lo que sugiere un artefacto ligero y de nicho.

Su relevancia es acotada: sirve como referencia reproducible para el pipeline de entrenamiento de microduck (task_id Mjlab-RollerSprint2m-MicroDuck, checkpoint 2500, semilla 1) y como ejemplo de política lista para desplegar en hardware mediante robotctl.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (no se detalla la topología de red) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) más manifest.json con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (capas, anchura, función de activación). Lo que sí se especifica es la interfaz: observación de 61 dimensiones, 14 acciones y control a 50 Hz sobre el robot microduck equipado con rollers. El normalizador de observaciones está integrado dentro de policy.onnx, de modo que se alimentan observaciones en bruto sin preprocesado externo.

El entrenamiento se realizó con el framework mjlab (base mjlab-microduck 0.1.0 en el commit 1efd853be) sobre el repositorio microduck-challenges, rama race-2, commit b44f7ffc9, con task_id Mjlab-RollerSprint2m-MicroDuck, checkpoint 2500, semilla 1, iniciado el 2026-11-02. La receta usa 2048 entornos paralelos y hasta 6000 iteraciones del agente, con logging en TensorBoard. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetirlo con el mismo código, uv.lock y semilla produce una política comparable, no idéntica.

## Capacidades

- Locomoción sobre ruedas del microduck: mantiene el equilibrio sobre los rollers y avanza de forma continua.
- Política perpetua: se ejecuta de forma indefinida hasta que se detiene o se descarga, sin condición de terminación por tarea.
- Control a 50 Hz con 61 observaciones de entrada y 14 acciones de salida.
- Despliegue directo en robot mediante el comando robotctl policy load sobre una ranura de política.
- Normalización de observaciones integrada en el modelo ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Carreras y competiciones de microduck sobre ruedas: la política está entrenada para velocidad y estabilidad, y el autor la validó cruzando la línea de meta en cinco pruebas, por lo que encaja como participante en las Arena races y cups del ecosistema QuackPack.
- Referencia reproducible de entrenamiento: sirve para replicar el pipeline con el mismo commit, uv.lock y semilla, útil para investigadores que quieran partir de una receta de RL que funciona sobre hardware real.
- Banco de pruebas de despliegue en robot: permite validar el flujo completo robotctl policy load, incluido el manifiesto de esquema 2 y la carga del ONNX con normalizador integrado.
- Base para ajuste fino de gait: al ser un checkpoint intermedio (2500) de una receta de velocidad, puede servir como inicialización para variantes de marcha o de terreno.
- Demostración educativa de RL aplicado a robótica: ilustra el ciclo entrenamiento en simulación (mjlab, 2048 entornos) y transferencia a un cuadrúpedo físico de bajo coste.
- Pruebas de integración del daemon de políticas: útil para verificar la carga de políticas en ranuras y el comportamiento continuo en el robot antes de desplegar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento cualitativo es la afirmación del autor de que la política se mantuvo sobre sus ruedas y cruzó la línea de meta en las cinco pruebas realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un ONNX de política de control, por lo que la huella es muy reducida.
- GPU recomendadas: no disponible; la inferencia de una política de este tipo suele ejecutarse en la CPU del propio robot o en hardware embebido, pero no se especifica en la información.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del artefacto, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: robotctl policy load sobre el daemon de microduck; ejecución del ONNX con un runtime compatible (no especificado).
- Latencia y throughput: control a 50 Hz (periodo de 20 ms); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roller-sprint-2m-roller-2-zd | Política RL ONNX para microduck sobre rollers | 61 / 14 | 50 Hz | no disponible | Hugging Face (GinDuck) |
| Otros checkpoints de microduck-challenges | Políticas RL para microduck | no disponible | no disponible | no disponible | Repositorio microduck-challenges |
| Políticas de locomoción de cuadrúpedos comerciales | Políticas RL propietarias | no disponible | no disponible | propietaria | no públicas |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: es una política de locomoción sobre rollers para un robot concreto (microduck), no un modelo de propósito general.
- No reproducible bit a bit: el propio autor advierte que reentrenar con la misma semilla produce pesos distintos.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del artefacto.
- Validación limitada: solo se reportan cinco pruebas del autor; no hay evaluación independiente ni métricas cuantitativas publicadas.
- Dependencia del hardware y del daemon: requiere el robot microduck con rollers y un daemon compatible con el manifiesto de esquema 2.
- Sin información sobre sesgos, alucinación o multilingüismo, al no ser un modelo de lenguaje.
- Fecha de creación futura en los metadatos (2026-12-10), lo que conviene verificar antes de tomarla como referencia temporal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-zd
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- QuackPack (Arena races y cups): https://www.imundo.ch/quackpack/
