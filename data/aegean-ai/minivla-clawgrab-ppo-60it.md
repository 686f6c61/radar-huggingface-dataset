# aegean-ai/minivla-clawgrab-ppo-60it

## Resumen

MiniVLA-clawgrab-ppo-60it es un modelo de política (policy) para control de agentes, publicado por el usuario aegean-ai en Hugging Face. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) de un modelo MiniVLA previo, que parte de una política de clonación de comportamiento (behavioral cloning) y se entrena contra una recompensa dispersa de entrega ("sparse delivery reward") con un factor de descuento gamma de 0,99. El nombre sugiere un entorno de tipo "claw grab" (agarre con pinza), típico de tareas de manipulación robótica o de agentes en entornos simulados.

El modelo es extremadamente pequeño: 915.853 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos ligeros para control reactivo más que en la de modelos de lenguaje generativos. El repositorio ocupa 0,0 GB y solo incluye pesos en formato safetensors bajo licencia Apache 2.0. No se dispone de información sobre arquitectura interna, longitud de contexto, idiomas ni pipeline en la información proporcionada.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación en aprendizaje por refuerzo aplicado a políticas VLA (vision-language-action), útil para quienes trabajen en replicar experimentos de PPO sobre políticas de imitación en entornos de manipulación. No obstante, la ausencia de model card detallada, benchmarks y documentación de uso limita seriamente su evaluación y su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de política MiniVLA; detalles internos no publicados) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un ajuste fino de un MiniVLA mediante PPO, partiendo de una política de clonación de comportamiento. El entrenamiento se realiza contra una recompensa dispersa de entrega con gamma 0,99, y el identificador "60it" sugiere 60 iteraciones de entrenamiento. La model card menciona además un campo "history" con una lista de 7 valores, presumiblemente la curva de recompensa o de pérdida a lo largo del entrenamiento, aunque no se detallan los valores.

No se especifican la arquitectura del backbone (transformer, CNN o híbrido), el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Todo ello debe considerarse no disponible.

## Capacidades

- Control de política para tareas de manipulación o agarre ("claw grab") en entornos simulados, presumiblemente.
- Aprendizaje por refuerzo con PPO sobre una política de imitación previa.
- No se documenta generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso más allá de la propia política de control.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo: servir como punto de partida para reproducir experimentos de PPO sobre políticas de clonación de comportamiento en entornos de manipulación, comparando la curva de recompensa con la del modelo base.
- Evaluación de recompensas dispersas: útil para estudiar cómo una política aprende con señal de recompensa escasa en tareas de entrega o agarre, dado que el modelo fue entrenado específicamente contra ese tipo de recompensa.
- Baseline en experimentos de VLA: al ser un modelo de 915.853 parámetros, puede emplearse como referencia ligera frente a políticas más grandes en estudios de escalado.
- Simulación robótica educativa: su tamaño reducido permite ejecutarlo en entornos de simulación sin requerir GPU de gama alta, facilitando prácticas docentes sobre PPO.
- Ablación de hiperparámetros: el identificador "60it" y gamma 0,99 permiten usar el modelo como referencia para estudiar el efecto de distintas iteraciones o factores de descuento.
- Prototipado de pipelines de RL: integrable en bucles de entrenamiento o evaluación personalizados que carguen pesos safetensors y ejecuten la política en un entorno propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (915.853 parámetros × 4 bytes ≈ 3,7 MB de pesos, más overhead de activaciones y framework).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en placas integradas.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles; dependen del entorno y del framework de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it | 915.853 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Política de clonación de comportamiento MiniVLA (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos MiniVLA de aegean-ai | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría; los datos de modelos comparables no están publicados en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan arquitectura, datos de entrenamiento, entorno de evaluación ni métricas, lo que impide validar su comportamiento.
- Riesgo de sobreajuste al entorno específico: al ser un ajuste PPO sobre una tarea concreta ("claw grab"), es probable que no generalice a otros entornos o tareas sin reentrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a la política base ni frente a alternativas.
- Idiomas y contexto no disponibles: no debe asumirse ningún soporte de lenguaje natural ni de ventana de contexto.
- Licencia Apache 2.0: permite uso comercial, pero al no haber documentación sobre el dataset de entrenamiento ni sobre el modelo base, persisten incertidumbres sobre la procedencia de los datos y posibles restricciones heredadas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura (2026-12-10): conviene verificar la autenticidad y vigencia del repositorio antes de integrarlo en producción.
- No apto para tareas de generación de texto, razonamiento o visión: es una política de control, no un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
