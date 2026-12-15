# Luis-Felipe-265/microduck-sprint-fwd3

## Resumen

`microduck-sprint-fwd3` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, lo que corresponde a los grados de libertad de las articulaciones y la información proprioceptiva del robot. Se trata de una política perpetua: una vez cargada en un slot, el robot ejecuta la marcha indefinidamente hasta que se le indique lo contrario.

El entrenamiento se realizó con el framework mjlab (versión 0.1.0) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 2048 entornos paralelos, 2500 iteraciones y semilla 1, alcanzando el checkpoint 2499. El artefacto se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio grafo, de modo que el consumidor debe alimentar observaciones en bruto. El repositorio ocupa 0,0 GB, lo que indica un modelo compacto orientado a ejecución embebida.

Su relevancia radica en que demuestra un flujo completo de entrenamiento sim-a-real para robótica de bajo coste, reproducible mediante código abierto y desplegable directamente en el daemon `robotctl` del microduck. No es un modelo de lenguaje ni un modelo fundacional: es una política de locomoción especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con RL (no se detalla la topología de red en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política reactiva por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Libreria | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La model card no describe la topología interna de la red neuronal (número de capas, anchuras, tipo de activaciones). Lo que sí se documenta es el procedimiento de entrenamiento: aprendizaje por refuerzo en simulación con mjlab 0.1.0 (commit `1efd853be`), sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `f55b29005`). Se emplearon 2048 entornos paralelos, un máximo de 2500 iteraciones y semilla 1, y se publica el checkpoint 2499.

Un detalle técnico relevante es que el normalizador de observaciones está embebido dentro de `policy.onnx`, por lo que el integrador debe pasar observaciones sin preprocesar. La política es de tipo perpetuo: no tiene condición de terminación propia y sigue generando acciones hasta que el daemon la descarga. El autor advierte explícitamente que el entrenamiento con RL sobre GPU no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no idéntica.

## Capacidades

- Locomoción cuadrúpeda: genera una marcha de avance ("sprint") para el robot microduck a 50 Hz.
- Control reactivo por paso: mapea 61 observaciones (propriocepción y estado del robot) a 14 acciones articulares.
- Ejecución perpetua: mantiene la marcha de forma continua sin necesidad de reenganche manual.
- Normalización integrada: el grafo ONNX incluye el normalizador, simplificando la integración.
- Compatibilidad con el daemon `robotctl`: se carga directamente en un slot de política mediante `robotctl policy load`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política de control especializada, no un modelo de propósito general.

## Casos de uso

- Locomoción autónoma del microduck en laboratorio: cargar la política en un slot con `robotctl policy load` y dejar que el robot avance de forma continua para pruebas de gait y caracterización mecánica.
- Benchmark de referencia para nuevas políticas: usar `sprint-fwd3` como línea base de velocidad y estabilidad al comparar políticas entrenadas con distintas semillas o hiperparámetros en la tarea `Mjlab-Sprint2m-MicroDuck`.
- Validación de pipelines sim-a-real: desplegar la política entrenada en mjlab sobre el robot físico para medir la brecha de rendimiento entre simulación y realidad en un robot de bajo coste.
- Docencia e investigación en RL para robótica: reproducir el entrenamiento completo con el comando documentado (`uv sync`, `uv run train ...`) y estudiar el efecto de la semilla y del número de entornos paralelos.
- Integración en demos de robótica educativa: el microduck de Pollen Robotics es una plataforma asequible; esta política permite disponer de una marcha funcional sin entrenar desde cero.
- Pruebas de estrés del daemon `robotctl`: al ser una política perpetua, sirve para validar la gestión de slots, la carga en caliente y la descarga de políticas en el daemon.
- Base para fine-tuning o currículos de locomoción: partir de este checkpoint (2499) para entrenar variantes de marcha (giros, retroceso, rampas) en el mismo entorno mjlab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de recompensa, velocidad alcanzada, tasa de caídas ni comparaciones con otras políticas. Tampoco se documentan latencias ni throughput medidos en hardware real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y la política se ejecuta en el propio robot a 50 Hz, lo que sugiere un modelo de muy pocos parámetros, pero no se publica el dato.
- GPU recomendadas para entrenamiento: no disponible. El comando documentado usa 2048 entornos paralelos en mjlab, lo que en la práctica requiere una GPU con memoria suficiente para simulación masiva; el autor no especifica el modelo empleado.
- Cabe en consumer GPU: previsiblemente sí para inferencia (el ONNX se ejecuta en el robot), pero no hay confirmación explícita en la información disponible.
- Opciones de despliegue: daemon `robotctl` del microduck (`robotctl policy load <slot> Luis-Felipe-265/microduck-sprint-fwd3`); ejecución del ONNX con cualquier runtime compatible con ONNX (no se documenta cuál usa el daemon).
- Latencia y throughput estimados: no disponible. La frecuencia de control es de 50 Hz (20 ms por paso), pero no se publica el tiempo de inferencia del grafo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables del mismo repositorio ni métricas que permitan una comparación cuantitativa. El ecosistema de referencia sería el repositorio `pollen-robotics/microduck-challenges`, que aloja otras tareas y políticas, pero no se han aportado datos de ellas.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica el término legal de uso, lo que impide confirmar si se permite uso comercial o redistribución. Es un riesgo relevante antes de integrarlo en productos.
- Modelo especializado: no es un modelo de lenguaje; no debe evaluarse con benchmarks de NLP ni usarse fuera del dominio de control del microduck.
- Sin métricas publicadas: no hay evidencia cuantitativa de robustez (terrenos irregulares, empujes, fallos de sensores) ni de tasa de éxito en el robot físico.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento RL en GPU no es bit-reproducible; los pesos publicados corresponden a una ejecución concreta (semilla 1, checkpoint 2499).
- Dependencia de versión: la política está ligada a `mjlab-microduck 0.1.0 @ 1efd853be` y al commit `f55b29005` de `microduck-challenges`; cambios en el entorno o en la definición de observaciones pueden invalidar la política.
- Normalizador embebido: alimentar observaciones ya normalizadas produciría un comportamiento incorrecto; hay que pasar observaciones en bruto.
- Política perpetua sin condición de parada: el robot seguirá ejecutando la marcha hasta que se descargue la política, lo que exige supervisión y mecanismos de parada de emergencia a nivel de daemon o hardware.
- Sesgos y alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe el riesgo de comportamientos no deseados fuera de la distribución de entrenamiento (por ejemplo, tras una caída o un terreno no visto).

## Enlaces

- Hugging Face: https://huggingface.co/Luis-Felipe-265/microduck-sprint-fwd3
- Repositorio microduck (hardware y daemon): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card, sin URL directa proporcionada)
