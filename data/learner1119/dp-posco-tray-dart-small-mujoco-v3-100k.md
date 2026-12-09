# learner1119/dp-posco-tray-dart-small-mujoco-v3-100k

## Resumen

`dp-posco-tray-dart-small-mujoco-v3-100k` es una política de imitación basada en Diffusion Policy, entrenada por el usuario `learner1119` para tareas de manipulación robótica bimanual sobre una mesa con dos bandejas. El modelo aprende a colocar un saggar cuadrado con la mano derecha en la bandeja derecha y un cilindro gris con la mano izquierda en la bandeja izquierda, partiendo de tres cámaras (cabeza y dos muñecas) y del estado articular completo de un robot de 57 articulaciones.

Se trata de un checkpoint de investigación (paso 100.000) de un entrenamiento más largo, construido sobre la implementación `DiffusionPolicy` de LeRobot 0.4.4 con tamaños por defecto y un backbone visual ResNet-18. No es un modelo de lenguaje: no procesa instrucciones en lenguaje natural y la selección de tarea se codifica mediante un valor +1/-1 inyectado en una dimensión concreta del vector de estado.

Su relevancia es acotada y experimental: ilustra el uso de datos de aumento DART (empujones pequeños y frecuentes fuera de la trayectoria) para mejorar la robustez ante perturbaciones, y sirve como referencia reproducible de un pipeline de entrenamiento de políticas de difusión en robótica con LeRobot. El repositorio ocupa 5,5 GB y no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (DDPM/DDIM) con encoder visual ResNet-18 y horizonte de acción 32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos de acción |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (diccionario `torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

La política sigue el esquema Diffusion Policy: un modelo de difusión condicionado por observaciones que genera secuencias de acciones de horizonte 32, muestreadas con 10 pasos DDIM. La entrada visual son tres cámaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`) redimensionadas a 192 x 336 y procesadas por un ResNet-18; la entrada de estado son las 57 articulaciones del robot. La tarea se indica mediante un valor +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la dimensión 55 del estado normalizado (`head_joint2`), una articulación que no se mueve en los datos. La salida son las 57 articulaciones como objetivos absolutos a 10 Hz.

El entrenamiento se realizó con `posco_act_train.py` sobre una única NVIDIA B200, con semilla 42, 100.000 pasos, batch de 32 y AdamW con learning rate 1e-4, warm-up y decaimiento coseno. El dataset es `learner1119/posco_square_cylinder_tray_mp_dart_small_mujoco` (revisión v2.1/main), con 100 episodios a 10 fps y aumentos DART de tipo "small": empujones pequeños y frecuentes fuera de la trayectoria, análogos al salto que se produce al cambiar de chunk de acción. Se guarda un checkpoint cada 10.000 pasos y se reservan 4 episodios de saggar y 4 de cilindro para validación, con el error de acción en unidades normalizadas en `val_mse.json`.

## Capacidades

- Generación de trayectorias de acción continuas para las 57 articulaciones del robot a 10 Hz, con objetivos absolutos.
- Manipulación bimanual coordinada: una mano por bandeja según la tarea codificada (+1/-1).
- Percepción visual multi-cámara: vista de cabeza y dos vistas de muñeca a resolución 192 x 336.
- Condicionamiento por estado articular completo (57 dimensiones) además de la imagen.
- Muestreo por difusión con 10 pasos DDIM, lo que reduce el coste de inferencia frente a un muestreo DDPM completo.
- Robustez parcial ante perturbaciones fuera de trayectoria gracias al entrenamiento con aumentos DART.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación en imitación robótica: servir como checkpoint de referencia para estudiar el efecto de los aumentos DART en políticas de difusión, comparando el error de validación entre checkpoints cada 10.000 pasos.
- Recogida y colocación bimanual en mesa: el modelo ejecuta la secuencia de coger el saggar cuadrado con la mano derecha y el cilindro gris con la mano izquierda y depositarlos en sus bandejas respectivas, con objetivos articulares absolutos a 10 Hz.
- Evaluación de robustez ante perturbaciones: los datos DART "small" permiten medir la recuperación de la política cuando un empujón la saca de la trayectoria nominal, un escenario habitual en entornos compartidos con humanos.
- Reproducción de pipelines LeRobot: el checkpoint incluye `stats`, `chunk`, `policy` y `tag_dim`, lo que facilita reconstruir la política con `posco_act_common.make_act_policy` / `make_dp_policy` y reutilizar el flujo de entrenamiento.
- Baseline para comparación de arquitecturas: al usar tamaños por defecto de DiffusionPolicy y ResNet-18, resulta útil como referencia frente a variantes ACT u otras políticas sobre el mismo dataset.
- Estudio de condicionamiento por estado: la codificación de tarea en la dimensión 55 del estado permite analizar cómo un modelo sin lenguaje selecciona entre dos comportamientos distintos a partir de una única señal escalar.
- Docencia y divulgación: ejemplo completo y acotado (100 episodios, 10 fps, tres cámaras) para explicar el entrenamiento de políticas de difusión en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta `val_mse.json`, el error de acción en unidades normalizadas sobre 4 episodios de saggar y 4 de cilindro reservados, sin cifras incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 5,5 GB e incluye múltiples checkpoints, por lo que un único checkpoint es sustancialmente menor. Con ResNet-18 y horizonte 32, es plausible que un checkpoint individual quepa en GPUs de consumo de 8-12 GB, pero no hay medición publicada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se puede usar cualquier GPU CUDA compatible con PyTorch. No hay datos de latencia ni throughput.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más, dado el tamaño del backbone, aunque no está verificado en la información disponible.
- Opciones de despliegue: carga directa en PyTorch reconstruyendo la política con `posco_act_common.make_act_policy` / `make_dp_policy`; no se publican exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El muestreo con 10 pasos DDIM a 10 Hz de frecuencia de control es el parámetro relevante, pero no se reportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dp-posco-tray-dart-small-mujoco-v3-100k | Diffusion Policy (LeRobot 0.4.4) | no disponible | Horizonte 32, 10 pasos DDIM | 3 cámaras 192x336 + 57 articulaciones | no disponible | Hugging Face, 0 descargas |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | Configurable | Imagen + estado | código abierto (repo original) | Repo público |
| ACT (Action Chunking Transformer, LeRobot) | Transformer de imitación | no disponible | Chunk de acción configurable | Imagen + estado | Apache 2.0 en LeRobot | Integrado en LeRobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada; la comparación se limita a arquitectura, formato de entrada y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no acepta instrucciones en lenguaje natural ni soporta tool calling, agentes o razonamiento simbólico.
- La selección de tarea depende de un único valor +1/-1 en la dimensión 55 del estado, una articulación que no se mueve en los datos; cualquier cambio en la definición del vector de estado invalida el condicionamiento.
- Entrenado exclusivamente sobre 100 episodios de dos tareas concretas (saggar cuadrado y cilindro gris); la generalización a otras geometrías, bandejas u objetos no está demostrada.
- La licencia no está declarada, lo que impide asumir uso comercial sin consultar al autor.
- Riesgo de sobreajuste al entorno de entrenamiento: la política replica distribuciones vistas y puede degradarse ante cambios de iluminación, cámara o posición inicial.
- Los aumentos DART "small" cubren perturbaciones pequeñas y frecuentes; empujones grandes o cambios bruscos de la escena pueden quedar fuera de la distribución de entrenamiento.
- No hay métricas de éxito en tarea publicadas, solo error de acción normalizado en validación, lo que dificulta evaluar el rendimiento real de manipulación.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de validación por terceros.
- El checkpoint corresponde al paso 100.000 de un entrenamiento más largo; puede no ser el mejor punto de la curva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/dp-posco-tray-dart-small-mujoco-v3-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_small_mujoco
- LeRobot (framework de entrenamiento): https://github.com/huggingface/lerobot
- Diffusion Policy (paper original): https://arxiv.org/abs/2303.04137
- DART (aumentos de datos para imitación robótica): https://arxiv.org/abs/2405.00719
