# cssam/smolvla_unfrozen_d1_d2_full_30k

## Resumen

`smolvla_unfrozen_d1_d2_full_30k` es un checkpoint de política robótica basado en SmolVLA (Small Vision-Language-Action), un modelo compacto de visión-lenguaje-acción desarrollado originalmente por Hugging Face y publicado en el paper arXiv:2506.01844. Lo ha subido el usuario `cssam` a partir del modelo base `lerobot/smolvla_base`, afinado sobre el dataset propio `cssam/toy_blocks_d1_d2_full`, presumiblemente para una tarea de manipulación de bloques de juguete. El sufijo `30k` del identificador sugiere 30.000 pasos de entrenamiento, aunque no se documenta en la model card.

SmolVLA está diseñado para control robótico de bajo coste computacional y despliegue en hardware de consumo. Combina un codificador de visión, un modelo de lenguaje compacto y un módulo de acciones que produce comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural. El checkpoint tiene 450.046.176 parámetros en pesos completos y un repositorio de 0,9 GB en formato safetensors, gestionado mediante la librería LeRobot.

Su relevancia radica en que ejemplifica el flujo de trabajo actual de LeRobot: afinar políticas de VLA sobre datasets propios y desplegarlas directamente con `lerobot-record`. No obstante, al tratarse de un afinado de usuario con 0 descargas y 0 likes, no hay documentación de rendimiento ni validación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), política robótica sobre LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción orientada a robótica, descrita en el paper arXiv:2506.01844. Integra percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motoras en un único modelo compacto pensado para ejecutarse en hardware de consumo. El checkpoint concreto deriva de `lerobot/smolvla_base` mediante afinado supervisado sobre el dataset `cssam/toy_blocks_d1_d2_full` usando LeRobot.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas aplicadas en este afinado. El nombre del repositorio indica un entrenamiento "unfrozen" (posiblemente con el backbone descongelado) durante 30.000 pasos, pero la model card no lo confirma ni aporta hiperparámetros.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural (visión-lenguaje-acción).
- Control de robots manipuladores compatibles con LeRobot (por ejemplo, SO-100 follower, según el ejemplo de la model card).
- Ejecución de políticas entrenadas mediante `lerobot-record` para evaluación e inferencia.
- Integración con el ecosistema LeRobot para entrenamiento, registro de episodios y evaluación.
- Capacidades generales de VLA heredadas de SmolVLA (percepción visual y comprensión de instrucciones), aunque no se documentan en esta ficha.
- Soporte de tool calling, agentes multi-paso, modo thinking o multimodalidad de audio: no disponible.

## Casos de uso

- Manipulación de bloques de juguete: el checkpoint se ha afinado específicamente sobre `cssam/toy_blocks_d1_d2_full`, por lo que su uso principal es ejecutar la tarea de bloques en un robot SO-100 o similar siguiendo instrucciones visuales.
- Evaluación de políticas en laboratorio: usar `lerobot-record` con `--policy.path` apuntando a este checkpoint para grabar 10 episodios de evaluación y medir la tasa de éxito de la tarea.
- Punto de partida para nuevos afinados: al derivar de `smolvla_base` con licencia Apache 2.0, puede servir como inicialización para experimentos propios de VLA en robótica de bajo coste.
- Prototipado en hardware de consumo: SmolVLA está pensado para desplegarse en GPUs de gama consumer, lo que permite validar políticas en estaciones de trabajo sin clúster.
- Reproducción de experimentos de investigación: útil para comparar el efecto de descongelar el backbone ("unfrozen") frente a otros regímenes de entrenamiento sobre el mismo dataset.
- Integración en pipelines de LeRobot: como checkpoint intermedio en un flujo de entrenamiento continuo o de evaluación automatizada dentro del ecosistema Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito de la tarea, curvas de entrenamiento ni comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 450 millones de parámetros en FP16 el peso ronda los 0,9 GB, más overhead de activaciones y del codificador visual.
- GPU recomendadas: no disponible; SmolVLA se describe como desplegable en hardware de consumo, por lo que GPUs como RTX 3090/4090 o superiores son candidatas razonables, pero no se confirma.
- Cabe en GPU consumer: sí, según la descripción general de SmolVLA ("consumer-grade hardware"), aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia/evaluación); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cssam/smolvla_unfrozen_d1_d2_full_30k` | 450 M | no disponible | no disponible | apache-2.0 | Hub HF (0 descargas) |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | apache-2.0 | Hub HF (modelo base oficial) |
| Políticas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | Hub HF / LeRobot |

La comparativa se limita al modelo base oficial de SmolVLA y a las políticas ACT mencionadas en la propia model card; no hay datos públicos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Checkpoint de usuario con 0 descargas y 0 likes: no hay validación externa ni evidencia pública de que la política funcione correctamente.
- Dataset de entrenamiento muy específico (`toy_blocks_d1_d2_full`): la política probablemente generaliza mal fuera de esa tarea y ese entorno.
- Sin métricas de éxito ni curvas de entrenamiento publicadas: no se puede evaluar la calidad del afinado.
- Sesgos conocidos: no disponibles; al ser un modelo de robótica, los sesgos relevantes serían de percepción visual y de dominio de tarea, no documentados.
- Riesgo de alucinación: no aplica en el sentido de texto libre, pero sí en cuanto a acciones erróneas o inseguras en el robot; no hay evaluación de seguridad.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados figuran como no disponibles en los metadatos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Caveat para producción: no se recomienda su uso en producción sin una evaluación propia exhaustiva en el robot y entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cssam/smolvla_unfrozen_d1_d2_full_30k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/cssam/toy_blocks_d1_d2_full
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
