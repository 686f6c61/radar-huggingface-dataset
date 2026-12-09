# learner1119/act-posco-round-isaac-v4-80k

## Resumen

`act-posco-round-isaac-v4-80k` es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) entrenado con la implementación `lerobot 0.4.4` (clase `ACTPolicy`, tamaños por defecto, backbone ResNet-18). Lo publica el usuario `learner1119` y está orientado a una tarea de manipulación muy concreta: el ensamblaje de bandejas POSCO, donde una mano robótica coloca un saggar cuadrado en la bandeja derecha y la otra coloca un saggar redondo en la bandeja izquierda.

El modelo no es un LLM ni un modelo de propósito general: es una política de imitación (behavior cloning) que mapea observaciones visuales y de estado articular a acciones de 57 articulaciones. Se entrenó sobre un dataset sintético (`learner1119/posco_square_round_tray_mp_isaac`, revisión `v2.1`/main) de 150 episodios generados con movimiento MP y física PhysX, con imágenes renderizadas en Isaac Sim. La tarea se codifica mediante un valor +1 o -1 inyectado en el estado normalizado de la articulación `head_joint2`, ya que el modelo no acepta instrucciones en lenguaje natural.

Es relevante como ejemplo de pipeline completo de entrenamiento de políticas robóticas con datos sintéticos y simulación física, y por su tamaño reducido (repo de 0,6 GB), que lo hace manejable para experimentación. Sin embargo, la información pública es mínima y no hay métricas absolutas de éxito en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), `lerobot 0.4.4` `ACTPolicy`, tamaños por defecto, backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; chunk de acciones de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `model.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se codifica con un escalar +1/-1) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`); checkpoints cada 10.000 pasos en `checkpoint-<step>/model.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT: un transformer que predice chunks de acciones (aquí de longitud 30) a partir de observaciones compuestas por tres cámaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`) redimensionadas a 192 x 336 píxeles y un vector de estado de 57 articulaciones. La tarea se indica mediante un valor +1 (saggar cuadrado, mano derecha) o -1 (saggar redondo, mano izquierda) en el estado normalizado de la articulación `head_joint2` (índice 55), que nunca se mueve en los datos. La salida son las 57 articulaciones como objetivos absolutos a 10 Hz.

El entrenamiento usó AdamW con learning rate 5e-5, semilla 42, 80.000 pasos y batch de 32, sobre una única NVIDIA B200, con el script `posco_act_train.py`. El dataset consta de 150 episodios (75 por tarea) con objetos distribuidos en una rejilla de 5 x 5, a 10 fps, generados con movimientos MP ejecutados con física PhysX e imágenes renderizadas en Isaac Sim. Se reservaron 4 episodios de saggar cuadrado y 4 de saggar redondo como validación (`val_episodes` en cada checkpoint), y `val_mse.json` recoge el error de acción en unidades normalizadas sobre esos episodios. No se documenta uso de RLHF, DPO ni aumentos de datos adicionales.

## Capacidades

- Generación de acciones de manipulación robótica: predice chunks de 30 pasos de las 57 articulaciones a 10 Hz.
- Percepción visual multi-cámara: consume tres vistas (cabeza y dos muñecas) a 192 x 336.
- Condicionamiento de tarea binario mediante un escalar en el estado (+1 saggar cuadrado, -1 saggar redondo).
- Ejecución de dos tareas concretas de colocación en bandejas (FFW SH5).
- No soporta tool calling, function calling ni agentes multi-paso.
- No soporta lenguaje natural ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades fuera de la política de control.

## Casos de uso

- Investigación en behavior cloning: servir como referencia reproducible de un pipeline ACT completo con datos sintéticos, útil para comparar curvas de entrenamiento y error de validación.
- Prototipado de manipulación bimanual en simulación: la política puede ejecutarse en Isaac Sim sobre las mismas escenas para validar la lógica de colocación antes de transferir a hardware.
- Generación de datos sintéticos: el dataset y los scripts asociados permiten estudiar cómo varía el error de acción al cambiar la distribución de objetos en la rejilla 5 x 5.
- Evaluación de robustez ante variaciones de cámara: al depender de tres vistas fijas, es un banco de pruebas para medir sensibilidad a cambios de calibración o iluminación.
- Formación y docencia: ejemplo didáctico de entrenamiento de una política con chunking de acciones y normalización de estados articulares.
- Integración en un stack LeRobot: el checkpoint se carga con `posco_act_common.make_act_policy` / `make_dp_policy`, lo que facilita incorporarlo a experimentos existentes del ecosistema.
- Baseline para comparar con políticas de difusión: al existir también `make_dp_policy`, puede usarse como referencia ACT frente a Diffusion Policy en las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es `val_mse.json`, que recoge el error de acción en unidades normalizadas sobre 8 episodios de validación (4 por tarea), pero no se proporcionan sus valores numéricos ni tasas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo completo ocupa 0,6 GB, por lo que el checkpoint cabe holgadamente en GPUs de consumo, pero el tamaño exacto del modelo no se documenta.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia basta una GPU con suficiente memoria para ResNet-18 y el transformer ACT, probablemente cualquier RTX con 8 GB o más.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, aunque no hay cifras oficiales.
- Opciones de despliegue: carga directa con PyTorch y LeRobot (`posco_act_common.make_act_policy`); no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la política opera a 10 Hz según el diseño del dataset.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-round-isaac-v4-80k | ACT (LeRobot) | no disponible | chunk 30 | no disponible | Hugging Face |
| ACT original (Zhao et al.) | ACT | no disponible | chunk configurable | código abierto (repo oficial) | Repo de investigación |
| Diffusion Policy (Chi et al.) | Política de difusión | no disponible | horizonte configurable | código abierto | Repo de investigación |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: solo ejecuta dos tareas de colocación de saggar en bandejas POSCO; no generaliza a otras tareas.
- No acepta instrucciones en lenguaje natural; la tarea se selecciona con un escalar +1/-1 en una articulación concreta.
- Entrenado exclusivamente con datos sintéticos de Isaac Sim; el gap sim-to-real no está documentado y puede degradar el rendimiento en hardware físico.
- Depende de una configuración fija de tres cámaras y de una rejilla de objetos 5 x 5; cambios en la disposición, iluminación o calibración pueden afectar al comportamiento.
- Riesgo de alucinación en el sentido de acciones no válidas o inseguras fuera de la distribución de entrenamiento; no hay mecanismos de seguridad documentados.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Sin descargas ni likes en el momento de la consulta, y sin pipeline declarado; la información de la model card es la única fuente disponible.
- Fecha de creación posterior a la actual (2026-12-09), lo que sugiere que el repositorio puede ser reciente o experimental.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-round-isaac-v4-80k
- Dataset: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_isaac (revisión `v2.1`/main)
- LeRobot (framework): https://github.com/huggingface/lerobot
- Isaac Sim (NVIDIA): https://developer.nvidia.com/isaac-sim
- No se han encontrado papers, blogs, repos de código ni demos adicionales en la información disponible.
