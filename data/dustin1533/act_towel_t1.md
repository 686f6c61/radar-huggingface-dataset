# dustin1533/act_towel_t1

## Resumen

`act_towel_t1` es un checkpoint de política de imitación basado en ACT (Action Chunking Transformer) que controla dos brazos robóticos ROBOTIS OMX para doblar una toalla por la mitad de forma coordinada. Lo publica el usuario dustin1533 en Hugging Face, dentro del ecosistema LeRobot, y se apoya en un dataset propio de demostraciones teleoperadas (`dustin1533/omx_dual_towel_t1`) y en un repositorio de código externo del autor. No es un modelo de lenguaje: es un modelo de control robótico que mapea observaciones visuales y de estado articular a comandos de posición de las articulaciones.

El modelo tiene 51.629.708 parámetros (unos 51,6 millones), un tamaño muy modesto propio de las políticas de imitación, y ocupa 0,2 GB en el repositorio. Recibe dos imágenes RGB (vista superior y lateral) de 3×240×320 píxeles cada una más un vector de estado de 12 dimensiones (posiciones articulares en radianes) y emite un chunk de 50 pasos de acciones de 12 dimensiones. Funciona a 15 fps.

Su relevancia es acotada pero clara: es un ejemplo temprano y reproducible de manipulación bimanual con hardware ROBOTIS OMX de bajo coste, entrenado en unos 41 minutos con una GPU de portátil. El propio autor advierte que la tasa de éxito no está medida y que debe tratarse como un primer checkpoint, no como un sistema listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18, dim_model 512, 4 capas de encoder y 1 de decoder, VAE con kl_weight 10 |
| Parámetros totales | 51.629.708 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 50 pasos con n_action_steps = 50 |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada o salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

Parámetros de entrada y salida relevantes:

| Aspecto | Valor |
|---|---|
| Entradas de imagen | `observation.images.rgb.top`, `observation.images.rgb.side`, 3×240×320 cada una |
| Entrada de estado | 12 valores (posiciones articulares de los seguidores, en radianes) |
| Salida de acción | 12 valores (posiciones articulares objetivo, en radianes), chunk de 50 pasos |
| Frecuencia | 15 fps |
| Orden de articulaciones | `left_joint1..left_joint5, left_gripper_joint_1, right_joint1..right_joint5, right_gripper_joint_1` |

## Arquitectura y entrenamiento

ACT es una política de imitación de tipo transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y suaviza el control. En este caso el backbone visual es un ResNet18 preentrenado en ImageNet, con dimensión de modelo 512, cuatro capas de encoder y una de decoder, y un componente VAE (kl_weight 10) que modela la variabilidad humana de las demostraciones. Se usa chunk_size = 50 y n_action_steps = 50 sin ensamblado temporal.

El entrenamiento se realizó sobre 44 episodios del dataset (episodios 0–45 excluyendo el 11 y el 27), que suman 12.990 fotogramas con vídeos reducidos a 320×240. Se dieron 40.000 pasos con batch 8, learning rate 1e-5 (también en el backbone), semilla 1000 y sin aumento de imagen, alcanzando una pérdida final de 0,078. El cómputo total fue de unos 41 minutos en una GPU RTX 5070 Ti Laptop, usando la librería lerobot-cyclo en su commit `83405ab` (LeRobot 0.6.1).

Un detalle crítico de implementación: las cámaras graban a 640×480, pero el modelo espera 320×240. Hay que reducir cada fotograma con interpolación por área antes de la inferencia; alimentar 640×480 produce acciones incorrectas. Además, las acciones de entrenamiento exceden los límites articulares de los seguidores en joint2 y joint3, por lo que es necesario recortar (clamp) las salidas a los límites reales.

## Capacidades

- Control bimanual coordinado de dos brazos ROBOTIS OMX con cinco articulaciones y una pinza por brazo.
- Ejecución de una tarea concreta de manipulación: doblar una toalla por la mitad.
- Política de imitación pura: no razona ni planifica, reproduce el comportamiento aprendido de las demostraciones.
- Predicción de chunks de 50 acciones a 15 fps, con opción de ejecutar solo la primera acción (n_action_steps = 1) para mayor precisión.
- Percepción visual mediante dos cámaras (superior y lateral) fusionadas en el encoder.
- Integración con el stack LeRobot y con Cyclo Intelligence para despliegue en robot real.
- No soporta tool calling, function calling, agentes, multilingüismo ni modalidades de texto, audio o vídeo.

## Casos de uso

- Investigación en imitación bimanual: sirve como punto de partida reproducible para estudiar ACT en tareas de dos brazos con hardware de bajo coste, ya que el dataset, el código y la configuración están publicados.
- Doblado de toallas en laboratorio: el modelo ejecuta la tarea de plegado en mitad sobre las OMX reales, útil para validar pipelines de teleoperación y control antes de escalar a tareas más complejas.
- Base para fine-tuning: al ser un checkpoint pequeño (51,6 M de parámetros) y entrenar en unos 41 minutos en una GPU de portátil, es adecuado para reentrenar con nuevos datasets de tareas similares.
- Pruebas de integración con Cyclo Intelligence: el modelo documenta paso a paso cómo cargarlo en el stack Cyclo, lo que lo convierte en un caso de prueba para validar el despliegue de políticas LeRobot en robot real.
- Benchmark de infraestructura de inferencia robótica: permite medir latencia y precisión de un pipeline ACT a 15 fps con dos cámaras y chunk de 50 en distintas GPUs.
- Docencia y demostraciones: por su tamaño y su documentación detallada, es útil para enseñar el flujo completo de imitación (recolección de datos, entrenamiento, evaluación offline y despliegue).
- Comparación de modos de ejecución: la diferencia entre ejecutar chunks completos y n_action_steps = 1 (7,5° frente a 3,3° de error articular medio) lo hace útil para estudiar el compromiso entre suavidad y precisión.

## Benchmarks y rendimiento

El autor solo publica evaluación offline sobre episodios reservados (46–49), midiendo el error articular medio frente al líder teleoperado. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

| Modo | Articulaciones del brazo | Pinza |
|---|---|---|
| Bucle abierto, chunks de 50 pasos | 7,5° | 0,066 |
| n_action_steps = 1 | 3,3° | 0,035 |
| Línea base: mantener el estado actual | 1,76° | no disponible |

El propio autor advierte que estos números solo indican que el modelo es aproximadamente correcto y que la evaluación real debe hacerse sobre los brazos físicos. La tasa de éxito en el robot real no está medida; solo consta que la primera ejecución (2026-12-05) dobló la toalla por la mitad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y dos imágenes de 240×320, la huella es pequeña y cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: RTX 5070 Ti Laptop, con unos 41 minutos para 40.000 pasos.
- GPU recomendadas: cualquier GPU moderna con soporte para el stack LeRobot; el autor construyó la imagen de worker con `GPU_ARCH=blackwell`, lo que sugiere uso de GPUs de arquitectura Blackwell (serie RTX 50).
- Cabe en GPU de consumo: sí, por el tamaño del modelo; el cuello de botella es más el pipeline de cámaras y control que la memoria.
- Opciones de despliegue: LeRobot (carga directa con `ACTPolicy.from_pretrained`) y Cyclo Intelligence (carpeta `docker/workspace/model/lerobot/act_towel_t1`).
- Latencia y throughput: no disponibles; la frecuencia de operación es de 15 fps.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada, y no se han identificado en ella otros checkpoints ACT para la misma tarea y hardware. Se indica "no disponible" para una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|
| act_towel_t1 | 51,6 M | chunk de 50 pasos | no disponible | Hugging Face |
| Alternativas ACT genéricas de LeRobot | no disponible | no disponible | no disponible | no disponible |
| Otras políticas de imitación (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tasa de éxito no medida: el autor la califica explícitamente como un primer checkpoint; no hay evidencia estadística de robustez.
- Tarea única: solo dobla una toalla por la mitad con esta configuración concreta de brazos y cámaras; no generaliza a otras tareas ni objetos.
- Dependencia estricta del preprocesado: alimentar imágenes a 640×480 en lugar de 320×240 produce acciones incorrectas; hay que aplicar resize con interpolación por área.
- Límites articulares: las acciones de entrenamiento exceden el rango de joint2 y joint3 de los seguidores; es obligatorio recortar las salidas a los límites reales.
- Dependencia de la pose inicial: hay que arrancar desde la pose indicada en `configs/poses.yaml`; otra pose inicial puede degradar el comportamiento.
- Nombres de cámara: deben terminar en `top` y `side` para que Cyclo los empareje por sufijo.
- Sesgos y alucinación: no aplica el concepto de alucinación de lenguaje, pero sí el de deriva fuera de distribución; el modelo puede fallar ante iluminación, fondo o posición de la toalla distintos de los del dataset.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Dataset pequeño: 44 episodios y 12.990 fotogramas limitan la variabilidad cubierta.
- Sin soporte de texto, agentes ni tool calling: no es un modelo de lenguaje y no debe evaluarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dustin1533/act_towel_t1
- Dataset de entrenamiento: https://huggingface.co/datasets/dustin1533/omx_dual_towel_t1
- Código: https://github.com/konor123/omx-dual-arm (rama `dhlee`, commit `3f79f0f`)
- Librería LeRobot: https://github.com/huggingface/lerobot
