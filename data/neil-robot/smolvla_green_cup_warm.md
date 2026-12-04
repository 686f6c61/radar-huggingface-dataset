# neil-robot/smolvla_green_cup_warm

## Resumen

SmolVLA for Neil: green cup, warm start es una política de visión-lenguaje-acción (VLA) derivada de `lerobot/smolvla_base` y ajustada por el usuario neil-robot para controlar a Neil, un manipulador móvil de código abierto construido con piezas de LEGO SPIKE Prime, una Raspberry Pi 4 y un Build HAT. El modelo resuelve una tarea concreta de robótica: recoger una taza verde. Para ello consume el estado del robot (velocidad de las dos ruedas y posición del brazo y la pinza) junto con dos cámaras, y emite secuencias de 50 acciones para los cuatro motores.

Se trata de un ajuste fino de tipo "warm start": no parte directamente de `lerobot/smolvla_base`, sino de un modelo anterior del mismo robot (`pick_cup_pos2`) entrenado para levantar una taza blanca. El checkpoint publicado corresponde al paso 1.000 de una ejecución de 5.000 pasos, entrenada con LeRobot 0.6.1 sobre una NVIDIA A100. El conjunto de datos son 49 demostraciones teleoperadas con mando (5.128 fotogramas a 10 fps) grabadas en un taller de Physical AI el 22 de octubre de 2026.

Con 450 millones de parámetros y licencia Apache-2.0, es un modelo pequeño orientado a despliegue en hardware de bajo coste (Raspberry Pi 4) y a experimentación educativa en robótica. No es un modelo de propósito general: su alcance está limitado a la tarea y al robot para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action); política de imitación con entrada multimodal (estado + 2 cámaras) y salida de chunks de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de robótica, no conversacional) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, una política de visión-lenguaje-acción de la familia LeRobot que combina un codificador visual y de lenguaje con un cabezal de acciones. En este caso concreto, las entradas son el estado del robot (velocidades de las dos ruedas, posiciones del brazo y de la pinza) y dos imágenes: `camera1`, la Pi Camera frontal del robot, y `camera2`, un teléfono situado sobre la mesa con vista cenital. La salida son chunks de 50 acciones en modo `delta`, es decir, grados que aún deben girar las ruedas y posiciones objetivo del brazo y la pinza.

El entrenamiento se realizó con LeRobot 0.6.1 durante 5.000 pasos, con batch de 32, learning rate de 5e-5 y semilla 1000, en una NVIDIA A100, guardando checkpoints cada 1.000 pasos. Los datos son 49 demostraciones teleoperadas con mando (5.128 fotogramas a 10 fps) de la tarea `green_cup`, grabadas el 22 de octubre de 2026 en un taller de Physical AI. El punto de partida fue `pick_cup_pos2`, un SmolVLA ajustado previamente sobre 47 demostraciones de levantar una taza blanca, lo que constituye el "warm start" del título. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de imitación robótica.

## Capacidades

- Control robótico de manipulación móvil: genera acciones para dos ruedas, brazo y pinza a partir de estado e imágenes.
- Percepción visual multimodal con dos cámaras simultáneas (frontal y cenital).
- Generación de chunks de acciones (50 pasos) en modo `delta`, adecuado para control en bucle cerrado.
- Ejecución de una tarea específica de pick-up: recoger una taza verde.
- Ajuste fino sobre una política previa (transferencia de la tarea de taza blanca a taza verde).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades conversacionales o multilingües; no es un modelo de lenguaje de propósito general.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Recogida de objetos en robótica educativa: el modelo ejecuta la tarea de coger una taza verde con un robot LEGO SPIKE Prime, sirviendo como ejemplo práctico en talleres y cursos de Physical AI.
- Investigación en imitación visual-motora: permite estudiar el efecto del warm start comparando este checkpoint con el modelo base `lerobot/smolvla_base` y con `pick_cup_pos2` sobre la misma plataforma.
- Prototipado de políticas VLA de bajo coste: con 450 M de parámetros y despliegue sobre Raspberry Pi 4, es viable para laboratorios con presupuesto limitado que quieran reproducir el pipeline LeRobot.
- Benchmark de transferencia entre tareas: el par taza blanca / taza verde permite medir cuánto conocimiento se transfiere al cambiar el objeto con pocas demostraciones (47 y 49 episodios respectivamente).
- Docencia de robótica con hardware asequible: el robot Neil, basado en LEGO y Raspberry Pi, facilita llevar el modelo a aulas sin GPUs de gama alta.
- Evaluación de robustez ante variaciones de iluminación y punto de vista: al usar una cámara cenital fija y una frontal, el modelo se puede emplear para analizar sensibilidad a cambios de escena en tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (fp32) el peso ronda los 1,8 GB, y en fp16 aproximadamente 0,9 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100; para inferencia no se especifican requisitos, pero por tamaño cabría en GPUs de consumo.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060/4060 o superiores), aunque no está confirmado en la información disponible.
- Despliegue: la librería indicada es `lerobot`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de robótica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neil-robot/smolvla_green_cup_warm | 450 M | no disponible | Recoger taza verde (Neil) | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Política VLA base | Apache-2.0 (heredada) | Hugging Face |
| Neil `pick_cup_pos2` | no disponible en la informacion | no disponible | Levantar taza blanca (Neil) | no disponible | No publicado como repo independiente en la informacion |

## Limitaciones y advertencias

- Modelo de tarea única: solo se ha entrenado para recoger una taza verde con el robot Neil; no generaliza a otros objetos, robots o entornos sin reentrenamiento.
- Riesgo de sobreajuste al entorno del taller: 49 demostraciones en una única sesión y con dos cámaras fijas limitan la variabilidad cubierta.
- Sesgos en los datos: las grabaciones incluyen personas identificables y se entrenó con las versiones sin difuminar, lo que plantea consideraciones de privacidad si se redistribuyen los datos originales.
- Sin datos de benchmarks ni métricas de éxito publicadas: no se puede evaluar su rendimiento objetivo frente a alternativas.
- Checkpoint intermedio: corresponde al paso 1.000 de 5.000, elegido por el equipo; puede no ser el de mejor rendimiento final.
- Licencia Apache-2.0 permite uso comercial, pero las marcas LEGO y Raspberry Pi no patrocinan ni endorsan el proyecto; hay que respetar sus condiciones de uso.
- No apto para tareas de lenguaje, código o conversación: es una política de control, no un LLM.
- No se documentan cuantizaciones ni requisitos de hardware de inferencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neil-robot/smolvla_green_cup_warm
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Librería LeRobot: https://github.com/huggingface/lerobot
