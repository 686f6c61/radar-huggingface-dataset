# neil-robot/smolvla_pick_cup_angle

## Resumen

SmolVLA para Neil: pick up the cup es una política vision-language-action (VLA) afinada a partir de `lerobot/smolvla_base` que controla a Neil, un manipulador móvil de código abierto construido con elementos LEGO SPIKE Prime, una Raspberry Pi 4 y un Build HAT. El modelo recibe el estado del robot (ángulos de las ruedas, posición del brazo y de la pinza), una instrucción en lenguaje natural ("pick up the cup") y dos imágenes de cámara, y emite secuencias de 50 acciones para los cuatro motores del robot. Resuelve una tarea concreta: desplazarse hasta un vaso de papel sobre una mesa y levantarlo.

El checkpoint corresponde al paso 10.000 de un entrenamiento realizado con LeRobot 0.6.1 sobre 46 demostraciones teleoperadas con mando (4.989 fotogramas a 10 fps), y fue seleccionado por su autora, Qiqian Qiu, como el mejor de sus modelos para la tarea del vaso. Con 450 millones de parámetros y un repositorio de 0,9 GB, es un modelo pequeño orientado a investigación en robótica de bajo coste, no a despliegue generalista.

Su relevancia es doble: por un lado demuestra que un VLA compacto puede ejecutar tareas de manipulación sobre hardware educativo asequible; por otro, ilustra el flujo completo de LeRobot (dataset, entrenamiento, checkpoint e inferencia en robot real) con una licencia Apache-2.0 que facilita la reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), política de imitación con salida en chunks de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés: "pick up the cup") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, una política VLA de la familia SmolVLA integrada en LeRobot. La arquitectura combina un codificador visual y de lenguaje con un cabezal de política que predice chunks de 50 acciones para los cuatro motores (dos ruedas, brazo y pinza). Las entradas son el estado del robot (ángulo acumulado de cada rueda desde el inicio de la ejecución, posiciones del brazo y de la pinza), la instrucción textual de la tarea y dos cámaras: `camera1`, la Pi Camera frontal del robot, y `camera2`, un teléfono situado sobre la mesa con vista cenital. La salida sigue el modo de acción `angle` del código de inferencia de Neil.

El entrenamiento se realizó con LeRobot 0.6.1 durante 10.000 pasos, con batch de 32, tasa de aprendizaje 1e-4, 1.000 pasos de warm-up, decaimiento coseno y semilla 1000, sobre una única NVIDIA A100 durante aproximadamente 50 minutos. El dataset `pick_cup_angle` contiene 46 demostraciones teleoperadas con mando, 4.989 fotogramas a 10 fps, para la tarea "pick up the cup". Se guardó un checkpoint cada 2.000 pasos y el publicado es el del paso 10.000. No se documenta uso de RLHF ni DPO; se trata de aprendizaje por imitación supervisado.

## Capacidades

- Control visomotor de un manipulador móvil: convierte observaciones visuales y estado propioceptivo en acciones de motor.
- Seguimiento de instrucciones de tarea en lenguaje natural, limitado a la tarea entrenada ("pick up the cup").
- Fusión de dos vistas de cámara (frontal en el robot y cenital sobre la mesa).
- Predicción de chunks de 50 acciones, lo que reduce la frecuencia de inferencia necesaria.
- Control de cuatro grados de libertad efectivos: dos ruedas diferenciales, brazo y pinza.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingües ni de propósito general; es una política específica de tarea.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como referencia reproducible de un pipeline completo de LeRobot (dataset, entrenamiento en A100, checkpoint e inferencia) para estudiar cómo escala el rendimiento con el número de demostraciones.
- Manipulación de bajo coste en educación: desplegar un VLA sobre un robot LEGO SPIKE Prime con Raspberry Pi 4 permite montar prácticas de robótica e IA sin hardware industrial.
- Base para ajuste fino en nuevas tareas: al partir de `smolvla_base` y estar bajo Apache-2.0, puede reentrenarse con un dataset propio de pocas decenas de demostraciones para tareas análogas de recogida.
- Evaluación de políticas en mesa de laboratorio: la configuración con cámara cenital y cámara frontal sirve para comparar esquemas de observación y su impacto en la tasa de éxito.
- Punto de partida para investigación en chunking de acciones: el tamaño de chunk de 50 acciones es un parámetro directamente modificable para estudiar latencia frente a reactividad.
- Demostración de extremo a extremo en robótica móvil: integra locomoción diferencial y manipulación en una sola política, útil para ilustrar arquitecturas VLA en docencia y divulgación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en precisión de 16 bits el peso ronda los 0,9 GB, por lo que en la práctica cabe en GPUs de consumo, aunque el dato no está confirmado por el autor.
- GPU de entrenamiento documentada: una NVIDIA A100, 10.000 pasos en aproximadamente 50 minutos.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM libre debería poder ejecutar la inferencia, pero no hay cifras publicadas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,9 GB), aunque no se especifica un modelo concreto.
- Opciones de despliegue: la librería `lerobot` (versión 0.6.1 en entrenamiento) con el código de inferencia de Neil; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neil-robot/smolvla_pick_cup_angle | 450 M | no disponible | Recoger un vaso (Neil) | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Política VLA base, ajustable | Apache-2.0 (según modelo derivado) | Hugging Face |
| Políticas de imitación tipo ACT/diffusion policy en LeRobot | no disponible | no disponible | Manipulación por imitación | variable | Repositorio LeRobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo ejecuta la tarea "pick up the cup" en la configuración física de Neil; no generaliza a otras instrucciones ni a otros robots.
- Dependencia del entorno: requiere la misma disposición de cámaras (Pi Camera frontal y teléfono cenital) y las mismas escalas de estado y acción que en el entrenamiento.
- Dataset pequeño: 46 demostraciones y 4.989 fotogramas implican riesgo de sobreajuste y baja robustez ante cambios de iluminación, posición de objetos o del propio robot.
- Riesgo de alucinación motora: al ser una política de imitación, puede producir acciones plausibles pero incorrectas sin señal de incertidumbre.
- Privacidad: las grabaciones originales muestran personas identificables del laboratorio; el modelo se entrenó con las grabaciones sin desenfocar, aunque no se publican hasta difuminar los rostros.
- Licencia Apache-2.0 permite uso comercial, pero las marcas LEGO y SPIKE y Raspberry Pi no patrocinan ni respaldan el proyecto; su uso está sujeto a las condiciones de sus titulares.
- No hay información sobre sesgos demográficos, rendimiento en producción ni métricas de tasa de éxito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neil-robot/smolvla_pick_cup_angle
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- LeRobot (librería): https://github.com/huggingface/lerobot
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales específicos de este checkpoint.
