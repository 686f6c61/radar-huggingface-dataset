# Haku-2004/act_is120e_pred_20

## Resumen
`Haku-2004/act_is120e_pred_20` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada en el Hub por el usuario Haku-2004 mediante la librería LeRobot de Hugging Face. ACT predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de composición y permite ejecutar tareas de manipulación aprendidas de datos de teleoperación con tasas de éxito altas en entornos controlados.

El modelo cuenta con 51.672.714 parámetros y un repositorio de 0,2 GB, lo que lo sitúa en el rango de políticas ligeras entrenables y desplegables en GPUs de consumo. Se entrenó sobre el dataset `Haku-2004/i_4seg` y se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones significativas.

Su relevancia radica en que ejemplifica el flujo estándar de LeRobot para políticas de imitación: entrenamiento reproducible con `lerobot-train`, evaluación con `lerobot-record` y despliegue directo sobre robots tipo SO-100 follower. No es un modelo de lenguaje, sino un policy de robótica, por lo que las métricas y casos de uso difieren de los de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.672.714 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación que combina un backbone transformer con un codificador de observaciones (típicamente ResNet) y un decodificador que predice chunks de acciones de longitud fija. La idea central es predecir varias acciones futuras de una vez, lo que mitiga el problema de error compounding típico de las políticas que predicen un solo paso. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot sobre el dataset `Haku-2004/i_4seg`, compuesto por episodios de teleoperación. No se dispone de información sobre el número de episodios, la composición exacta del dataset, la duración de las trayectorias ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco se documenta el uso de RLHF, DPO u otras fases de ajuste posteriores al entrenamiento supervisado.

## Capacidades
- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración nativa con el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- Compatibilidad con robots tipo SO-100 follower según los comandos de evaluación de la model card.
- Ejecución de políticas en GPU CUDA (`--policy.device=cuda`).
- No soporta generación de texto, visión general, tool calling, agentes conversacionales ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso
- Manipulación robótica de precisión en laboratorio: la política predice chunks de acciones que permiten ejecutar tareas de pick-and-place aprendidas de teleoperación, reduciendo el error acumulado frente a políticas paso a paso.
- Automatización de tareas repetitivas en entornos controlados: con 51,7 M de parámetros, el modelo cabe en GPUs de consumo y puede desplegarse en estaciones de trabajo junto al robot para tareas de ensamblaje o clasificación.
- Investigación en aprendizaje por imitación: sirve como baseline reproducible para comparar variantes de ACT, cambios en el dataset o estrategias de chunking.
- Evaluación de pipelines LeRobot: el modelo se usa con `lerobot-record` para validar el flujo completo de entrenamiento, checkpointing y despliegue sobre SO-100 follower.
- Prototipado rápido de políticas: al ser ligero (0,2 GB), permite iterar sobre datasets pequeños (`i_4seg`) y validar hipótesis antes de escalar a modelos mayores.
- Docencia y formación en robótica: ejemplo didáctico de política de imitación con licencia Apache 2.0 y flujo de entrenamiento documentado.
- Integración en celdas de fabricación flexibles: la política puede reentrenarse con nuevos datos de teleoperación para adaptarse a variaciones de la tarea sin cambiar la arquitectura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros en safetensors (0,2 GB de repo), la inferencia en fp32 requiere aproximadamente 0,2 GB de pesos más activaciones, por lo que es viable en GPUs de consumo.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM es suficiente; la model card usa `--policy.device=cuda` sin especificar modelo.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con robots SO-100 follower; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haku-2004/act_is120e_pred_20 | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face Hub |
| ACT original (paper 2304.13705) | no disponible | no aplica | reportado en paper | no disponible | paper y código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, TDMPC) | variable | no aplica | no disponible en esta ficha | variable | Hugging Face Hub / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset pequeño (`i_4seg`), la política puede sobreajustarse a las condiciones de ese dataset y generalizar mal a nuevas configuraciones.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de predicciones de acción erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la model card.
- Caveats para producción: el modelo no incluye métricas de éxito publicadas, no se documenta el número de episodios de entrenamiento ni la duración de las trayectorias, y el despliegue está acoplado al ecosistema LeRobot y a robots compatibles (SO-100 follower en los ejemplos). No se recomienda su uso en entornos no controlados sin validación previa.

## Enlaces
- Hugging Face: https://huggingface.co/Haku-2004/act_is120e_pred_20
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: Haku-2004/i_4seg (referenciado en la model card)
