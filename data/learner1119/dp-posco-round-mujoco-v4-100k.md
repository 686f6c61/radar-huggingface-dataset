# learner1119/dp-posco-round-mujoco-v4-100k

## Resumen

dp-posco-round-mujoco-v4-100k es un modelo de política de difusión (Diffusion Policy) para control robótico de manipulación bimanual, entrenado sobre tareas de bandeja del entorno POSCO. Lo desarrolla el usuario learner1119 y se publica como checkpoint de entrenamiento dentro del ecosistema LeRobot 0.4.4. No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones visuales y proprioceptivas a acciones articulares absolutas a 10 Hz.

El modelo resuelve una tarea concreta de pick-and-place bimanual: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un saggar redondo (cuenco pequeño) en la bandeja izquierda. La tarea se codifica mediante un valor +1 o -1 inyectado en la dimensión 55 del vector de estado normalizado, ya que el modelo no acepta instrucciones en lenguaje natural.

Técnicamente emplea la implementación DiffusionPolicy de LeRobot con tamaños por defecto y backbone ResNet-18, horizonte de 32 pasos y muestreo DDIM de 10 pasos. Se entrenó durante 100.000 pasos sobre 150 episodios de datos de planificación de movimiento en MuJoCo, con checkpoints cada 10.000 pasos. Su interés es acotado: sirve como referencia reproducible de un pipeline de imitación bimanual, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4 DiffusionPolicy, tamaños por defecto, backbone ResNet-18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos de acción |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, `model.pt`) |
| Idiomas soportados | no aplica (modelo de control robótico sin entrada de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

La política sigue el esquema Diffusion Policy: un modelo generativo de difusión que predice secuencias de acciones (chunks) condicionado por observaciones. La entrada combina tres cámaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`) redimensionadas a 192 x 336 píxeles y un vector de estado de 57 articulaciones. La salida son las 57 articulaciones como objetivos absolutos a 10 Hz, con horizonte de 32 y 10 pasos de muestreo DDIM en inferencia. El backbone visual es ResNet-18 con los tamaños por defecto de LeRobot.

El entrenamiento usó el dataset `learner1119/posco_square_round_tray_mp_mujoco` (revisión v2.1 / main), con 150 episodios (75 por tarea, objetos distribuidos en una rejilla de 5 x 5) a 10 fps, generados mediante planificación de movimiento en MuJoCo. Se entrenó con AdamW a 1e-4 con warm-up y decaimiento coseno, batch 32, semilla 42 y 100.000 pasos, guardando checkpoint cada 10.000. La tarea se inyecta como +1 (saggar cuadrado, mano derecha) o -1 (saggar redondo, mano izquierda) en la dimensión 55 del estado normalizado de `head_joint2`, articulación que no se mueve en los datos. Se reservaron 4 episodios por tarea para validación y el error de acción se reporta en `val_mse.json` en unidades normalizadas.

## Capacidades

- Generación de trayectorias de acción articular (57 articulaciones) a 10 Hz para control bimanual.
- Percepción visual multimodal a partir de tres cámaras (cabeza y dos muñecas).
- Condicionamiento de tarea binario mediante un valor +1/-1 en la dimensión 55 del estado, sin entrada de lenguaje.
- Ejecución de dos tareas de pick-and-place: saggar cuadrado a bandeja derecha y saggar redondo a bandeja izquierda.
- Predicción de chunks de acción con horizonte 32 y muestreo DDIM de 10 pasos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Investigación en imitación bimanual: servir como baseline reproducible de Diffusion Policy con configuración documentada (semilla, pasos, batch) para comparar variantes de arquitectura o datos.
- Evaluación de pipelines LeRobot: cargar el checkpoint con `posco_act_common.make_dp_policy` para validar el flujo de entrenamiento e inferencia de la versión 0.4.4.
- Generación de datos sintéticos de manipulación: usar las trayectorias predichas como referencia para aumentar datasets de planificación de movimiento en MuJoCo.
- Estudio de condicionamiento de tarea: analizar cómo un único escalar en la dimensión 55 del estado modula el comportamiento bimanual sin entrada lingüística.
- Benchmark de error de acción: emplear `val_mse.json` sobre los episodios reservados como métrica de referencia para nuevos checkpoints del mismo dataset.
- Prototipado de control a 10 Hz: integrar la política en un bucle de control simulado para medir latencia y estabilidad de los chunks de acción.
- Docencia en robótica de imitación: ejemplo completo de extremo a extremo con datos, entrenamiento, validación y formato de checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El único dato de rendimiento es el error de acción en validación (`val_mse.json`), expresado en unidades normalizadas sobre 4 episodios por tarea, sin valores numéricos concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 4,4 GB e incluye múltiples checkpoints, por lo que el checkpoint individual es menor.
- GPU de entrenamiento documentada: una NVIDIA B200.
- GPU recomendadas para inferencia: cualquier GPU con soporte CUDA suficiente para ResNet-18 y el proceso de difusión; no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente sí para un checkpoint individual, aunque no se confirma en la información disponible.
- Opciones de despliegue: carga mediante `torch.save` y las factorías `posco_act_common.make_act_policy` / `make_dp_policy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el control opera a 10 Hz con 10 pasos DDIM por chunk.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-round-mujoco-v4-100k | Diffusion Policy (LeRobot) | no disponible | horizonte 32 | no disponible | Hugging Face |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | configurable | código abierto (repo original) | Repositorio académico |
| ACT (Action Chunking Transformer) | Transformer de imitación | no disponible | chunk configurable | código abierto (LeRobot) | LeRobot |
| Otros checkpoints POSCO de learner1119 | Diffusion Policy / ACT | no disponible | variable | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea: solo ejecuta las dos tareas de bandeja POSCO descritas; no generaliza a otras tareas ni entornos.
- Sin entrada de lenguaje: el condicionamiento es un escalar +1/-1 en la dimensión 55 del estado, lo que limita la interfaz y la extensibilidad.
- Dependencia del entorno: entrenado con datos de planificación de movimiento en MuJoCo; el rendimiento en hardware real no está validado en la información disponible.
- Dataset pequeño: 150 episodios con objetos en una rejilla de 5 x 5; posible sobreajuste a posiciones y condiciones de la simulación.
- Validación limitada: solo 4 episodios por tarea en validación, lo que reduce la fiabilidad estadística del error reportado.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones fuera de distribución ante observaciones no vistas.
- Sesgos: no documentados; cabe esperar sesgos derivados de la distribución del dataset y de la física del simulador.
- Repositorio de 4,4 GB con múltiples checkpoints: requiere gestión de almacenamiento y selección explícita del checkpoint a desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/dp-posco-round-mujoco-v4-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_mujoco
- LeRobot (framework): https://github.com/huggingface/lerobot
- Diffusion Policy (paper original): https://arxiv.org/abs/2303.04137
- Diffusion Policy (repositorio original): https://github.com/real-stanford/diffusion_policy
