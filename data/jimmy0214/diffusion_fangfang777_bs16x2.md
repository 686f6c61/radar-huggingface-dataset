# jimmy0214/diffusion_fangfang777_bs16x2

## Resumen

Diffusion Policy para la recogida de bloques de juguete es una política de imitación robótica entrenada con el algoritmo Diffusion Policy (implementación `diffusion` de LeRobot) sobre 855 demostraciones scriptadas del entorno `HCIS-ToyBlocksCollection-SingleArm-v0` en NVIDIA Isaac Sim 5.1. El modelo controla un brazo Franka Panda que debe recoger tres bloques (verde, azul y rojo) y depositarlos en una caja de almacenamiento. Lo desarrolla el usuario jimmy0214 y se publica bajo licencia Apache 2.0.

La arquitectura es una U-Net condicional 1-D con difusión DDPM, con un backbone visual ResNet18 preentrenado en ImageNet y un codificador independiente por cámara. El modelo tiene aproximadamente 278 M de parámetros (1,1 GB en safetensors) y consume dos cámaras RGB de 480×640 sin redimensionar, además de un vector de estado de 9 dimensiones. Predice 64 pasos de acción de los que ejecuta los 32 primeros antes de replanificar.

Es relevante como ejemplo reproducible de entrenamiento de Diffusion Policy en simulación con LeRobot, con configuración de entrenamiento, checkpoints y evaluaciones documentadas de forma transparente. No obstante, los resultados de éxito son bajos y el propio autor advierte que las muestras de evaluación son pequeñas, por lo que debe interpretarse como un caso de estudio más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy: U-Net condicional 1-D con DDPM, backbone visual ResNet18 |
| Parametros totales | Aproximadamente 278 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; horizonte de predicción de 64 pasos, 32 ejecutados antes de replanificar |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; no está condicionado por instrucciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de Diffusion Policy: una U-Net condicional 1-D que predice el ruido (epsilon prediction) sobre secuencias de acciones, con 100 pasos de difusión en entrenamiento, schedule `squaredcos_cap_v2` y clipping de muestras a ±1. La U-Net usa `down_dims=[512, 1024, 2048]`, kernel de tamaño 5, 8 grupos y modulación FiLM con embedding de paso de dimensión 128. La observación combina dos cámaras RGB (`front` y `wrist`, 480×640 sin recorte ni redimensionado) procesadas por un ResNet18 preentrenado en ImageNet con GroupNorm desactivado, spatial softmax de 32 keypoints y un codificador separado por cámara, más un vector de estado de 9 dimensiones y 2 pasos de observación. La salida es un vector de acción de 8 dimensiones (7 articulaciones del brazo más la pinza).

El entrenamiento se realizó sobre el dataset `fangfang777/toyblocks_wide_20261208_855`: 855 demostraciones scriptadas, 2.073.375 frames a 60 fps, con episodios de 2.425 frames cada uno. Se usaron 2 × RTX 3090 (24 GB) con paralelismo de datos vía `accelerate`, batch de 16 por GPU (32 efectivo), AdamW con learning rate 1e-4, cosine decay y 500 pasos de warm-up, durante 64.800 pasos (aproximadamente 1 época, unas 14,4 h), semilla 42 y sin aumentación de datos. Se guardaron 12 checkpoints cada 5.400 pasos. La pérdida final fue de aproximadamente 0,001, aunque sin split de validación, por lo que no informa sobre el éxito de la tarea.

## Capacidades

- Control robótico de manipulación: genera comandos de articulación y pinza para un brazo Franka Panda a partir de observaciones visuales y de estado.
- Política de imitación multimodal: integra dos vistas de cámara (frontal y de muñeca) con un estado proprioceptivo de 9 dimensiones.
- Predicción de secuencias de acción con horizonte de 64 pasos y ejecución de 32 antes de replanificar.
- Generalización limitada a posiciones iniciales de bloques dentro del rango muestreado en el dataset (aproximadamente x 3,21–3,60 m, y 0,66–1,00 m).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No está condicionado por lenguaje: las dos formulaciones de instrucción presentes en el dataset no se utilizan.
- No soporta otros idiomas ni modalidades distintas de imagen RGB y estado numérico.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible para estudiar el comportamiento de Diffusion Policy en tareas de manipulación con LeRobot, comparando checkpoints y configuraciones de difusión.
- Evaluación de pipelines de simulación: permite validar el flujo completo desde la recogida de datos en Isaac Sim hasta el despliegue y la evaluación con `rollout.py` y `eval/toy_blocks_collection_eval.py`.
- Estudio de sensibilidad a parámetros físicos: el desajuste documentado entre el damping de las demostraciones (10) y el de evaluación (4) lo convierte en un caso útil para analizar el impacto de la dinámica del simulador en el éxito de la política.
- Base para fine-tuning en tareas de pick-and-place: el checkpoint y la configuración pueden adaptarse a variantes del entorno con nuevos objetos o posiciones, reentrenando sobre datasets propios.
- Docencia y formación: ejemplo completo de entrenamiento multi-GPU con `accelerate`, seguimiento en Weights & Biases y gestión de checkpoints en un proyecto de robótica.
- Prototipado de políticas visuomotoras: útil para experimentar con backbones visuales (ResNet18) y esquemas de codificación por cámara antes de escalar a entornos reales.
- Análisis de robustez ante ruido de muestreo: la variabilidad entre ejecuciones con la misma semilla (posiciones iniciales idénticas en solo 1 de 20 episodios) permite estudiar la estabilidad de la evaluación.

## Benchmarks y rendimiento

Resultados de evaluación del checkpoint final (064800) con 20 episodios, semilla 42, damping 4 y `n_action_steps=32`. Un episodio se considera exitoso solo si los tres bloques acaban en la caja.

| Script de evaluacion | Episodios | Tres bloques | Verde | Azul | Rojo |
|---|---|---|---|---|---|
| `rollout.py` oficial | 20 | 5 | 19 | 14 | 5 |
| `rollout.py` con grabacion de video | 20 | 6 | 17 | 14 | 6 |

Barrido de todos los checkpoints con 5 episodios cada uno (versión con grabación, damping 4):

| Checkpoint | Tres bloques | Verde | Azul | Rojo |
|---|---|---|---|---|
| 005400 | 0 | 3 | 3 | 0 |
| 010800 | 0 | 1 | 0 | 0 |
| 016200 | 0 | 0 | 0 | 0 |
| 021600 | 0 | 3 | 1 | 0 |
| 027000 | 0 | 1 | 1 | 0 |
| 032400 | 0 | 0 | 0 | 0 |
| 037800 | 0 | 5 | 1 | 0 |
| 043200 | 0 | 4 | 0 | 0 |
| 048600 | 0 | 1 | 0 | 0 |
| 054000 | 0 | 4 | 3 | 0 |
| 059400 | 0 | 4 | 4 | 0 |
| 064800 | 0 | 5 | 4 | 0 |

El barrido de 5 episodios no reprodujo los éxitos del checkpoint 064800 con 20 episodios (0 de 5 frente a 5–6 de 20), por lo que los números por checkpoint son demasiado ruidosos para clasificarlos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó 2 × RTX 3090 de 24 GB con batch de 16 por GPU, y un batch de 32 por GPU agotó la memoria.
- GPU recomendadas: RTX 3090 (usada en entrenamiento), y por tamaño de pesos (1,1 GB) cabría en GPUs consumer con al menos 8 GB de VRAM, aunque no se documenta una estimación oficial.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 o superiores, dado el tamaño del checkpoint; sin confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-train`, `rollout.py`), con soporte de `accelerate` para multi-GPU; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, la familia Diffusion Policy (Cheng Chi et al., Universidad de Columbia) es el marco original en el que se basa esta implementación de LeRobot; otras políticas de imitación visuomotora como ACT o VQ-BeT son alternativas habituales en LeRobot, pero no se aportan cifras comparativas en la documentación disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Diffusion Policy (este modelo) | ~278 M | Horizonte de 64 pasos | Apache 2.0 | Hugging Face |
| Diffusion Policy original (Columbia) | No disponible | No disponible | No disponible | Repositorio público |
| Otras políticas LeRobot (ACT, VQ-BeT) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Tasa de éxito baja: solo 5–6 de 20 episodios completan los tres bloques; el bloque rojo es el que menos se coloca (5–6 de 20).
- Muestras de evaluación pequeñas (5 o 20 episodios, una sola semilla), por lo que diferencias de dos o tres episodios están dentro del ruido de muestreo.
- Desajuste físico entre entrenamiento y evaluación: las demostraciones se grabaron con damping articular 10 y la evaluación oficial usa damping 4, lo que puede degradar el rendimiento.
- Sin split de validación: la pérdida de entrenamiento (~0,001) no informa sobre el éxito de la tarea.
- Generalización limitada a las posiciones iniciales de bloques del dataset y a un único entorno simulado; no se documenta transferencia a robot real.
- No condicionado por lenguaje: las instrucciones del dataset no se utilizan, lo que impide controlar la tarea mediante texto.
- Sin cuantizaciones publicadas ni estimaciones oficiales de latencia o VRAM para inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de pesos preentrenados de ResNet18 en ImageNet, cuyos términos deben verificarse por separado.
- Repositorio de 40 GB con 12 checkpoints, lo que implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimmy0214/diffusion_fangfang777_bs16x2
- Dataset de entrenamiento: https://huggingface.co/datasets/fangfang777/toyblocks_wide_20261208_855
- Diffusion Policy (sitio oficial): https://diffusion-policy.cs.columbia.edu/
- LeRobot: no disponible en la información proporcionada
- NVIDIA Isaac Sim: no disponible en la información proporcionada
