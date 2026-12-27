# jamierytlewski/microduck-sprint-warm1

## Resumen

`jamierytlewski/microduck-sprint-warm1` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo MicroDuck de Pollen Robotics, con observaciones de 61 dimensiones y 14 acciones a 50 Hz. El check-in corresponde a la tarea `Mjlab-Sprint2m-MicroDuck` y se ha exportado como `policy.onnx` para su carga directa en un slot de política del daemon `robotctl`.

El modelo no es un LLM: es una política perpetua de locomoción (marcha tipo sprint) que se ejecuta de forma continua hasta que se le indica lo contrario. El repositorio se ha creado el 27 de diciembre de 2026, tiene un tamaño de 0,0 GB (lo que sugiere que los pesos no están subidos o son de tamaño despreciable) y no registra descargas ni likes.

Su relevancia radica en que documenta el proceso de entrenamiento (commit, seed, checkpoint 300, configuración de `mjlab-microduck 0.1.0`) y ofrece la posibilidad de reproducirlo con el mismo código y seed, aunque no de forma bit-reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (arquitectura de red no especificada en la información disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (política reactiva: 61 observaciones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

Se trata de una política de control entrenada con aprendizaje por refuerzo en simulación, sobre el entorno `Mjlab-Sprint2m-MicroDuck` del framework mjlab (versión `mjlab-microduck 0.1.0`, commit base `1efd853be`). La tarea se llama `sprint-warm1` y corresponde a un entrenamiento de locomoción de sprint. No se especifica en la información disponible el tipo de red neuronal (MLP, transformer u otra) ni el número de parámetros.

El entrenamiento se realizó con 4096 entornos paralelos (`--env.scene.num-envs 4096`), un máximo de 1000 iteraciones (`--agent.max-iterations 1000`), seed 1 y registros de TensorBoard. El checkpoint seleccionado es el 300. El código de entrenamiento se encuentra en el repositorio `jamierytlewski/microduck-challenges` (branch `main`, commit `28525ff08`) y el autor indica que reproducirlo con el mismo código, `uv.lock`, comando y seed produce una política comparable, no los mismos pesos, porque el RL en GPU no es bit-reproducible. La normalización de observaciones está incluida dentro de `policy.onnx`, por lo que se deben introducir observaciones sin normalizar.

## Capacidades

- Locomoción cuadrúpeda de tipo sprint para el robot MicroDuck: 14 acciones de control a 50 Hz.
- Política perpetua: se ejecuta de forma continua hasta que se interrumpe, sin condición de finalización propia.
- Ingesta de observaciones de 61 dimensiones sin preprocesar (la normalización está integrada en el modelo ONNX).
- Carga mediante el daemon `robotctl` en un slot de política.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Locomoción de sprint en el robot MicroDuck: cargar `policy.onnx` en un slot con `sudo robotctl policy load <slot> jamierytlewski/microduck-sprint-warm1` y dejar que la política genere la marcha a 50 Hz de forma continua.
- Benchmark de locomoción: usar esta política como referencia base de sprint en experimentos de comparación con otras políticas entrenadas en `Mjlab-Sprint2m-MicroDuck`.
- Reproducción de experimentos de RL: clonar `microduck-challenges` en el commit `28525ff08`, ejecutar `uv sync` y lanzar el comando indicado con seed 1 para obtener una política comparable y comparar curvas en TensorBoard.
- Integración en el simulador mjlab: evaluar la política en el entorno simulado antes de transferirla al robot físico, con checkpoint 300 y seed 1.
- Investigación en aprendizaje por refuerzo para robótica: analizar el efecto de 4096 entornos paralelos y 1000 iteraciones en la estabilidad de una marcha de sprint.
- Educación y desarrollo de controladores: material de ejemplo para desarrolladores que quieran aprender a exportar una política RL a ONNX y cargarla en el daemon de MicroDuck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 0,0 GB y no se especifica el número de parámetros).
- GPU recomendadas: no disponible para inferencia; para el entrenamiento se indica que se usó RL en GPU con 4096 entornos paralelos, pero no se nombra modelo concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante ONNX (`policy.onnx`) y carga en el robot a través del daemon `robotctl`; el entrenamiento se ejecuta con `uv run train ...` usando mjlab. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas RL).
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz por diseño del entorno.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones/acciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| jamierytlewski/microduck-sprint-warm1 | Política RL para MicroDuck (sprint) | 61-D obs / 14 acciones a 50 Hz | No disponible | Hugging Face |
| Otras políticas de MicroDuck | No disponible | No disponible | No disponible | No disponible |
| Políticas RL para cuadrúpedos en mjlab | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si se permite el uso comercial ni la redistribución; hay que consultar con el autor antes de emplearla en producción.
- Tamaño del repo de 0,0 GB: podría indicar que los pesos no están realmente subidos o que son muy pequeños; conviene verificar `policy.onnx` antes de usarlo.
- La política está entrenada para la tarea concreta `Mjlab-Sprint2m-MicroDuck`; no hay evidencia de generalización a otras tareas, terrenos o robots.
- No es un modelo de lenguaje: no tiene sesgos textuales, alucinaciones ni capacidades multilingües, pero sí puede fallar fuera de la distribución de observaciones vista en entrenamiento.
- Reproducibilidad limitada: el propio autor advierte de que el RL en GPU no es bit-reproducible, por lo que no se obtendrán los mismos pesos al reentrenar.
- Sin documentación sobre consumo de recursos, latencia ni fiabilidad en el robot físico.
- El manifiesto `manifest.json` sigue el schema 2 del repositorio del daemon; versiones distintas del daemon podrían no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/jamierytlewski/microduck-sprint-warm1
- Repositorio de entrenamiento: https://github.com/jamierytlewski/microduck-challenges
- MicroDuck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas (referenciada en la model card): `docs/policy-manifest.md` en el repositorio del daemon de microduck
