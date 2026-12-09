# learner1119/dp-posco-round-dart-mujoco-v4-100k

## Resumen

dp-posco-round-dart-mujoco-v4-100k es una política de imitación basada en Diffusion Policy, publicada por el usuario learner1119 en Hugging Face. No es un modelo de lenguaje: es un checkpoint de control robótico entrenado con LeRobot 0.4.4 (DiffusionPolicy con tamaños por defecto y backbone ResNet-18) para ejecutar tareas de manipulación bimanual sobre una bandeja en el entorno MuJoCo de POSCO. El modelo recibe tres cámaras (cabeza y dos muñecas) más el estado articular y emite consignas absolutas de 57 articulaciones a 10 Hz.

El problema que resuelve es la ejecución de dos tareas concretas de colocación: la mano derecha deposita un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un saggar redondo (cuenco pequeño) en la bandeja izquierda. La tarea se selecciona mediante un único valor escalar (+1 o -1) inyectado en la dimensión 55 del estado normalizado, correspondiente a head_joint2; el modelo no acepta instrucciones en lenguaje natural.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin licencia declarada, entrenado sobre 150 episodios de un dataset propio. Resulta útil como referencia de reproducción de Diffusion Policy en tareas bimanuales con aumento de datos DART, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4, tamaños por defecto) con codificador visual ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos de acción |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, `model.pt`) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model` como state_dict, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

La política sigue el esquema Diffusion Policy: un proceso de difusión condicionado por observaciones que genera chunks de acciones, con muestreo DDIM de 10 pasos y un horizonte de predicción de 32. La entrada visual son tres cámaras (cam_head, cam_wrist_left, cam_wrist_right) redimensionadas a 192 x 336 y procesadas por un ResNet-18; la entrada de estado son las 57 articulaciones. La salida son las 57 articulaciones como objetivos absolutos a 10 Hz. La selección de tarea se codifica como +1 (saggar cuadrado, mano derecha) o -1 (saggar redondo, mano izquierda) en la dimensión 55 del estado normalizado (head_joint2), articulación que no se mueve en los datos.

El entrenamiento usó el dataset `learner1119/posco_square_round_tray_mp_dart_mujoco` (revisión v2.1 / main), con 150 episodios (75 por tarea, objetos distribuidos sobre una rejilla de 5 x 5) a 10 fps y datos DART A con 2-3 empujones fuera de la trayectoria por episodio. Se ejecutaron 100.000 pasos con AdamW a 1e-4, warm-up y decaimiento coseno, batch de 32 y semilla 42, guardando un checkpoint cada 10.000 pasos. El entrenamiento se realizó en una NVIDIA B200 con el script `posco_act_train.py`. Se reservaron 4 episodios por tarea para validación, con el error de acción en unidades normalizadas registrado en `val_mse.json`.

## Capacidades

- Generación de secuencias de acción de 57 articulaciones a 10 Hz para control bimanual.
- Condicionamiento multimodal: tres vistas de cámara más estado articular completo.
- Selección de tarea mediante un escalar (+1/-1) en la dimensión 55 del estado; sin entrada de lenguaje.
- Colocación de objetos en bandejas: saggar cuadrado con mano derecha y saggar redondo con mano izquierda.
- Robustez parcial ante perturbaciones fuera de trayectoria gracias al aumento de datos DART (2-3 empujones por episodio).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües, de visión general, audio o modo de razonamiento.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: sirve como checkpoint de referencia para comparar configuraciones por defecto de LeRobot 0.4.4 en tareas bimanuales de bandeja.
- Evaluación de aumento de datos DART: permite medir el efecto de los empujones fuera de trayectoria comparando el error de validación en `val_mse.json` frente a entrenamientos sin DART.
- Investigación en manipulación bimanual: el esquema de condicionamiento por un único escalar en el estado es un caso de estudio para selección de tarea sin lenguaje.
- Pruebas de pipeline de simulación a robot: al emitir objetivos articulares absolutos a 10 Hz, se integra en bucles de control en MuJoCo para validar la interfaz de observación-acción.
- Benchmark interno de políticas de imitación: con 4 episodios retenidos por tarea, se usa como línea base en comparaciones de error de acción normalizado.
- Formación y docencia: ejemplo didáctico de entrenamiento de políticas de difusión con tres cámaras y estado articular de 57 dimensiones en una sola GPU B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es `val_mse.json`, que recoge el error de acción en unidades normalizadas sobre 4 episodios por tarea retenidos, pero su valor no se especifica en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,4 GB e incluye múltiples checkpoints cada 10.000 pasos.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia, una GPU con suficiente memoria para ResNet-18 más el proceso de difusión (una RTX 4090 o superior es un punto de partida razonable, sin dato confirmado).
- Cabe en GPU de consumo: probablemente sí en modelos con 16 GB o más, pero no hay medición publicada.
- Opciones de despliegue: carga directa con PyTorch reconstruyendo la política mediante `posco_act_common.make_act_policy` o `make_dp_policy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el control opera a 10 Hz con 10 pasos de muestreo DDIM, lo que fija un requisito de cómputo por paso de control, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-round-dart-mujoco-v4-100k | Diffusion Policy (LeRobot 0.4.4, ResNet-18) | no disponible | horizonte 32 | no disponible | Hugging Face, 0 descargas |
| Otros checkpoints de Diffusion Policy en LeRobot | Diffusion Policy | no disponible | variable | según autor | ecosistema LeRobot |
| Políticas ACT del mismo autor (`posco_act_common`) | ACT | no disponible | no disponible | no disponible | referenciadas en la model card |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea: solo ejecuta las dos colocaciones descritas; no generaliza a otras tareas ni objetos.
- Sin entrada de lenguaje: la tarea se selecciona con un escalar en la dimensión 55 del estado, lo que limita la interfaz y exige conocer el esquema exacto de observaciones.
- Entrenado sobre 150 episodios de un único dataset propio, con distribución de objetos limitada a una rejilla de 5 x 5.
- Riesgo de sobreajuste al entorno simulado de MuJoCo; no hay evidencia de transferencia a robot real.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución.
- Sin métricas de rendimiento publicadas más allá de `val_mse.json`, cuyo valor no se detalla.
- Repositorio de 4,4 GB con checkpoints redundantes; conviene descargar solo el checkpoint deseado.
- Sin garantías de mantenimiento: 0 descargas, 0 likes y autor único.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-round-dart-mujoco-v4-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_dart_mujoco
- LeRobot (framework): https://github.com/huggingface/lerobot
- Diffusion Policy (paper original): https://arxiv.org/abs/2303.04137
