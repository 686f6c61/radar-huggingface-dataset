# Haku-2004/act_is120e_c50_pred_20

## Resumen

`Haku-2004/act_is120e_c50_pred_20` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación publicado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de robótica de Hugging Face, a partir del dataset `Haku-2004/i_4seg`.

Con 51.621.514 parámetros y un tamaño de repositorio de 0,2 GB, se trata de un modelo compacto orientado a control robótico de imitación, no a generación de texto. Su relevancia radica en que ejemplifica el flujo estándar de LeRobot para entrenar políticas ACT reproducibles y desplegables sobre robots tipo SO-100, con licencia Apache 2.0 y pesos en formato safetensors.

No se dispone de información sobre idiomas, benchmarks ni resultados de evaluación en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.621.514 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un decodificador que predice chunks de acciones (secuencias cortas de comandos motores) en lugar de una única acción por paso. Este diseño reduce el error de acumulación típico de las políticas paso a paso y suele lograr tasas de éxito elevadas en tareas de manipulación aprendidas de datos teleoperados.

El modelo se ha entrenado con LeRobot sobre el dataset `Haku-2004/i_4seg`, que presumiblemente contiene episodios de teleoperación segmentados. No se dispone de información sobre el número de tokens, la composición del dataset, ni sobre si se aplicó RLHF, DPO u otras técnicas de ajuste. Tampoco se detallan innovaciones adicionales más allá del propio mecanismo de action chunking descrito en el paper.

## Capacidades

- Predicción de chunks de acciones para control robótico de imitación.
- Aprendizaje a partir de datos teleoperados (dataset `Haku-2004/i_4seg`).
- Integración con el ecosistema LeRobot para entrenamiento e inferencia.
- Compatible con robots tipo `so100_follower` según los ejemplos de la model card.
- No dispone de capacidades de generación de texto, visión, código, matemáticas ni multilingües.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Manipulación robótica de imitación en laboratorio: el modelo puede ejecutar tareas aprendidas de teleoperación sobre un robot SO-100, prediciendo chunks de acciones que reducen la acumulación de error frente a políticas paso a paso.
- Evaluación reproducible de políticas ACT: con `lerobot-record` y `--policy.path` apuntando a este checkpoint se pueden grabar episodios de evaluación (`eval_<dataset>`) para medir tasas de éxito de forma estandarizada.
- Punto de partida para fine-tuning: al estar entrenado con LeRobot y en safetensors, sirve como checkpoint inicial para reentrenar sobre nuevos datasets de teleoperación con `lerobot-train --policy.type=act`.
- Prototipado de pipelines de imitación en robótica de bajo coste: sus 51,6 M de parámetros y 0,2 GB de repositorio permiten iterar rápidamente en estaciones de trabajo con GPU consumer.
- Integración en flujos de investigación sobre action chunking: permite reproducir y comparar variantes de ACT sobre el mismo dataset base (`i_4seg`).
- Despliegue en robots de escritorio tipo SO-100: el tamaño reducido del modelo facilita la inferencia en hardware modesto junto al robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (0,2 GB de repo), la inferencia en FP32 ocuparía del orden de 200 MB de pesos, aunque no se confirma el dtype de los pesos.
- GPU recomendadas: no disponible; el ejemplo de entrenamiento de la model card usa `--policy.device=cuda`.
- Compatibilidad con GPU consumer: previsiblemente sí por el tamaño del modelo, aunque no se documenta hardware concreto.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT (arXiv:2304.13705) es el método base sobre el que se construye esta política, pero no se ofrecen datos comparativos de rendimiento frente a otras políticas de LeRobot.

## Limitaciones y advertencias

- Modelo de robótica de imitación: no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- No se documentan sesgos conocidos, pero al aprender de teleoperación hereda las limitaciones y sesgos de la distribución del dataset `Haku-2004/i_4seg`.
- Riesgo de fallo fuera de distribución: las políticas de imitación generalizan mal a configuraciones, objetos o entornos no vistos en entrenamiento.
- No se especifica la longitud de contexto ni la ventana de observación, por lo que no se puede evaluar su comportamiento en tareas de horizonte largo.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del dataset de entrenamiento.
- El modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; no hay evidencia pública de su rendimiento real.
- No se documentan requisitos de calibración, cámara ni configuración del robot necesarios para reproducir la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Haku-2004/act_is120e_c50_pred_20
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- LeRobot Docs: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/Haku-2004/i_4seg
