# GinDuck/microduck-sock-heist-6m-continue-2-d

## Resumen

microduck-sock-heist-6m-continue-2-d es un checkpoint de política de aprendizaje por refuerzo (RL) entrenado para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: es una política de control perpetua que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, empaquetada como un grafo ONNX listo para desplegar en el daemon del robot mediante `robotctl`. El autor es GinDuck, un usuario independiente que publica sus experimentos dentro del ecosistema de retos de microduck.

El modelo resuelve una tarea concreta de manipulación locomotora denominada "Sock Heist": el robot debe sortear guardias y recoger un calcetín sin ser detectado, completando cada episodio en menos de 10 segundos. Se trata del segundo checkpoint de una ejecución de entrenamiento continuada (rama `sock-continue-2`, iteración 800), construida sobre el simulador mjlab-microduck 0.1.0.

Su relevancia es acotada pero clara para quien trabaja en robótica de bajo coste: demuestra un flujo completo de entrenamiento masivo en paralelo (4096 entornos), exportación a ONNX con la normalización de observaciones embebida y despliegue directo en hardware real. El repositorio ocupa 0.0 GB y acumula 17 descargas, lo que refleja un artefacto experimental más que un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de RL (red neuronal feed-forward exportada a ONNX); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrena con RL en el simulador mjlab-microduck 0.1.0 (commit 1efd853be) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, definida en el repositorio microduck-challenges (rama `sock-continue-2`, commit 10ba3a426). El entrenamiento emplea 4096 entornos paralelos, un máximo de 1000 iteraciones del agente y semilla 1, con registro en TensorBoard bajo el nombre de ejecución `continue-2`. El checkpoint publicado corresponde a la iteración 800. No se especifican en la model card el número de capas, el ancho de la red ni el algoritmo exacto de RL empleado.

El espacio de observación es de 61 dimensiones y el de acción de 14, con una frecuencia de control de 50 Hz. Un detalle técnico relevante es que el normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo sin preprocesar. La política es "perpetua": se ejecuta como una marcha cargada en una ranura de política del daemon hasta que se le indique lo contrario. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo seed produce una política comparable, no idéntica.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecución de la tarea "Sock Heist": evasión de guardias y recogida de un calcetín sin ser detectado.
- Completar cada episodio en menos de 10 segundos según el autor.
- Comportamiento perpetuo: la política corre de forma continua hasta que el daemon la detiene o la sustituye.
- Despliegue directo en hardware mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-continue-2-d`.
- Compatibilidad con el esquema 2 del manifiesto de políticas microduck (`manifest.json`).
- No dispone de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento: es exclusivamente una política motora.

## Casos de uso

- Investigación en RL para robótica de bajo coste: reproducir el pipeline completo con `uv sync` y `uv run train` permite estudiar la sensibilidad al seed y la variabilidad entre ejecuciones en un robot accesible.
- Demostración educativa de sim-to-real: el checkpoint sirve para ilustrar cómo una política entrenada en simulador con 4096 entornos se exporta a ONNX y se carga en hardware real sin reentrenamiento.
- Benchmark de tareas de evasión y recogida: la tarea Sock Heist puede usarse como referencia comparativa para nuevas políticas dentro de microduck-challenges.
- Pruebas de integración del daemon: validar el flujo `robotctl policy load` y el esquema 2 del manifiesto en pipelines de CI del robot.
- Replay y análisis de comportamiento: la app QuackPack permite visualizar cada ejecución como replay 3D para inspeccionar la trayectoria y las decisiones de la política.
- Punto de partida para fine-tuning: al ser un checkpoint intermedio de una ejecución continuada, puede servir como inicialización para variantes de la tarea o para estudiar la evolución del entrenamiento entre iteraciones.
- Validación de normalización embebida: caso práctico para verificar que un consumidor ONNX alimenta observaciones en crudo correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una métrica cualitativa del autor: finalización de cada episodio en menos de 10 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y no se documentan parámetros, por lo que la huella es presumiblemente muy reducida.
- GPU recomendadas: no especificadas. Para entrenamiento, el comando de reproducción asume aceleración por GPU con 4096 entornos paralelos, lo que en la práctica requiere GPUs de datacenter (A100/H100) o equivalentes.
- GPU de consumo: la inferencia ONNX de una política de control a 50 Hz es viable en CPU y en GPU de consumo, pero no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: `robotctl policy load` sobre el daemon de microduck; el artefacto ONNX puede ejecutarse con ONNX Runtime en otros entornos.
- Latencia y throughput: no disponibles. El único dato temporal es el límite de 10 segundos por episodio indicado por el autor.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables de la misma tarea, tamaño o familia dentro de microduck-challenges.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir permiso para uso comercial ni redistribución; conviene contactar con el autor antes de integrarlo en productos.
- Artefacto experimental: 17 descargas y 0 likes indican un checkpoint de investigación sin validación externa.
- Tarea única y estrecha: la política está especializada en Sock Heist; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Sin reproducibilidad bit a bit: el propio autor advierte que el mismo seed en otra máquina produce pesos distintos, lo que complica la auditoría y la comparación estricta.
- Dependencia del simulador y del hardware: el rendimiento sim-to-real no está cuantificado; puede degradarse ante cambios en el robot, el terreno o la iluminación.
- Normalización embebida: alimentar observaciones preprocesadas romperá el comportamiento esperado; hay que pasar observaciones en crudo.
- Sin información sobre sesgos, alucinación o idiomas: al no ser un modelo de lenguaje, esas categorías no aplican, pero tampoco hay documentación sobre robustez frente a perturbaciones.
- Sin datos de parámetros ni de arquitectura interna: difícil estimar coste computacional o auditar la red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-d
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (replays y leaderboards): https://www.imundo.ch/quackpack/
