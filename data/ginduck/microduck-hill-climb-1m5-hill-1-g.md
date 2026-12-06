# GinDuck/microduck-hill-climb-1m5-hill-1-g

## Resumen

microduck-hill-climb-1m5-hill-1-g es un checkpoint de política de control entrenado por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics. Lo desarrolla el usuario GinDuck y se publica como un fichero ONNX listo para cargarse en una ranura de política del daemon del robot. Resuelve una tarea concreta de locomoción: subir una rampa de 1,5 metros de altura (task_id `Mjlab-HillClimb1m5-MicroDuck`) manteniendo una marcha estable y perpetua.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política de control entrenada con RL en simulación (mjlab, sobre el simulador MuJoCo) y exportada a ONNX. Recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. Se trata de un checkpoint temprano del autor (iteración 500 de entrenamiento, semilla 1), entrenado con la receta estándar de Pollen sin ajustes posteriores.

Su relevancia es acotada pero clara para la comunidad de robótica open source: demuestra el flujo completo de entrenamiento, exportación y despliegue de políticas de locomoción para un robot de bajo coste, con instrucciones reproducibles y un manifiesto de política versionado (schema 2).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control por reinforcement learning (red neuronal exportada a ONNX); arquitectura interna no especificada |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (exportación ONNX; normalizador de observaciones incluido en el fichero) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Dimensiones de observación | 61 |
| Dimensiones de acción | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de política | perpetua (se ejecuta hasta que se detiene) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, anchura, tipo de activación). Se sabe que es una política entrenada con reinforcement learning en el entorno `Mjlab-HillClimb1m5-MicroDuck`, del repositorio `pollen-robotics/microduck-challenges`, sobre la base `mjlab-microduck 0.1.0` (commit `1efd853be`). El entrenamiento se ejecutó con 4096 entornos en paralelo, un máximo de 3000 iteraciones y semilla 1, y este checkpoint corresponde a la iteración 500. El commit de código usado es `dc73b9237` (rama `main`).

El autor advierte explícitamente de que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el robot debe alimentar observaciones en crudo. La política es perpetua: genera una marcha continua hasta que se le indica lo contrario.

## Capacidades

- Locomoción de subida de rampa: la política completa la subida de una rampa de 1,5 m según las pruebas del autor (alcanzó la cima en las cinco pruebas realizadas).
- Control a 50 Hz con 61 entradas de observación y 14 salidas de acción, adaptado a la morfología del microduck.
- Ejecución perpetua: mantiene la marcha de forma continua sin terminación implícita.
- Despliegue directo en robot mediante `robotctl policy load <slot> GinDuck/microduck-hill-climb-1m5-hill-1-g`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión ni audio: es una política motora, no un modelo generativo.

## Casos de uso

- Investigación en locomoción de bajo coste: usar el checkpoint como línea base para comparar políticas de subida de rampa entrenadas con distintas recetas sobre el mismo task_id.
- Reproducción de experimentos de RL: clonar `microduck-challenges` en el commit `dc73b9237`, sincronizar con `uv` y reentrenar con la misma semilla para estudiar la variabilidad entre ejecuciones.
- Demostración educativa de pipeline completo: sirve para ilustrar el flujo entrenamiento en simulación (mjlab/MuJoCo) → exportación ONNX → carga en el daemon del robot vía `robotctl`.
- Pruebas de integración del daemon: al ser una política perpetua con manifiesto schema 2, es útil para validar la carga de ranuras de política y el manejo de observaciones en crudo.
- Benchmark interno de robustez: evaluar cuántas subidas consecutivas completa antes de fallar, dado que el autor solo reporta cinco pruebas exitosas.
- Punto de partida para ajuste fino: al provenir de la receta estándar sin tuning, sirve como referencia para medir la mejora que aportan recetas posteriores del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es cualitativo: la política alcanzó la cima de la rampa en las cinco pruebas realizadas, con una marcha lenta en la rampa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un fichero ONNX muy pequeño, pero no se aporta la cifra exacta.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó con 4096 entornos en paralelo, lo que requiere una GPU de gama alta (modelo no especificado).
- ¿Cabe en GPU de consumo? No disponible, aunque por el tamaño del repositorio es plausible, sin confirmación del autor.
- Opciones de despliegue: carga en el robot mediante `robotctl policy load`; inferencia ONNX estándar (ONNX Runtime u otro runtime compatible).
- Latencia y throughput: no disponibles; la política opera a 50 Hz, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de políticas microduck con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no especificada: no hay confirmación de permisos para uso comercial; conviene contactar con el autor antes de usarla en producción.
- Checkpoint temprano (iteración 500 de 3000 máximas) y sin ajuste: el propio autor indica que la marcha es lenta en la rampa.
- Validación limitada: solo cinco pruebas de subida reportadas, sin datos de robustez ante perturbaciones, terreno variable o fallos.
- No reproducible bit a bit: los pesos no se pueden regenerar exactamente en otra máquina.
- Sin información sobre sesgos, alucinación o limitaciones de idioma, al no ser un modelo de lenguaje.
- Dependencia del ecosistema microduck: la política está acoplada a la morfología del robot y al manifiesto schema 2 del daemon; no es portable a otros robots sin reentrenamiento.
- El enlace promocional a QuackPack incluido en la model card no aporta información técnica sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-1-g
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Enlace promocional del autor (QuackPack): https://www.imundo.ch/quackpack/
