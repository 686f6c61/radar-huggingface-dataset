# GinDuck/microduck-sock-heist-6m-continue-2-f

## Resumen

microduck-sock-heist-6m-continue-2-f es un checkpoint de política de aprendizaje por refuerzo (reinforcement learning) publicado por el usuario GinDuck para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje ni un transformer generativo: es una política de control continuo que mapea una observación de 61 dimensiones a 14 acciones, ejecutada a 50 Hz sobre el robot físico. El autor lo describe como una política "perpetua" que corre de forma indefinida hasta que se le ordene lo contrario, cargada en una ranura de política del demonio `robotctl`.

El modelo resuelve una tarea concreta de la suite de retos microduck-challenges, identificada como `Mjlab-SockHeist6m-MicroDuck`: el robot debe escabullirse entre guardias y coger un calcetín sin ser detectado, completando cada episodio en menos de 10 segundos según la model card. Se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio grafo, de modo que el consumidor alimenta observaciones en crudo.

Es relevante en el contexto de la robótica open source porque demuestra un flujo completo de entrenamiento reproducible con mjlab (entorno de RL sobre MuJoCo), empaquetado de políticas como ONNX y despliegue en hardware real mediante un manifiesto versionado. El repositorio es de tamaño 0.0 GB, tiene 26 descargas y ningún "like" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control por aprendizaje por refuerzo (entrenada con mjlab sobre MuJoCo); topología de red no especificada en la model card |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` con esquema 2 del manifiesto de políticas microduck |

Otros datos técnicos declarados: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, `task_id` `Mjlab-SockHeist6m-MicroDuck`, checkpoint 500, semilla 1, base `mjlab-microduck 0.1.0 @ 1efd853be`, commit de entrenamiento `10ba3a426`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red neuronal (número de capas, anchura, activaciones ni tipo de política, por ejemplo MLP o red recurrente). Lo que sí se documenta es el pipeline de entrenamiento: la política se entrena con mjlab, un entorno de reinforcement learning construido sobre MuJoCo, dentro del repositorio `pollen-robotics/microduck-challenges`, en la rama `sock-continue-2` y el commit `10ba3a426`. El entrenamiento se lanzó el 2026-11-01 con 4096 entornos paralelos, un máximo de 1000 iteraciones del agente, semilla 1 y registro en TensorBoard bajo el nombre de ejecución `continue-2`.

El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, pero no idéntica. El normalizador de observaciones está integrado en `policy.onnx`, una decisión de empaquetado que simplifica el despliegue al eliminar la necesidad de replicar la normalización en el lado del robot. No se mencionan datos sobre número de pasos totales, composición de recompensas, técnicas de RLHF/DPO (no aplicables aquí) ni innovaciones como decodificación especulativa.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck a 50 Hz con 61 entradas de observación y 14 salidas de acción.
- Ejecución de una política perpetua: no tiene condición de terminación propia y corre hasta que el operador la detiene o la sustituye.
- Navegación evasiva: según el autor, "se escabulle entre los guardias" en el escenario Sock Heist.
- Manipulación de objeto: recoge el calcetín sin ser detectado, completando cada episodio en menos de 10 segundos.
- Despliegue mediante `robotctl policy load` en una ranura de política del demonio microduck.
- Compatibilidad con el manifiesto de políticas esquema 2.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües, visión, audio ni modo de pensamiento; es exclusivamente una política motora.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como checkpoint de referencia para estudiar la progresión de una misma tarea (Sock Heist) a lo largo de distintas ejecuciones y semillas, comparando políticas "continue-2" frente a otros checkpoints del mismo autor.
- Despliegue en robot físico microduck: cargar la política en una ranura con `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-continue-2-f` permite ejecutar la política en hardware real alimentando observaciones en crudo, gracias al normalizador embebido en el ONNX.
- Evaluación de pipelines de simulación a realidad: al estar entrenada en mjlab/MuJoCo y distribuirse en ONNX, es útil para medir la brecha sim-to-real en un robot de bajo coste y 14 actuaciones.
- Reproducción de experimentos: el bloque "Reproduce" de la model card permite reentrenar con `uv sync` y `uv run train Mjlab-SockHeist6m-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 1000 --agent.seed 1` para obtener una política comparable y contrastar variabilidad entre máquinas.
- Benchmarking de políticas en la Microduck Arena: la aplicación QuackPack muestra clasificaciones, repeticiones 3D y copas, de modo que este checkpoint puede compararse contra otras políticas en el mismo reto.
- Integración en sistemas de control personalizados: al ser un grafo ONNX autocontenido, puede cargarse en runtimes ONNX (onnxruntime, etc.) para experimentar con control en tiempo real fuera del demonio `robotctl`, siempre que se respete la frecuencia de 50 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una afirmación cualitativa del autor: la política completa cada ejecución en menos de 10 segundos y evita ser detectada por los guardias. No hay métricas numéricas de recompensa, tasa de éxito, distancia recorrida ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un grafo ONNX muy pequeño, pero no se documenta el número de parámetros.
- GPU recomendadas: no disponible. Para entrenamiento se usó un entorno con 4096 entornos paralelos y mjlab, lo que típicamente requiere GPU de datacenter, pero el autor no especifica el modelo utilizado.
- ¿Cabe en GPU de consumo? No disponible. Por el tamaño del repositorio y la naturaleza de la política (61 entradas, 14 salidas), es plausible que quepa en cualquier GPU de consumo e incluso en CPU, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: demonio microduck mediante `robotctl policy load`; al ser ONNX, es compatible con runtimes ONNX estándar (onnxruntime). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de control.
- Latencia y throughput: la política está diseñada para ejecutarse a 50 Hz (periodo de 20 ms por paso de control). No se publican mediciones de latencia real ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la misma tarea ni políticas comparables con parámetros, contexto o licencia documentados. El propio autor menciona que este es "otro checkpoint" de su segunda ejecución de Sock Heist, pero no se aportan datos de los demás.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo de nicho: es una política específica para el robot microduck y la tarea Sock Heist; no es reutilizable en otros robots, tareas o dominios sin reentrenamiento.
- Sin métricas de rendimiento publicadas: la única evidencia de éxito es la afirmación cualitativa del autor; no hay tasas de éxito ni evaluaciones independientes.
- Reproducibilidad limitada: el autor advierte que el entrenamiento con RL sobre GPU no es reproducible bit a bit entre máquinas, por lo que los pesos exactos no pueden regenerarse de forma determinista.
- Riesgo de sobreajuste al escenario: al ser un checkpoint 500 de una ejecución concreta, puede generalizar mal a variaciones del entorno (posición de guardias, iluminación, fricción) no vistas durante el entrenamiento.
- Dependencia de infraestructura: el despliegue en robot requiere el demonio microduck, `robotctl` y el esquema 2 del manifiesto de políticas; no se documentan alternativas de ejecución fuera de ese ecosistema.
- Sin información sobre sesgos: al no tratar datos humanos ni lenguaje, los sesgos sociales no aplican, pero no se documentan sesgos de simulación (por ejemplo, condiciones físicas del simulador que no reflejen el mundo real).
- Fecha de creación futura (2026-11-11) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-f
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (iMundo): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio microduck (no se proporciona URL directa)
