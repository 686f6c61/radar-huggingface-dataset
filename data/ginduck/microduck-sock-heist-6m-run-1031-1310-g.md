# GinDuck/microduck-sock-heist-6m-run-1031-1310-g

## Resumen

microduck-sock-heist-6m-run-1031-1310-g es un checkpoint de política de aprendizaje por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo, sino de una política de control motor entrenada para ejecutar una tarea concreta de manipulación: robar un calcetín (sock heist) sin ser detectado. El autor, GinDuck, lo publica como su primer entrenamiento exitoso sobre la receta estándar de Pollen.

El modelo opera como una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetada en formato ONNX con el normalizador de observaciones integrado. Se carga en una ranura de política del demonio robotctl del robot mediante un manifiesto que sigue el esquema 2 de microduck.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline completo de RL para robótica con mjlab, y como ejemplo de despliegue de políticas ONNX en hardware real. El repositorio es de tamaño prácticamente nulo (0.0 GB reportados), lo que sugiere pesos muy ligeros propios de una política de control, no de una red de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para control robótico (detalles de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json |
| Dimension de observacion | 61 dimensiones |
| Dimension de accion | 14 acciones |
| Frecuencia de control | 50 Hz |
| Libreria | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La política se entrenó con mjlab (base mjlab-microduck 0.1.0, commit 1efd853be) sobre la tarea Mjlab-SockHeist6m-MicroDuck del repositorio microduck-challenges, en la rama main y el commit a9cdfdd03. El entrenamiento usó 4096 entornos paralelos, un máximo de 1000 iteraciones del agente, semilla 1 y logging en TensorBoard, con nombre de ejecución run-1031-1310. El checkpoint publicado corresponde a la iteración 400. La arquitectura interna de la red no se detalla en la información disponible.

El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con el mismo seed produce una política comparable pero no idéntica, algo habitual en RL con GPU. El normalizador de observaciones está integrado dentro de policy.onnx, de modo que el robot debe alimentar observaciones en crudo. El manifiesto sigue el esquema 2 del manifiesto de políticas de microduck.

## Capacidades

- Control motor de un robot cuadrúpedo microduck con observaciones de 61 dimensiones y 14 acciones a 50 Hz.
- Ejecución de una política perpetua: se mantiene activa hasta que se le indique lo contrario, actuando como una marcha cargada en una ranura de política.
- Ejecución de la tarea sock heist: acercarse al calcetín y agarrarlo sin ser detectado.
- Despliegue en hardware real mediante el comando robotctl policy load.
- Normalización de observaciones integrada en el propio ONNX, lo que simplifica la integración en el demonio del robot.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Demostración educativa de RL para robótica: sirve para ilustrar un pipeline completo de entrenamiento con mjlab, desde la definición de la tarea hasta el despliegue de una política ONNX en el robot, usando el comando de reproducción documentado.
- Prueba de integración del demonio robotctl: permite validar el flujo de carga de políticas en ranuras (policy load) y el consumo del manifiesto esquema 2 en un entorno real o simulado.
- Base de comparación para nuevos entrenamientos: al estar entrenada con la receta estándar de Pollen y una semilla concreta, sirve como referencia para medir si variaciones de hiperparámetros o entornos mejoran la tasa de éxito en la tarea sock heist.
- Evaluación de robustez en competición: el autor reporta éxito en las cinco pruebas realizadas, lo que permite usarla como política de referencia en pruebas de fiabilidad sobre el robot físico.
- Punto de partida para fine-tuning o curriculum learning: al ser un checkpoint de la iteración 400, puede servir como inicialización para entrenamientos posteriores en tareas relacionadas dentro de microduck-challenges.
- Docencia en sistemas embebidos y robótica: demuestra cómo una política ligera en ONNX se ejecuta a 50 Hz en el hardware del microduck sin infraestructura de inferencia pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es cualitativo: la política agarra el calcetín sin ser detectada en las cinco pruebas realizadas, aunque se desplaza con cierta lentitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio se reporta como 0.0 GB, lo que sugiere una política muy ligera que probablemente se ejecuta en CPU o en el propio hardware del robot.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó con 4096 entornos paralelos, lo que requiere una GPU de gama alta (modelo concreto no disponible).
- ¿Cabe en GPU de consumo? La inferencia de una política ONNX de este tipo es viable en CPU y en GPUs de consumo, aunque no se especifican requisitos exactos.
- Opciones de despliegue: ONNX Runtime a través del demonio robotctl del microduck (comando robotctl policy load).
- Latencia y throughput: control a 50 Hz según especificación del modelo; latencia concreta no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado otros checkpoints de políticas para microduck con los que comparar parámetros, contexto o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, generación de texto ni razonamiento simbólico; cualquier expectativa en ese sentido es un error de categoría.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo en producción.
- Rendimiento limitado a la tarea y al robot para los que fue entrenada (microduck, tarea sock heist); no se garantiza su transferencia a otras tareas o morfologías.
- El autor describe la marcha como "un poco lenta", lo que puede ser una limitación en escenarios que requieran rapidez.
- Entrenamiento no reproducible bit a bit: los pesos publicados no pueden regenerarse de forma idéntica, solo aproximada.
- Sin datos de benchmarks cuantitativos ni de robustez fuera de las cinco pruebas del autor; el éxito reportado es anecdótico y de muestra pequeña.
- Riesgo de sobreajuste a la semilla y configuración concretas (seed 1, checkpoint 400); no se documenta variabilidad entre semillas.
- Idiomas no disponibles: al no ser un modelo lingüístico, la ficha de idiomas no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-run-1031-1310-g
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (docs/policy-manifest.md en el repo del demonio): https://github.com/pollen-robotics/microduck
- Enlace externo del autor (QuackPack): https://www.imundo.ch/quackpack/
