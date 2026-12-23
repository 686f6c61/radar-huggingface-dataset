# Morris0401/act-toyblocks-l1r-40

## Resumen

ACT (Action Chunking with Transformers) es una política de imitación para robótica desarrollada sobre la librería LeRobot (versión 0.4.4). El checkpoint `act-toyblocks-l1r-40`, publicado por el usuario Morris0401, corresponde a un experimento de control aleatorio (random control) dentro de un proyecto académico de aprendizaje con pocos datos: se entrenó con 40 demostraciones (20 iniciales más 20 adicionales colocadas aleatoriamente) para la tarea de recogida de bloques de juguete.

El modelo emplea un backbone ResNet18 para extraer características visuales y una política ACT con action chunking de 100 pasos, entrenada desde cero durante 40.000 pasos con batch size 32. Con 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para evaluación en simulación y reproducción de experimentos, no para despliegue en producción.

Su relevancia radica en que sirve como línea base de comparación frente a la política principal del proyecto (L2-T-60, con 96/100 de éxito en las mismas escenas), lo que permite medir el impacto de la cantidad y calidad de datos de demostración en el rendimiento de una política de imitación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet18 |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.4.4 |
| Pipeline | robotics |
| Tamaño del repositorio | 0,2 GB |
| Action chunk | 100 pasos |
| Pasos de entrenamiento | 40.000 |
| Batch size | 32 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers), una política de imitación diseñada para tareas de manipulación robótica que predice bloques de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. El backbone visual es una ResNet18 que procesa las observaciones de cámara, y sobre ella se aplica un transformer que genera las secuencias de acciones.

El entrenamiento se realizó desde cero durante 40.000 pasos con batch size 32, utilizando el dataset `Morris0401/toyblocks-l1r-40`, compuesto por 40 demostraciones: 20 demostraciones iniciales más 20 adicionales con colocaciones aleatorias de los bloques. No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni sobre el uso de RLHF o DPO (no aplicables en el contexto de una política de imitación robótica). Cada política del proyecto proviene de una única ejecución de entrenamiento.

## Capacidades

- Control robótico mediante imitación para la tarea de recogida de bloques de juguete (toy blocks collection).
- Predicción de action chunks de 100 pasos para secuencias de manipulación.
- Procesamiento de observaciones visuales mediante backbone ResNet18.
- Evaluación en simulación con métricas de tasa de éxito por semilla.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos académicos: el checkpoint se publica específicamente para reproducir las comparativas del informe del proyecto, permitiendo verificar los resultados de éxito (84/100) en las escenas de evaluación.
- Línea base de comparación en estudios de pocos datos: sirve para cuantificar el efecto de añadir demostraciones aleatorias frente a demostraciones curadas, comparando con la política principal L2-T-60 (96/100).
- Evaluación de políticas de imitación en simulación: permite validar el pipeline de entrenamiento ACT de LeRobot 0.4.4 con un conjunto de datos pequeño y controlado.
- Investigación sobre action chunking: el tamaño de chunk de 100 pasos lo convierte en un punto de referencia para estudiar el efecto del horizonte de predicción en tareas de manipulación.
- Docencia y formación en robótica de aprendizaje: al ser un modelo compacto (0,2 GB, ~51,7 M de parámetros) y entrenado desde cero, es adecuado como ejemplo didáctico de entrenamiento de políticas ACT.
- Pruebas de integración con LeRobot: permite verificar la carga de checkpoints safetensors y la ejecución de políticas en el ecosistema LeRobot antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Evaluación formal en simulación | Éxitos |
|---|---|
| Semilla 101 | 43/50 |
| Semilla 202 | 41/50 |
| Total | 84/100 |

Como referencia, la política principal del proyecto (L2-T-60) obtiene 96/100 en las mismas escenas. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de una política robótica y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos en safetensors, la huella en memoria es reducida (el repositorio completo ocupa 0,2 GB), por lo que es previsible que quepa en GPUs de consumo, aunque no se confirma con datos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño del modelo es plausible en RTX 4090 y gamas similares, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot 0.4.4 (librería declarada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-toyblocks-l1r-40 (este) | 51.673.736 | no aplica | 84/100 en simulación | no disponible | Hugging Face (Morris0401) |
| act-toyblocks-l2t-60 | no disponible | no aplica | 96/100 en las mismas escenas | no disponible | Hugging Face (Morris0401) |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

La única alternativa directamente comparable documentada es la política principal del mismo proyecto, L2-T-60, que supera a este checkpoint en 12 puntos porcentuales de tasa de éxito. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse con solo 40 demostraciones, es previsible una cobertura limitada de configuraciones de la tarea, aunque no se documenta explícitamente.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; en robótica el riesgo equivalente es la generalización pobre a escenas no vistas, no cuantificada en la información disponible.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: el checkpoint se publica para reproducir comparativas de un informe académico, no como política lista para producción; proviene de una única ejecución de entrenamiento; el rendimiento se midió únicamente en simulación (84/100), sin validación en entorno real; el número de descargas y likes es 0, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morris0401/act-toyblocks-l1r-40
- Dataset de entrenamiento: https://huggingface.co/datasets/Morris0401/toyblocks-l1r-40
- Política principal del proyecto (L2-T-60): https://huggingface.co/Morris0401/act-toyblocks-l2t-60
- Código y pasos de reproducción: https://github.com/morris0401/physical-ai26-course-project/tree/main/experiments/lowdata
