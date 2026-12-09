# GinDuck/microduck-hill-climb-1m5-hill-1

## Resumen

Microduck hill-climb-1m5-hill-1 es una política de control por refuerzo (reinforcement learning) entrenada para que el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics, sea capaz de subir una rampa de 1,5 metros de forma continua. No es un modelo de lenguaje: es un controlador neuronal que recibe observaciones del robot (61 dimensiones) y emite comandos de acción (14 dimensiones) a 50 Hz, empaquetado como un grafo ONNX listo para cargarse en un slot de política del daemon `robotctl`. Lo publica el usuario GinDuck bajo el paraguas del proyecto microduck-challenges.

El interés de esta ficha es doble. Por un lado, demuestra el flujo completo de entrenamiento y despliegue de políticas de locomoción en un cuadrúpedo de hardware abierto: simulación con mjlab (MuJoCo), entrenamiento masivo en paralelo (4096 entornos) y exportación a ONNX con el normalizador de observaciones embebido. Por otro lado, sirve como ejemplo de política "perpetua": no tiene condición de parada, ejecuta la marcha indefinidamente hasta que el operador la descarga del slot.

La información pública es escasa: no hay datos de benchmarks, ni licencia declarada, ni idiomas (no aplica), y el repositorio ocupa 0.0 GB según Hugging Face. Todo lo que se detalla a continuación proviene de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control (entrenada con RL, exportada a ONNX); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de política | perpetua (sin condición de terminación propia) |

## Arquitectura y entrenamiento

La política se entrenó con el framework mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-HillClimb1m5-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `dc73b9237`). El entrenamiento usó 4096 entornos en paralelo, un máximo de 3000 iteraciones del agente, semilla 1 y logging a TensorBoard; el checkpoint publicado corresponde al paso 750. La topología exacta de la red (capas, unidades, activaciones) no se documenta en la model card.

Una decisión técnica relevante es que el normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor puede alimentar observaciones en bruto sin preprocesar. El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no idéntica. La política es "perpetua": no incluye lógica de parada y se ejecuta hasta que se descarga del slot mediante `robotctl`.

## Capacidades

- Locomoción cuadrúpeda: marcha estable para ascender una rampa de 1,5 metros, según declara el autor ("finishes every run").
- Control en bucle cerrado a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecución perpetua: mantiene la marcha indefinidamente hasta que el operador la retira del slot de política.
- Integración con el daemon `robotctl` del ecosistema microduck mediante `robotctl policy load <slot> ...`.
- Preprocesado integrado: normalizador de observaciones embebido en el grafo ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; no es un modelo generativo.

## Casos de uso

- Demostración de ascenso de rampa en el robot microduck: cargar la política en un slot con `robotctl policy load` y dejar que el robot suba una rampa de 1,5 m de forma autónoma y continua, útil para validar el hardware y el firmware del cuadrúpedo.
- Benchmark de referencia en la Microduck Arena: la política sirve como baseline reproducible (commit y semilla documentados) contra el que comparar políticas propias en la tarea HillClimb1m5.
- Docencia e investigación en RL aplicado a robótica: el par repositorio de entrenamiento + política publicada permite estudiar el pipeline completo (simulación MuJoCo, entrenamiento paralelo, exportación ONNX) sin reentrenar desde cero.
- Pruebas de integración del daemon `robotctl`: al ser una política perpetua y de comportamiento simple, es adecuada para validar la carga de slots, el manifiesto schema 2 y el bucle de control a 50 Hz en pruebas de CI del daemon.
- Recolección de datos de locomoción: ejecutar la política de forma sostenida para grabar telemetría (observaciones y acciones) y usarla después en análisis de estabilidad o en aprendizaje por imitación.
- Base para fine-tuning o destilación: partir de esta política como inicialización en tareas de terreno similar (rampas, pendientes suaves) dentro de microduck-challenges, reduciendo el coste de entrenamiento frente a empezar de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una afirmación cualitativa del autor ("sube la rampa de forma estable y termina todas las ejecuciones"), sin métricas numéricas de recompensa, tasa de éxito ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB según Hugging Face, lo que sugiere un grafo ONNX muy pequeño (política de control, no un LLM), probablemente ejecutable en CPU.
- GPU recomendadas: no aplica para inferencia; para reentrenar, el comando documentado asume entrenamiento en GPU con 4096 entornos paralelos (modelo de GPU no especificado).
- ¿Cabe en GPU de consumo? Prácticamente con certeza sí, dado el tamaño del artefacto, aunque no hay cifras publicadas.
- Opciones de despliegue: ONNX Runtime sobre el robot vía el daemon `robotctl` (flujo documentado); otros runtimes ONNX no están documentados.
- Latencia y throughput: control a 50 Hz (20 ms por paso) según la model card; latencia real de inferencia no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas publicadas para la misma tarea (HillClimb1m5) ni para el mismo robot con las que comparar parámetros, contexto o rendimiento. La referencia más cercana sería el resto de políticas del repositorio `pollen-robotics/microduck-challenges`, pero no se aportan datos de ellas.

## Limitaciones y advertencias

- Entrenada para una tarea concreta (rampa de 1,5 m); no se garantiza su comportamiento en otros terrenos, pendientes o condiciones de fricción.
- Política perpetua sin condición de parada: requiere que el operador la descargue del slot; no finaliza por sí sola.
- Entrenamiento no bit-reproducible: los pesos publicados no pueden regenerarse exactamente, solo aproximarse con la misma semilla y commit.
- Licencia no declarada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de integrarla en un producto.
- Sin métricas de rendimiento publicadas (tasa de éxito, recompensa, robustez ante perturbaciones), por lo que la afirmación de estabilidad no está cuantificada.
- Sesgos y alucinación no aplican en el sentido de los modelos de lenguaje, pero sí existe riesgo de sobreajuste al dominio simulado (sim-to-real gap) no documentado.
- Dependencia del ecosistema microduck y del daemon `robotctl` con manifiesto schema 2; no es portable a otros robots sin reentrenamiento.
- Información muy escasa: sin detalles de la topología de red, dataset de entrenamiento ni número de pasos de simulación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-1
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
