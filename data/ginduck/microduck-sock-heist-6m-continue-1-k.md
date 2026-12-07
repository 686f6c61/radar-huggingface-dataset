# GinDuck/microduck-sock-heist-6m-continue-1-k

## Resumen

microduck-sock-heist-6m-continue-1-k es un checkpoint de política de aprendizaje por refuerzo (reinforcement learning) entrenado para el robot cuadrúpedo microduck de Pollen Robotics. Lo publica el usuario GinDuck en Hugging Face como parte de una serie de experimentos de "sock heist": el objetivo de la tarea es que el robot se acerque sigilosamente a un calcetín, lo agarre y lo recupere sin ser detectado por los guardias del escenario simulado. Según el autor, en sus propias pruebas el robot completa la tarea en unos 10 segundos.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política de control continuo que consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetada como un grafo ONNX autocontenido (el normalizador de observaciones está embebido en el propio `policy.onnx`). Se carga en el robot mediante el daemon `robotctl` de microduck y se ejecuta como una "marcha" (gait) perpetua hasta que se le indique lo contrario.

Es relevante ahora porque ilustra el flujo de trabajo moderno de robótica con RL: entrenamiento masivo en simulación (4096 entornos paralelos, 1500 iteraciones), exportación a ONNX para inferencia en tiempo real en hardware embebido y publicación reproducible mediante un manifiesto de política versionado. El repositorio es de tamaño prácticamente nulo (0,0 GB), coherente con una política pequeña de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (red neuronal de control; topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La política se entrenó con el framework mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, dentro del repositorio `microduck-challenges` de Pollen Robotics, rama `sock-continue`, commit `395d47056`. El entrenamiento usó 4096 entornos simulados en paralelo, un máximo de 1500 iteraciones y semilla 1, con logging a TensorBoard bajo el nombre de ejecución `continue-1`. El checkpoint publicado corresponde a la iteración 1300. La fecha de inicio del entrenamiento registrada es 2026-10-31T20:10:50Z.

El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: ejecutar el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos. La política resultante es "perpetua": se ejecuta de forma continua hasta que se le ordena lo contrario y se carga en una ranura de política del daemon del robot. La normalización de observaciones está integrada en el propio ONNX, de modo que la política recibe observaciones en crudo. No se dispone de información sobre la topología interna de la red (capas, tamaño de las capas ocultas) ni sobre el algoritmo concreto de RL empleado (PPO u otro).

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck a 50 Hz con 14 acciones continuas.
- Ejecución de una tarea específica de "robo de calcetín": aproximación sigilosa, agarre y recuperación del objeto evitando a los guardias del escenario.
- Política perpetua: mantiene la marcha indefinidamente hasta recibir una orden de parada o cambio.
- Observaciones en crudo: el normalizador está embebido en el ONNX, lo que simplifica la integración con el daemon.
- Carga y despliegue mediante `robotctl policy load <slot>`.
- No soporta tool calling, function calling, agentes de múltiples pasos, capacidades multilingües, visión, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como checkpoint de referencia para estudiar la evolución de una política de manipulación y locomoción en la tarea SockHeist6m, comparando iteraciones y semillas.
- Reproducción de experimentos: el autor documenta el comando exacto de entrenamiento, el commit y el `uv.lock`, lo que permite reentrenar y obtener políticas comparables para análisis de varianza entre ejecuciones.
- Demostraciones de robótica en vivo: al ser una política perpetua que completa la tarea en unos 10 segundos, es adecuada para exhibiciones donde el robot debe interactuar de forma autónoma con objetos y "guardias" del escenario.
- Desarrollo y prueba de pipelines de despliegue: útil para validar el flujo `robotctl policy load` y el esquema de manifiesto de políticas (schema 2) en el daemon de microduck.
- Base para fine-tuning o continuación de entrenamiento: al ser un checkpoint "continue", puede servir como punto de partida para variantes de la tarea (por ejemplo, cambiar la posición del calcetín o el número de guardias).
- Benchmarking de simulación a realidad: permite evaluar la transferencia de políticas entrenadas con 4096 entornos paralelos a un robot físico microduck, midiendo latencia y robustez a 50 Hz.
- Educación y divulgación: ejemplo didáctico de un ciclo completo de RL (entrenamiento en simulación, exportación a ONNX, despliegue embebido) para cursos y talleres de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo: la política completa la tarea de robo del calcetín en aproximadamente 10 segundos en sus propias pruebas, sin especificar la tasa de éxito ni las condiciones exactas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y se trata de una política pequeña exportada a ONNX, por lo que se espera que quepa holgadamente en hardware embebido, pero no se aportan cifras.
- GPU recomendadas: no disponible. El despliegue previsto es en el propio robot microduck mediante el daemon `robotctl`, no en GPU de servidor.
- ¿Cabe en GPU de consumo? No disponible, aunque por el tamaño del artefacto es altamente probable que sí; no se confirma en la información.
- Opciones de despliegue: `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-continue-1-k` sobre el daemon de microduck; el artefacto es un `policy.onnx` con `manifest.json` en schema 2.
- Latencia y throughput: frecuencia de control de 50 Hz (20 ms por paso); no se publican cifras de latencia real medidas en el robot.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la misma tarea ni políticas comparables de microduck con las que contrastar parámetros, contexto, rendimiento o licencia. El propio autor menciona que este es su "primer run de seguimiento" de sock heist, pero no ofrece referencias a políticas alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia alguna, por lo que el uso comercial y la redistribución quedan en un limbo legal; conviene contactar con el autor antes de cualquier uso en producción.
- Tarea muy específica: la política está entrenada únicamente para la tarea SockHeist6m; no es generalizable a otras tareas de manipulación o locomoción sin reentrenamiento.
- Sin reproducibilidad bit a bit: el autor advierte que reentrenar con la misma semilla y comando produce pesos distintos, lo que complica la auditoría y la comparación exacta de resultados.
- Evaluación limitada: el dato de "unos 10 segundos" proviene de pruebas del propio autor, sin protocolo de evaluación publicado, sin tasa de éxito y sin número de ensayos.
- Sin datos de robustez sim-to-real: no se documenta el rendimiento en el robot físico frente a la simulación, ni la sensibilidad a variaciones del entorno.
- Ausencia de información sobre sesgos y alucinaciones: al no ser un modelo de lenguaje, estas categorías no aplican directamente, pero tampoco se documentan modos de fallo de la política (por ejemplo, comportamientos inseguros ante obstáculos no vistos).
- Dependencia de la infraestructura microduck: el despliegue requiere el daemon `robotctl` y el esquema de manifiesto de políticas de microduck; no es portable a otras plataformas sin adaptación.
- Repositorio sin descargas ni likes y con tamaño de 0,0 GB: indica un artefacto muy pequeño y sin validación comunitaria; tratarlo con cautela en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-1-k
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Enlace externo mencionado por el autor (QuackPack): https://www.imundo.ch/quackpack/
