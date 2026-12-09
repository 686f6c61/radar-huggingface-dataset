# GinDuck/microduck-hill-climb-1m5-hill-2-c

## Resumen

microduck-hill-climb-1m5-hill-2-c es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta de locomoción: subir una rampa de 1,5 metros de altura a la máxima velocidad posible, manteniendo la trayectoria recta. Se distribuye como un archivo ONNX listo para cargarse en el daemon del robot mediante el comando `robotctl policy load`, sin necesidad de infraestructura de inferencia adicional.

El modelo es un checkpoint intermedio (iteración 2000) de la segunda campaña de entrenamiento de escalada del autor, GinDuck, sobre una receta compartida por otro desarrollador (TheSauceman). No es un modelo de lenguaje ni un modelo generativo: es una política perpetua que opera a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones de control articular. Cada episodio de escalada se completa en aproximadamente 1,4 segundos.

Su relevancia es acotada pero clara dentro del ecosistema microduck: forma parte de los retos de la Microduck Arena, una competición de políticas de locomoción donde los resultados se comparan por tiempo y estabilidad. El repositorio es de tamaño despreciable (0,0 GB), lo que confirma que se trata de una red neuronal pequeña empaquetada en ONNX, no de un modelo de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL (detalles internos no disponibles); empaquetada en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (distribución en ONNX, presumiblemente FP32) |
| Idiomas soportados | no aplica (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Checkpoint | 2000 |
| Semilla | 1 |

## Arquitectura y entrenamiento

La política se entrenó con el framework mjlab (versión mjlab-microduck 0.1.0, commit 1efd853be) sobre la tarea `Mjlab-HillClimb1m5-MicroDuck`, dentro del repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. El entrenamiento se lanzó con 4096 entornos paralelos, un máximo de 3000 iteraciones y semilla 1, con registro en TensorBoard bajo el nombre de ejecución `hill-2`. El checkpoint publicado corresponde a la iteración 2000, es decir, un estado intermedio del entrenamiento y no el final de la campaña.

La normalización de observaciones está integrada dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto y el propio grafo aplica la normalización. El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, pero no idéntica. La arquitectura interna de la red (capas, activaciones, número de parámetros) no se detalla en la información disponible.

## Capacidades

- Locomoción de escalada: sube una rampa de 1,5 metros manteniendo la línea recta.
- Política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario; no tiene condición de terminación propia.
- Control a 50 Hz con 61 observaciones de entrada y 14 acciones de salida.
- Normalización de observaciones embebida en el grafo ONNX.
- Integración con el daemon del robot mediante `robotctl policy load <slot> <repo>`.
- Compatible con el sistema de slots de políticas del microduck, lo que permite cargarla como una marcha más.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión ni audio.

## Casos de uso

- Competición en la Microduck Arena: la política está pensada para el reto de escalada de la rampa de 1,5 m, donde se mide el tiempo de subida; su tiempo de aproximadamente 1,4 s por episodio la hace adecuada para comparar recetas de entrenamiento.
- Evaluación comparativa de recetas de RL: al ser un checkpoint intermedio de una campaña con semilla y commit documentados, sirve como referencia para estudiar el efecto de la iteración 2000 frente a checkpoints posteriores o anteriores.
- Demostración de locomoción rápida en rampa: útil en vídeos y presentaciones del robot microduck subiendo desniveles pronunciados a velocidad alta.
- Base para fine-tuning o continuación de entrenamiento: el manifiesto y el commit permiten reanudar la campaña desde el mismo entorno de simulación con `uv sync` y el comando de entrenamiento documentado.
- Pruebas de integración del daemon: al cargarse mediante `robotctl policy load`, sirve para validar el pipeline de despliegue de políticas en slots del robot real.
- Reproducción de experimentos en simulación: el repositorio de retos y el commit permiten replicar la tarea `Mjlab-HillClimb1m5-MicroDuck` con 4096 entornos para estudiar la variabilidad del entrenamiento entre máquinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado por el autor es el tiempo de finalización de cada episodio de escalada, aproximadamente 1,4 segundos, sin comparación numérica con otras políticas.

## Requisitos de hardware

- Inferencia en robot: el modelo se ejecuta en el propio microduck a 50 Hz; el tamaño del repositorio (0,0 GB) indica que la política es muy ligera y no requiere GPU para inferencia en tiempo real.
- Entrenamiento: se realizó con 4096 entornos paralelos en GPU, según el comando documentado; no se especifica el modelo de GPU empleado.
- GPU recomendadas para reentrenamiento: no disponible en la información proporcionada.
- Despliegue: daemon microduck con `robotctl`; el modelo se carga como política en un slot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (20 ms por paso); no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Entrada/salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-hill-climb-1m5-hill-2-c | Política RL para microduck | Escalada de rampa 1,5 m | 61 obs / 14 acciones a 50 Hz | ONNX | no disponible | Hugging Face |
| Otras políticas de microduck-challenges | Políticas RL para microduck | Distintos retos de locomoción | Variable según reto | ONNX | no disponible | Repositorio de retos |
| Políticas de referencia de TheSauceman | Políticas RL para microduck | Receta base compartida | Variable | ONNX | no disponible | No disponible en la información |

No se dispone de datos numéricos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de control robótico sin capacidades de lenguaje, razonamiento, código ni visión; no debe evaluarse con benchmarks de LLM.
- Es un checkpoint intermedio (iteración 2000 de 3000), no el estado final de la campaña; su rendimiento puede ser inferior al de checkpoints posteriores.
- Entrenamiento no reproducible bit a bit: los pesos exactos no se pueden regenerar aunque se repita el comando con la misma semilla.
- Licencia no especificada: no hay garantía explícita de uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- La política está especializada en una única tarea (rampa de 1,5 m) y no se documenta su robustez ante otras geometrías, superficies o perturbaciones.
- No se documentan sesgos ni riesgos de alucinación por tratarse de un modelo de control, pero sí existe riesgo de fallo físico del robot si se ejecuta fuera de las condiciones de entrenamiento.
- El modelo se distribuye únicamente en ONNX con normalización embebida; alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.
- Depende del daemon y del esquema de manifiesto de microduck (esquema 2); versiones distintas del daemon pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2-c
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
