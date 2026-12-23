# hershel-robotics/act_so100_jellybelly_popcorn

## Resumen

`act_so100_jellybelly_popcorn` es una política de imitación para robótica basada en Action Chunking with Transformers (ACT), desarrollada por hershel-robotics y publicada a través de LeRobot. No es un modelo de lenguaje: es un controlador visual-motor entrenado para una tarea concreta de manipulación con el brazo robótico SO-100 (`so_follower`).

El modelo recibe el estado de las articulaciones (vector de 6 dimensiones) y una imagen de cámara de muñeca (3x480x640) y predice fragmentos de acciones de 6 dimensiones. ACT se caracteriza por predecir "chunks" de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de imitación con pocos datos.

Su relevancia es práctica: demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento y despliegue) sobre un robot de bajo coste, con una licencia permisiva (Apache 2.0) y un repositorio de 6,2 GB que incluye los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observacion basada en imagen y estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada | `observation.state` (6,), `observation.images.wrist` (3, 480, 640) |
| Salida | `action` (6,) |
| Robot | `so_follower` (SO-100) |
| Camaras | `wrist` |
| Frecuencia de datos | 30 FPS |
| Libreria | LeRobot |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de un único paso. La arquitectura combina un codificador visual (procesa la imagen de muñeca) con un transformer que, condicionado por el estado actual y la observación visual, genera una secuencia de acciones. Esta formulación mitiga el problema de compounding error típico de las políticas que predicen paso a paso.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `hershel-robotics/so100-jellybelly-popcorn`: 20 episodios, 20.828 fotogramas a 30 FPS, para la tarea "Pick up a Buttered Popcorn Jelly Belly and drop it in the popcorn bucket". Configuración: 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta el número de parámetros ni detalles del backbone visual en la model card.

## Capacidades

- Control visual-motor para manipulación robótica de una tarea específica.
- Predicción de fragmentos de acción (action chunking) a partir de estado articular e imagen.
- Aprendizaje por imitación a partir de datos teleoperados.
- Integración con el ecosistema LeRobot (entrenamiento, rollout y evaluación).
- No dispone de capacidades de generación de texto, código, matemáticas, visión general ni tool calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de un LLM.
- Sin capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Recogida automatizada de objetos pequeños: el modelo ejecuta la tarea de coger un Jelly Belly y depositarlo en un cubo, usando la imagen de muñeca para localizar el objeto y el estado articular para cerrar el lazo de control.
- Prototipado de flujos de imitación con LeRobot: sirve como referencia reproducible para grabar datos con SO-100, entrenar con `lerobot-train` y desplegar con `lerobot-rollout`.
- Investigación en aprendizaje por imitación con pocos datos: 20 episodios y 20.828 fotogramas constituyen un caso de estudio de ACT en condiciones de bajo presupuesto de datos.
- Benchmark de hardware de bajo coste: permite evaluar la viabilidad de políticas ACT sobre brazos SO-100 en laboratorios o aulas.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con nuevos datasets de recogida y depósito de objetos.
- Demostración educativa de robótica visual: ilustra el pipeline completo desde la teleoperación hasta la inferencia en tiempo real a 30 FPS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 6,2 GB, pero no se especifica el tamaño de los pesos ni el desglose por fichero.
- GPU recomendadas: no disponible. El entrenamiento se realizó con `--policy.device=cuda`, lo que indica uso de GPU NVIDIA, pero no se detalla el modelo.
- Cabe en GPU de consumo: no disponible; no se puede confirmar sin conocer el tamaño real de los pesos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con robot `so_follower` y cámara OpenCV a 640x480 y 30 FPS.
- Latencia y throughput: no disponibles; la inferencia debe sostener la frecuencia de control de 30 FPS, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, ACT es el método citado en el paper arXiv:2304.13705, y LeRobot incluye otras políticas (por ejemplo, difusión) que podrían compararse, pero no hay métricas publicadas para esta política concreta.

## Limitaciones y advertencias

- Política entrenada para una única tarea y un único robot (`so_follower`); no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Depende de la cámara de muñeca y de la configuración exacta de observaciones; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- Sin resultados de evaluación publicados: no hay tasa de éxito medida en robot real.
- Dataset pequeño (20 episodios), lo que limita la robustez ante variaciones de iluminación, posiciones de objetos o distracciones.
- Riesgo de sobreajuste a las condiciones de grabación.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar los términos completos antes de producción.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, razonamiento o generación.
- El recuento de parámetros no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hershel-robotics/act_so100_jellybelly_popcorn
- Dataset: https://huggingface.co/datasets/hershel-robotics/so100-jellybelly-popcorn
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hershel-robotics/so100-jellybelly-popcorn
