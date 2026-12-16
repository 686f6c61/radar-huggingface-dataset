# mrharm/microduck-superduck-v2

## Resumen

microduck-superduck-v2 es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics. El modelo se publica como un archivo ONNX (`policy.onnx`) que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse en bucle perpetuo sobre el robot físico hasta que se detenga de forma explícita.

Lo desarrolla el usuario mrharm dentro del ecosistema del proyecto microduck y de sus desafíos de entrenamiento (microduck-challenges). La tarea concreta para la que se entrenó es `Mjlab-TugOfWar-MicroDuck`, un escenario de tracción de cuerda simulado con el framework mjlab (basado en MuJoCo). Es relevante porque muestra un flujo completo de sim-to-real para robótica: entrenamiento masivo en paralelo (2048 entornos), exportación a ONNX con normalizador integrado y despliegue directo en el daemon del robot mediante `robotctl policy load`.

No es un modelo de lenguaje: no tiene parámetros de texto, contexto ni capacidades multilingües. Toda la ficha se adapta a su naturaleza como política de control robótico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (arquitectura de red no detallada en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifest de políticas de microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, tamaño, tipo de red neuronal); solo se indica que es una política de control entrenada con aprendizaje por refuerzo y exportada a ONNX. La observación tiene 61 dimensiones y la salida 14 acciones, ejecutadas a 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesar.

El entrenamiento se realizó con el framework mjlab (versión 0.1.0, commit `1efd853be`) sobre la tarea `Mjlab-TugOfWar-MicroDuck` del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `4fcdaf59a`). Se usaron 2048 entornos en paralelo, un máximo de 5000 iteraciones del agente, semilla `566646` y se seleccionó el checkpoint 250. El entrenamiento comenzó el 2026-12-15T21:26:14Z. El autor advierte que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas: repetir el proceso con el mismo código y semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Control robótico en bucle perpetuo: la política se ejecuta de forma continua a 50 Hz hasta que se detiene explícitamente.
- Tarea específica de tracción de cuerda (TugOfWar) en el robot microduck.
- Carga como slot de política en el daemon del robot mediante `robotctl policy load <slot> mrharm/microduck-superduck-v2`.
- Normalización de observaciones integrada en el modelo ONNX, lo que simplifica la integración.
- Compatibilidad con el esquema 2 del manifest de políticas de microduck (`manifest.json`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Despliegue en el robot microduck físico: cargar la política en un slot con `robotctl policy load` y ejecutarla a 50 Hz para que el robot realice la tarea de tracción de cuerda de forma continua.
- Investigación en sim-to-real: usar la política como referencia de un entrenamiento en mjlab y comparar el comportamiento simulado con el real para estudiar la brecha de transferencia.
- Benchmark de políticas en microduck-challenges: servir como baseline publicada para la tarea `Mjlab-TugOfWar-MicroDuck` frente a nuevas políticas entrenadas por otros autores.
- Reproducción de experimentos de RL: seguir el comando documentado (2048 entornos, 5000 iteraciones, semilla 566646) para generar políticas comparables y estudiar la variabilidad entre ejecuciones.
- Integración en pipelines de robótica con ONNX Runtime: al ser un archivo ONNX con normalizador incluido, puede ejecutarse en entornos de inferencia estándar para pruebas offline con observaciones grabadas.
- Docencia y demostración de RL aplicado a robótica: ejemplo completo y reproducible de entrenamiento con mjlab, exportación a ONNX y despliegue en un robot de bajo coste.
- Evaluación de controladores en bucle cerrado: usar la política como componente de un sistema mayor que decida cuándo cargarla o descargarla según la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, tasas de éxito ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y el modelo es un ONNX de política de control, por lo que previsiblemente ocupa muy pocos megabytes, aunque no se confirma el dato.
- GPU recomendadas: no disponible. Para entrenamiento, el autor indica que se usó RL en GPU con 2048 entornos en paralelo, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: no disponible de forma explícita; por la naturaleza de política de control en ONNX es probable que sí, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: el método documentado es el daemon del robot microduck con `robotctl policy load`; al ser ONNX, podría ejecutarse con ONNX Runtime, aunque no se documenta.
- Latencia y throughput estimados: la política está diseñada para ejecutarse a 50 Hz (20 ms por paso); no se publican latencias medidas.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para microduck ni sobre modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-superduck-v2 | no disponible | no aplica (obs. 61-D) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide determinar si se permite el uso comercial o la redistribución.
- La política está entrenada para una única tarea (`Mjlab-TugOfWar-MicroDuck`) y un único robot (microduck); no se espera generalización a otras tareas o morfologías.
- El entrenamiento no es bit-reproducible: la misma semilla y código producen políticas comparables, no idénticas.
- No hay métricas publicadas de rendimiento en simulación ni en el robot real, por lo que no se puede evaluar su fiabilidad antes de desplegarla.
- El repositorio tiene 0 descargas y 0 likes, y se creó y actualizó el mismo día (2026-12-16), lo que indica que no ha sido validada por la comunidad.
- La arquitectura interna de la red y el número de parámetros no se detallan, lo que dificulta auditar el modelo.
- Al ser un modelo de robótica y no de lenguaje, no aplican sesgos lingüísticos, riesgo de alucinación textual ni limitaciones de contexto; el riesgo principal es el fallo físico del robot si la política se ejecuta en condiciones distintas a las de entrenamiento.
- No se documentan requisitos de seguridad para la ejecución en bucle perpetuo en un robot físico.

## Enlaces

- Hugging Face: https://huggingface.co/mrharm/microduck-superduck-v2
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Desafíos de entrenamiento microduck: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifest de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
