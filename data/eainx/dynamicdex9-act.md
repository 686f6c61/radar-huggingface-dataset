# eainx/dynamicdex9-act

## Resumen

DynamicDex-9 ACT es una política de control robótico basada en la arquitectura ACT (Action Chunking with Transformers) desarrollada por el usuario eainx. El modelo resuelve tareas de manipulación diestra dinámica en simulación MuJoCo, concretamente sobre el benchmark DynamicDex, que combina un brazo Franka FR3 (uno o dos) con una mano diestra Inspire RH56DFX. Se trata de un único modelo multi-tarea entrenado de forma conjunta sobre nueve tareas del benchmark, excluyendo `bowling-ball-return`.

El modelo es relevante por su enfoque de política única sin condicionamiento por lenguaje: la tarea se infiere directamente de las imágenes de entrada, lo que simplifica el despliegue en entornos donde la instrucción explícita no está disponible. Está entrenado desde cero con un backbone ResNet-18 y un objetivo VAE, con un total de 51.709.594 parámetros y un tamaño de repositorio de 0,2 GB.

El checkpoint publicado corresponde al paso 350.000 de entrenamiento. Es importante señalar que el autor no ha publicado tasas de éxito ni resultados de evaluación en el benchmark, por lo que el rendimiento real del modelo no está validado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet-18 y objetivo VAE |
| Parametros totales | 51.709.594 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa observaciones de 26 joints y 3 cámaras RGB) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la política ACT de LeRobot (`policy.type=act`), una arquitectura transformer diseñada para imitación robótica que predice secuencias de acciones (action chunks) en lugar de acciones individuales. El backbone visual es una ResNet-18 inicializada con pesos de ImageNet y entrenada desde cero, con un objetivo VAE que modela la variabilidad de las demostraciones. El chunk de acciones es de 100 pasos, lo que equivale a 2 segundos a 50 Hz.

El entrenamiento se realizó con el framework LeRobot en el commit `56d1c5b18`, con batch de 8 y 350.000 pasos, lo que supone 2.800.000 muestras y aproximadamente 3,0 épocas sobre el dataset. El optimizador es el preset ACT de LeRobot (AdamW, learning rate 1e-5, backbone lr 1e-5, weight decay 1e-4). Los datos de entrenamiento consisten en 2.700 demostraciones scriptadas (300 por tarea), con 929.443 frames a 50 Hz. La observación incluye 26 posiciones de joints y tres cámaras RGB a 180x320 (`cam_ego`, `cam_wrist_left`, `cam_wrist_right`; `cam_third` no se usa). La acción son 26 objetivos absolutos de posición de joints con un layout bimanual fijo: `[0:7]` FR3 izquierdo, `[7:14]` FR3 derecho, `[14:20]` mano Inspire izquierda, `[20:26]` mano Inspire derecha. No hay condicionamiento por lenguaje: un solo modelo para las nueve tareas.

## Capacidades

- Manipulación diestra dinámica en simulación MuJoCo con brazo Franka FR3 e mano Inspire RH56DFX.
- Control bimanual: el layout de acciones es bimanual para todas las tareas; en tareas de un solo brazo, el brazo izquierdo permanece estático.
- Inferencia de tarea a partir de imágenes: no requiere instrucción textual ni identificador de tarea en la entrada.
- Predicción de chunks de acción de 100 pasos (2 s a 50 Hz) para control suave y consistente.
- Percepción multimodal: una cámara ego y dos cámaras de muñeca (izquierda y derecha).
- Ejecución de tareas dinámicas como rebote de balón, captura de críquet, redirección de hockey, recogida en cinta transportadora, entre otras.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- Sin capacidades multilingües.

## Casos de uso

- Investigación en imitación robótica multi-tarea: el modelo sirve como baseline único para nueve tareas de manipulación diestra dinámica, permitiendo evaluar la generalización de una política sin condicionamiento por lenguaje en el benchmark DynamicDex.
- Manipulación bimanual en simulación: útil para estudiar el control coordinado de dos brazos FR3 con manos diestras Inspire, por ejemplo en tareas de recogida y colocación con ambas manos.
- Tareas de captura dinámica: el modelo está entrenado para capturar objetos en movimiento (críquet, rebote de balón), lo que permite investigar políticas reactivas con chunks de acción cortos.
- Recogida en cinta transportadora: adecuado para simular entornos industriales donde el objeto se mueve y el robot debe sincronizar la recogida.
- Redirección de objetos (hockey): permite estudiar políticas de interacción rápida con objetos que se desplazan, con aplicación en robótica de manipulación dinámica.
- Manipulación con herramientas (pinzas para salchichas): caso de uso para investigar el control fino de manos diestras con útiles.
- Benchmarking de políticas ACT: el checkpoint permite reproducir experimentos y comparar variantes de ACT en un conjunto de tareas estandarizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo no ha sido evaluado y que las tasas de éxito en el benchmark no se reportan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos safetensors, el modelo es muy ligero y probablemente quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. Por tamaño, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente en términos de memoria, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí, dado el reducido número de parámetros, aunque no se especifica.
- Opciones de despliegue: LeRobot (`get_policy_class("act").from_pretrained("eainx/dynamicdex9-act")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de manipulación diestra dinámica con ACT en el benchmark DynamicDex.

## Limitaciones y advertencias

- No se han publicado tasas de éxito ni evaluación en el benchmark; el rendimiento real es desconocido.
- El modelo está entrenado exclusivamente en simulación MuJoCo; no se garantiza transferencia a robots físicos.
- Sin condicionamiento por lenguaje: la tarea se infiere de las imágenes, lo que puede provocar confusión en escenarios visualmente similares entre tareas.
- Excluye la tarea `bowling-ball-return` del benchmark; no cubre las nueve tareas originales completas.
- Requiere el layout bimanual fijo de 26 joints y las tres cámaras especificadas; no es flexible a otras configuraciones sin reentrenamiento.
- Posible riesgo de alucinación en el sentido de acciones incorrectas ante observaciones fuera de distribución; no hay datos de robustez.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una política de investigación sin garantías de seguridad en entornos reales.
- Sin soporte multilingüe ni capacidades de texto; no debe evaluarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/eainx/dynamicdex9-act
- LeRobot: https://github.com/huggingface/lerobot
- Dataset amr-tote-pick: https://huggingface.co/datasets/eainx/dynamicdex-amr-tote-pick
- Dataset basketball-bounce-pass: https://huggingface.co/datasets/eainx/dynamicdex-basketball-bounce-pass
- Dataset conveyor-pick: https://huggingface.co/datasets/eainx/dynamicdex-conveyor-pick
- Dataset cricket-catch: https://huggingface.co/datasets/eainx/dynamicdex-cricket-catch
- Dataset hockey-redirect: https://huggingface.co/datasets/eainx/dynamicdex-hockey-redirect
- Dataset hoist-jig: https://huggingface.co/datasets/eainx/dynamicdex-hoist-jig
- Dataset lazy-susan-pick: https://huggingface.co/datasets/eainx/dynamicdex-lazy-susan-pick
- Dataset sweep-ball: https://huggingface.co/datasets/eainx/dynamicdex-sweep-ball
- Dataset tongs-sausage: https://huggingface.co/datasets/eainx/dynamicdex-tongs-sausage
