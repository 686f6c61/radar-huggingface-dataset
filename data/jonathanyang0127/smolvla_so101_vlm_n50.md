# jonathanyang0127/smolvla_so101_VLM_N50

## Resumen

SmolVLA sobre SO-101 (VLM_N50) es un checkpoint de política robótica de tipo vision-language-action (VLA) publicado por el usuario jonathanyang0127 en Hugging Face. Se trata de un ajuste fino del modelo base `lerobot/smolvla_base` sobre el conjunto de datos Pac-man11/VLM_N50, orientado a la tarea de manipulación "Moving_Pills" con el brazo robótico SO-101. El modelo parte de la familia SmolVLA, un enfoque compacto de VLA pensado para control robótico en hardware asequible.

El checkpoint corresponde al paso 20000 de entrenamiento (checkpoint final en la raíz del repositorio, con checkpoints intermedios en `checkpoints/<step>/`). El entrenamiento se realizó con lerobot 0.7.0, semilla 1000 y precisión mixta bf16, como parte de un experimento de comparación de curación de datos (DemINF_N50 frente a VLM_N50 frente a Random_N50, con 25 episodios cada uno, subconjuntos de N50). El repositorio ocupa 3,6 GB y contiene pesos en formato safetensors con 450.046.176 parámetros.

Es relevante para investigadores en robótica de imitación que quieran reproducir o comparar estrategias de selección de datos en el ajuste de políticas VLA compactas sobre el SO-101. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, no declara licencia ni idiomas, y su model card es muy escueta, por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA (lerobot); detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.7.0 |
| Pipeline | robotics |
| Dataset de entrenamiento | Pac-man11/VLM_N50 |
| Tarea | Moving_Pills sobre SO-101 |
| Checkpoint | paso 20000 (final); intermedios en `checkpoints/<step>/` |
| Tamano del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, la política SmolVLA de la librería LeRobot. SmolVLA es un enfoque de vision-language-action compacto que combina un modelo de visión-lenguaje con una cabeza de acción para generar comandos motores a partir de observaciones visuales y una instrucción en lenguaje natural. La model card no detalla la arquitectura interna (número de capas, dimensión del modelo, tipo de atención o esquema de fusión visión-acción), por lo que esos datos se consideran no disponibles.

El entrenamiento se realizó con lerobot 0.7.0 durante 20000 pasos, con batch de 16, semilla 1000 y precisión mixta bf16. Se configuraron dos cámaras (front asignada a `camera1`, wrist a `camera2`) y `empty_cameras=1`. El conjunto de datos Pac-man11/VLM_N50 contiene 25 episodios de la tarea Moving_Pills y forma parte de un experimento comparativo de curación de datos (DemINF_N50 frente a VLM_N50 frente a Random_N50, todos subconjuntos de N50). No se indica si hubo RLHF, DPO ni ninguna otra fase de alineación, ni el número de tokens o composición detallada del dataset.

## Capacidades

- Control robótico de manipulación: genera acciones para el brazo SO-101 en la tarea Moving_Pills a partir de observaciones de dos cámaras y una instrucción.
- Política vision-language-action: integra percepción visual y comprensión de instrucciones en lenguaje natural para producir comandos motores.
- Entrada multimodal: dos flujos de cámara (frontal y de muñeca) más una cámara vacía configurada (`empty_cameras=1`).
- Ajuste específico de tarea: entrenado para un único entorno y una única tarea, no para generalización amplia.
- Integración con LeRobot: se carga mediante `--policy.path=jonathanyang0127/smolvla_so101_VLM_N50` o con `subfolder=checkpoints/<step>`.
- Checkpoints intermedios disponibles para análisis de curvas de aprendizaje.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, thinking mode, visión general, audio: no disponible (no es un modelo de propósito general; es una política robótica).

## Casos de uso

- Reproducción de experimentos de curación de datos: cargar este checkpoint junto con los de DemINF_N50 y Random_N50 para comparar el efecto de la estrategia de selección de datos en el éxito de la tarea Moving_Pills.
- Evaluación de políticas VLA compactas en el SO-101: servir como referencia de ajuste fino de `smolvla_base` sobre un dataset reducido (25 episodios) en hardware de bajo coste.
- Análisis de curvas de aprendizaje: usar los checkpoints intermedios en `checkpoints/<step>/` para estudiar la evolución del rendimiento entre el paso inicial y el 20000.
- Prototipado de pipelines de imitación con LeRobot: integrar el checkpoint en flujos de entrenamiento y evaluación de lerobot 0.7.0 para validar configuraciones de cámaras y batch.
- Docencia e investigación en robótica de imitación: ejemplo reproducible de ajuste de una política VLA con precisión mixta bf16 y semilla fija.
- Base para nuevos ajustes: punto de partida para fine-tuning sobre tareas relacionadas del mismo robot SO-101, dado el bajo número de parámetros (450 M) y el tamaño manejable del repositorio (3,6 GB).
- Comparación de configuraciones de cámara: evaluar el efecto de la asignación front→camera1 y wrist→camera2 frente a otras disposiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otros checkpoints del experimento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450 M parámetros, en bf16 los pesos ocupan aproximadamente 0,9 GB; en fp32, unos 1,8 GB. El repositorio completo ocupa 3,6 GB por incluir checkpoints intermedios.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo debería caber en GPUs de consumo, pero no se confirma en la model card.
- Cabe en GPU de consumo: probablemente sí por número de parámetros, aunque no está verificado en la documentación.
- Opciones de despliegue: LeRobot 0.7.0 (carga mediante `--policy.path`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son el formato habitual para políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_so101_VLM_N50 (este) | 450 M | no disponible | Moving_Pills (SO-101) | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base | no disponible | Hugging Face |
| Checkpoints DemINF_N50 / Random_N50 del mismo experimento | no disponible | no disponible | Moving_Pills (SO-101) | no disponible | Referenciados en la model card, sin enlaces |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: entrenado exclusivamente para Moving_Pills sobre SO-101; no se espera generalización a otras tareas, objetos o robots.
- Dataset muy reducido: 25 episodios, lo que limita la robustez y aumenta el riesgo de sobreajuste al entorno de recogida.
- Licencia no declarada: no se especifican términos de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no hay información sobre el idioma de las instrucciones de texto admitidas.
- Sin métricas publicadas: no hay tasas de éxito ni benchmarks que permitan evaluar su calidad frente a alternativas.
- Repositorio con pocas señales de validación: cero descargas y cero likes, model card escueta y sin documentación de evaluación.
- Riesgo de sobreajuste a la configuración de cámaras: los resultados dependen de la asignación front→camera1, wrist→camera2 y `empty_cameras=1`.
- Sin información sobre sesgos, alucinación o limitaciones de contexto; al ser una política robótica, el riesgo principal es la ejecución de acciones incorrectas en el entorno físico.
- Uso en producción no recomendado sin una evaluación independiente en el entorno real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonathanyang0127/smolvla_so101_VLM_N50
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Pac-man11/VLM_N50
- Librería LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
