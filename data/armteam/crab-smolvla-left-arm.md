# armteam/crab-smolvla-left-arm

## Resumen

Crab SmolVLA Left Arm es un modelo de vision-lenguaje-acción (VLA) especializado en manipulación robótica de un solo brazo, desarrollado por el equipo armteam. Se trata de un ajuste fino del modelo base SmolVLA de Hugging Face (lerobot/smolvla_base, 450M parámetros) orientado específicamente al brazo izquierdo de un manipulador móvil bimanual denominado Crab. El modelo traduce observaciones visuales y lenguaje natural en comandos de posición articular absoluta de 6 grados de libertad (DOF), lo que permite controlar directamente el brazo robótico a partir de instrucciones y cámaras.

El modelo es relevante porque demuestra el patrón de reutilización de un VLA pequeño (450M parámetros) mediante ajuste fino con muy pocas demostraciones: solo 27 episodios repartidos en 3 tareas (huevos, lata y gofres). Esto ilustra la viabilidad de adaptar modelos VLA genéricos a hardware robótico concreto con recursos modestos, en este caso una única RTX 4090 durante aproximadamente 3,5 horas y 50.000 pasos de entrenamiento. El resultado es un checkpoint de 0,9 GB con una pérdida de validación de 0,46.

La ficha técnica que sigue se basa exclusivamente en la model card del autor y en los metadatos de Hugging Face. No se dispone de información sobre benchmarks, idiomas, cuantizaciones ni detalles completos de la arquitectura más allá de lo indicado. El modelo se distribuye bajo licencia Apache 2.0 y está vinculado a la publicación HapticVLA presentada en IROS 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA (transformer multimodal con cabeza de acciones) |
| Parametros totales | 450M (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`best/model.pt`) |
| Espacio de acciones | 6-DOF posiciones articulares absolutas (indices 0-5) |
| Entradas | 3 camaras a 256x256 |
| Tamano del repositorio | 0,9 GB |
| Modelo base | lerobot/smolvla_base |

## Arquitectura y entrenamiento

El modelo se construye sobre SmolVLA, un VLA de 450M parámetros que combina percepción visual, comprensión de lenguaje y generación de acciones motoras en un único transformer. La cabeza de acciones produce posiciones articulares absolutas de 6 grados de libertad correspondientes a los índices 0 a 5 del espacio de acciones del brazo izquierdo del robot Crab. La entrada visual procede de tres cámaras a resolución 256x256.

El ajuste fino se realizó durante 50.000 pasos en una RTX 4090 (unas 3,5 horas) con AdamW, tasa de aprendizaje 1e-4, weight decay 0,01 y batch efectivo de 32 (8 x 4 de acumulación de gradientes). Se aplicó aumento de datos con ColorJitter y RandomResizedCrop. El conjunto de entrenamiento consta de solo 27 demostraciones repartidas en tres tareas (huevos, lata y gofres), lo que da lugar a una pérdida de validación de 0,46. No se detalla en la información disponible si hubo RLHF, DPO ni la composición exacta del dataset más allá de estas cifras.

## Capacidades

- Generación de comandos de posición articular de 6-DOF para el brazo izquierdo de un manipulador móvil bimanual.
- Percepción visual multimodal a partir de tres cámaras simultáneas a 256x256.
- Condicionamiento por instrucciones en lenguaje natural para ejecutar tareas de manipulación concretas.
- Manipulación de objetos en tres tareas específicas: huevos, lata y gofres.
- Integración en un pipeline robótico completo mediante el repositorio del proyecto Crab.
- No se ha documentado soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos especiales como thinking o audio.

## Casos de uso

- Manipulación robótica de un solo brazo en el robot Crab: el modelo genera posiciones articulares absolutas de 6-DOF a partir de las tres cámaras y la instrucción, permitiendo ejecutar tareas de recogida y colocación de objetos como huevos, latas o gofres en el brazo izquierdo del manipulador.
- Investigación en aprendizaje por imitación con pocas demostraciones: con solo 27 episodios de entrenamiento, sirve como caso de estudio para evaluar la adaptación de VLA pequeños a hardware concreto y comparar la eficiencia de ajuste fino frente a entrenamiento desde cero.
- Reproducción de experimentos académicos: el checkpoint y la configuración de entrenamiento permiten reproducir el ajuste fino descrito en el paper HapticVLA (IROS 2026) en una única GPU de consumo.
- Desarrollo de pipelines de control bimanual: al estar especializado en el brazo izquierdo, se puede combinar con un modelo equivalente para el brazo derecho dentro de una arquitectura de control bimanual coordinada.
- Prototipado en laboratorio con hardware de gama media: el tamaño de 450M parámetros y las 3,5 horas de entrenamiento en una RTX 4090 lo hacen adecuado para iterar rápidamente en entornos de investigación con recursos limitados.
- Base para ajuste fino en nuevas tareas de manipulación: al derivar de SmolVLA y tener licencia Apache 2.0, puede reutilizarse como punto de partida para otras tareas de manipulación con pocas demostraciones.
- Evaluación de robustez ante variaciones visuales: el uso de ColorJitter y RandomResizedCrop en el entrenamiento permite probar la generalización del modelo ante cambios de iluminación y encuadre en entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una pérdida de validación de 0,46 tras 50.000 pasos de entrenamiento, sin comparaciones con otros modelos ni métricas de éxito en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M parámetros en precisión completa se sitúa en torno a 2 GB de pesos, aunque el pipeline completo con tres cámaras y el entorno de LeRobot puede requerir más memoria.
- GPU de entrenamiento documentada: una única RTX 4090 durante aproximadamente 3,5 horas para 50.000 pasos.
- Cabe en GPU de consumo: sí, el ajuste fino se realizó en una RTX 4090, lo que confirma viabilidad en hardware consumer de gama alta.
- Opciones de despliegue: el autor indica carga mediante `torch.load("best/model.pt")` y remite al repositorio de GitHub del proyecto Crab para el pipeline de inferencia completo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crab SmolVLA Left Arm | 450M | no disponible | Manipulacion 6-DOF brazo izquierdo | Apache 2.0 | Hugging Face (armteam/crab-smolvla-left-arm) |
| lerobot/smolvla_base | 450M | no disponible | VLA generalista base | no disponible en la informacion | Hugging Face (lerobot/smolvla_base) |
| Otros VLA de referencia (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | Manipulacion generalista | no disponible en la informacion | no disponible en la informacion |

La comparación se limita al modelo base, ya que la información proporcionada no incluye datos de benchmarks ni especificaciones de alternativas que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Especialización estrecha: entrenado únicamente para el brazo izquierdo del robot Crab y para tres tareas concretas (huevos, lata, gofres); no se espera generalización a otros brazos, tareas u objetos sin nuevo ajuste fino.
- Conjunto de entrenamiento muy reducido: 27 demostraciones pueden provocar sobreajuste y escasa robustez ante variaciones de entorno, iluminación u objetos no vistos.
- Pérdida de validación de 0,46 sin métricas de éxito en tarea: no se reporta tasa de éxito real en el robot, por lo que el rendimiento práctico es incierto.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución: la model card no documenta evaluación de seguridad ni de fallos.
- Idiomas no especificados: no se detalla en qué idioma se proporcionan las instrucciones de condicionamiento.
- Formato de pesos propietario del pipeline: requiere el repositorio del proyecto Crab y `torch.load`, lo que añade dependencias de código externo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del base SmolVLA cuyas condiciones deben verificarse por separado.
- No apto para producción sin validación adicional: es un checkpoint de investigación con 5 descargas y sin likes, sin evidencia de despliegue en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armteam/crab-smolvla-left-arm
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Repositorio del proyecto Crab: https://github.com/Advanced-Robotic-Manipulation/crab
- Paper HapticVLA (IROS 2026), DOI: 10.1109/IROS61738.2026.11777360
