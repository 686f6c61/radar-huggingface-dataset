# BeMujic/ur5e_molmoact2_pp_yellow

## Resumen

MolmoAct2-YellowCube-BlueBin es un modelo visión-lenguaje-acción (VLA) afinado a partir del modelo base allenai/MolmoAct2, desarrollado por el autor BeMujic en el contexto del proyecto HIT-Robotics. El checkpoint está especializado en una única tarea de manipulación robótica: localizar un bloque amarillo entre un conjunto de bloques de distintos colores situados en posiciones fijas dentro del espacio de trabajo de un robot UR5e y depositarlo en un contenedor azul designado. No se trata de un modelo de propósito general, sino de una política especializada lista para ejecución y evaluación en ese entorno concreto.

El modelo combina un componente de visión-lenguaje (VLM) con un experto de acción continuo, siguiendo la arquitectura del MolmoAct2 original. Con aproximadamente 5.590 millones de parámetros almacenados en formato safetensors y un tamaño de repositorio de 11,5 GB, el checkpoint incluye además los metadatos de normalización del mezclado de post-entrenamiento en el archivo `norm_stats.json`.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de cómo adaptar un VLA multi-embodiment a una tarea concreta de pick-and-place sobre un brazo UR5e, y como punto de partida para nuevos afinamientos sobre otras morfologías o benchmarks. La model card advierte explícitamente de que no incluye código de inferencia de política y remite a otros checkpoints afinados del ecosistema MolmoAct2 para ejemplos ejecutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLM + experto de accion continuo), derivada de allenai/MolmoAct2 |
| Parametros totales | 5.591.928.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | allenai/MolmoAct2 |
| Pipeline | robotics |
| Tamano del repositorio | 11,5 GB |
| Descargas | 41 |
| Likes | 2 |
| Fecha de creacion | 2026-11-03 |
| Ultima actualizacion | 2026-11-04 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MolmoAct2, un VLA que acopla un modelo de visión-lenguaje con un experto de acción que genera trayectorias continuas a partir de observaciones visuales e instrucciones en lenguaje natural. El checkpoint conserva tanto los pesos del VLM como los del experto de acción, junto con los metadatos de normalización del mezclado de post-entrenamiento en `norm_stats.json`, lo que permite reutilizarlo como base para nuevos afinamientos sobre otras morfologías o benchmarks.

El entrenamiento parte del modelo base allenai/MolmoAct2, que es un modelo multi-embodiment de propósito general, y se afina sobre un dataset específico de pick-and-place con un UR5e: tres bloques de distintos colores (uno amarillo) en posiciones fijas y un contenedor azul como destino. El dataset asociado se publica como MolmoAct2-Yellow_Stone_Dataset en el espacio HIT-Robotics. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en esta etapa de afinamiento.

## Capacidades

- Generación de acciones robóticas continuas a partir de observaciones visuales e instrucciones en lenguaje natural.
- Percepción visual para localizar objetos por color y posición dentro del espacio de trabajo del robot.
- Ejecución de una tarea específica de pick-and-place: seleccionar el bloque amarillo y depositarlo en el contenedor azul.
- Salida de mapas de profundidad adaptativos como representación intermedia interpretable, según indica la model card del modelo base.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes multi-paso ni de razonamiento encadenado más allá de la propia política de control.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio u otras capacidades especiales: no documentadas para este checkpoint.

## Casos de uso

- Evaluación de políticas VLA en entornos controlados: el checkpoint permite reproducir la tarea de pick-and-place sobre un UR5e y comparar el comportamiento con el modelo base MolmoAct2 en las mismas condiciones.
- Punto de partida para afinamiento en nuevas morfologías: al conservar los pesos del VLM y del experto de acción más `norm_stats.json`, puede reentrenarse para otros brazos o tareas con un dataset propio.
- Docencia e investigación en robótica de manipulación: sirve como ejemplo didáctico de adaptación de un VLA multi-embodiment a una tarea concreta con posiciones fijas.
- Pruebas de seguridad y validación de acciones: la model card recomienda monitorizar las salidas mediante mapas de profundidad adaptativos, rollouts en simulación y límites de acción antes de ejecutar en hardware real.
- Benchmark interno de pipelines de inferencia robótica: útil para medir latencia y estabilidad de la política en un entorno reproducible con tres bloques y un contenedor.
- Generación de datos sintéticos o etiquetados en simulación: el modelo puede emplearse para producir trayectorias candidatas que luego se filtren y validen antes de incorporarlas a un dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.590 millones de parámetros en safetensors, los pesos en precisión completa ocupan aproximadamente 11,2 GB, por lo que se requiere al menos esa cantidad de memoria más el espacio para activaciones y buffers del experto de acción.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar que funcione en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A100 40 GB, H100), pero no se confirma en la model card.
- Cabe en GPU de consumo: probablemente en modelos con 24 GB o más, sujeto a verificación empírica; no confirmado.
- Opciones de despliegue: la librería declarada es transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeMujic/ur5e_molmoact2_pp_yellow | 5.591.928.368 | no disponible | Pick-and-place especializado en UR5e | Apache 2.0 | Hugging Face |
| allenai/MolmoAct2 (base) | no disponible | no disponible | VLA multi-embodiment de propósito general | no disponible en esta ficha | Hugging Face |
| MolmoAct2-LIBERO | no disponible | no disponible | Manipulación en benchmark LIBERO | no disponible en esta ficha | Hugging Face |
| MolmoAct2-DROID | no disponible | no disponible | Manipulación sobre dataset DROID | no disponible en esta ficha | Hugging Face |

La comparación con alternativas de otros ecosistemas (por ejemplo, políticas VLA de otros laboratorios) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está especializado en una única tarea y un único entorno con posiciones fijas de bloques; no generaliza a otras disposiciones, colores u objetos sin reentrenamiento.
- La model card advierte de que el comportamiento del modelo puede variar entre morfologías, entornos y configuraciones de hardware, por lo que debe validarse antes de cualquier despliegue físico.
- Riesgo de alucinación y de acciones incorrectas: se recomienda monitorizar las salidas mediante mapas de profundidad adaptativos, rollouts en simulación, límites de acción y otras comprobaciones de seguridad antes de ejecutar en hardware.
- El espacio de acciones debe acotarse según los datos de entrenamiento, los límites del controlador del robot y las restricciones de seguridad específicas de la tarea (velocidad, espacio de trabajo, par y fuerza de contacto).
- Es obligatorio seguir las guías de seguridad del fabricante del hardware, disponer de paradas de emergencia y operar con supervisión humana en un entorno configurado de forma segura.
- La model card no incluye código de inferencia de política; para ejemplos ejecutables remite a otros checkpoints afinados del ecosistema MolmoAct2.
- No se documentan sesgos conocidos, limitaciones idiomáticas ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales de atribución.
- Los datos de benchmarks, contexto, cuantización e idiomas no están disponibles, lo que limita la evaluación previa a un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeMujic/ur5e_molmoact2_pp_yellow
- Modelo base: https://huggingface.co/allenai/MolmoAct2
- Modelos del proyecto HIT-Robotics: https://huggingface.co/HIT-Robotics/ur5e_molmoact2_pp_yellow/tree/main
- Dataset asociado: https://huggingface.co/datasets/HIT-Robotics/ur5e_pick_and_place_yellow_stone/tree/main
