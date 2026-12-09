# learner1119/dp-posco-tray-dart-mujoco-v3-100k

## Resumen

dp-posco-tray-dart-mujoco-v3-100k es un modelo de política de difusión (Diffusion Policy) para control robótico de manipulación bimanual, entrenado sobre tareas de bandeja del entorno POSCO. Lo desarrolla el usuario learner1119 y se distribuye a través de Hugging Face con un tamaño de repositorio de 1,1 GB. No es un modelo de lenguaje: es una política de imitación que mapea observaciones visuales y propioceptivas a acciones de articulaciones, por lo que su relevancia es para robótica de manipulación, no para generación de texto.

El modelo emplea la implementación DiffusionPolicy de lerobot 0.4.4 con tamaños por defecto y un backbone visual ResNet-18, con un horizonte de predicción de 32 pasos y muestreo DDIM de 10 pasos. Se entrenó durante 100.000 pasos con AdamW, learning rate 1e-4, warm-up y decaimiento coseno, sobre el dataset `learner1119/posco_square_cylinder_tray_mp_dart_mujoco` (100 episodios a 10 fps) con datos DART A (2-3 empujones fuera de la trayectoria por episodio).

La tarea concreta es bimanual: la mano derecha coloca el saggar cuadrado en la bandeja derecha y la mano izquierda coloca el cilindro gris en la bandeja izquierda. El modelo no acepta instrucciones en lenguaje natural; la tarea se codifica como +1 o -1 en la dimensión 55 del vector de estado normalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (lerobot 0.4.4 DiffusionPolicy, tamaños por defecto, ResNet-18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; horizonte de acción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (torch.save con dict: `model` state_dict, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

La política sigue el esquema Diffusion Policy: un modelo generativo de difusión que produce secuencias de acciones de 32 pasos (horizonte) mediante 10 pasos de muestreo DDIM, condicionado por tres cámaras (cam_head, cam_wrist_left, cam_wrist_right) redimensionadas a 192 x 336 y por el estado de 57 articulaciones. La codificación visual usa ResNet-18. La salida son los 57 objetivos absolutos de articulación a 10 Hz.

El entrenamiento se realizó durante 100.000 pasos con batch 32, semilla 42, optimizador AdamW con learning rate 1e-4, warm-up y decaimiento coseno, guardando un checkpoint cada 10.000 pasos. Se usó una única GPU NVIDIA B200 y el script `posco_act_train.py`. El dataset de entrenamiento contiene 100 episodios a 10 fps con aumentación DART A (2-3 empujones fuera de la trayectoria por episodio). La tarea se indica mediante +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la dimensión 55 del estado normalizado de head_joint2, que no se mueve en los datos. Se reservaron 4 episodios de saggar y 4 de cilindro para validación.

## Capacidades

- Generación de trayectorias de acción de 57 articulaciones para manipulación bimanual a 10 Hz.
- Condicionamiento multimodal: tres cámaras (cabeza y dos muñecas) más estado propioceptivo de 57 articulaciones.
- Ejecución de dos tareas discretas codificadas en el estado (saggar cuadrado a bandeja derecha; cilindro gris a bandeja izquierda).
- Robustez parcial ante perturbaciones gracias al entrenamiento con datos DART A (empujones fuera de trayectoria).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni procesa texto.
- No dispone de modo thinking, visión para descripción de imágenes ni audio.

## Casos de uso

- Manipulación bimanual en línea de montaje: el modelo coloca piezas en bandejas designadas a partir de observaciones de cámara, adecuado por su horizonte de 32 pasos y control a 10 Hz.
- Investigación en imitación robótica: sirve como política de referencia para comparar variantes de Diffusion Policy sobre tareas de bandeja con datos DART.
- Evaluación de robustez ante perturbaciones: los datos DART A permiten estudiar la recuperación tras empujones fuera de trayectoria en entornos simulados MuJoCo.
- Reentrenamiento y fine-tuning: el checkpoint con `stats` y configuración de política permite adaptar la política a nuevas tareas de bandeja con el mismo espacio de observación.
- Prototipado de pipelines de aprendizaje por imitación: integrable con lerobot 0.4.4 y el script `posco_act_train.py` para reproducir el entrenamiento en una B200.
- Validación de sistemas de control bimanual en simulación: útil para probar la coordinación de dos brazos antes de transferir a hardware, dado que el modelo opera sobre el entorno MuJoCo POSCO.
- Docencia y demostraciones: ejemplo compacto (1,1 GB) de Diffusion Policy con condicionamiento por tarea codificado en el estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor incluye `val_mse.json` con el error de acción en unidades normalizadas sobre los episodios de validación (4 de saggar y 4 de cilindro) en cada checkpoint, pero no se proporcionan los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,1 GB y el backbone es ResNet-18, por lo que es probable que quepa en GPUs de consumo, aunque no se confirma.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican requisitos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga mediante `torch.save` y construcción de la política con `posco_act_common.make_act_policy` / `make_dp_policy`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-tray-dart-mujoco-v3-100k | Diffusion Policy, ResNet-18 | no disponible | horizonte 32, DDIM 10 | no disponible | Hugging Face |
| Otras políticas Diffusion Policy en lerobot | Diffusion Policy | variable | variable | según repositorio | Hugging Face / lerobot |
| Políticas ACT (Action Chunking Transformer) | Transformer | variable | variable | según repositorio | Hugging Face / lerobot |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni instrucciones naturales; la tarea se selecciona mediante un valor +1/-1 en la dimensión 55 del estado.
- Entrenado solo con 100 episodios y dos tareas concretas; la generalización a otras tareas, objetos o entornos no está garantizada.
- Depende de la configuración exacta de cámaras y del espacio de 57 articulaciones del entorno POSCO; no es portable sin reentrenamiento.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Riesgo de sobreajuste a las condiciones de simulación MuJoCo; la transferencia a hardware real no está documentada.
- Sin datos publicados de benchmarks ni de error de validación en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos generativos de texto, pero sí existe riesgo de fallo en la ejecución física de la política.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-tray-dart-mujoco-v3-100k
- Dataset: `learner1119/posco_square_cylinder_tray_mp_dart_mujoco` (revisión v2.1 / main)
- Repositorio lerobot (DiffusionPolicy): no disponible en la información proporcionada
- Paper de Diffusion Policy: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
