# leeswallow/act_grasp_slot3_driver

## Resumen

`act_grasp_slot3_driver` es una política de imitación basada en ACT (Action Chunking Transformer) publicada por el usuario `leeswallow` en Hugging Face, orientada a robótica de manipulación móvil. Concretamente, el modelo aprende únicamente la habilidad de agarrar un destornillador situado en la ranura 3 de una bandeja de brazo abierto, sobre un manipulador móvil GonguBot equipado con brazo OMX.

El modelo se entrenó con la librería LeRobot sobre 15 episodios (numerados 165 a 179) del dataset `leeswallow/gongubot_grasp`, durante 60 000 pasos, con una configuración de *chunk* de 30 acciones y 15 pasos de acción por inferencia. El checkpoint pesa 0,2 GB y contiene 51 596 934 parámetros en formato safetensors.

Su relevancia es acotada pero clara: es un ejemplo de política de imitación especializada en una tarea concreta (picking de un objeto en una posición fija), útil para quien trabaje con LeRobot, ACT y robots móviles GonguBot/OMX, o como referencia para pipelines de entrenamiento de manipulación con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación |
| Parametros totales | 51 596 934 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (*Action Chunking Transformer*), un transformer de imitación que predice bloques de acciones futuras (*action chunks*) a partir de observaciones visuales y del estado del robot. En esta configuración, el chunk es de 30 acciones y se ejecutan 15 pasos de acción por inferencia (`n_action_steps 15`), lo que reduce el error de acumulación típico de políticas de imitación paso a paso.

El entrenamiento se realizó con LeRobot sobre el dataset `leeswallow/gongubot_grasp`, usando exclusivamente 15 episodios (165 a 179) correspondientes a la tarea de agarrar un destornillador en la ranura 3 (bandeja de brazo abierto). Se ejecutaron 60 000 pasos de entrenamiento. La model card indica que esta política aprende *solo* la acción de agarre: el desplazamiento hasta la ranura, el levantamiento y la entrega se resuelven mediante trayectorias de coordenadas externas. No se documentan detalles sobre aumento de datos, RLHF/DPO ni innovaciones adicionales más allá del propio esquema de *action chunking*.

## Capacidades

- Predicción de acciones de manipulación para un brazo OMX montado en un robot móvil GonguBot.
- Ejecución de la habilidad concreta de agarrar un destornillador en la ranura 3 de una bandeja.
- Generación de *action chunks* de 30 acciones con ejecución de 15 pasos por inferencia.
- Integración con el stack LeRobot (carga de checkpoints, inferencia y evaluación).
- Compatible con el nodo de inferencia `il_policy_node.py` del repositorio `gongubot_mobile_robot`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.
- No se documentan capacidades de visión más allá de las observaciones propias de ACT (imágenes de cámara del robot).

## Casos de uso

- **Automatización de picking en laboratorio o almacén**: el modelo ejecuta el agarre de un destornillador en una posición fija de bandeja; combinado con trayectorias de coordenadas para aproximación y retirada, permite montar una estación de recogida repetitiva.
- **Integración en un pipeline de manipulación móvil**: se usa como política de bajo nivel dentro del nodo `il_policy_node.py` del robot GonguBot, encargado de la fase de agarre mientras el sistema de navegación y los waypoints gestionan el resto del ciclo.
- **Referencia para entrenar políticas ACT propias**: sirve como ejemplo reproducible de entrenamiento con LeRobot (15 episodios, 60k pasos, chunk 30 / n_action_steps 15) para quienes quieran replicar el flujo con sus propios datos.
- **Evaluación de imitación con pocos datos**: útil para estudiar cuánta habilidad se aprende con 15 episodios en una tarea de agarre acotada y comparar con configuraciones alternativas de chunk y pasos de entrenamiento.
- **Prototipado de tareas de ensamblaje o mantenimiento**: el agarre de herramientas (destornillador) es el primer paso de secuencias más largas; esta política cubre esa subtarea y se orquesta con el resto de habilidades.
- **Validación de despliegue de checkpoints LeRobot en robot real**: el checkpoint en safetensors y la librería `lerobot` permiten cargarlo directamente en el robot o en un entorno de simulación compatible para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito, tasas de agarre ni comparaciones cuantitativas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Con 51,6 millones de parámetros en safetensors (0,2 GB de repo), el checkpoint es pequeño y cabe holgadamente en cualquier GPU consumer moderna; la memoria real dependerá del tamaño de las imágenes de entrada y del batch.
- **GPU recomendadas**: no se especifican. Por tamaño, una RTX 3060/4060 o superior sería suficiente; para despliegue en robot suele usarse la GPU integrada del propio robot o una Jetson, aunque no hay datos confirmados.
- **Cabe en GPU consumer**: sí, por tamaño de pesos (0,2 GB), aunque no hay requisitos oficiales publicados.
- **Opciones de despliegue**: LeRobot (carga nativa del checkpoint), nodo `il_policy_node.py` del repositorio `gongubot_mobile_robot`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia cualitativa, otras políticas de imitación del ecosistema LeRobot (por ejemplo, políticas ACT o Diffusion Policy entrenadas con LeRobot) comparten el mismo formato de checkpoint y flujo de entrenamiento, pero no se dispone de datos de rendimiento para comparar con este modelo concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `leeswallow/act_grasp_slot3_driver` | 51,6 M | No aplica | No disponible | No disponible | Hugging Face (repo 0,2 GB) |
| Otras políticas ACT en LeRobot | No disponible | No aplica | No disponible | Variable | Hugging Face |
| Diffusion Policy (LeRobot) | No disponible | No aplica | No disponible | Variable | Hugging Face |

## Limitaciones y advertencias

- **Alcance muy restringido**: la política solo aprende el agarre del destornillador en la ranura 3; la aproximación, el levantamiento y la entrega dependen de trayectorias de coordenadas externas.
- **Datos de entrenamiento mínimos**: 15 episodios (165 a 179) y 60 000 pasos; la generalización a variaciones de posición, iluminación, objeto o robot es muy limitada y no está evaluada.
- **Sin métricas publicadas**: no hay tasas de éxito ni benchmarks que permitan estimar fiabilidad en producción.
- **Licencia no disponible**: no se indica licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- **Dependencia del hardware específico**: entrenado para el manipulador móvil GonguBot con brazo OMX; no hay evidencia de que funcione en otras plataformas.
- **Riesgo de alucinación en el sentido de acciones**: como toda política de imitación, puede generar acciones fuera de distribución ante observaciones no vistas; se recomienda supervisión y límites de seguridad en el robot.
- **Idioma y documentación**: la model card está en coreano y no incluye detalles de configuración de entrenamiento más allá de los pasos, chunk y n_action_steps.

## Enlaces

- Hugging Face: https://huggingface.co/leeswallow/act_grasp_slot3_driver
- Dataset: `leeswallow/gongubot_grasp` (referenciado en la model card; no se proporciona URL directa)
- Código: https://github.com/JunYeoby/gongubot_mobile_robot (`mobile_robot_arm/scripts/il_policy_node.py`)
- Librería LeRobot: no se proporciona enlace en la información disponible.
