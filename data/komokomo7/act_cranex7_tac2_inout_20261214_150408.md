# komokomo7/act_cranex7_tac2_inout_20261214_150408

## Resumen

El modelo `act_cranex7_tac2_inout_20261214_150408`, publicado por el usuario komokomo7 en Hugging Face, es una política de robótica entrenada con el método Action Chunking with Transformers (ACT). ACT es una técnica de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que permite obtener tasas de éxito elevadas a partir de datos de teleoperación. El modelo se ha entrenado y subido al Hub mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica.

Se trata de un modelo de tamaño reducido (51.676.297 parámetros según los metadatos del Hub, con un repositorio de 0,2 GB) orientado exclusivamente a control robótico, no a generación de texto ni a tareas de lenguaje. Su relevancia radica en que ejemplifica el flujo de trabajo actual de LeRobot: entrenar una política ACT sobre un dataset propio de demostraciones y desplegarla directamente en un robot seguidor, en este caso aparentemente asociado a un dispositivo denominado cranex7.

La información pública disponible es muy limitada: no hay descargas ni interacciones, no se especifican idiomas y la model card es prácticamente la plantilla por defecto de LeRobot. Por tanto, muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con action chunking (ACT) |
| Parametros totales | 51.676.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv 2304.13705. La arquitectura es un transformer que, en lugar de predecir una única acción por paso de tiempo, predice un chunk de varias acciones futuras de forma conjunta. Esta formulación reduce el error de compounding y mejora la estabilidad en tareas de manipulación, y suele combinarse con una técnica de ensembling temporal en inferencia para suavizar las trayectorias.

El modelo se ha entrenado con el dataset `komokomo7/cranex7_gc_on20261214_124626_acttac2`, que no está descrito en detalle en la información disponible. No se especifican el número de episodios, la composición de las demostraciones, ni si hubo aumentos de datos o regularización adicional. El entrenamiento se realizó con la herramienta `lerobot-train` sobre dispositivo CUDA, según el flujo documentado en la model card.

## Capacidades

- Control robótico por imitación: predice chunks de acciones a partir de observaciones, adecuado para tareas de manipulación.
- Aprendizaje a partir de teleoperación: se entrena con datasets de demostraciones grabadas.
- Despliegue en robots seguidores mediante `lerobot-record` (el ejemplo de la model card usa `so100_follower`).
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y registro de episodios.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Manipulación robótica de precisión: el modelo predice chunks de acciones que permiten ejecutar secuencias de agarre y colocación aprendidas de demostraciones humanas, adecuado para tareas repetitivas en entornos controlados.
- Automatización de pick-and-place en laboratorio: entrenado sobre el dataset cranex7, puede desplegarse en el robot cranex7 para recoger y depositar objetos siguiendo la política aprendida.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar variantes de ACT, ajustar hiperparámetros o probar nuevos datasets con LeRobot.
- Evaluación de políticas en robot real: mediante `lerobot-record` con `--policy.path` apuntando a este checkpoint, se pueden grabar episodios de evaluación y medir tasas de éxito.
- Prototipado rápido de flujos teleoperados: al ser un modelo pequeño (0,2 GB), se puede iterar rápidamente entre grabación de datos, reentrenamiento y despliegue.
- Docencia y demostraciones: su tamaño reducido y licencia permisiva lo hacen útil para mostrar el ciclo completo de LeRobot en cursos o talleres de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y pesos en safetensors, la huella es muy reducida (del orden de cientos de MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el flujo de entrenamiento de la model card usa `--policy.device=cuda`. Para entrenamiento se recomienda al menos una RTX 3060 o superior; para inferencia basta una GPU de gama baja.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio (0,2 GB).
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no se documentan otras opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cranex7_tac2_inout_20261214_150408 | 51.676.297 | no disponible | Control robótico (ACT) | apache-2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | variable | no disponible | Control robótico (ACT) | variable (habitualmente apache-2.0) | Hugging Face |
| Políticas Diffusion Policy | variable | no disponible | Control robótico | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Entrenado sobre un dataset concreto (cranex7); su generalización a otros robots, entornos o tareas no está documentada y probablemente sea limitada.
- Riesgo de sobreajuste a las condiciones de las demostraciones (iluminación, posiciones de objetos, configuración del robot).
- Sin datos publicados sobre sesgos, tasas de éxito o robustez ante perturbaciones.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento antes de desplegar en producción.
- La model card es la plantilla por defecto de LeRobot; no incluye información sobre el hardware objetivo, la tarea concreta ni las métricas de evaluación.
- No se especifican idiomas ni capacidades multilingües porque no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/komokomo7/act_cranex7_tac2_inout_20261214_150408
- Dataset de entrenamiento: https://huggingface.co/datasets/komokomo7/cranex7_gc_on20261214_124626_acttac2
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
