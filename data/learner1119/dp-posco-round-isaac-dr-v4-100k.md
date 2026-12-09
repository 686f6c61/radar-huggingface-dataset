# learner1119/dp-posco-round-isaac-dr-v4-100k

## Resumen

dp-posco-round-isaac-dr-v4-100k es una política de difusión (Diffusion Policy) para control robótico de manipulación bimanual, desarrollada por el usuario learner1119 y publicada en Hugging Face. El modelo aprende dos tareas concretas de bandeja sobre un entorno simulado: la mano derecha deposita un saggar cuadrado en la bandeja derecha y la mano izquierda deposita un saggar redondo (cuenco pequeño) en la bandeja izquierda. Está construido sobre la implementación DiffusionPolicy de lerobot 0.4.4 con tamaños por defecto y un backbone visual ResNet-18.

El modelo consume tres cámaras (cabeza y dos muñecas) redimensionadas a 192 x 336 píxeles y un vector de estado de 57 articulaciones, y produce objetivos absolutos de las 57 articulaciones a 10 Hz. La tarea se selecciona mediante un valor +1 o -1 inyectado en la dimensión 55 del estado normalizado (head_joint2), por lo que el modelo no procesa lenguaje ni instrucciones textuales. Se entrenó durante 100.000 pasos con batch 32 sobre un dataset sintético de 150 episodios generado en Isaac Sim con domain randomization y física PhysX.

Su relevancia es acotada pero técnica: sirve como referencia reproducible de un pipeline completo de imitación visual con datos sintéticos y aleatorización de dominio, y como baseline para tareas de bandeja bimanual en robótica de manipulación. No es un modelo de propósito general ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (lerobot 0.4.4 DiffusionPolicy, tamaños por defecto, backbone ResNet-18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos de acción |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` con `torch.save`) |
| Idiomas soportados | no aplica (modelo de control robótico sin entrada de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save`: `model` state_dict, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

La arquitectura es una Diffusion Policy estándar de lerobot 0.4.4 con tamaños por defecto, que combina un codificador visual ResNet-18 para cada una de las tres cámaras (cam_head, cam_wrist_left, cam_wrist_right) con un vector de estado de 57 articulaciones. El modelo genera trayectorias de acción mediante difusión, con un horizonte de predicción de 32 pasos y muestreo DDIM de 10 pasos. La salida son objetivos absolutos de las 57 articulaciones a 10 Hz. La tarea se codifica como +1 (saggar cuadrado, mano derecha) o -1 (saggar redondo, mano izquierda) en la dimensión 55 del estado normalizado (head_joint2), una articulación que nunca se mueve en los datos.

El entrenamiento se realizó durante 100.000 pasos con batch 32, optimizador AdamW con learning rate 1e-4, warm-up y decaimiento coseno, semilla 42, sobre una única NVIDIA B200. El dataset es `learner1119/posco_square_round_tray_mp_isaac_dr` (revisión v2.1 / main): 150 episodios (75 por tarea) con objetos distribuidos en una rejilla de 5 x 5, a 10 fps, generados con movimientos MP planos ejecutados con física PhysX e imágenes renderizadas en Isaac Sim con domain randomization. Se reservaron 4 episodios de cada tarea como validación (`val_episodes` en cada checkpoint) y se guarda un checkpoint cada 10.000 pasos. El error de acción en validación se reporta en `val_mse.json` en unidades normalizadas.

## Capacidades

- Control robótico bimanual de manipulación: genera objetivos articulares absolutos para 57 articulaciones a 10 Hz.
- Percepción visual multi-cámara: procesa tres vistas simultáneas (cabeza y dos muñecas) redimensionadas a 192 x 336.
- Selección de tarea mediante señal escalar (+1 / -1) en la dimensión 55 del estado normalizado.
- Generación de trayectorias por difusión con horizonte de 32 pasos y muestreo DDIM de 10 pasos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- No tiene capacidades multilingües: no procesa lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Investigación en imitación visual con datos sintéticos: el modelo sirve como referencia reproducible de un pipeline completo que va de Isaac Sim con domain randomization a una política de difusión entrenada con lerobot, útil para estudiar la transferencia sim-to-real.
- Baseline para tareas de bandeja bimanual: permite comparar nuevas arquitecturas o esquemas de aumento de datos contra una política de difusión estándar con ResNet-18 y horizonte 32 en las mismas dos tareas.
- Evaluación de robustez ante aleatorización de dominio: al haberse entrenado con objetos distribuidos en una rejilla de 5 x 5 y renderizado con DR, sirve para medir cómo afecta la variabilidad visual a la tasa de éxito.
- Prototipado de control bimanual coordinado: las dos tareas (saggar cuadrado a bandeja derecha, saggar redondo a bandeja izquierda) permiten estudiar la coordinación entre manos en un entorno controlado.
- Docencia y divulgación en robótica de manipulación: el checkpoint y los scripts (`posco_act_common.make_dp_policy`, `posco_act_train.py`) permiten reproducir el entrenamiento y el muestreo en un curso o taller.
- Pruebas de infraestructura de entrenamiento: el registro de checkpoints cada 10.000 pasos y el `val_mse.json` facilitan experimentos sobre curvas de aprendizaje y selección de checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es el error de acción en validación (`val_mse.json`) sobre 4 episodios retenidos por tarea, en unidades normalizadas, sin valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 2,2 GB, lo que da una cota superior aproximada del tamaño de los pesos, pero no se especifica el consumo en ejecución.
- GPU de entrenamiento: una NVIDIA B200 (según la model card).
- GPU recomendadas para inferencia: no disponible; por el tamaño del repo, una GPU consumer con suficiente VRAM para cargar el checkpoint y ejecutar tres codificadores ResNet-18 es plausible, pero no se confirma.
- ¿Cabe en GPU consumer? No confirmado; depende del checkpoint concreto y del framework de ejecución.
- Opciones de despliegue: el modelo se construye con `posco_act_common.make_dp_policy` / `make_act_policy` y se entrena con `posco_act_train.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / horizonte | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-round-isaac-dr-v4-100k | Diffusion Policy (lerobot 0.4.4, ResNet-18) | Horizonte 32, DDIM 10 pasos | 3 cámaras + 57 articulaciones | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras políticas de difusión de lerobot | Diffusion Policy (lerobot) | Configurable | Configurable | según lerobot | Repositorio lerobot |
| Políticas ACT de lerobot | Action Chunking Transformer | Configurable | Configurable | según lerobot | Repositorio lerobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo cubre dos tareas de bandeja (saggar cuadrado y redondo) en un entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- Sin entrada de lenguaje: la tarea se selecciona con un escalar +1 / -1 en la dimensión 55 del estado, por lo que no admite instrucciones textuales ni composición de tareas.
- Entrenado íntegramente en simulación (Isaac Sim con domain randomization): el rendimiento en el mundo real no está documentado y puede degradarse por la brecha sim-to-real.
- Dataset pequeño: 150 episodios (75 por tarea) y solo 4 episodios de validación por tarea, lo que limita la fiabilidad de las métricas de validación.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Repositorio sin descargas ni likes y con fecha de creación futura (2026-12-09): trazabilidad y mantenimiento inciertos.
- Riesgo de sobreajuste a la rejilla de 5 x 5 y a las condiciones de renderizado del dataset sintético.
- No se documentan sesgos demográficos ni de otro tipo, pero al no procesar lenguaje ni datos humanos, los riesgos de sesgo social son marginales; el riesgo principal es de fallo físico en manipulación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-round-isaac-dr-v4-100k
- Dataset: `learner1119/posco_square_round_tray_mp_isaac_dr` (revisión v2.1 / main)
- lerobot 0.4.4 (DiffusionPolicy): repositorio de lerobot
- Isaac Sim / PhysX: documentación de NVIDIA
- No se han encontrado papers, blogs, repos adicionales ni demos en la información disponible.
