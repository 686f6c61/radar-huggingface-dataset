# learner1119/gr00t-n1.7-posco-tray-dart-mujoco-v3-50k

## Resumen

gr00t-n1.7-posco-tray-dart-mujoco-v3-50k es un fine-tune de GR00T N1.7 (nvidia/GR00T-N1.7-3B), el modelo fundacional de robotica de NVIDIA, especializado en tareas de manipulacion bimanual sobre una mesa con bandejas. El autor, learner1119, lo ha entrenado sobre el dataset sintetico `learner1119/posco_square_cylinder_tray_mp_dart_mujoco`, generado en MuJoCo, para la tarea FFW SH5: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda.

El modelo parte de un backbone vision-language-action (VLA) de aproximadamente 3.000 millones de parametros, con el VLM y el encoder visual congelados durante el fine-tune. Solo se entrenan las cabezas de accion y estado, lo que reduce el coste de adaptacion a un dominio de manipulacion concreto. El entrenamiento se realizo en una NVIDIA B200 durante 50.000 pasos, con checkpoints cada 10.000 pasos.

Es relevante como ejemplo de adaptacion de un modelo fundacional de robotica a un entorno industrial concreto (referencias a POSCO, el acerero coreano) mediante datos sinteticos de MuJoCo y una configuracion de modalidad especifica. El repo ocupa 12,6 GB y contiene unicamente pesos en safetensors (checkpoints solo de modelo, sin estado del optimizador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7, backbone Cosmos-Reason2-2B |
| Parametros totales | ~3B (modelo base GR00T-N1.7-3B); parametros del fine-tune no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada | imagenes de 3 camaras (cam_head, cam_wrist_left, cam_wrist_right) + estado de 54 articulaciones |
| Salida | acciones de 54 articulaciones (ambos brazos y ambas manos), horizonte de accion 30 |
| Frecuencia de datos | 10 fps |

## Arquitectura y entrenamiento

El modelo es un fine-tune de GR00T N1.7, un VLA que combina un backbone vision-language (Cosmos-Reason2-2B) con cabezas de politica para generar acciones motoras. La configuracion de modalidad (`gr00t_ffw_sh5_posco_h30_config.py`) define el espacio de estado y accion: 54 articulaciones absolutas que cubren ambos brazos y ambas manos, con un horizonte de accion de 30 pasos. Las observaciones incluyen tres camaras (cabeza y una por muneca).

El entrenamiento se realizo durante 50.000 pasos con seed 42, learning rate 1e-4, warmup de 0,05, weight decay 1e-5 y batch global de 32, sobre una NVIDIA B200 usando la rama `n1.7-doyoung-h100` de KimDoYoung1997/Isaac-GR00T. El VLM y el encoder visual permanecieron congelados; solo se adaptaron las capas de politica. Se uso la etiqueta de embodiment `NEW_EMBODIMENT`. Los checkpoints (cada 10.000 pasos) son solo de modelo, sin estado del optimizador. El dataset de entrenamiento consta de 100 episodios sinteticos de MuJoCo a 10 fps, con 2-3 empujones fuera de la trayectoria por episodio (variante DART A) para aumentar la robustez.

## Capacidades

- Manipulacion bimanual: control simultaneo de ambos brazos y ambas manos (54 articulaciones) para tareas de pick-and-place.
- Percepcion multimodal: procesa imagenes de tres camaras (cabeza y dos munecas) junto con el estado articular.
- Generacion de acciones con horizonte de 30 pasos: produce trayectorias de accion continuas y absolutas.
- Ejecucion de tareas especificas: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda.
- Robustez ante perturbaciones: entrenado con empujones fuera de la trayectoria (DART A), lo que le permite recuperarse de desviaciones.
- No se dispone de informacion sobre tool calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Automatizacion de lineas de montaje con bandejas: el modelo puede controlar un robot bimanual para clasificar piezas (saggar cuadrado y cilindro) en bandejas designadas, usando las tres camaras para localizar los objetos y el estado articular para planificar el movimiento.
- Prototipado rapido de tareas de pick-and-place en simulacion: al estar entrenado en MuJoCo, sirve como politica base para evaluar variantes de la tarea antes de desplegar en hardware real.
- Investigacion en aprendizaje por imitacion con datos sinteticos: permite estudiar como un VLA fundacional se adapta a un dominio concreto con solo 100 episodios y 50.000 pasos de entrenamiento.
- Entrenamiento de robustez ante perturbaciones: la variante DART A (empujones fuera de la trayectoria) hace que el modelo sea util para entornos donde el robot recibe interferencias, como celdas compartidas con operarios.
- Benchmark de fine-tuning de VLAs: sirve como referencia para comparar estrategias de congelacion de backbone, learning rates y horizontes de accion en tareas de manipulacion bimanual.
- Base para transferencia a hardware real: aunque entrenado en MuJoCo, el modelo puede servir como punto de partida para un posterior fine-tune con datos reales de un robot bimanual con 54 articulaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 12,6 GB en safetensors; en precision completa (fp16/bf16) se estima un consumo de VRAM en torno a 6-8 GB para los pesos, mas el coste de las tres camaras y el estado. No se dispone de mediciones oficiales.
- GPU recomendadas: NVIDIA B200 (usada para entrenamiento), H100 (usada en ejecuciones previas segun la model card) y A100. Para inferencia en fp16, una RTX 4090 (24 GB) deberia ser suficiente para los pesos, aunque no se confirma.
- Cabe en GPU de consumo: probablemente si en RTX 4090 o RTX 3090 (24 GB), sujeto a validacion; no confirmado por el autor.
- Opciones de despliegue: el codigo de Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un VLA con salidas de accion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-dart-mujoco-v3-50k | ~3B (base) | no disponible | Manipulacion bimanual en bandejas | no disponible | Hugging Face (learner1119) |
| nvidia/GR00T-N1.7-3B | ~3B | no disponible | VLA generalista | no disponible en la informacion | Hugging Face (NVIDIA) |
| Otros fine-tunes de GR00T N1.7 | ~3B | no disponible | Tareas especificas | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad de dominio: el modelo esta entrenado exclusivamente para la tarea FFW SH5 (saggar cuadrado a bandeja derecha, cilindro gris a bandeja izquierda) y no generaliza a otras tareas sin reentrenamiento.
- Dependencia de simulacion: los datos de entrenamiento son imagenes de MuJoCo; el rendimiento en hardware real no esta validado y puede degradarse por la brecha sim-to-real.
- Configuracion de backbone: `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para poder cargar el modelo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base GR00T N1.7 de NVIDIA.
- Riesgo de alucinacion motora: como politica de accion, puede generar trayectorias invalidas ante configuraciones de escena no vistas durante el entrenamiento.
- Sin estado del optimizador: los checkpoints son solo de modelo, por lo que no se puede reanudar el entrenamiento desde ellos.
- Sin datos de benchmarks ni de latencia: no hay evidencia publicada de rendimiento que permita comparar con alternativas.
- Idiomas no disponibles: no se documenta soporte multilingue, algo esperable en un VLA orientado a acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-dart-mujoco-v3-50k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_mujoco
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio de codigo (fork usado): https://github.com/KimDoYoung1997/Isaac-GR00T
- Repositorio original de Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
