# JHC1226/act_cup_r2

## Resumen

`JHC1226/act_cup_r2` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705, y distribuida en formato LeRobot. El modelo lo ha subido el usuario JHC1226 y está entrenado sobre el dataset propio `JHC1226/cup_r2`, presumiblemente una tarea de manipulación de una taza. No es un modelo de lenguaje: es un controlador visuomotor que mapea observaciones (imágenes de cámara y estado de las articulaciones) a secuencias cortas de acciones para un brazo robótico.

La relevancia de ACT radica en que predice *chunks* de acciones (varios pasos futuros de golpe) en lugar de una acción por paso, lo que reduce el error de acumulación y la varianza en tareas de imitación con datos de teleoperación. Con 51.673.736 parámetros, es un modelo ligero que puede ejecutarse en tiempo real en hardware de consumo.

Al estar alojado en la librería LeRobot, se integra directamente en el ecosistema de Hugging Face para robótica: entrenamiento con `lerobot-train`, evaluación con `lerobot-record` y despliegue sobre robots tipo SO-100. Es un artefacto muy específico (una única tarea, un único dataset) y con cero descargas, por lo que debe tratarse como un checkpoint experimental más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers) con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de observación definida por la configuración de entrenamiento, no documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo visuomotor, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.2 GB) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para imitación visuomotora. El codificador procesa las observaciones (imágenes de las cámaras y el vector de estado de las articulaciones) y el decodificador genera un chunk de acciones futuras de forma autorregresiva. Una innovación clave del método es el uso de una *query* latente estilo CVAE que modela la variabilidad de las demostraciones humanas, junto con un mecanismo de *temporal ensembling* que suaviza las predicciones entre chunks consecutivos durante la inferencia.

El entrenamiento es de imitación supervisada sobre datos de teleoperación del dataset `JHC1226/cup_r2`. No se documenta en la model card el número de episodios, la composición del dataset, la resolución de las cámaras ni si se aplicó alguna fase de refinamiento. No hay información sobre RLHF ni DPO, algo esperable en un modelo de estas características.

## Capacidades

- Control visuomotor de un brazo robótico para la tarea concreta del dataset `cup_r2` (manipulación de una taza).
- Predicción de chunks de acciones, lo que permite movimientos más suaves y menor acumulación de error que el control paso a paso.
- Inferencia en tiempo real sobre robots compatibles con LeRobot (por ejemplo, SO-100 follower).
- Integración con el pipeline de entrenamiento y evaluación de LeRobot (`lerobot-train`, `lerobot-record`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo *thinking*, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de una tarea de pick-and-place de una taza: la política reproduce la secuencia de agarre y colocación aprendida de las demostraciones, adecuada porque ACT está optimizado para tareas de manipulación con un único objeto.
- Prototipado rápido de políticas en laboratorio: con `lerobot-train` se puede reentrenar sobre el dataset `cup_r2` y evaluar con `lerobot-record` en pocos minutos, lo que lo hace útil para iterar sobre configuraciones de cámara o de robot.
- Base para *fine-tuning* en tareas similares: al ser un checkpoint ligero de 51,7 M de parámetros, sirve como inicialización para otras tareas de manipulación con objetos parecidos.
- Evaluación de pipelines de robótica en simulación o en banco de pruebas: el modelo permite validar la cadena completa de LeRobot (dataset, entrenamiento, despliegue) sin necesidad de GPU de gama alta.
- Demostraciones educativas de imitación robótica: su tamaño reducido y su licencia Apache 2.0 lo hacen apto para cursos y talleres donde se enseña el flujo de trabajo de ACT.
- Despliegue en robots de bajo coste tipo SO-100: la política cabe en GPUs de consumo y puede ejecutarse en un equipo de escritorio conectado al brazo, lo que abarata la experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 51,7 M de parámetros; en la práctica, el cuello de botella es la memoria para las imágenes de entrada y el buffer de inferencia, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para entrenamiento, se recomienda una RTX 3090/4090 o una A100 si se aumenta el tamaño de lote.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del robot, la resolución de cámara y la frecuencia de control configurada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JHC1226/act_cup_r2 | 51,7 M | no disponible | Manipulación de taza (imitación) | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | ~80 M (según configuración) | no disponible | Imitación visuomotora genérica | Código abierto (repo oficial) | GitHub / paper |
| Diffusion Policy | no disponible | no disponible | Imitación visuomotora | MIT (repo oficial) | GitHub |
| VQ-BeT | no disponible | no disponible | Imitación visuomotora | MIT (repo oficial) | GitHub |

La comparación es aproximada: ACT, Diffusion Policy y VQ-BeT son métodos de imitación, no modelos preentrenados de propósito general, y sus resultados dependen fuertemente del dataset y de la tarea. No hay datos públicos de rendimiento para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`cup_r2`): no generaliza a otros objetos ni entornos sin reentrenamiento.
- Sin datos de evaluación publicados: no se conoce la tasa de éxito real de la política.
- Sesgos: hereda los sesgos de las demostraciones de teleoperación (posiciones, iluminación, configuración de cámara y robot del autor).
- Riesgo de fallo ante cambios de iluminación, fondo, posición inicial del objeto o del brazo.
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como modelo de texto.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes: checkpoint experimental sin validación comunitaria.
- No se documentan requisitos de versión de LeRobot ni compatibilidad con otros robots distintos del SO-100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JHC1226/act_cup_r2
- Dataset de entrenamiento: https://huggingface.co/datasets/JHC1226/cup_r2
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
