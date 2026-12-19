# leeswallow/act_grasp_slot3_axe

## Resumen

`act_grasp_slot3_axe` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada para un brazo manipulador móvil OMX del robot Gongubot. El modelo aprende específicamente la tarea de agarrar herramientas colocadas en compartimentos, y su autor indica que reutiliza los mismos pesos que la política de martillo (`act_grasp_slot3`), validada en tres de tres intentos reales con un hacha.

Se trata de un modelo de robótica de propósito muy acotado, no de un modelo de lenguaje: su salida son acciones motoras del manipulador, no texto. Cuenta con 51,6 millones de parámetros y un repositorio de 0,2 GB en formato safetensors, gestionado mediante la librería LeRobot de Hugging Face.

Su relevancia es práctica para el ecosistema de manipulación móvil en código abierto: documenta un pipeline completo de aprendizaje por imitación (dataset de 15 episodios, 60.000 pasos de entrenamiento, chunk de 30 acciones con 15 pasos de acción) y un nodo de integración en ROS/robot real publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.596.934 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de acciones, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de transformador diseñada para aprendizaje por imitación en robótica: predice un bloque ("chunk") de acciones futuras a partir de la observación actual, lo que reduce el error de acumulación típico de las políticas paso a paso. En este caso el chunk es de 30 acciones y se ejecutan 15 pasos de acción antes de volver a inferir.

El entrenamiento se realizó durante 60.000 pasos sobre el dataset `leeswallow/gongubot_grasp`, compuesto por 15 episodios (identificados como 150 a 164). No se documenta en la información disponible el número de tokens, la composición del dataset, ni si se aplicó RLHF o DPO (no aplica en este tipo de política). El autor señala que los pesos son los mismos que los de la política de martillo `act_grasp_slot3`, entrenada con el mismo conjunto de episodios.

## Capacidades

- Ejecución de una tarea motora concreta: agarrar una herramienta situada en un compartimento con un brazo OMX de manipulador móvil.
- Generación de trayectorias de acción en bloques (chunk de 30, ejecución de 15 pasos).
- Reutilización de pesos entre herramientas (martillo y hacha) según indica el autor.
- Integración con un nodo de política de imitación en el repositorio `gongubot_mobile_robot`.
- No dispone de generación de texto, razonamiento, código, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Automatización de recogida de herramientas en almacén: el modelo permite que el manipulador móvil agarre una herramienta de un compartimento concreto sin programación explícita de trayectorias, usando la política entrenada sobre 15 episodios demostrados.
- Validación de pipelines de aprendizaje por imitación: sirve como referencia reproducible para equipos que quieran montar un flujo LeRobot completo (dataset, entrenamiento ACT, despliegue en robot) con un caso de uso acotado.
- Investigación en manipulación móvil: útil como punto de partida para estudiar la transferencia de pesos entre tareas de agarre (martillo frente a hacha) y el efecto del chunking en la precisión de agarre.
- Pruebas de integración en ROS: el nodo `il_policy_node.py` del repositorio del autor permite conectar la política a un robot real o simulado para pruebas de extremo a extremo.
- Benchmark interno de agarre: al ser una tarea de una sola acción, permite medir tasas de éxito de agarre (el autor reporta 3/3 en hacha) y comparar variantes de entrenamiento.
- Demostración educativa de robótica de código abierto: adecuado para talleres o cursos donde se explique ACT con un ejemplo real y de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es una tasa de éxito de 3/3 en pruebas reales con hacha, sin protocolo detallado ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 millones de parámetros, el modelo es muy pequeño y cabe holgadamente en GPU de consumo, aunque no se documenta la huella exacta.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM sería suficiente, pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (51,6 M de parámetros), aunque no se especifica el modelo mínimo.
- Opciones de despliegue: librería LeRobot de Hugging Face; el autor publica un nodo de integración (`mobile_robot_arm/scripts/il_policy_node.py`) en GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de acciones).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_grasp_slot3_axe | 51,6 M | no aplica | 3/3 en hacha (autor) | no disponible | Hugging Face (LeRobot) |
| act_grasp_slot3 (martillo) | no disponible | no aplica | no disponible | no disponible | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | no disponible | no aplica | no disponible | variable | Hugging Face (LeRobot) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única referencia directa es la política de martillo del mismo autor, que comparte pesos.

## Limitaciones y advertencias

- Tarea extremadamente acotada: solo aprende a agarrar una herramienta en un compartimento; no generaliza a otras tareas ni objetos sin reentrenamiento.
- Dataset muy pequeño (15 episodios), lo que limita la robustez ante variaciones de iluminación, posición o tipo de herramienta.
- No se documenta licencia, por lo que el uso comercial queda sin marco legal explícito.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje.
- El rendimiento reportado (3/3) es una validación anecdótica sin protocolo estadístico ni condiciones detalladas.
- Depende de la integración específica con el robot Gongubot y el brazo OMX; su uso en otro hardware requeriría adaptación.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/leeswallow/act_grasp_slot3_axe
- Dataset: `leeswallow/gongubot_grasp` (referenciado en la model card)
- Código: https://github.com/JunYeoby/gongubot_mobile_robot (`mobile_robot_arm/scripts/il_policy_node.py`)
- Librería: LeRobot (Hugging Face)
