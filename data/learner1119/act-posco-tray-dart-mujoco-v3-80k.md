# learner1119/act-posco-tray-dart-mujoco-v3-80k

## Resumen

act-posco-tray-dart-mujoco-v3-80k es una política de imitación para robótica manipulada, publicada por el usuario learner1119 en Hugging Face. No se trata de un modelo de lenguaje, sino de un checkpoint de ACT (Action Chunking Transformer) implementado con la clase `ACTPolicy` de lerobot 0.4.4, con tamaños por defecto y un backbone visual ResNet-18. El modelo aprende a ejecutar una tarea de manipulación bimanual de dos brazos sobre una mesa: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda.

El entrenamiento se realizó sobre el dataset `learner1119/posco_square_cylinder_tray_mp_dart_mujoco` (revisión v2.1, 100 episodios a 10 fps) en un entorno MuJoCo, con datos DART A que introducen entre dos y tres empujes fuera de la trayectoria por episodio para aumentar la robustez frente a perturbaciones. El modelo consume tres cámaras (cabeza y dos muñecas), un vector de estado de 57 articulaciones y una señal de tarea codificada como +1 o -1 en una dimensión concreta del estado normalizado, y produce objetivos absolutos de las 57 articulaciones a 10 Hz con un horizonte de acción (chunk) de 30 pasos.

Es relevante como ejemplo de política visuomotora entrenada con correcciones humanas simuladas (DART) para tareas de ensamblaje tipo POSCO, y como artefacto reproducible dentro del ecosistema lerobot. El repositorio ocupa 1,0 GB, no tiene descargas ni likes en el momento de la consulta y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), `ACTPolicy` de lerobot 0.4.4, backbone ResNet-18 |
| Parametros totales | no disponible (tamaños por defecto de ACTPolicy, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de acción (chunk) = 30 pasos |
| Tipos de cuantizacion | no disponible; pesos en `model.pt` (torch.save) |
| Idiomas soportados | no aplica; el modelo no acepta lenguaje natural |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`) |
| Entrada visual | cam_head, cam_wrist_left, cam_wrist_right a 192 x 336 |
| Entrada de estado | 57 articulaciones; señal de tarea en `head_joint2` (índice 55) |
| Salida | 57 articulaciones, objetivos absolutos a 10 Hz |
| Frecuencia de control | 10 Hz |
| Pasos de entrenamiento | 80.000, batch 32, checkpoint cada 10.000 pasos |
| Optimizador | AdamW, lr 5e-5 |
| Semilla | 42 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT: un transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas. El backbone visual es ResNet-18, aplicado a tres cámaras redimensionadas a 192 x 336 píxeles. El estado de entrada son 57 articulaciones; la instrucción de tarea no se da en lenguaje, sino como un valor +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) inyectado en la posición 55 del estado normalizado (`head_joint2`), una articulación que no se mueve en los datos. El modelo emite objetivos absolutos para las 57 articulaciones a 10 Hz con un horizonte de 30 pasos.

El entrenamiento usó el dataset POSCO de tareas de bandeja (100 episodios, 10 fps) con datos DART A: entre dos y tres empujes fuera de la trayectoria por episodio, lo que introduce ruido de corrección y busca robustez ante desviaciones. Se realizaron 80.000 pasos con AdamW a 5e-5, batch 32 y semilla 42, guardando checkpoints cada 10.000 pasos. Se reservaron cuatro episodios de saggar y cuatro de cilindro para validación (`val_episodes` en cada checkpoint), y el error de acción se registra en `val_mse.json` en unidades normalizadas. El entrenamiento se ejecutó en una única NVIDIA B200 con el script `posco_act_train.py`. La construcción de la política se hace con `posco_act_common.make_act_policy` o `make_dp_policy`.

## Capacidades

- Manipulación bimanual de precisión: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda.
- Control visuomotor a partir de tres cámaras (cabeza y dos muñecas) con resolución de entrada 192 x 336.
- Predicción de chunks de acción de 30 pasos a 10 Hz, con salida de 57 articulaciones en objetivos absolutos.
- Selección de tarea mediante una señal escalar (+1 / -1) en el estado normalizado, sin instrucciones en lenguaje natural.
- Robustez parcial frente a perturbaciones gracias al entrenamiento con datos DART (empujes fuera de trayectoria).
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento; es una política motora, no un modelo generativo de texto.

## Casos de uso

- Automatización de ensamblaje en línea de producción: el modelo ejecuta la secuencia de recogida y colocación de piezas (saggar y cilindro) en bandejas designadas, adecuado porque fue entrenado exactamente sobre esa tarea en MuJoCo a 10 Hz.
- Investigación en imitación bimanual: sirve como línea base reproducible de ACT con lerobot 0.4.4 para comparar variantes de chunk, backbone o datos de corrección.
- Estudio de robustez con DART: permite evaluar cómo los empujes fuera de trayectoria durante la recogida de datos afectan a la tasa de éxito en validación, usando los episodios reservados y `val_mse.json`.
- Simulación a realidad (sim-to-real) como paso previo: al estar entrenado en MuJoCo, puede servir de punto de partida para fine-tuning con datos reales del mismo montaje POSCO.
- Evaluación de políticas condicionadas por tarea sin lenguaje: útil para comparar la señal escalar (+1/-1) frente a condicionamiento por lenguaje en tareas de dos variantes.
- Docencia y prototipado en robótica: el checkpoint de 1,0 GB y el script de entrenamiento permiten reproducir el pipeline completo en un solo nodo con GPU de datacenter.
- Pruebas de integración en stacks lerobot: validar la carga de `model.pt` mediante `make_act_policy` y el bucle de inferencia a 10 Hz en un entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a una política motora. El único dato de rendimiento es el error de acción en validación (`val_mse.json`) sobre ocho episodios reservados (cuatro de saggar y cuatro de cilindro), en unidades normalizadas, pero su valor numérico no se incluye en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1,0 GB y la política usa ResNet-18 con tamaños por defecto de ACT, por lo que la inferencia es ligera y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores; no se ha publicado una medición oficial.
- Opciones de despliegue: carga mediante lerobot 0.4.4 (`posco_act_common.make_act_policy`), ejecución en MuJoCo para simulación; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el bucle de control opera a 10 Hz, lo que fija un presupuesto de 100 ms por paso de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-tray-dart-mujoco-v3-80k | ACT (lerobot 0.4.4) | no disponible | chunk 30, 10 Hz | no disponible | Hugging Face, 0 descargas |
| Políticas ACT por defecto de lerobot | ACT | no disponible | configurable | según lerobot | Repositorio lerobot |
| Diffusion Policy (`make_dp_policy`) | Diffusion Policy | no disponible | configurable | según implementación | Disponible en el mismo script |
| Otros checkpoints POSCO del mismo autor | no disponible | no disponible | no disponible | no disponible | no verificados |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo ejecuta las dos variantes de la tarea POSCO de bandeja; no generaliza a otras tareas, objetos o disposiciones sin reentrenamiento.
- Sin condicionamiento por lenguaje: la tarea se selecciona con un escalar +1/-1 en una articulación concreta; no admite instrucciones en texto ni composición de tareas.
- Entrenado en simulación (MuJoCo): el rendimiento en un robot real no está validado y requerirá ajuste de dominio.
- Sesgos de los datos: 100 episodios a 10 fps con DART A; la distribución de perturbaciones y posiciones iniciales está acotada y puede no cubrir variaciones reales.
- Riesgo de fallo silencioso: al predecir objetivos absolutos de 57 articulaciones, errores de normalización (`stats`) o de orden de articulaciones pueden producir movimientos incorrectos sin aviso.
- Licencia no declarada: no se especifican condiciones de uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Repositorio sin tracción: cero descargas y cero likes en la fecha de consulta, sin revisión comunitaria ni resultados de éxito publicados.
- Dependencia de versión: requiere lerobot 0.4.4 y las funciones `posco_act_common`; cambios de API pueden romper la carga del checkpoint.
- Sin datos de benchmarks ni de latencia real: no es posible estimar la tasa de éxito en producción a partir de la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-tray-dart-mujoco-v3-80k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_mujoco
- Repositorio lerobot: https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
