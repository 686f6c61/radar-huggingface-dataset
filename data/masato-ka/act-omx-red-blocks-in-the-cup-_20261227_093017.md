# masato-ka/act-omx-red-blocks-in-the-cup._20261227_093017

## Resumen

`act-omx-red-blocks-in-the-cup._20261227_093017` es una política de robótica entrenada mediante imitación con el método Action Chunking with Transformers (ACT), publicada por el usuario masato-ka y empaquetada con la librería LeRobot. El modelo implementa una política visuomotora que recibe el estado articular del robot y una imagen cenital de 640x480, y predice bloques de acciones de 6 dimensiones para controlar un brazo manipulador de tipo `omx_follower`.

El problema que resuelve es concreto: la tarea "Put the red blocks in the cup" (introducir bloques rojos en una taza), aprendida a partir de 10 episodios teleoperados y 17.219 fotogramas a 30 FPS. ACT aborda tareas de manipulación de precisión prediciendo fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y la varianza temporal en tareas de contacto.

Es relevante porque ejemplifica el flujo actual de robótica open source: entrenamiento local ligero (20.000 pasos, batch 8, optimizador AdamW) y publicación directa en el Hub con pesos safetensors de 51,6 millones de parámetros, en un repositorio de apenas 0,2 GB. Su alcance es reducido y específico: una tarea, un tipo de robot, una cámara y una configuración de grasping, sin extensión multilingüe ni generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): codificador visual + transformer con cabeza de predicción de acciones y decodificación en bloques |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de política robótica; no maneja contexto de texto) |
| Tipos de cuantizacion | No disponible (formato safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; entrada visual y estado articular) |
| Licencia | No disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice *chunks* de acciones cortos en lugar de un único paso. La arquitectura combina un backbone de visión para la observación de tipo `VISUAL` de forma `(3, 480, 640)` (cámara `overhead`, una sola vista) con un transformer que atiende conjuntamente la imagen y el estado del robot de forma `(6,)` (6 grados de libertad de articulaciones), y produce una secuencia de acciones futuras con salida de forma `(6,)` por paso. El entrenamiento se realiza desde datos teleoperados, de modo que la política aprende a reproducir la trayectoria humana en la tarea de colocar bloques rojos en una taza.

El dataset de entrenamiento es `masato-ka/omx-red-blocks-in-the-cup._20261227_093017`, con 10 episodios y 17.219 fotogramas grabados a 30 FPS. La configuración reportada es de 20.000 pasos de entrenamiento, batch size 8, optimizador AdamW, tasa de aprendizaje 1e-05, semilla 1000 y versión de LeRobot 0.7.2. No se documenta número de tokens ni composición de dataset más allá del recuento de episodios y fotogramas, ni si hubo etapas adicionales de refinamiento (RLHF/DPO no aplica a un modelo de política robótica). No se mencionan innovaciones técnicas propias de este checkpoint más allá de las propias del método ACT descrito en el paper 2304.13705.

## Capacidades

- Generación de acciones de control robótico: predice `action` de dimensión (6,) a partir de `observation.state` (6,) y una imagen cenital (3, 480, 640).
- Imitación de una tarea específica de manipulación: colocar bloques rojos en una taza ("Put the red blocks in the cup.").
- Predicción en *chunks* de acciones (ACT), orientada a trayectorias de precisión con contacto y grasping.
- Entrada visual única: una cámara `overhead`; no soporta vistas múltiples según los metadatos del checkpoint.
- Integración nativa con el ecosistema LeRobot: ejecución mediante `lerobot-rollout` y reentrenamiento mediante `lerobot-train`.
- Soporte de ejecución remota o local desde el Hub de Hugging Face usando el campo `--policy.path`.
- No soporta tool calling, agentes multi-paso, razonamiento simbólico, generación de texto, visión general ni capacidades multilingües: estas no aparecen en la model card y no son coherentes con el pipeline `robotics`.

## Casos de uso

- Automatización de una celda de pick-and-place: ejecutar el checkpoint sobre un brazo `omx_follower` con cámara cenital para depositar bloques rojos en una taza, usando `lerobot-rollout --strategy.type=base --policy.path=... --task="Put the red blocks in the cup."`.
- Banco de pruebas de manipulación de precisión: replicar el montaje del dataset (10 episodios, 30 FPS, cámara `overhead` a 640x480) para medir variaciones de éxito con respecto a la reproducción del mono del teleoperador.
- Punto de partida para *fine-tuning* en tareas similares: modificar o ampliar el dataset de 10 episodios y reentrenar con `lerobot-train --policy.type=act --policy.device=cuda`, reutilizando la configuración (batch 8, lr 1e-05, AdamW).
- Prototipado en laboratorio de aprendizaje por imitación: usar el checkpoint como referencia para validar la cadena completa de hardware, calibración de cámaras y grabación de datos antes de escalar a tareas más complejas.
- Investigación en evaluaciones de politiques robóticas: servir como baseline task-specific para comparar con otros métodos de imitación (por ejemplo, difusión de políticas) sobre la misma tarea y el mismo robot.
- Despliegue de demostración educativa: grabar y visualizar la trayectoria del robot con `lerobot-rollout` durante un número acotado de segundos (`--duration=60`) para ilustrar el ciclo datos-entrenamiento-despliegue con LeRobot 0.7.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye explícitamente la línea "No evaluation results have been provided for this policy yet.", de modo que no existen tasas de éxito, número de ensayos ni condiciones de evaluación reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia de magnitud, un checkpoint de 51,7 millones de parámetros en safetensors dentro de un repo de 0,2 GB implica requisitos de memoria moderados (del orden de pocos cientos de MB para los pesos en precisión flotante y algo más para el cómputo de la imagen), pero no hay cifras publicadas.
- GPU recomendadas: no especificadas por el autor. El comando de entrenamiento de la tarjeta usa `--policy.device=cuda`, indicando que se entrenó en GPU NVIDIA.
- GPU de consumo: no disponible como dato oficial. Por tamaño de checkpoint es plausible su ejecución en GPU de gama media, pero la tarjeta no confirma ningún modelo concreto.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento); la integración con vLLM, TGI, llama.cpp u Ollama no aplica a una política robótica.
- Latencia y throughput: no disponibles. El sistema debe operar a 30 FPS (frecuencia de grabación del dataset) para ser consistente con la dinámica de entrenamiento, pero no se reportan tiempos reales de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye checkpoints comparables del mismo autor ni referencias a otras políticas ACT del mismo tipo de robot, así que no es posible construir una comparativa con datos verificables.

## Limitaciones y advertencias

- Alcance extremadamente reducido: entrenado exclusivamente para la tarea "Put the red blocks in the cup." y para un robot `omx_follower` con una cámara `overhead`. Cualquier cambio de tarea, robot, cámara o iluminación puede degradar el rendimiento.
- Visión monocámara: solo se ha entrenado con una vista cenital a 480x640; la oclusión o cambios de encuadre no están cubiertos por la configuración declarada.
- Dataset pequeño: 10 episodios y 17.219 fotogramas, lo que limita la diversidad de posiciones de objetos y condiciones de agarre representadas.
- Sin evaluación publicada: no hay tasa de éxito verificable ni número de ensayos; no es posible afirmar que la política funcione en producción.
- Licencia no disponible: la model card indica "[More Information Needed]", por lo que no se puede confirmar el uso comercial ni la redistribución.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de lenguaje; el riesgo análogo es la deriva de la política fuera de la distribución observada (por ejemplo, objetos nuevos o distractores), que puede producir acciones erráticas.
- Idiomas: no disponible. No es un modelo de lenguaje; no procesa textos salvo la cadena de tarea de la interfaz de LeRobot.
- Entorno de ejecución: la tarjeta asume LeRobot 0.7.2 y un puerto y cámaras específicos del montaje del autor; los marcadores `<...>` en los comandos deben rellenarse con los valores de cada máquina y los nombres de cámara deben coincidir con las claves de observación del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masato-ka/act-omx-red-blocks-in-the-cup._20261227_093017
- Dataset de entrenamiento: https://huggingface.co/datasets/masato-ka/omx-red-blocks-in-the-cup._20261227_093017
- Visualización del dataset (Space de LeRobot): https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/omx-red-blocks-in-the-cup._20261227_093017
- Paper de ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento (imitación): https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
