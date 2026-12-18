# jklingman/jbot-ur3e-pick-gr00t-clean_v1

## Resumen

J-bot UR3e pick-and-place (clean_v1) es una política vision-language-action (VLA) obtenida mediante fine-tuning de NVIDIA GR00T N1.7-3B sobre 93 demostraciones teleoperadas. Su tarea es recoger un cartón de la mesa con una ventosa y depositarlo en un tote, usando un brazo Universal Robots UR3e equipado con una pinza de vacío OnRobot VGC10 en el simulador NVIDIA Isaac Sim 6.2. El autor es jklingman y el entrenamiento, así como la inferencia, se realizaron sobre una Jetson AGX Thor.

El modelo resuelve el problema de generar trayectorias de brazo y comandos de vacío a partir de dos cámaras RGB, el estado articular y una instrucción en lenguaje natural. Es relevante porque demuestra un flujo completo de imitación en simulación con un VLA de 3B de parámetros, incluyendo detalles de despliegue (frecuencia de acción de 30 Hz, horizonte de 40 pasos, latencia de unos 117 ms por llamada en PyTorch sin TensorRT) y una evaluación en bucle cerrado con cartones no vistos durante el entrenamiento.

Se trata de un modelo de simulación únicamente: no se ha ejecutado en un robot real. La arquitectura concreta del backbone no se detalla en la información disponible, más allá de heredar la de GR00T N1.7-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA derivada de NVIDIA GR00T N1.7-3B (detalle interno no disponible) |
| Parametros totales | 3B (según el modelo base GR00T N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en PyTorch, sin TensorRT) |
| Idiomas soportados | en |
| Licencia | other (nvidia-open-model-license) |
| Formato de pesos | no disponible (cargado vía librería gr00t / Gr00tPolicy) |

Entradas y salidas del modelo:

| Tipo | Clave | Forma | Significado |
|---|---|---|---|
| Vídeo | overhead | 480 × 640 RGB | Cámara en el marco de la celda, mirando mesa y tote |
| Vídeo | wrist | 480 × 640 RGB | Cámara en la muñeca junto a la pinza |
| Estado | single_arm | 6 | Ángulos articulares en radianes (convención J-bot) |
| Estado | gripper | 1 | 1 = objeto sujeto por la ventosa, 0 = no |
| Lenguaje | annotation.human.task_description | texto | Instrucción de la tarea |
| Acción | single_arm | 40 × 6 | Objetivos de posición articular a 30 Hz, 1,33 s hacia delante |
| Acción | gripper | 40 × 1 | Vacío activado (1) o desactivado (0) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7-3B, un VLA de 3B de parámetros, y se ha ajustado con 93 demostraciones teleoperadas (19 minutos a 30 fps, grabadas el 17 de diciembre de 2026) del dataset jklingman/UR3e-pick-n-place-sim-v2 en formato LeRobot v2.1. Las demostraciones se recogieron con J-bot, un brazo líder impreso en 3D con la geometría articular del UR3e y un gatillo para el vacío, a través de una Jetson AGX Thor con ROS 2 e Isaac ROS, mientras Isaac Sim se ejecutaba en un portátil RTX aparte.

Cada episodio tiene una única instrucción. La acción registrada es el comando limitado en velocidad enviado al brazo simulado, no los ángulos crudos del brazo líder, de modo que la política no aprende saltos que el brazo no realizó. En 14 episodios hubo saltos de comando de 7 a 30 rad/s cuando el bucle de teleoperación se pausó y luego se recuperó; cada salto se sustituyó por una curva suave de como máximo 6 rad/s empalmada con la grabación a ambos lados a velocidad coincidente, sin modificar estados articulares, vídeo ni succión. La etiqueta de embodiment es `new_embodiment`; la acción del brazo se entrena como relativa al estado actual y `Gr00tPolicy` la devuelve como objetivos articulares absolutos, mientras que la acción de succión es absoluta. La convención articular es la del brazo líder J-bot: ángulo UR3e = ángulo J-bot + [0, −90°, 0, −90°, 0, 0], con orden shoulder pan, shoulder lift, elbow, wrist 1, wrist 2, wrist 3.

## Capacidades

- Generación de trayectorias de brazo de 6 articulaciones a 30 Hz con horizonte de 40 pasos (1,33 s hacia delante).
- Control binario de vacío (encendido/apagado) sincronizado con la trayectoria.
- Política multimodal: combina dos cámaras RGB (overhead y wrist), estado articular y de pinza, e instrucción en lenguaje natural.
- Generalización a cartones no vistos en entrenamiento (productos de supermercado inventados con tamaños y masas realistas).
- Robustez a cambios de superficie de mesa, color del tote, iluminación y pose de cámara en cada montaje.
- Aprendizaje por imitación a partir de teleoperación, sin refuerzo ni RLHF documentado.
- Capacidad limitada a una tarea de pick-and-place con una única instrucción fija en inglés; no se documentan tool calling, razonamiento multi-paso ni otras capacidades de lenguaje.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el modelo sirve como referencia reproducible para comparar algoritmos de VLA en una tarea de pick-and-place con métrica objetiva (tasa de éxito en bucle cerrado sobre cartones no vistos, 35/40 = 88 %).
- Generación de datos sintéticos para entrenamiento: al ejecutarse en Isaac Sim 6.2, puede rodar en bucle para producir demostraciones adicionales o escenarios de estrés (iluminación, posiciones de cámara) antes de entrenar políticas mayores.
- Validación de pipelines de teleoperación: el flujo J-bot + ROS 2 + Isaac ROS + Jetson AGX Thor documentado permite probar la cadena completa de captura y despliegue en hardware embebido.
- Pruebas de control de pinzas de vacío: la modelización simplificada de la ventosa OnRobot VGC10 (sellado cuando el labio está plano sobre una cara, acumulación de vacío en una fracción de segundo, fuerza dependiente de vacío, área de copa, masa y descentrado) sirve para estudiar estrategias de agarre y liberación.
- Despliegue en robótica de borde: con unos 117 ms por llamada en PyTorch sobre Jetson AGX Thor, es un caso de referencia para medir latencia de inferencia VLA en hardware embebido sin TensorRT.
- Investigación en empalme de planes (plan blending): la estrategia de saltar pasos ya pasados, ejecutar los 16 siguientes, lanzar la siguiente llamada antes de agotarlos y mezclar planes viejo y nuevo durante 5 pasos es un patrón reutilizable en otros VLA.
- Formación y prototipado académico: por su licencia abierta de NVIDIA y su tamaño de 3B, es adecuado para laboratorios que quieran reproducir un fine-tune de GR00T N1.7 en una sola GPU.

## Benchmarks y rendimiento

| Resultado, bucle cerrado en Isaac Sim | Puntuación | Rango probable (95 %) |
|---|---|---|
| Cartones nunca vistos en entrenamiento | 35 / 40 (88 %) | 74 – 95 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se documentan métricas de latencia más allá de los aproximadamente 117 ms por llamada en PyTorch sobre Jetson AGX Thor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3B de parámetros en PyTorch en precisión de entrenamiento típica (bf16/fp16) serían del orden de 6-8 GB de pesos más activaciones y búferes de vídeo, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: Jetson AGX Thor (probada por el autor, entrenamiento e inferencia); el entrenamiento se realizó con Isaac Sim en un portátil RTX. No se especifica el modelo exacto de GPU del portátil.
- ¿Cabe en GPU de consumo? No confirmado; el modelo base es de 3B y el despliegue documentado usa Jetson AGX Thor, que es hardware de borde para robótica.
- Opciones de despliegue: librería `gr00t` con `Gr00tPolicy` (commit `83485ee` de Isaac-GR00T); inferencia en PyTorch sin TensorRT. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: aproximadamente 117 ms por llamada en PyTorch sobre Jetson AGX Thor, sin TensorRT. Cada llamada devuelve 40 pasos; se ejecutan los 16 siguientes al recibir la respuesta y se lanza la siguiente llamada antes de agotarlos, con mezcla de planes durante 5 pasos. Velocidad articular limitada a 3 rad/s. El vacío, una vez encendido, permanece al menos 1,2 s para permitir el sellado; con un objeto sujeto, solo se libera tras 0,5 s de "off" estable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jklingman/jbot-ur3e-pick-gr00t-clean_v1 | 3B (base GR00T N1.7-3B) | no disponible | 35/40 (88 %) en bucle cerrado, simulación | nvidia-open-model-license | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible en esta ficha | nvidia-open-model-license | Hugging Face (modelo base) |
| Política entrenada con jklingman/UR3e-pick-n-place-sim (154 episodios, 55 instrucciones) | no disponible | no disponible | no disponible | no disponible | Dataset anterior en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo simulación: el modelo no se ha ejecutado en un robot real, por lo que la transferencia sim-to-real no está validada.
- Tarea única: entrenado para una sola instrucción fija ("pick up the box and place it in the tote on the robot's right") y un único tipo de objeto (cartones de supermercado inventados); no se documenta generalización a otras tareas ni a objetos arbitrarios.
- Idioma: solo inglés en las instrucciones.
- Dependencia de versión: requiere la misma versión de Isaac-GR00T con la que se entrenó (commit `83485ee`); checkouts más antiguos pueden rechazar los ajustes de procesador guardados con el modelo.
- Convención articular no estándar: los ángulos siguen la convención del brazo líder J-bot, no el cero del UR3e, con un desplazamiento fijo de [0, −90°, 0, −90°, 0, 0]; usarla mal produce comandos incorrectos.
- Modelización simplificada de la ventosa: el vacío se modela de forma aproximada (sellado solo con el labio plano sobre una cara, acumulación en una fracción de segundo, fuerza dependiente de vacío, área, masa y descentrado); no refleja la física real de una pinza OnRobot VGC10.
- Fragilidad del control de vacío: sin la lógica de permanencia mínima (1,2 s encendido, 0,5 s de "off" estable para liberar), el vacío parpadeaba y se perdían la mayoría de los agarres; cualquier despliegue debe replicar esa lógica.
- Datos de entrenamiento limitados: 93 demostraciones y 19 minutos; el intervalo de confianza del 95 % de la tasa de éxito (74-95 %) indica incertidumbre considerable.
- Licencia: nvidia-open-model-license (etiquetada como "other" en Hugging Face); deben revisarse sus términos antes de uso comercial.
- Sesgos: no se documentan sesgos específicos, pero el conjunto de cartones inventados y los montajes aleatorios de mesa, iluminación y cámara no cubren la variabilidad del mundo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jklingman/jbot-ur3e-pick-gr00t-clean_v1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/jklingman/UR3e-pick-n-place-sim-v2
- Dataset anterior: https://huggingface.co/datasets/jklingman/UR3e-pick-n-place-sim
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper referenciado (arXiv:2503.14734): https://arxiv.org/abs/2503.14734
