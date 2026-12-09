# kavin734/twohandedsort_smolvla

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de instrucciones en lenguaje natural e imágenes de cámara. El modelo que nos ocupa, `kavin734/twohandedsort_smolvla`, es un ajuste fino de `lerobot/smolvla_base` sobre el dataset `kavin734/twohandedsortv2`, orientado a una tarea concreta de clasificación con dos brazos robóticos.

La relevancia de SmolVLA radica en que demuestra que un VLA de apenas 450 millones de parámetros puede ejecutar políticas de manipulación en hardware de consumo, sin necesidad de clústeres de GPU. Esto lo convierte en una opción práctica para laboratorios con presupuesto limitado y para prototipado rápido de tareas robóticas.

Esta ficha describe el checkpoint ajustado publicado por kavin734, no el modelo base original. La información disponible sobre el proceso de ajuste, los datos de entrenamiento y los resultados es muy limitada: la model card es la plantilla genérica de LeRobot y no aporta métricas específicas de esta política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer, derivada de SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base |
| Dataset de ajuste | kavin734/twohandedsortv2 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones en una arquitectura transformer compacta. El modelo base fue presentado en el paper arXiv:2506.01844, que describe un diseño orientado a eficiencia computacional para permitir despliegue en hardware de consumo. No se dispone de detalles adicionales sobre la composición exacta del backbone, el número de capas o la dimensión de las representaciones en la información proporcionada.

Este checkpoint concreto es un ajuste fino supervisado (fine-tuning) del modelo base sobre el dataset `kavin734/twohandedsortv2`. No se ha publicado información sobre el número de episodios, la composición del dataset, si se aplicaron técnicas de RLHF o DPO, ni sobre innovaciones técnicas específicas de este ajuste. El entrenamiento se realizó presumiblemente con la herramienta `lerobot-train` del ecosistema LeRobot, según indica la model card.

## Capacidades

- Generación de acciones motoras para robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de tareas de clasificación y manipulación con dos brazos (two-handed sorting), según el nombre del checkpoint.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- Ejecución de inferencia en hardware de consumo, según las características del modelo base SmolVLA.
- Compatibilidad con robots tipo SO-100 follower, según el ejemplo de la model card.
- No se ha documentado soporte de tool calling, agentes multi-paso ni capacidades multilingües para este checkpoint.

## Casos de uso

- Clasificación automatizada de objetos con dos brazos: el modelo puede ejecutar políticas de sorting sobre una mesa de trabajo, recibiendo imágenes de cámara e instrucciones textuales, adecuado por su entrenamiento específico en el dataset twohandedsortv2.
- Prototipado de políticas robóticas en laboratorio: investigadores pueden desplegar el checkpoint en un robot SO-100 y evaluar su comportamiento con `lerobot-record`, sin necesidad de infraestructura de GPU de datacenter.
- Educación y docencia en robótica: al caber en hardware de consumo y tener licencia Apache 2.0, es apto para cursos y talleres donde se enseñe entrenamiento de políticas VLA.
- Benchmarking de modelos VLA compactos: sirve como referencia de ajuste fino sobre tareas específicas para comparar con otros checkpoints de SmolVLA.
- Investigación en manipulación bimanual: el checkpoint puede utilizarse como punto de partida para experimentos de coordinación de dos brazos.
- Demostraciones de integración visión-lenguaje-acción: útil para mostrar pipelines completos de percepción, comprensión de instrucciones y actuación en ferias o presentaciones técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 450 millones de parámetros; en precisión completa (fp32) requiere aproximadamente 1,8 GB solo para pesos, y en fp16 alrededor de 0,9 GB. Con overhead de activaciones y codificadores visuales, se estima un consumo de 2-4 GB de VRAM, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; se espera compatibilidad con RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con el ecosistema Hugging Face. No se ha documentado soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/twohandedsort_smolvla | 450 M | no disponible | Sorting bimanual (ajuste fino) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista (base) | Apache 2.0 | Hugging Face |
| Otros checkpoints de SmolVLA en LeRobot | variable | no disponible | Tareas específicas | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está ajustado para una tarea muy específica (two-handed sorting) y probablemente generaliza mal fuera de ese dominio.
- No se han publicado métricas de éxito, tasas de error ni evaluaciones cuantitativas, por lo que se desconoce su fiabilidad en producción.
- La model card es la plantilla genérica de LeRobot y no documenta sesgos, datos de entrenamiento ni limitaciones específicas.
- Riesgo de alucinación en el sentido de acciones incorrectas o inseguras: al ser un modelo de control robótico, los errores pueden causar daños físicos o materiales.
- No se dispone de información sobre el idioma de las instrucciones soportadas ni sobre el contexto máximo.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluación y documentación hace desaconsejable su despliegue en entornos de producción sin validación previa.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/twohandedsort_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de ajuste: https://huggingface.co/datasets/kavin734/twohandedsortv2
