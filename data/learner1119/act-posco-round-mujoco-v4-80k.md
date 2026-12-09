# learner1119/act-posco-round-mujoco-v4-80k

## Resumen

`act-posco-round-mujoco-v4-80k` es un checkpoint de política de imitación basada en ACT (Action Chunking with Transformers), entrenado con la implementación `lerobot 0.4.4` (ACTPolicy con tamaños por defecto y backbone ResNet-18) sobre tareas de manipulación robótica bimanual con bandejas del entorno POSCO. El autor es el usuario de Hugging Face `learner1119`. El modelo no es un modelo de lenguaje: es un controlador visuomotor que mapea tres cámaras y el estado de 57 articulaciones a objetivos absolutos de articulación a 10 Hz.

Resuelve una tarea concreta y acotada: colocar un saggar cuadrado con la mano derecha en la bandeja derecha y un saggar redondo (cuenco pequeño) con la mano izquierda en la bandeja izquierda. La tarea se selecciona mediante un único valor en la entrada de estado normalizada (índice 55, `head_joint2`), con +1 para la tarea cuadrada y -1 para la redonda; el modelo no acepta instrucciones en lenguaje natural.

Es relevante como ejemplo de pipeline de entrenamiento de políticas de imitación con datos de planificación de movimiento (MP) generados en MuJoCo, con checkpoints cada 10 000 pasos y evaluación sobre episodios reservados. El repositorio ocupa 0,6 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), `lerobot 0.4.4` ACTPolicy, tamaños por defecto, backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, formato PyTorch) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje; no acepta instrucciones textuales) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`) |
| Entradas | `cam_head`, `cam_wrist_left`, `cam_wrist_right` redimensionadas a 192 x 336; 57 articulaciones como estado |
| Salidas | 57 articulaciones, objetivos absolutos a 10 Hz |
| Frecuencia de control | 10 Hz |
| Checkpoints | cada 10 000 pasos hasta 80 000 (`checkpoint-<step>/model.pt`) |
| Hardware de entrenamiento | 1x NVIDIA B200 |
| Script de entrenamiento | `posco_act_train.py` |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la receta ACT: un transformer que predice un chunk de 30 acciones futuras a partir de observaciones visuales y de estado, con un backbone ResNet-18 para las tres cámaras (cabeza y dos muñecas) y codificación del estado articular. La construcción de la política se realiza con `posco_act_common.make_act_policy` / `make_dp_policy`, lo que sugiere compatibilidad con una variante de diffusion policy en el mismo código base. El chunk de 30 acciones a 10 Hz cubre 3 segundos de trayectoria por inferencia.

El entrenamiento usó 80 000 pasos con batch 32, optimizador AdamW con learning rate 5e-5 y semilla 42. Los datos provienen del dataset `learner1119/posco_square_round_tray_mp_mujoco` (revisión `v2.1`/main): 150 episodios, 75 por tarea, con objetos distribuidos sobre una rejilla de 5 x 5, capturados a 10 fps y generados mediante planificación de movimiento en MuJoCo (sin teleoperación humana). La selección de tarea se codifica como +1/-1 en la dimensión 55 del estado normalizado, una articulación (`head_joint2`) que no se mueve en los datos; no hay condicionamiento por lenguaje. La evaluación se hace sobre 4 episodios cuadrados y 4 redondos reservados, con el error de acción en unidades normalizadas registrado en `val_mse.json`.

## Capacidades

- Control visuomotor bimanual: genera objetivos absolutos para 57 articulaciones a partir de tres vistas de cámara y el estado articular.
- Ejecución de dos tareas discretas: colocación del saggar cuadrado con la mano derecha y del saggar redondo con la mano izquierda, seleccionables mediante el valor +1/-1 en el índice 55 del estado.
- Predicción de chunks de acción de 30 pasos (3 segundos a 10 Hz), lo que reduce la frecuencia efectiva de inferencia.
- Generalización limitada a la distribución del dataset: objetos sobre rejilla 5 x 5 en el entorno MuJoCo de POSCO.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni generación de texto.

## Casos de uso

- Evaluación de recetas ACT en manipulación bimanual: sirve como referencia reproducible (semilla 42, hiperparámetros documentados) para comparar variantes de ACT frente a diffusion policy en las mismas tareas.
- Generación de datos sintéticos con planificación de movimiento: el pipeline MuJoCo + MP permite escalar episodios sobre la rejilla 5 x 5 sin teleoperación, útil para estudiar el efecto del volumen de datos en el error de acción.
- Pruebas de selección de tarea por estado: el esquema +1/-1 en una articulación fija es un caso de estudio de condicionamiento sin lenguaje, aplicable a entornos con tareas discretas y sin instrucciones textuales.
- Benchmark de infraestructura de entrenamiento: al documentarse el uso de una B200 y 80 000 pasos, permite estimar coste y throughput de ACTPolicy en hardware de datacenter.
- Validación de despliegue en simulación: el checkpoint puede cargarse con `make_act_policy` para reproducir las trayectorias y medir el MSE en los episodios reservados antes de transferir a un robot real.
- Estudio de chunking en control: con chunk 30 a 10 Hz se puede analizar el compromiso entre latencia de inferencia y suavidad de trayectoria en tareas de pick-and-place con dos brazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El único dato de evaluación es `val_mse.json`, que contiene el error de acción en unidades normalizadas sobre 4 episodios cuadrados y 4 redondos reservados; su valor no se incluye en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 0,6 GB, por lo que el checkpoint completo cabe holgadamente en GPUs de consumo con 8 GB o más, asumiendo inferencia en fp32 sin cuantización.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB de VRAM para las tres cámaras a 192 x 336 y el backbone ResNet-18; el entrenamiento documentado usó una NVIDIA B200.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 en adelante, aunque no se ha verificado en la información disponible.
- Opciones de despliegue: carga directa en PyTorch mediante `posco_act_common.make_act_policy` / `make_dp_policy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles; a 10 Hz el control exige inferencia por debajo de 100 ms por chunk de 30 acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-round-mujoco-v4-80k | no disponible | chunk 30 a 10 Hz | 3 cámaras + 57 articulaciones | no disponible | Hugging Face, 0 descargas |
| ACT original (Zhao et al., 2023) | no disponible | chunk configurable | cámaras + estado | código abierto (repositorio original) | público |
| Diffusion Policy (Chi et al., 2023) | no disponible | horizonte configurable | cámaras + estado | código abierto | público |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Específico de tarea y entorno: solo cubre las dos tareas de bandeja POSCO en MuJoCo con objetos sobre rejilla 5 x 5; no generaliza a otras tareas, objetos ni disposiciones.
- Sin condicionamiento por lenguaje: la tarea se selecciona con un valor fijo en el índice 55 del estado; no admite instrucciones textuales ni cambios dinámicos de objetivo.
- Datos sintéticos de planificación de movimiento: al no haber teleoperación humana, la política puede reproducir sesgos del planificador y fallar ante perturbaciones no modeladas.
- Riesgo de sobreajuste a la distribución: 150 episodios y 80 000 pasos con batch 32; la validación se limita a 8 episodios reservados, una muestra pequeña.
- Licencia no especificada: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Sin métricas publicadas de éxito en tarea: solo se documenta el MSE de acción normalizado, insuficiente para garantizar robustez en un robot real.
- Repositorio sin descargas ni validación de la comunidad: no hay evidencia externa de reproducibilidad.
- El formato `model.pt` requiere el código `posco_act_common` y `lerobot 0.4.4` para cargarse; no es un formato estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-round-mujoco-v4-80k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_mujoco
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- ACT original (paper): https://arxiv.org/abs/2304.13705
- Diffusion Policy (paper): https://arxiv.org/abs/2303.04137
