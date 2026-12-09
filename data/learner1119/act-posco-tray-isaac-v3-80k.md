# learner1119/act-posco-tray-isaac-v3-80k

## Resumen

act-posco-tray-isaac-v3-80k es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), en concreto la implementación ACTPolicy de lerobot 0.4.4 con tamaños por defecto y backbone ResNet-18. Lo publica el usuario learner1119 en Hugging Face y está entrenado para dos tareas concretas de manipulación sobre una bandeja POSCO: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda. No es un modelo de lenguaje: es un modelo de imitación que mapea tres cámaras y el estado articular a comandos de articulaciones absolutos.

El modelo se ha entrenado sobre el dataset `learner1119/posco_square_cylinder_tray_mp_isaac` (revisión v2.1, 100 episodios a 10 fps), generado a partir de movimientos MP ejecutados con física PhysX e imágenes renderizadas en Isaac Sim. La entrada son las cámaras cam_head, cam_wrist_left y cam_wrist_right redimensionadas a 192 x 336, más los 57 joints como estado; la tarea se codifica como +1 o -1 en la dimensión 55 del estado normalizado (head_joint2), que no se mueve en los datos. El modelo no acepta instrucciones en lenguaje natural.

El interés de esta ficha es acotado: se trata de un artefacto de investigación reproducible (semilla 42, 80.000 pasos, batch 32, checkpoint cada 10.000 pasos) para evaluar el pipeline ACT de lerobot en tareas de bandeja con dos brazos y objetos distintos. No hay información pública sobre licencia, idiomas ni pipeline declarado, y el repositorio ocupa 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), ACTPolicy de lerobot 0.4.4, tamaños por defecto, backbone ResNet-18 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos, salida a 10 Hz |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica; el modelo no acepta lenguaje natural |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model` state_dict, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

ACT es un transformer que predice un chunk de acciones futuras (aquí 30 pasos) a partir de observaciones visuales y de estado, con un backbone ResNet-18 para las tres cámaras. La entrada visual se redimensiona a 192 x 336 y el estado son los 57 joints del robot. La tarea se selecciona mediante un valor +1 o -1 en la dimensión 55 del estado normalizado (head_joint2), que permanece constante en los datos; no hay condicionamiento por lenguaje. La salida son los 57 joints como objetivos absolutos a 10 Hz.

El entrenamiento usó AdamW con learning rate 5e-5, batch 32, semilla 42 y 80.000 pasos, con checkpoint cada 10.000 pasos, sobre una única NVIDIA B200 mediante `posco_act_train.py`. El dataset de origen son 100 episodios a 10 fps de movimientos MP ejecutados con física PhysX e imágenes renderizadas en Isaac Sim. Se reservan 4 episodios de saggar cuadrado y 4 de cilindro como validación (`val_episodes` en cada checkpoint), y `val_mse.json` recoge el error de acción en unidades normalizadas sobre esos episodios.

## Capacidades

- Generación de comandos de articulación (57 joints) como objetivos absolutos a 10 Hz para control de robot.
- Predicción de chunks de 30 acciones, lo que reduce el error de compounding frente a políticas paso a paso.
- Percepción visual multi-cámara: cabeza y dos muñecas (cam_head, cam_wrist_left, cam_wrist_right).
- Ejecución de dos tareas discretas de colocación sobre bandeja: saggar cuadrado con mano derecha y cilindro gris con mano izquierda.
- Selección de tarea mediante señal escalar en la dimensión 55 del estado normalizado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta lenguaje natural ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico entrenado.

## Casos de uso

- Evaluación del pipeline ACT de lerobot: sirve como referencia reproducible (semilla y pasos documentados) para comparar configuraciones de ACTPolicy en tareas de bandeja con dos objetos.
- Pruebas de simulación a realidad en Isaac Sim: al estar entrenado con imágenes renderizadas y física PhysX, permite medir la brecha sim-to-real antes de desplegar en hardware.
- Benchmark de políticas de imitación: el error de validación en `val_mse.json` sobre 8 episodios retenidos permite comparar contra otros checkpoints del mismo entrenamiento (10k, 20k, etc.).
- Control bimanual con tareas asimétricas: la codificación +1/-1 en head_joint2 permite entrenar y evaluar una sola política para dos tareas distintas sin condicionamiento por lenguaje.
- Docencia y prototipado en robótica: el formato `model.pt` con `stats`, `chunk` y `policy` facilita cargar la política con `posco_act_common.make_act_policy` y reproducir la inferencia.
- Validación de infraestructura de entrenamiento: el uso de una B200 y de `posco_act_train.py` sirve para estimar tiempos y throughput de entrenamiento de ACT a 80.000 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible. El único dato de rendimiento es `val_mse.json`, que recoge el error de acción en unidades normalizadas sobre 4 episodios de saggar cuadrado y 4 de cilindro retenidos, pero su valor no se incluye en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,2 GB y el backbone es ResNet-18 con tamaños por defecto de ACTPolicy, por lo que la inferencia es ligera y cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con suficiente VRAM para ResNet-18 y el transformer de ACT; una RTX 4090 o superior es holgada. El entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, aunque no se aporta una cifra exacta de VRAM.
- Opciones de despliegue: carga directa con PyTorch mediante `posco_act_common.make_act_policy` / `make_dp_policy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la salida está pensada para 10 Hz (chunks de 30 acciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-tray-isaac-v3-80k | no disponible | chunk 30, 10 Hz | val_mse no publicado | no disponible | Hugging Face, 0 descargas |
| Otros checkpoints del mismo entrenamiento (10k, 20k, …) | no disponible | chunk 30, 10 Hz | val_mse por checkpoint | no disponible | mismos artefactos |
| Políticas ACT genéricas de lerobot | no disponible | configurable | no comparable sin mismo dataset | según lerobot | repositorio lerobot |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma tarea.

## Limitaciones y advertencias

- Modelo de imitación específico para dos tareas y un montaje concreto; no generaliza a otras tareas, objetos ni configuraciones de robot.
- No acepta lenguaje natural: la tarea se selecciona con un escalar fijo en la dimensión 55 del estado, lo que limita su reutilización.
- Entrenado sobre datos sintéticos (Isaac Sim, física PhysX); el rendimiento en el mundo real puede degradarse por la brecha sim-to-real.
- Solo 100 episodios a 10 fps, con 8 retenidos para validación; el riesgo de sobreajuste y de varianza alta en la evaluación es considerable.
- No hay información sobre sesgos; al operar sobre imágenes renderizadas, puede heredar sesgos del renderizador y de la distribución de escenas del dataset.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Licencia no disponible: no se puede asumir uso comercial sin confirmación del autor.
- Sin descargas ni likes y con pipeline no declarado; la reproducibilidad depende de scripts externos (`posco_act_train.py`, `posco_act_common`) que no se enlazan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-tray-isaac-v3-80k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_isaac
- Repositorio lerobot: no disponible en la información proporcionada
- Paper de ACT: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
