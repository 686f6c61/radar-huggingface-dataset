# kiteml/G1-ego-test-smolvla

## Resumen

G1-ego-test-smolvla es una política robótica basada en SmolVLA, un modelo de visión-lenguaje-acción (VLA) publicado por Hugging Face en el paper arXiv:2506.01844 y afinado aquí por el usuario kiteml sobre el dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset`. El modelo parte del checkpoint base `lerobot/smolvla_base` y se ha entrenado durante 20.000 pasos con un tamaño de lote de 64 para la tarea concreta de introducir una tostada en una tostadora usando un robot Unitree G1 equipado con manos Dex3.

Con 450.046.176 parámetros (aproximadamente 450 millones) y un tamaño de repositorio de 1,2 GB en formato safetensors, se trata de un modelo compacto orientado a inferencia en bucle cerrado sobre hardware robótico. La política consume el estado articular del robot (28 dimensiones) y cuatro cámaras RGB de 480×640 (dos de cabeza o vista alta y dos de muñeca) para producir una acción de 28 dimensiones.

Su relevancia radica en que demuestra el flujo completo de afinado de un VLA pequeño sobre un dataset de manipulación bimanual con manos diestras, reproducible mediante la librería LeRobot. No obstante, el propio autor indica que no se publica tasa de éxito para este checkpoint, por lo que debe tratarse como un artefacto experimental y no como una política validada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción basada en transformer, según paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Entradas | observation.state (28), 4 imágenes 3×480×640 (cam_left_high, cam_right_high, cam_left_wrist, cam_right_wrist) |
| Salidas | action (28) |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | unitreerobotics/G1_Dex3_ToastedBread_Dataset |
| Pasos de entrenamiento | 20.000 |
| Batch size | 64 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844, una política de visión-lenguaje-acción de tamaño reducido diseñada para control robótico. La política combina observaciones visuales de múltiples cámaras con el estado propioceptivo del robot y genera comandos de acción continuos, en este caso un vector de 28 dimensiones que corresponde a las articulaciones y manos del Unitree G1 con manos Dex3.

El entrenamiento consiste en un ajuste fino supervisado (behavior cloning) sobre el dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset`, partiendo de `lerobot/smolvla_base` durante 20.000 pasos con batch size 64. No se documenta en la información disponible el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal específicas de este checkpoint.

## Capacidades

- Generación de acciones robóticas continuas de 28 dimensiones a partir de observaciones multimodales.
- Fusión de cuatro flujos de imagen RGB (vistas altas izquierda y derecha, y vistas de muñeca izquierda y derecha) con el estado articular del robot.
- Control de manipulación bimanual con manos diestras Dex3 sobre el robot humanoide Unitree G1.
- Ejecución de una tarea específica de pick-and-place: colocar una tostada en una tostadora.
- Integración con el ecosistema LeRobot para carga, preprocesado y postprocesado de políticas.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling ni agentes multi-paso, al no ser un modelo de lenguaje generalista.

## Casos de uso

- Investigación en aprendizaje por imitación: el checkpoint sirve como punto de partida reproducible para estudiar el ajuste fino de SmolVLA sobre datasets de manipulación bimanual con manos diestras, comparando configuraciones de entrenamiento (pasos, batch size) frente al modelo base.
- Reproducción de experimentos de VLA en robótica humanoide: permite validar el pipeline completo de LeRobot (carga de política, preprocesadores y postprocesadores) sobre el robot Unitree G1 en un entorno controlado de laboratorio.
- Benchmark interno de tareas de pick-and-place: al estar entrenado sobre una tarea concreta (tostada en tostadora), puede usarse como referencia para medir la degradación o mejora al transferir a otras tareas de manipulación.
- Desarrollo de sistemas de control visual multi-cámara: el modelo ejemplifica cómo combinar dos vistas de cabeza y dos de muñeca con estado propioceptivo, útil para diseñar arquitecturas de percepción en robots humanoides.
- Prototipado de políticas para manos diestras: el vector de acción de 28 dimensiones y las entradas de 28 dimensiones de estado sirven de plantilla para tareas que requieran control fino de dedos en manos Dex3.
- Docencia y formación en robótica con IA: como ejemplo práctico de ajuste fino de un VLA pequeño (450M parámetros) con LeRobot, adecuado para cursos y talleres sobre políticas robóticas.
- Base para experimentos de evaluación de robustez: al no publicarse tasa de éxito, puede emplearse para diseñar protocolos de evaluación propios que midan la fiabilidad real del checkpoint en el entorno físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (1,2 GB de repositorio), la inferencia en precisión completa requeriría del orden de 2 a 4 GB de VRAM, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Al tratarse de una política robótica de 450M de parámetros, es plausible su ejecución en GPUs de gama media, pero no se documenta hardware de referencia.
- Cabe en GPU de consumo: no confirmado en la documentación; por tamaño de parámetros es compatible con GPUs de consumo modernas, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (librería oficial indicada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/G1-ego-test-smolvla | 450.046.176 | no disponible | Política VLA para G1 + Dex3 (tostada en tostadora) | no disponible | Hugging Face (4 descargas) |
| lerobot/smolvla_base | no disponible en la información | no disponible | Política VLA base de SmolVLA | no disponible | Hugging Face |
| Otros VLA de manipulación (p. ej. familias OpenVLA, pi0) | no disponible en la información | no disponible | Políticas visión-lenguaje-acción generales | no disponible | no disponible |

La comparación se limita al modelo base `lerobot/smolvla_base`, del que este checkpoint es un ajuste fino. No se dispone de datos de rendimiento ni de licencia de ninguno de los dos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No se publica tasa de éxito del checkpoint, por lo que su fiabilidad real en la tarea es desconocida.
- El modelo está especializado en una única tarea (colocar una tostada en una tostadora) y no generaliza a otras tareas sin reentrenamiento.
- La licencia no está disponible, lo que impide determinar si se permite uso comercial o redistribución.
- Los idiomas soportados no están disponibles; al ser una política robótica, la dimensión lingüística no aplica de forma directa.
- El número de descargas (4) y de likes (0) sugiere que es un checkpoint experimental sin validación comunitaria.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos de lenguaje, pero sí existe el riesgo propio de las políticas de behavior cloning: fallos de generalización ante variaciones de iluminación, posición de objetos o condiciones del entorno no vistas en el dataset.
- La dependencia de LeRobot y de un robot físico Unitree G1 con manos Dex3 limita su uso fuera de ese hardware.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/G1-ego-test-smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/unitreerobotics/G1_Dex3_ToastedBread_Dataset
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Librería LeRobot: https://github.com/huggingface/lerobot
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Sitio de Kite: https://kiteml.com
