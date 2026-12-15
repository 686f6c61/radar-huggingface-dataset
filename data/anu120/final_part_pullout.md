# Anu120/FINAL_part_pullout

## Resumen

Anu120/FINAL_part_pullout es un policy de robótica basado en SmolVLA, un modelo de visión-lenguaje-acción (VLA) compacto y eficiente desarrollado en el ecosistema LeRobot de Hugging Face. Se trata de un fine-tuning del modelo base lerobot/smolvla_base sobre el dataset Anu120/VLA_Datacollection_FINAL_PP, orientado a una tarea concreta de manipulación robótica denominada "part_pullout".

Con aproximadamente 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, el modelo está diseñado para ejecutarse en hardware de consumo, reduciendo los costes computacionales frente a VLA de mayor tamaño manteniendo un rendimiento competitivo según el paper de SmolVLA (arXiv:2506.01844). Su relevancia radica en que permite desplegar políticas de control robótico entrenadas con datos de demostración en robots de bajo coste como el SO-100, sin necesidad de infraestructura de GPU de gama alta.

El modelo se distribuye con licencia Apache 2.0 y en formato safetensors, integrado en la librería LeRobot para entrenamiento, evaluación e inferencia mediante comandos de línea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de lerobot/smolvla_base, un VLA compacto que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para generar comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural. SmolVLA está diseñado para reducir el coste computacional y poder desplegarse en hardware de consumo, según se describe en el paper arXiv:2506.01844.

El entrenamiento se realizó con la herramienta LeRobot sobre el dataset Anu120/VLA_Datacollection_FINAL_PP, que contiene demostraciones de la tarea "part_pullout". No se dispone de información sobre el número de tokens, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del fine-tuning en la información proporcionada.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones de tarea (visión-lenguaje-acción).
- Control de robots manipuladores de bajo coste, como el SO-100 follower, mediante el comando `lerobot-record`.
- Ejecución de una tarea específica de manipulación ("part_pullout") aprendida por imitación.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking.

## Casos de uso

- Manipulación robótica de precisión en entornos de laboratorio: el policy puede ejecutar la tarea "part_pullout" sobre un robot SO-100, usando las observaciones visuales para generar las acciones de los actuadores.
- Automatización de tareas de extracción de piezas en líneas de montaje de bajo coste: al ser un modelo de 450M de parámetros desplegable en hardware de consumo, permite integrar control robótico en celdas de fabricación con presupuesto reducido.
- Investigación en aprendizaje por imitación: sirve como punto de partida para experimentar con fine-tuning de SmolVLA sobre nuevos datasets de demostración mediante `lerobot-train`.
- Prototipado rápido de políticas VLA: el flujo de trabajo de LeRobot permite entrenar y evaluar el modelo en pocos pasos con comandos de línea de comandos, adecuado para iterar sobre tareas de manipulación.
- Validación de pipelines de recogida de datos: el modelo puede usarse en modo evaluación (`lerobot-record`) para verificar la calidad de nuevos datasets de demostración antes de entrenar políticas definitivas.
- Educación y formación en robótica: al ejecutarse en hardware asequible y con documentación pública de LeRobot, es adecuado para enseñar conceptos de VLA y aprendizaje por imitación en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M de parámetros en safetensors (0,9 GB de repositorio), la inferencia en precisión completa requiere aproximadamente 1-2 GB de VRAM, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible; el modelo base SmolVLA está diseñado para hardware de consumo según la model card.
- Cabe en GPU de consumo: sí, según la model card de SmolVLA, que indica que puede desplegarse en hardware de consumo.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia/evaluación, `lerobot-train` para entrenamiento). No se dispone de información sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anu120/FINAL_part_pullout | 450.046.176 | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos VLA comparables en la información proporcionada, más allá del modelo base lerobot/smolvla_base del que deriva este fine-tuning.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea ("part_pullout") y no se ha validado su generalización a otras tareas de manipulación.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base lerobot/smolvla_base, cuya licencia no está confirmada en la información disponible.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no cuenta con validación comunitaria ni evidencia de robustez en producción.
- No se dispone de información sobre el dataset de entrenamiento (tamaño, composición, calidad), lo que limita la evaluación de su fiabilidad.
- Al ser un policy de robótica, su uso en entornos físicos conlleva riesgos de seguridad que deben mitigarse con protocolos de parada de emergencia y validación supervisada.

## Enlaces

- Hugging Face: https://huggingface.co/Anu120/FINAL_part_pullout
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/Anu120/VLA_Datacollection_FINAL_PP
