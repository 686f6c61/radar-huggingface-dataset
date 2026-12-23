# jklingman/jbot-ur3e-pick-gr00t-clean_v1

## Resumen

jbot-ur3e-pick-gr00t-clean_v1 es una política visión-lenguaje-acción (VLA) para robótica, publicada por el usuario jklingman como fine-tune de NVIDIA GR00T N1.7-3B. El modelo resuelve una tarea concreta de pick-and-place: coger un cartón de la mesa con una ventosa y depositarlo en una caja, sobre un brazo Universal Robots UR3e con pinza de vacío OnRobot VGC10 simulado en NVIDIA Isaac Sim 6.2. Se entrenó con 93 demostraciones teleoperadas y se ejecuta en una Jetson AGX Thor.

La relevancia radica en que demuestra el flujo completo de especialización de un modelo fundacional robótico de 3B de parámetros sobre un caso de uso industrial acotado, con observaciones multimodales (dos cámaras RGB de 640 × 480 a 30 fps, estado articular y descripción en lenguaje) y salidas de acción a 30 Hz con horizonte de 1,33 segundos. El modelo es exclusivamente de simulación: no se ha probado en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7 (transformer multimodal con codificador visual, codificador de lenguaje y cabeza de acción por difusión) |
| Parametros totales | 3B (heredados de nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (librería `gr00t`, tamaño de repo 7,6 GB) |
| Pipeline | robotics |
| Embodiment tag | `new_embodiment` |
| Entrada de video | `overhead` y `wrist`, RGB 480 × 640 |
| Entrada de estado | `single_arm` (6 ángulos articulares en radianes) + `gripper` (1 bit) |
| Salida de acción | `single_arm` (40 × 6, objetivos de posición articular a 30 Hz) + `gripper` (40 × 1, vacío on/off) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7-3B, un modelo fundacional VLA de 3B de parámetros que combina un codificador de visión, un codificador de lenguaje y una cabeza de acción generativa que produce trayectorias de 40 pasos a 30 Hz (1,33 s de horizonte). La acción del brazo se entrena como desplazamiento relativo al estado actual y `Gr00tPolicy` la devuelve como objetivos articulares absolutos; la acción de succión es absoluta. El embodiment tag empleado es `new_embodiment`.

El fine-tune se realizó sobre el dataset jklingman/UR3e-pick-n-place-sim-v2 en formato LeRobot v2.1: 93 demostraciones exitosas, 19 minutos a 30 fps, grabadas el 17 de diciembre de 2026 mediante teleoperación con J-bot, un brazo maestro impreso en 3D con la geometría articular del UR3e y un gatillo para controlar el vacío. Las cámaras simuladas reproducen una RealSense D435 cenital (FOV horizontal 69,4°) y una D405 en muñeca (FOV 87°, desplazada 78 mm del eje de la herramienta e inclinada 10° hacia la ventosa). En cada layout las cámaras se perturban hasta ±3 mm y ±1°, y varían la superficie de la mesa, el color de la caja, la iluminación y la pose de cámara. La pinza modela una OnRobot VGC10 con ventosa de fuelle de 40 mm: la fuerza de agarre depende del vacío, el área de la ventosa, la masa del cartón y el descentramiento.

## Capacidades

- Generación de trayectorias de acción robótica a 30 Hz con horizonte de 40 pasos (1,33 s) para un brazo de 6 grados de libertad.
- Control binario de ventosa de vacío (on/off) sincronizado con la trayectoria.
- Fusión de dos vistas RGB (cenital y de muñeca) con el estado articular y una instrucción en lenguaje natural.
- Ejecución de instrucciones en inglés del tipo "pick up the box and place it in the tote on the robot's right".
- Generalización a cartones no vistos en entrenamiento (88 % de éxito en bucle cerrado en simulación).
- Robustez a perturbaciones de montaje de cámara (±3 mm, ±1°) y a cambios de iluminación, color de caja y superficie de mesa.
- Sin capacidades de tool calling, agentes, visión genérica, audio ni razonamiento multi-paso fuera de la tarea de pick-and-place.

## Casos de uso

- Automatización de pick-and-place en célula simulada: el modelo ejecuta la tarea completa (aproximación, activación de vacío, elevación, transporte y liberación) en 9-19 s, comparable a las demostraciones humanas, lo que permite validar layouts y tiempos de ciclo antes de invertir en hardware.
- Generación de datos sintéticos y aumento de datasets: al ejecutarse en Isaac Sim, puede rodar en paralelo sobre múltiples layouts con variaciones de iluminación y cámara para producir trayectorias etiquetadas que alimenten otros entrenamientos.
- Evaluación de políticas VLA en bucle cerrado: sirve como referencia reproducible (35/40 en cartones no vistos) para comparar arquitecturas o hiperparámetros en la misma tarea.
- Prototipado de células con brazo UR3e y pinza de vacío: permite comprobar la viabilidad de la tarea y del montaje de cámaras (D435 cenital + D405 en muñeca) antes de comprar el hardware.
- Investigación en imitación con pocas demostraciones: con solo 93 episodios y 19 minutos de datos se obtiene un 88 % de éxito, lo que lo convierte en un caso de estudio de fine-tuning eficiente de modelos fundacionales robóticos.
- Despliegue en el borde con Jetson AGX Thor: la inferencia a ~117 ms por llamada en PyTorch sin TensorRT demuestra que un VLA de 3B puede ejecutarse en hardware embarcado con el bucle de control descrito (16 pasos ejecutados por llamada, cross-fade de 5 pasos).

## Benchmarks y rendimiento

| Evaluación (bucle cerrado en Isaac Sim) | Resultado | Rango probable (95 %) |
|---|---|---|
| Cartones nunca vistos en entrenamiento | 35 / 40 (88 %) | 74 – 95 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de robótica y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 7,6 GB en safetensors, lo que sugiere del orden de 8-10 GB en precisión nativa y menos con cuantización.
- GPU recomendadas: no se especifican; el autor lo ejecutó en una Jetson AGX Thor (memoria unificada) con PyTorch y sin TensorRT.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos es plausible en GPUs con 12-16 GB de VRAM, pero no hay datos publicados.
- Opciones de despliegue: librería `gr00t` (clase `Gr00tPolicy`), con la versión de Isaac-GR00T en el commit `83485ee`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~117 ms por llamada de inferencia en Jetson AGX Thor (PyTorch, sin TensorRT); cada llamada devuelve 40 pasos, se ejecutan los 16 siguientes y se solapan planes con cross-fade de 5 pasos. Velocidad articular limitada a 3 rad/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jbot-ur3e-pick-gr00t-clean_v1 | 3B | no disponible | Pick-and-place UR3e simulado | nvidia-open-model-license | Hugging Face (6 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional VLA general | nvidia-open-model-license | Hugging Face |
| Otros VLA de tamaño similar (p. ej. OpenVLA, π0) | no disponible en la información proporcionada | no disponible | Manipulación robótica general | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas en la información disponible.

## Limitaciones y advertencias

- Solo simulación: el modelo no se ha ejecutado en un robot real; el gap sim-to-real no está caracterizado.
- Tarea única y muy acotada: solo pick-and-place de un cartón con ventosa sobre UR3e; no generaliza a otras tareas, objetos ni efectores.
- Idioma: solo inglés; las instrucciones en otros idiomas no están soportadas.
- Dependencia de versión: requiere Isaac-GR00T en el commit `83485ee`; versiones anteriores pueden rechazar los ajustes del procesador guardados con el modelo.
- Convención articular específica: los ángulos siguen la convención del brazo maestro J-bot, no el cero del UR3e (UR3e = J-bot + [0, −90°, 0, −90°, 0, 0]); usarlo con otra convención produce acciones incorrectas.
- Control de vacío sensible: sin el filtrado descrito (mínimo 1,2 s encendido, liberación tras 0,5 s de "off" estable) el vacío parpadea y se pierden la mayoría de agarres.
- Licencia: nvidia-open-model-license con etiqueta `license: other`; conviene revisar los términos de uso comercial del acuerdo de NVIDIA antes de desplegar.
- Riesgo de alucinación de trayectorias: como política generativa, puede producir acciones inválidas ante layouts u objetos fuera de distribución; el éxito del 88 % tiene un intervalo de confianza del 74-95 %.
- Sesgos de datos: entrenado con objetos y masas inventados pero realistas y con un único brazo y pinza; no hay evidencia de robustez frente a objetos deformables, transparentes o con geometrías fuera de las categorías del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jklingman/jbot-ur3e-pick-gr00t-clean_v1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/jklingman/UR3e-pick-n-place-sim-v2
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper asociado (arXiv:2503.14734): https://arxiv.org/abs/2503.14734
