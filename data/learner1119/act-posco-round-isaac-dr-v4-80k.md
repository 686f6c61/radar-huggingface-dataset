# learner1119/act-posco-round-isaac-dr-v4-80k

## Resumen

`act-posco-round-isaac-dr-v4-80k` es una política de imitación (imitation learning) para robótica de manipulación, desarrollada por el usuario `learner1119` y publicada en Hugging Face. No se trata de un modelo de lenguaje, sino de un checkpoint de ACT (Action Chunking with Transformers) implementado sobre la librería LeRobot 0.4.4 con la clase `ACTPolicy` y un backbone visual ResNet-18. El modelo aprende a ejecutar dos tareas de bandeja sobre un escenario POSCO: la mano derecha deposita un saggar cuadrado en la bandeja derecha y la mano izquierda deposita un saggar redondo en la bandeja izquierda.

El modelo se ha entrenado sobre el dataset `learner1119/posco_square_round_tray_mp_isaac_dr` (revisión v2.1), compuesto por 150 episodios (75 por tarea) a 10 fps, con los objetos distribuidos sobre una rejilla de 5 x 5. Los datos se generan con movimientos MP (motion primitives) ejecutados bajo física PhysX en Isaac Sim y renderizados con domain randomization, lo que busca mejorar la transferencia a un entorno real. El entrenamiento se realizó durante 80.000 pasos con batch 32 y AdamW a 5e-5 sobre una única GPU NVIDIA B200.

Es relevante dentro del nicho de políticas robóticas de imitación porque documenta de forma explícita el pipeline de datos sintéticos con domain randomization y ofrece checkpoints intermedios cada 10.000 pasos, lo que facilita analizar la curva de aprendizaje y la robustez frente a variaciones visuales. No obstante, su alcance es muy acotado: dos tareas específicas, sin entrada de lenguaje, y con una licencia sin especificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4 `ACTPolicy`, backbone ResNet-18, tamaños por defecto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación, no modelo de lenguaje); chunk de acciones de 30 pasos |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` de PyTorch) |
| Idiomas soportados | no disponible (el modelo no recibe entrada de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model` state_dict, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

El modelo es una política ACT con tamaños por defecto y backbone visual ResNet-18, entrenada con la implementación `posco_act_common.make_act_policy` / `make_dp_policy` sobre LeRobot 0.4.4. Recibe tres cámaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`) redimensionadas a 192 x 336 y un vector de estado de 57 articulaciones. La tarea se codifica como +1 (saggar cuadrado, mano derecha) o -1 (saggar redondo, mano izquierda) en la entrada de estado normalizada de `head_joint2` (índice 55), una articulación que nunca se mueve en los datos; el modelo no acepta instrucciones en lenguaje natural. La salida son las 57 articulaciones como objetivos absolutos a 10 Hz, con un chunk de 30 pasos.

El entrenamiento usó AdamW con learning rate 5e-5, batch 32, semilla 42 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos en `checkpoint-<step>/model.pt`. Los datos provienen de 150 episodios (75 por tarea) generados con primitivas de movimiento ejecutadas bajo física PhysX en Isaac Sim y renderizadas con domain randomization, con objetos repartidos en una rejilla de 5 x 5. Se reservaron 4 episodios de saggar cuadrado y 4 de saggar redondo para validación (`val_episodes`), y `val_mse.json` recoge el error de acción en unidades normalizadas. Todo el entrenamiento se ejecutó en una NVIDIA B200 con el script `posco_act_train.py`.

## Capacidades

- Control de manipulación bimanual: genera objetivos absolutos para las 57 articulaciones a 10 Hz.
- Ejecución de dos tareas concretas de bandeja: colocación del saggar cuadrado en la bandeja derecha con la mano derecha y del saggar redondo en la bandeja izquierda con la mano izquierda.
- Percepción visual multi-cámara: integra vista de cabeza y de ambas muñecas a resolución 192 x 336.
- Selección de tarea mediante un valor escalar (+1 / -1) inyectado en el estado normalizado, no mediante lenguaje.
- Generación de secuencias de acción en chunks de 30 pasos, lo que reduce la frecuencia de replanificación.
- Robustez potencial a variaciones visuales gracias al domain randomization aplicado durante la generación de datos.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en imitation learning: sirve como referencia reproducible de un pipeline ACT completo (datos sintéticos con domain randomization, entrenamiento con LeRobot y evaluación con episodios reservados) para comparar curvas de aprendizaje entre checkpoints.
- Benchmark de sim-a-real: permite evaluar hasta qué punto el domain randomization en Isaac Sim mejora la transferencia de una política ACT a un robot físico con las mismas tareas POSCO.
- Automatización de tareas de bandeja en laboratorio: el modelo puede desplegarse en un brazo bimanual para depositar saggars cuadrados o redondos en la bandeja correspondiente, siempre que el entorno coincida con la distribución de entrenamiento.
- Estudio de chunking de acciones: el checkpoint con chunk 30 y salida a 10 Hz es útil para analizar el compromiso entre latencia de replanificación y suavidad de trayectoria en políticas de imitación.
- Base para fine-tuning en tareas similares: al incluir `stats` de normalización y la estructura `policy`/`tag_dim`, puede reutilizarse como inicialización para variantes de la misma celda de trabajo.
- Evaluación de robustez visual: los checkpoints cada 10.000 pasos permiten medir cómo evoluciona el error de acción en los 8 episodios de validación frente a cambios de iluminación, textura o posición de cámara.
- Docencia y prototipado en robótica: ejemplo compacto (repo de 0,2 GB) para enseñar el flujo completo de una política visuomotora con LeRobot sin necesidad de infraestructura de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje. El único dato de evaluación es `val_mse.json`, que recoge el error de acción en unidades normalizadas sobre 4 episodios de saggar cuadrado y 4 de saggar redondo reservados, pero sus valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 0,2 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer con al menos 4-6 GB, aunque la cifra exacta depende del backbone ResNet-18 y de los tamaños por defecto de ACT.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia basta una GPU consumer moderna (RTX 3060 en adelante) o incluso CPU para pruebas puntuales, aunque la latencia a 10 Hz exige GPU para cumplir el tiempo real.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX 30/40 o equivalente, dado el tamaño del repo.
- Opciones de despliegue: LeRobot 0.4.4 con `posco_act_common.make_act_policy` / `make_dp_policy`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la salida está pensada para 10 Hz con chunks de 30 acciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada. Cualitativamente, podría compararse con otras políticas ACT de LeRobot o con Diffusion Policy (mencionada en la model card a través de `make_dp_policy`), pero no hay cifras de parámetros, contexto ni benchmarks para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-round-isaac-dr-v4-80k | no disponible | no aplica (chunk 30) | solo `val_mse.json` | no disponible | Hugging Face |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |
| Diffusion Policy (`make_dp_policy`) | no disponible | no aplica | no disponible | no disponible | referenciada en la model card |

## Limitaciones y advertencias

- Alcance muy restringido: solo dos tareas de bandeja y un único escenario POSCO; no generaliza a otras tareas sin reentrenamiento.
- Sin entrada de lenguaje: la tarea se selecciona con un escalar +1/-1 en el estado normalizado, lo que limita la interfaz con sistemas de alto nivel.
- Dependencia de la distribución de entrenamiento: los objetos se distribuyen en una rejilla de 5 x 5 y los datos son sintéticos con domain randomization; el rendimiento en un robot real no está validado en la información disponible.
- Riesgo de sobreajuste a la apariencia de Isaac Sim pese al domain randomization; no se documentan pruebas sim-a-real.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sesgos conocidos: no documentados; al ser una política de imitación, hereda los sesgos de las primitivas de movimiento y del dataset sintético.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de estados vista en entrenamiento.
- Sin métricas públicas de éxito en tareas reales ni valores de `val_mse.json` en la información disponible.
- Solo se ha entrenado con semilla 42; no hay evidencia de estabilidad entre semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-round-isaac-dr-v4-80k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_isaac_dr
- LeRobot (librería base): https://github.com/huggingface/lerobot
- Isaac Sim (NVIDIA): https://developer.nvidia.com/isaac-sim
- Paper de ACT (Action Chunking with Transformers): no disponible en la información proporcionada
- Repositorio del código de entrenamiento (`posco_act_train.py`, `posco_act_common`): no disponible en la información proporcionada
