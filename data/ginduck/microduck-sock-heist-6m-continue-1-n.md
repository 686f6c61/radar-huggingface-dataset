# GinDuck/microduck-sock-heist-6m-continue-1-n

## Resumen

microduck-sock-heist-6m-continue-1-n es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El checkpoint, publicado por el usuario GinDuck, implementa un comportamiento concreto ("sock heist": esquivar guardias y robar un calcetín en unos 10 segundos), empaquetado como un fichero ONNX que se carga directamente en el demonio del robot a través de un slot de política.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política de control continuo que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. Se ejecuta de forma perpetua hasta que se le indica lo contrario, comportándose como una marcha o gait cargada en el robot. La arquitectura interna de la red no se detalla en la model card.

Su relevancia es acotada pero práctica: demuestra el flujo completo de entrenamiento con el framework mjlab sobre el entorno de retos de microduck, con instrucciones de reproducción exactas (commit, semilla, comando) y un manifiesto de política conforme al esquema 2 del demonio. Es un artefacto de investigación en robótica con refuerzo, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política para control robótico (detalle interno no disponible); empaquetada en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) más manifest.json con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en simulación usando el framework mjlab (base mjlab-microduck 0.1.0, commit 1efd853be) sobre el entorno de retos microduck-challenges (rama sock-continue, commit 395d47056). La tarea se identifica como Mjlab-SockHeist6m-MicroDuck, con checkpoint 300, semilla 1 y 4096 entornos paralelos durante hasta 1500 iteraciones. El entrenamiento comenzó el 2026-10-31T20:10:50Z.

El modelo consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz. El normalizador de observaciones está integrado dentro del propio policy.onnx, de modo que el robot debe alimentar observaciones en crudo. La model card advierte que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con la misma semilla produce una política comparable, no idéntica. No se especifica la topología de la red (capas, tamaño, función de activación) ni el algoritmo de RL empleado.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck a 50 Hz con 14 acciones de salida.
- Ejecución de una tarea específica de evasión y manipulación ("sock heist"): esquivar guardias y recoger un calcetín en aproximadamente 10 segundos según las pruebas del autor.
- Comportamiento perpetuo: la política se ejecuta de forma continua hasta que se detiene o se sustituye.
- Carga directa en el robot mediante el comando `robotctl policy load <slot>`, integrándose en un slot de política del demonio.
- Normalización de observaciones incorporada en el propio ONNX, sin necesidad de preprocesado externo.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es una política de control, no un modelo generativo.

## Casos de uso

- Demostración de robótica con refuerzo: sirve como ejemplo reproducible del pipeline completo de mjlab sobre microduck, útil para investigadores que quieran replicar el flujo de entrenamiento con el comando y la semilla documentados.
- Pruebas de carga de políticas en el robot: permite validar el mecanismo de slots del demonio microduck y el formato de manifiesto esquema 2 en un entorno real.
- Benchmark de comportamiento en simulación frente a realidad: al estar entrenada en simulación y ejecutarse en hardware, es un caso útil para estudiar la brecha sim-a-real en un cuadrúpedo pequeño.
- Base para fine-tuning de tareas de evasión: el checkpoint puede servir de punto de partida (como indica el sufijo "continue") para entrenar variantes de la misma tarea con distintas semillas o escenarios.
- Docencia y divulgación en RL aplicado: el comportamiento observable en unos 10 segundos y la simplicidad de carga lo hacen adecuado para demostraciones prácticas de políticas entrenadas con refuerzo.
- Evaluación de infraestructura de entrenamiento: los parámetros documentados (4096 entornos, 1500 iteraciones, tensorboard) permiten medir throughput y coste de cómputo en configuraciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una observación cualitativa del autor: la política completa la tarea en aproximadamente 10 segundos en sus propias pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeño, pero no se publica el número de parámetros.
- GPU recomendadas: no disponible para inferencia; para reentrenamiento se empleó GPU con 4096 entornos paralelos (modelo de GPU no especificado).
- Cabe en GPU de consumo: probablemente sí por el tamaño del artefacto, aunque no hay confirmación oficial.
- Opciones de despliegue: ejecución mediante el demonio microduck con `robotctl policy load`; el artefacto es ONNX, por lo que también puede ejecutarse con runtimes ONNX estándar (onnxruntime) fuera del robot.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms) por requisito del entorno; no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-continue-1-n | Política RL para microduck | Sock heist | ONNX | no disponible | Hugging Face |
| Otras políticas del reto microduck-challenges | Políticas RL para microduck | Distintas tareas del reto | ONNX (presumible) | no disponible | Repositorio microduck-challenges |
| Políticas de locomotion para cuadrúpedos (p. ej. familias de legged gym) | Políticas RL | Locomoción | Varía | Varía | Repositorios de investigación |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Específica del robot microduck y de su espacio de observación (61-D) y acción (14-D a 50 Hz); no es reutilizable en otros robots sin reentrenamiento.
- Entrenada en simulación: puede presentar brecha sim-a-real no cuantificada; el autor solo reporta resultados en sus propias pruebas.
- Entrenamiento no reproducible bit a bit: la misma semilla y comando producen pesos distintos en otra máquina.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de usarla en producción.
- Comportamiento perpetuo: requiere un mecanismo externo para detenerla o sustituirla; no finaliza por sí sola.
- No se documentan sesgos, alucinaciones ni limitaciones idiomáticas por no ser un modelo lingüístico.
- La model card incluye un enlace promocional externo (QuackPack) ajeno al modelo; no debe interpretarse como parte del artefacto técnico.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-1-n
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Enlace promocional citado en la model card: https://www.imundo.ch/quackpack/
