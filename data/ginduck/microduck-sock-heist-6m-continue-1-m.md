# GinDuck/microduck-sock-heist-6m-continue-1-m

## Resumen

microduck-sock-heist-6m-continue-1-m es una política de control por refuerzo entrenada para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta de manipulación motora: acercarse sigilosamente a un objetivo ("el calcetín"), esquivar a los guardias y agarrar el objeto sin ser detectado en aproximadamente 10 segundos, según las pruebas del propio autor. Se publica como un checkpoint intermedio de una ejecución de seguimiento ("continue-1") sobre el entorno de simulación Mjlab-SockHeist6m.

El artefacto es una política perpetua que se ejecuta de forma continua a 50 Hz hasta que se le indica lo contrario, con una observación de 61 dimensiones y 14 acciones. Se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio fichero, de modo que el robot puede alimentarse con observaciones en bruto. Está pensado para cargarse en una ranura de política del daemon robotctl del microduck.

Por su naturaleza, no es un modelo de lenguaje ni un modelo fundacional de propósito general: es un controlador especializado de robótica con refuerzo, de tamaño muy reducido (repo de 0.0 GB) y con un alcance funcional limitado a la tarea entrenada. Su relevancia es la de un ejemplo reproducible de entrenamiento RL con mjlab sobre hardware microduck, no la de un modelo evaluable en tareas cognitivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de refuerzo (reinforcement learning) para control robótico; arquitectura de red no detallada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Frecuencia de control | 50 Hz |
| Dimensión de observación | 61 |
| Dimensión de acciones | 14 |
| Tarea | Mjlab-SockHeist6m-MicroDuck |
| Checkpoint | 400 |
| Semilla | 1 |

## Arquitectura y entrenamiento

Se trata de una política de aprendizaje por refuerzo entrenada en simulación con mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre el repositorio `microduck-challenges`, rama `sock-continue`, commit `395d47056`. El entrenamiento se lanzó el 2026-10-31T20:10:50Z con 4096 entornos en paralelo, un máximo de 1500 iteraciones del agente, semilla 1 y registro en TensorBoard con nombre de ejecución `continue-1`. El checkpoint publicado corresponde al paso 400.

La política es de tipo perpetuo: una marcha que se ejecuta de forma continua hasta que se le indica lo contrario y que se carga en una ranura de política del daemon. El normalizador de observaciones está integrado en `policy.onnx`, por lo que la entrada son observaciones en bruto. El autor advierte que el entrenamiento RL en GPU no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, pero no idéntica en pesos. No se detalla en la información disponible la topología exacta de la red, el número de parámetros ni la composición del dataset de simulación más allá de la tarea y el entorno.

## Capacidades

- Control locomotor y de manipulación del robot microduck a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecución de una tarea específica: aproximación sigilosa, evasión de guardias y agarre del calcetín sin ser detectado, en torno a 10 segundos según las pruebas del autor.
- Comportamiento perpetuo: la política se mantiene activa de forma continua hasta recibir una orden de parada o sustitución.
- Inferencia con observaciones en bruto gracias al normalizador embebido en el fichero ONNX.
- Carga mediante el comando `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-continue-1-m`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: sirve como checkpoint de referencia para estudiar la evolución de una política en la tarea SockHeist6m y comparar curvas de entrenamiento con la misma semilla y configuración.
- Reproducción de experimentos: el autor documenta el comando exacto, el commit y el `uv.lock` para reentrenar y obtener una política comparable, lo que facilita la validación de pipelines de entrenamiento con mjlab.
- Demostración de control sigiloso: útil para exhibir comportamientos de evasión y agarre en demostraciones del robot microduck, con una ejecución de aproximadamente 10 segundos por episodio.
- Pruebas de integración del daemon robotctl: permite validar la carga de políticas en ranuras, el formato de manifiesto esquema 2 y la alimentación de observaciones en bruto al modelo ONNX.
- Benchmark interno de políticas: al ser un checkpoint intermedio (paso 400) de una ejecución de continuación, sirve para comparar el rendimiento frente a checkpoints posteriores o frente a políticas de otras ramas.
- Docencia y divulgación en robótica: ejemplo compacto de política RL desplegable en hardware real para explicar el ciclo simulación-entrenamiento-despliegue en un cuadrúpedo de bajo coste.
- Base para ajuste fino: punto de partida para continuar el entrenamiento en variantes de la tarea o en entornos con obstáculos distintos, reutilizando la política como inicialización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo: la política completa la tarea de evasión y agarre del calcetín en aproximadamente 10 segundos en sus propias pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y la política es de dimensiones reducidas (61 observaciones, 14 acciones), por lo que la huella debería ser mínima, pero no se confirma en la información.
- GPU recomendadas: no disponible. Para el entrenamiento se emplearon 4096 entornos en paralelo, lo que requiere una GPU de gama alta, aunque no se especifica el modelo.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño aparente del artefacto es plausible que la inferencia quepa en GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: el runtime previsto es el daemon robotctl del microduck, que carga `policy.onnx` en una ranura de política. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (20 ms por ciclo de control); no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints o políticas comparables de la misma tarea, ni datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Alcance funcional restringido: la política está entrenada exclusivamente para la tarea Mjlab-SockHeist6m-MicroDuck; no generaliza a otras tareas ni a otros robots.
- Sin licencia declarada: no se especifican términos de uso, lo que impide confirmar si se permite el uso comercial o la redistribución.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento RL en GPU no es bit-reproducible; repetir la ejecución produce una política comparable, no los mismos pesos.
- Checkpoint intermedio: corresponde al paso 400 de una ejecución de continuación, por lo que su rendimiento puede ser inferior al de checkpoints posteriores de la misma rama.
- Dependencia de simulación: el rendimiento en el robot real puede diferir del obtenido en simulación; no se documenta el gap sim-to-real.
- Sin datos de sesgos, alucinación o multilingüismo: no aplican en el sentido habitual, pero tampoco se documentan evaluaciones de robustez frente a perturbaciones, cambios de iluminación o variaciones del entorno.
- Enlace externo promocional: la model card incluye un enlace a un sitio de terceros (quackpack) sin relación técnica con el modelo; conviene tratarlo con cautela.
- Falta de documentación técnica: no se detallan arquitectura de red, número de parámetros ni composición del dataset de entrenamiento, lo que dificulta la evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-1-m
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Enlace externo citado en la model card (sin relación técnica): https://www.imundo.ch/quackpack/
