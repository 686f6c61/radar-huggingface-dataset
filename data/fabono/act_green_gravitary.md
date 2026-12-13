# fabono/act_green_gravitary

## Resumen

`fabono/act_green_gravitary` es una política de imitación (imitation learning) para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. La desarrolla el usuario fabono y se distribuye a través del Hub de Hugging Face empaquetada con la librería LeRobot. No es un modelo de lenguaje: es un controlador visomotor que, a partir de dos cámaras (muñeca y cenital) y del estado articular de un brazo robótico de 6 grados de libertad, predice directamente comandos de acción de 6 dimensiones.

El modelo resuelve una tarea concreta de manipulación: "put the cube on green gravity", es decir, colocar un cubo sobre una superficie o receptáculo verde. Se entrenó por imitación a partir de 27 episodios teleoperados (21.058 fotogramas a 30 FPS) sobre un robot de tipo `so_follower`, el seguidor del brazo SO-100/SO-101 de bajo coste. Su relevancia es acotada: es un ejemplo reproducible de extremo a extremo de un pipeline de LeRobot para entrenar y desplegar una política ACT en hardware asequible.

La arquitectura ACT es un transformer encoder-decoder con un cuello de botella de variación condicional (CVAE) que predice trozos de acción (action chunks) en lugar de pasos individuales. El checkpoint tiene 51.668.614 parámetros y un peso de repositorio de 0,2 GB en formato safetensors. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer encoder-decoder con CVAE |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política visomotora; horizonte de chunk de acción, no disponible en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo robótico sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |
| Tipo de robot | `so_follower` (SO-100/SO-101 seguidor) |
| Cámaras de entrada | `wrist` y `top`, RGB 3×480×640 |
| Entrada de estado | `observation.state`, vector (6,) |
| Salida de acción | `action`, vector (6,) |
| Dataset de entrenamiento | `fabono/green_gravitary_27ep` (27 episodios, 21.058 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 40.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Seed | 1000 |
| Versión de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

ACT es un método de imitación que combina un transformer con un autocodificador variacional condicional (CVAE). El encoder del CVAE procesa la secuencia de acciones junto con las observaciones para inferir una variable latente de estilo durante el entrenamiento; en inferencia se usa la media de la distribución. El transformer decoder genera un chunk de acciones futuras de forma conjunta, lo que reduce el error de acumulación típico de las políticas que predicen un paso por paso y mejora la suavidad del movimiento. La entrada multimodal fusiona las dos imágenes RGB (muñeca y cenital) con el vector de estado de 6 dimensiones mediante un backbone visual (ResNet) y proyecciones lineales.

El entrenamiento se realizó por imitación supervisada (behavior cloning) sobre 27 episodios teleoperados del dataset `green_gravitary_27ep`, con 40.000 pasos, batch 16, AdamW y learning rate 1e-5. No se documenta uso de RLHF, DPO ni refuerzo; tampoco se especifica el número de tokens ni la composición del dataset más allá de la tarea y el número de episodios. La información disponible no detalla innovaciones adicionales como decodificación especulativa o atención lineal, más allá del propio mecanismo de action chunking del paper original.

## Capacidades

- Control visomotor de un brazo robótico de 6 grados de libertad a partir de dos cámaras RGB y del estado articular.
- Predicción de chunks de acción (secuencias cortas de comandos) en lugar de pasos individuales, lo que produce trayectorias más suaves.
- Ejecución de una única tarea de manipulación: colocar un cubo sobre una superficie o receptáculo verde.
- Aprendizaje por imitación a partir de demostraciones teleoperadas, sin recompensa explícita.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de la tarea de pick-and-place: desplegar la política con `lerobot-rollout` sobre un SO-100/SO-101 para colocar un cubo sobre la zona verde, sirviendo como referencia de éxito de un pipeline ACT completo.
- Docencia y formación en robótica de imitación: usar el checkpoint como ejemplo funcional para explicar behavior cloning, action chunking y el flujo de datos de LeRobot sin necesidad de entrenar desde cero.
- Base para fine-tuning en tareas similares: reentrenar con `lerobot-train` sobre un dataset propio de pick-and-place para adaptar la política a nuevos objetos o posiciones, aprovechando los 51,7 M de parámetros y el bajo coste computacional.
- Validación de hardware de bajo coste: probar la viabilidad de un brazo SO-100/SO-101 con dos cámaras USB a 30 FPS en tareas de manipulación sencillas antes de invertir en plataformas mayores.
- Generación de datos sintéticos o aumentados: usar la política como generador de trayectorias plausibles para aumentar datasets de imitación en escenarios de laboratorio.
- Benchmark interno de infraestructura de inferencia robótica: medir latencia y throughput de LeRobot sobre GPU consumer con un modelo pequeño (0,2 GB) antes de escalar a políticas mayores.
- Prototipado de automatización de laboratorio: integrar la política en una celda de manipulación controlada donde la tarea esté acotada y el entorno sea repetible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de trials/success rate vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos en safetensors de 0,2 GB, la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM, incluidas GTX 1650, RTX 3050 o superiores.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; para entrenamiento, una RTX 3060/4060 o superior es suficiente dado el tamaño del modelo y el batch de 16.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) sobre PyTorch/CUDA; no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información; dependen del robot, de las cámaras y de la frecuencia de control (30 FPS en el dataset).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fabono/act_green_gravitary | ACT (LeRobot) | 51,7 M | 2 cámaras + estado (6,) | Pick-and-place de cubo sobre verde | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (generales) | ACT | ~50 M típicamente | Cámaras + estado | Múltiples tareas según dataset | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy (referencia del ecosistema LeRobot) | Política por difusión | variable | Cámaras + estado | Manipulación diversa | según checkpoint | LeRobot |
| SmolVLA (referencia del ecosistema LeRobot) | VLA | cientos de M | Visión + lenguaje + estado | Manipulación guiada por lenguaje | según checkpoint | LeRobot |

La comparación con Diffusion Policy y SmolVLA es cualitativa: no se dispone de resultados de benchmarks comunes en la información proporcionada, por lo que no es posible establecer una comparación numérica de rendimiento.

## Limitaciones y advertencias

- Entrenado para una única tarea y un único tipo de robot (`so_follower`); no generaliza a otras tareas, objetos o plataformas sin reentrenamiento.
- Sin resultados de evaluación en robot real: la tasa de éxito es desconocida, por lo que no debe asumirse fiabilidad en producción.
- Dataset muy pequeño (27 episodios, 21.058 fotogramas): alta sensibilidad a cambios de iluminación, posiciones de objetos, distracciones o variaciones de la cámara.
- Riesgo de sobreajuste a las condiciones exactas del dataset de demostración; la política puede fallar ante distribuciones fuera de entrenamiento.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en entornos reales.
- Dependencia de la versión de LeRobot (0.6.1) y de la configuración exacta de cámaras (`wrist`, `top`) y del vector de estado de 6 dimensiones; desviaciones rompen la inferencia.
- No se documentan sesgos de datos ni composición del dataset más allá de la tarea, lo que impide auditar posibles sesgos de demostración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabono/act_green_gravitary
- Dataset de entrenamiento: https://huggingface.co/datasets/fabono/green_gravitary_27ep
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=fabono/green_gravitary_27ep
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
