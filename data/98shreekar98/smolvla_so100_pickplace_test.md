# 98shreekar98/smolvla_so100_pickplace_test

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, presentado en el artículo arXiv 2506.01844. Este repositorio concreto (`98shreekar98/smolvla_so100_pickplace_test`) es un ajuste fino del modelo base `lerobot/smolvla_base` sobre el conjunto de datos `lerobot/svla_so100_pickplace`, orientado a la tarea robótica de recoger un cubo y depositarlo en una caja con un brazo SO-100.

El modelo consume observaciones multimodales (estado articular de 6 dimensiones e imágenes de tres cámaras a 256x256) y produce acciones de 6 dimensiones, lo que lo convierte en una política de imitación lista para desplegar en hardware de consumo. Con 450 millones de parámetros y un repositorio de 0,9 GB, su interés radica en demostrar que un VLA de tamaño reducido puede ejecutar tareas de manipulación sin infraestructura de datacenter.

Este repositorio es un ajuste fino de prueba (500 pasos, 50 episodios) y no incluye resultados de evaluación publicados, por lo que debe tratarse como material de referencia para el flujo de trabajo de LeRobot más que como una política validada en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), política de imitación sobre LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural como entrada; recibe una instrucción de tarea fija) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

Especificaciones de entrada y salida:

| Elemento | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | (6,) |
| `observation.images.camera1` | VISUAL | (3, 256, 256) |
| `observation.images.camera2` | VISUAL | (3, 256, 256) |
| `observation.images.camera3` | VISUAL | (3, 256, 256) |
| `action` | ACTION | (6,) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción compacto que combina un codificador visual y un codificador de lenguaje con un cabezal de acciones, siguiendo el paradigma de imitación supervisada de LeRobot. La política procesa tres flujos de imagen de 256x256 píxeles junto con el estado articular de 6 dimensiones y emite un vector de acción de 6 dimensiones por paso de control. El modelo base es `lerobot/smolvla_base`, del que este repositorio es un ajuste fino.

El ajuste fino se realizó sobre el dataset `lerobot/svla_so100_pickplace`: 50 episodios, 19.631 fotogramas a 30 FPS, con la tarea "Pick up the cube and place it in the box". La configuración de entrenamiento fue de 500 pasos, batch size 8, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.7.1. Se trata, por tanto, de un ajuste ligero y de prueba, no de un entrenamiento extensivo. No se dispone de información sobre composición del dataset de preentrenamiento del modelo base ni sobre uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 grados de libertad para un brazo SO-100 a partir de observaciones visuales y de estado articular.
- Percepción visual multi-cámara: consume tres flujos de imagen (cámara superior y de muñeca, según la model card) a 256x256.
- Ejecución de una tarea específica de pick-and-place: "Pick up the cube and place it in the box".
- Integración con el ecosistema LeRobot: entrenamiento, rollout y evaluación mediante las herramientas `lerobot-train` y `lerobot-rollout`.
- Despliegue en hardware de consumo: el tamaño de 450 M de parámetros permite su ejecución en equipos de gama alta sin GPU de datacenter.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento en lenguaje natural: es una política de imitación, no un modelo conversacional.
- Capacidades multilingües: no aplicables; la instrucción de tarea es una cadena fija.

## Casos de uso

- Recogida y colocación de objetos en un brazo SO-100: el caso de uso directo del repositorio; se ejecuta con `lerobot-rollout` pasando la tarea "Pick up the cube and place it in the box" y las cámaras configuradas.
- Base para ajuste fino de tareas similares: sirve como punto de partida para entrenar políticas de pick-and-place con nuevos objetos o posiciones usando `lerobot-train` sobre `lerobot/smolvla_base`.
- Prototipado de pipelines de imitación en robótica de bajo coste: permite validar el flujo completo (grabación de datos, entrenamiento, rollout) en un brazo SO-100 de hardware abierto.
- Docencia y experimentación en VLA: su tamaño reducido y licencia Apache 2.0 lo hacen adecuado para laboratorios y cursos que necesiten un VLA ejecutable en estaciones de trabajo.
- Pruebas de integración con LeRobot 0.7.1: útil para verificar compatibilidad de versiones y comandos CLI en entornos de desarrollo.
- Evaluación comparativa de políticas de imitación: como referencia de ajuste ligero (500 pasos) frente a entrenamientos más largos sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en safetensors (0,9 GB de repositorio), la inferencia en precisión nativa requiere del orden de 1-2 GB de memoria, aunque no se confirma en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada; el artículo del modelo base indica despliegue en hardware de consumo.
- Compatibilidad con GPU de consumo: plausible por el tamaño del modelo, pero sin confirmación oficial en esta ficha.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `98shreekar98/smolvla_so100_pickplace_test` | 450 M | no aplica | Pick-and-place SO-100 | Apache 2.0 | Hugging Face, 0 descargas |
| `lerobot/smolvla_base` | no disponible | no aplica | VLA base para ajuste fino | no disponible | Hugging Face |
| Políticas ACT / Diffusion Policy de LeRobot | no disponible | no aplica | Imitación robótica | no disponible | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política de prueba sin evaluación: la model card declara que no hay resultados de éxito en robot real; no debe asumirse un rendimiento fiable.
- Entrenamiento muy corto: 500 pasos y 50 episodios son insuficientes para generalización; el modelo probablemente se limita a la distribución del dataset.
- Tarea única: solo se ha entrenado para "Pick up the cube and place it in the box" con un brazo SO-100 y una configuración de cámaras concreta.
- Dependencia de la configuración de hardware: los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento; cambios de iluminación, posiciones u objetos pueden degradar el comportamiento.
- Riesgo de alucinación: no aplica en el sentido conversacional, pero sí existe riesgo de acciones erráticas fuera de distribución.
- Sesgos: no documentados; el dataset de 50 episodios puede introducir sesgos de posición y de entorno.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin soporte multilingüe ni de lenguaje natural más allá de la instrucción de tarea fija.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/98shreekar98/smolvla_so100_pickplace_test
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/svla_so100_pickplace
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/svla_so100_pickplace
