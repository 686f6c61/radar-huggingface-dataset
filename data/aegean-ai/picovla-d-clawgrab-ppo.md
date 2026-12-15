# aegean-ai/picovla-d-clawgrab-ppo

## Resumen

PicoVLA-D ClawGrab PPO es un modelo de política viso-lenguaje-acción (VLA, *Vision-Language-Action*) de tamano muy reducido, desarrollado por aegean-ai. Se trata de un ajuste fino mediante PPO (*Proximal Policy Optimization*) de la política base PicoVLA-D, partiendo de una política entrenada por clonación de comportamiento (*behavioral cloning*) y optimizando durante 100 iteraciones frente a una recompensa dispersa de entrega (*sparse delivery reward*).

El modelo se publica en el Hub de Hugging Face con un total de 915.853 parámetros (según los metadatos del Hub), lo que lo sitúa en la categoría de políticas ligeras pensadas para control robótico o tareas de manipulación en entornos simulados. El nombre "ClawGrab" sugiere una tarea de agarre con pinza o garra.

La relevancia de este checkpoint reside en que documenta un experimento de refinamiento por refuerzo sobre una política de clonación de comportamiento, un enfoque habitual para corregir el sesgo de distribución de los datos de demostración. No obstante, la información publicada es mínima: la model card solo incluye una tabla con una métrica `history` de 11 valores, sin detallar la arquitectura, el dataset ni los resultados numéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política VLA viso-lenguaje-acción; detalles de la red no publicados) |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que PicoVLA-D ClawGrab PPO es un ajuste fino de PicoVLA-D mediante PPO durante 100 iteraciones, partiendo de la política de clonación de comportamiento. La recompensa utilizada es una recompensa dispersa de entrega (*sparse delivery reward*), lo que implica que la señal de refuerzo solo se proporciona al completar la tarea de entrega, y no en pasos intermedios.

No se publican detalles sobre la arquitectura interna (número de capas, dimensión de los embeddings, encoders visuales o de lenguaje, cabeza de acción), ni sobre el dataset de demostraciones usado para la fase de clonación de comportamiento, ni sobre el entorno de simulación o el número de episodios de entrenamiento. Tampoco se especifica si se emplearon técnicas auxiliares como *reward shaping*, *curriculum learning* o regularización KL frente a la política base.

La única métrica reportada en la model card es una entrada `history` descrita como "list of 11 values", sin que se indique qué magnitud representa (posiblemente la recompensa media por iteración o el retorno acumulado), ni se muestran los valores concretos.

## Capacidades

- Control de política viso-lenguaje-acción (VLA) para tareas de manipulación robótica, presumiblemente agarre con garra ("ClawGrab").
- Ajuste por refuerzo con PPO sobre una política de clonación de comportamiento, orientado a optimizar una recompensa dispersa de entrega.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión general ni soporte multilingüe.
- No se documenta soporte de *tool calling*, *function calling* ni comportamiento de agentes multi-paso.
- No se documenta modo de razonamiento (*thinking mode*), audio ni otras modalidades.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el checkpoint sirve como punto de partida para reproducir o extender el experimento de PPO sobre una política VLA de clonación de comportamiento en una tarea de agarre con garra.
- Estudio de recompensas dispersas: permite analizar cómo evoluciona una política cuando solo recibe señal al completar la entrega, útil para comparar con enfoques de *reward shaping*.
- Evaluación de políticas ligeras en simulación: con menos de un millón de parámetros, el modelo es adecuado para experimentos de bajo coste computacional en entornos simulados de manipulación.
- Línea base para comparativas de fine-tuning: puede usarse como referencia frente a políticas entrenadas solo por clonación de comportamiento o con otros algoritmos de RL (SAC, TD3, etc.).
- Docencia y prototipado: su tamano reducido y licencia Apache 2.0 facilitan su uso en cursos o talleres sobre VLA y RL aplicado a robótica.
- Integración en pipelines de investigación reproducibles: al publicarse en safetensors con licencia permisiva, puede cargarse en frameworks de RL y servir como checkpoint intermedio para estudios de ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una métrica `history` descrita como "list of 11 values", sin valores numéricos ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 915.853 parámetros (aproximadamente 3,7 MB en fp32 y 1,8 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también cabe en CPU para inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser una política VLA y no un modelo de lenguaje, su despliegue habitual sería mediante un framework de RL o robótica que cargue los pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con otras políticas VLA de tamano comparable. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoVLA-D ClawGrab PPO | 915.853 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| PicoVLA-D (política base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras políticas VLA open source (p. ej. OpenVLA, RT-2) | cientos de millones a miles de millones | no disponible | no disponible | variable | variable |

Los modelos citados como alternativas tienen ordenes de magnitud más parámetros y no son directamente comparables en la misma tarea de agarre con garra.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura, dataset, entorno de entrenamiento ni resultados numéricos, lo que dificulta evaluar su calidad.
- Sesgos conocidos: no disponibles; al ser una política entrenada en un entorno concreto, es probable que presente sesgo hacia las condiciones de la simulación usada en el entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se documentan; no es un modelo de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el checkpoint corresponde a un ajuste de solo 100 iteraciones de PPO sobre una política de clonación de comportamiento; no hay evidencia publicada de robustez, seguridad ni rendimiento en entornos reales. Su uso en producción requeriría validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
