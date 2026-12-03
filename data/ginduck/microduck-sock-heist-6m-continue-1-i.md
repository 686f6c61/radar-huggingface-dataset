# GinDuck/microduck-sock-heist-6m-continue-1-i

## Resumen

`microduck-sock-heist-6m-continue-1-i` es una política de aprendizaje por refuerzo entrenada para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, empaquetado en formato ONNX para su ejecución directa sobre el robot. La política resuelve una tarea concreta de manipulación y locomoción llamada "sock heist": acercarse a un calcetín, agarrarlo y escapar de los guardias sin ser detectado, en aproximadamente 10 segundos según las pruebas del autor.

El modelo lo publica el usuario GinDuck en Hugging Face y se enmarca en el ecosistema de retos de microduck (`microduck-challenges`), que usa el simulador mjlab (basado en MuJoCo) para entrenar políticas mediante RL masivo en paralelo. Se trata de un checkpoint de continuación (`continue-1`) de un entrenamiento previo, con 1499 iteraciones y semilla 1, entrenado con 4096 entornos simultáneos.

Su relevancia es acotada: es un artefacto de investigación y experimentación en robótica de bajo coste, no un modelo de propósito general. Resulta útil para quienes trabajan con el microduck, quieran reproducir el entrenamiento o cargar la política directamente en un robot físico mediante `robotctl`, o estudien técnicas de RL para control de locomotion y manipulación en cuadrúpedos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de RL (red feed-forward, arquitectura concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de politica | Perpetua (se ejecuta hasta que se detiene) |

## Arquitectura y entrenamiento

La política es una red neuronal entrenada mediante aprendizaje por refuerzo en el simulador mjlab, sobre el entorno `Mjlab-SockHeist6m-MicroDuck`. El entrenamiento se realizó con 4096 entornos en paralelo, 1500 iteraciones máximas (checkpoint final en la iteración 1499), semilla 1 y registro en TensorBoard bajo el nombre de ejecución `continue-1`. Parte de la base `mjlab-microduck 0.1.0` en el commit `1efd853be` y del repositorio `microduck-challenges`, rama `sock-continue`, commit `395d47056`.

El modelo recibe observaciones crudas de 61 dimensiones y emite 14 acciones de control a 50 Hz. El normalizador de observaciones está integrado dentro del propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones sin preprocesar. La política es de tipo "perpetuo": no tiene condición de terminación interna y se ejecuta de forma continua hasta que el sistema de control la descarga. El entrenamiento no es bit-reproducible entre máquinas, según advierte el autor: misma configuración y semilla producen políticas comparables, no pesos idénticos.

## Capacidades

- Control de locomoción y manipulación del cuadrúpedo microduck para la tarea "sock heist" (acercarse, agarrar el calcetín y escapar de los guardias).
- Ejecución de una marcha (gait) perpetua cargable en una ranura de política del robot.
- Inferencia en tiempo real a 50 Hz a partir de observaciones crudas de 61 dimensiones.
- Exportación a ONNX con normalización integrada, lo que simplifica el despliegue en el daemon del robot.
- Carga mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-continue-1-i`.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, multilingüismo, visión ni audio.

## Casos de uso

- Investigación en RL para robótica de bajo coste: servir como punto de partida o referencia para estudiar cómo se comporta una política entrenada con 4096 entornos en paralelo sobre el microduck, comparando curvas de entrenamiento y resultados en simulación.
- Reproducción de experimentos: el autor documenta el comando exacto (`uv run train Mjlab-SockHeist6m-MicroDuck --env.scene.num-envs 4096 ...`) para reentrenar una política comparable, útil para validar pipelines de entrenamiento en mjlab.
- Demostraciones de manipulación y locomoción: cargar la política en un microduck físico para mostrar la tarea de "sock heist" en demos, ferias o vídeos, dado que el autor reporta unos 10 segundos de ejecución en sus pruebas.
- Base para fine-tuning de tareas relacionadas: al ser un checkpoint de continuación, puede servir como inicialización para variantes de la tarea (distinta posición del calcetín, obstáculos adicionales) mediante el mismo entorno de entrenamiento.
- Benchmarking de políticas en microduck: comparar esta política con otras del ecosistema `microduck-challenges` en términos de éxito y tiempo de ejecución de la tarea.
- Integración en el daemon del robot: usar el formato `manifest.json` (schema 2) y `policy.onnx` para probar el flujo de carga de políticas en la ranura del robot y validar el sistema `robotctl` en un entorno real.
- Docencia y talleres de RL: ejemplo práctico de entrenamiento con RL masivamente paralelo y despliegue en hardware real para cursos de robótica o aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta cualitativamente que la política "se escabulle de los guardias y agarra el calcetín sin ser detectado, en unos 10 segundos en sus propias pruebas". No hay métricas de tasa de éxito, recompensa media ni comparación numérica con otras políticas.

## Requisitos de hardware

- Inferencia: al ser una política de control a 50 Hz con observación de 61 dimensiones y 14 acciones, la carga computacional es mínima; se ejecuta en la CPU del propio robot o en un ordenador de placa reducida. No requiere GPU para inferencia.
- VRAM estimada para inferencia: no disponible; presumiblemente insignificante (modelo ONNX de pequeño tamaño, repo de 0.0 GB).
- GPU recomendadas para entrenamiento: no especificadas en la información disponible; el autor menciona entrenamiento con GPU y 4096 entornos en paralelo, pero no indica el modelo concreto.
- ¿Cabe en GPU de consumo? Para inferencia, sí con total seguridad; para entrenamiento, no disponible.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) y el daemon del robot mediante `robotctl policy load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-sock-heist-6m-continue-1-i | Política RL (ONNX) | Sock heist en microduck | no disponible | no aplica (obs. 61-D) | no disponible | Hugging Face (0 descargas) |
| Otras políticas de `microduck-challenges` | Políticas RL | Distintas tareas del reto | no disponible | no aplica | no disponible | Repositorio de retos |
| Políticas de quadruped locomotion (p. ej. Isaac Gym / mjlab) | Políticas RL | Locomoción genérica | no disponible | no aplica | variable | Papers y repos varios |

No se dispone de datos numéricos para una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo altamente específico: solo resuelve la tarea "sock heist" en el microduck; no es reutilizable para otras tareas sin reentrenamiento.
- Sin licencia declarada: no se especifican términos de uso comercial; conviene contactar con el autor antes de cualquier uso productivo.
- Sin datos de benchmarks: la única evidencia de rendimiento es la observación cualitativa del autor (~10 s en sus pruebas), sin tasa de éxito medida.
- Entrenamiento no bit-reproducible: misma semilla y configuración producen pesos distintos entre máquinas, según advierte el autor.
- Dependencia del hardware y del entorno: el comportamiento puede degradarse fuera de las condiciones de simulación o con variaciones físicas del robot no contempladas.
- Riesgo de fallo en la tarea: al ser una política de RL sin garantías formales, puede no completar la tarea en condiciones distintas a las de entrenamiento.
- Sin soporte multilingüe, de visión ni de razonamiento simbólico: no aplica como modelo de lenguaje.
- Repo de 0.0 GB y 0 descargas: ecosistema muy pequeño, con poca validación externa de la política.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-1-i
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Enlace externo citado por el autor (QuackPack): https://www.imundo.ch/quackpack/
