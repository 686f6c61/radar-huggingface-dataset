# learner1119/dp-posco-tray-mujoco-v3-100k

## Resumen

dp-posco-tray-mujoco-v3-100k es una política de imitación basada en Diffusion Policy, entrenada con la implementación DiffusionPolicy de LeRobot 0.4.4 (tamaños por defecto, backbone visual ResNet-18), para tareas de manipulación robótica bimanual sobre una bandeja. El autor es el usuario de Hugging Face learner1119 y el modelo resuelve la tarea POSCO tray: la mano derecha coloca el saggar cuadrado en la bandeja derecha y la mano izquierda coloca el cilindro gris en la bandeja izquierda.

El modelo no es un LLM ni un modelo de lenguaje: es un checkpoint de política (policy) para control robótico, entrenado sobre datos de planificación de movimiento (MP) del dataset `learner1119/posco_square_cylinder_tray_mp_mujoco` (revisión v2.1, 100 episodios a 10 fps). Predice las 57 articulaciones del robot como objetivos absolutos a 10 Hz a partir de tres cámaras y el estado articular.

Es relevante como ejemplo reproducible de entrenamiento de Diffusion Policy con LeRobot sobre hardware de gama alta (una NVIDIA B200), con checkpoints cada 10.000 pasos y métricas de validación en episodios retenidos. Su utilidad práctica está acotada al entorno y robot concretos del dataset; no es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (DDPM/DDIM) con backbone visual ResNet-18, implementación LeRobot 0.4.4 DiffusionPolicy, tamaños por defecto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de acciones de 32 pasos |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `model.pt` en fp32 presumiblemente) |
| Idiomas soportados | no aplica (el modelo no acepta lenguaje; la tarea se codifica como +1 o -1 en la dimensión 55 del estado normalizado) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model` state_dict, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

Diffusion Policy condicional: un modelo de difusión que genera secuencias de acciones (chunks) de horizonte 32, muestreadas con 10 pasos DDIM. La observación combina tres cámaras (cam_head, cam_wrist_left, cam_wrist_right) redimensionadas a 192 x 336, procesadas por un ResNet-18, y un vector de estado con las 57 articulaciones. La tarea se inyecta como una etiqueta escalar (+1 para saggar cuadrado con mano derecha, -1 para cilindro con mano izquierda) en la dimensión 55 del estado normalizado (`head_joint2`), una articulación que nunca se mueve en los datos; el modelo no procesa lenguaje.

Entrenamiento: 100.000 pasos, batch 32, optimizador AdamW con learning rate 1e-4, warm-up y decaimiento coseno, semilla 42, sobre una NVIDIA B200 usando `posco_act_train.py`. Dataset de 100 episodios a 10 fps de planificación de movimiento. Se guarda un checkpoint cada 10.000 pasos y se reservan 4 episodios de saggar cuadrado y 4 de cilindro para validación (`val_episodes`), con el error de acción en unidades normalizadas registrado en `val_mse.json`. La política se reconstruye con `posco_act_common.make_act_policy` / `make_dp_policy`.

## Capacidades

- Generación de trayectorias de acción para 57 articulaciones como objetivos absolutos a 10 Hz.
- Condicionamiento multimodal: tres vistas de cámara más estado articular completo.
- Diferenciación de dos subtareas mediante etiqueta escalar en el estado (no lenguaje).
- Predicción en chunks de 32 pasos con muestreo DDIM de 10 pasos.
- Ejecución bimanual coordinada en el entorno POSCO tray.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en imitación robótica: reproducir el pipeline completo de Diffusion Policy con LeRobot 0.4.4 sobre un dataset propio, usando los checkpoints intermedios para estudiar la curva de convergencia.
- Benchmark de políticas de difusión: comparar el error de acción normalizado (`val_mse.json`) frente a otras arquitecturas (ACT, VQ-BeT) sobre los mismos episodios retenidos.
- Manipulación bimanual en laboratorio: desplegar la política en el robot POSCO para las tareas de colocación de saggar cuadrado y cilindro gris en sus bandejas respectivas.
- Ajuste fino sobre nuevos datasets: reutilizar el checkpoint como inicialización para variantes de la tarea con `posco_act_train.py`, aprovechando la normalización guardada en `stats`.
- Validación de infraestructura de entrenamiento: usar la configuración (B200, batch 32, 100k pasos) como referencia de coste y tiempos para proyectos de robótica.
- Docencia y divulgación: ejemplo didáctico de condicionamiento por etiqueta escalar en lugar de lenguaje para tareas discretas en políticas de difusión.
- Análisis de robustez visual: evaluar cómo afectan las tres cámaras (cabeza y dos muñecas) a la precisión en episodios de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es el error de acción en unidades normalizadas sobre 8 episodios retenidos, almacenado en `val_mse.json` dentro de cada checkpoint, sin valores numéricos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 4,4 GB e incluye múltiples checkpoints, por lo que un único checkpoint es sustancialmente menor. Con backbone ResNet-18 y horizonte 32, es probable que quepa en GPUs consumer de 8-12 GB, aunque no se confirma.
- GPU de entrenamiento documentada: NVIDIA B200 (una unidad).
- GPU recomendadas para inferencia: cualquier GPU CUDA con al menos 8 GB de VRAM; RTX 3060/4060 en adelante.
- Despliegue: carga directa con PyTorch mediante `posco_act_common.make_dp_policy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas de robótica).
- Latencia y throughput: no disponibles; a 10 Hz de control, el presupuesto por paso es de 100 ms, holgado para un ResNet-18 con 10 pasos DDIM en GPU moderna.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-tray-mujoco-v3-100k | Diffusion Policy (LeRobot) | no disponible | 32 pasos de acción | no disponible | Hugging Face |
| ACT (Action Chunking Transformer) | Transformer de imitación | no disponible | chunk configurable | MIT (repo original) | GitHub / LeRobot |
| VQ-BeT | Transformer discretizado | no disponible | chunk configurable | MIT (repo original) | GitHub |
| Diffusion Policy original (Chi et al.) | Difusión | no disponible | 16 pasos típico | MIT (repo original) | GitHub |

La comparación cuantitativa con estas alternativas no está disponible en la información proporcionada; solo se conocen la arquitectura y la configuración de entrenamiento del modelo descrito.

## Limitaciones y advertencias

- El modelo no acepta lenguaje: la tarea se selecciona con un escalar (+1/-1) en una dimensión concreta del estado, lo que limita su generalización a tareas nuevas.
- Entrenado exclusivamente sobre 100 episodios de planificación de movimiento a 10 fps; la diversidad de datos es reducida y el riesgo de sobreajuste al entorno es alto.
- Depende de la configuración exacta de cámaras (resolución 192 x 336, posiciones cabeza y muñecas) y del robot de 57 articulaciones; no es transferible sin recalibración.
- No se especifica licencia, por lo que el uso comercial queda sin autorización explícita.
- No hay métricas absolutas publicadas (solo error normalizado en `val_mse.json`), lo que dificulta evaluar su rendimiento real.
- Riesgo de fallo en episodios fuera de distribución (objetos distintos, iluminación, posiciones iniciales no vistas).
- El repo incluye múltiples checkpoints (4,4 GB en total); es necesario seleccionar el adecuado y cargar `stats` para la normalización correcta.
- Sin soporte documentado de cuantización ni de despliegue en entornos de producción estándar de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/dp-posco-tray-mujoco-v3-100k
- Dataset: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_mujoco
- LeRobot (librería): https://github.com/huggingface/lerobot
- Paper Diffusion Policy: https://arxiv.org/abs/2303.04137
- Repositorio original Diffusion Policy: https://github.com/real-stanford/diffusion_policy
