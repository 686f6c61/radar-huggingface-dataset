# aegean-ai/minivla-clawgrab-ppo-60it-seed1

## Resumen

`aegean-ai/minivla-clawgrab-ppo-60it-seed1` es un checkpoint de un modelo de vision-lenguaje-accion (VLA) denominado PicoVLA-D, desarrollado por aegean-ai y afinado mediante aprendizaje por refuerzo con el algoritmo PPO sobre una recompensa dispersa de entrega (*sparse delivery reward*). El punto de partida es una política de clonado de comportamiento (behavioral cloning) publicada como `aegean-ai/picovla-d-clawgrab-bc@v3`, y esta variante corresponde a la configuración *baseline* con la segunda semilla (seed 1) de una campaña de 60 iteraciones.

El modelo pertenece a la familia de políticas VLA aplicadas a tareas robóticas de manipulación, en concreto a la tarea `clawgrab` (agarre con garra). Los metadatos del Hub indican un total de 915.853 parámetros de pesos, lo que lo sitúa en la categoría de modelos ultraligeros orientados a control en bucle cerrado más que a generación de lenguaje general. Su relevancia radica en que documenta de forma reproducible el proceso de ajuste por RL de una política de imitación, incluyendo hiperparámetros e historial de métricas por iteración.

La información pública disponible es escasa: la model card se limita a la configuración de entrenamiento y a la tabla de métricas, sin descripción de la arquitectura interna, del dataset ni de los benchmarks. Esta ficha refleja únicamente lo que consta en los metadatos y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política VLA de tipo PicoVLA-D; no se detalla la arquitectura interna) |
| Parametros totales | 915.853 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (horizonte de episodio de 64 pasos en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. Por el nombre y el contexto (`PicoVLA-D`, tarea `clawgrab`), se trata de una política de visión-lenguaje-acción de tamaño reducido, pero no consta el tipo de backbone, el mecanismo de atención ni la composición de las entradas (imágenes, instrucciones, estado propioceptivo).

El entrenamiento consta de dos fases. La primera es un clonado de comportamiento desde el checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3`. La segunda es un ajuste con PPO durante 60 iteraciones, con los siguientes hiperparámetros: `clip=0.2`, `gamma=0.99`, `lam=0.95`, `lr=3e-05`, `epochs=4`, `minibatch=1024`, `n_envs=128`, `horizon=64`, `temp=0.5`, `critic_warmup=5`, `detach_critic=True`, `max_kl=0.01`, `log_every=10` y semilla 1. La recompensa es dispersa y se define sobre la entrega (*delivery*). El historial registra `iteration`, `rollout_delivery`, `greedy_delivery` y `approx_kl` cada 10 iteraciones.

## Capacidades

- Control robótico de manipulación para la tarea `clawgrab` (agarre con garra) en episodios de hasta 64 pasos.
- Política entrenada para maximizar una recompensa dispersa de entrega, con evaluación tanto en modo de muestreo (`rollout_delivery`) como greedy (`greedy_delivery`).
- Ajuste por RL (PPO) sobre una política de imitación previa, con control de divergencia mediante `max_kl` y `approx_kl` registrado.
- No consta soporte de tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.
- No consta modo de pensamiento (*thinking*), visión general, audio ni generación de texto libre.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el checkpoint sirve como referencia reproducible de una campaña PPO de 60 iteraciones sobre una política BC, con hiperparámetros y métricas públicas para comparar variantes (por ejemplo, frente a otras semillas o configuraciones).
- Evaluación de estabilidad del ajuste RL: la serie de `approx_kl` (de 5,42e-09 en la iteración 1 a 0,0114 en la 60, con un pico de 0,173 en la iteración 30) permite analizar la divergencia respecto a la política base y calibrar `max_kl` y `clip`.
- Línea base para ablaciones de recompensa: al tratarse de la variante *baseline* con seed 1, es el punto de comparación natural para experimentos con recompensas densas, curricula o distintas semillas.
- Despliegue en simulación de bajo coste: con 915.853 parámetros, la política cabe en CPU o en GPU de gama baja para ejecutar rollouts masivos en entornos simulados (`n_envs=128` en entrenamiento sugiere paralelización ligera).
- Estudio de la brecha entre política estocástica y greedy: los pares `rollout_delivery`/`greedy_delivery` (por ejemplo, 0,727/0,692 en la iteración 1 y 0,656/0,638 en la 60) permiten analizar la sensibilidad a la temperatura de muestreo (`temp=0.5`).
- Docencia y material de curso: la model card enlaza a una página de libro sobre VLA y PPO, por lo que el checkpoint puede usarse como ejemplo práctico en formación sobre RL aplicado a políticas de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente el historial de entrenamiento con la métrica de entrega (*delivery*) y la KL aproximada:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0,727 | 0,692 | 5,42e-09 |
| 10 | 0,704 | 0,598 | 0,0192 |
| 20 | 0,662 | 0,628 | 0,0146 |
| 30 | 0,600 | 0,676 | 0,173 |
| 40 | 0,681 | 0,682 | 0,0147 |
| 50 | 0,667 | 0,668 | 0,00621 |
| 60 | 0,656 | 0,638 | 0,0114 |

No consta la métrica de la política BC de partida (`picovla-d-clawgrab-bc@v3`), por lo que no puede cuantificarse la mejora atribuible al PPO con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 915.853 parámetros en safetensors, el peso en precisión de 32 bits es de aproximadamente 3,7 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU moderna (incluidas RTX 3060 o superiores) es sobrada; no se especifica hardware de entrenamiento.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del checkpoint.
- Opciones de despliegue: no se documentan. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una política de control y no un modelo de lenguaje, el despliegue habitual sería cargar los safetensors en un entorno de simulación o en un stack de robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia citado es el checkpoint base `aegean-ai/picovla-d-clawgrab-bc@v3`, del que no constan parámetros, contexto ni métricas de rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minivla-clawgrab-ppo-60it-seed1 | 915.853 | no disponible | delivery greedy 0,638 en iter. 60 | apache-2.0 | Hugging Face |
| picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una política entrenada en simulación para una tarea concreta, no se documenta su comportamiento fuera de la distribución de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo equivalente es la ejecución de acciones fuera de la distribución entrenada sin garantías de seguridad.
- Limitaciones de contexto o idioma: no disponible. El modelo no es de propósito general y no consta soporte multilingüe.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y sin garantía; conviene revisar las obligaciones de aviso de licencia en productos derivados.
- Caveats para producción: el checkpoint está asociado a una tarea específica (`clawgrab`), a una semilla concreta (seed 1) y a un horizonte de 64 pasos; no hay validación publicada en entornos reales. La métrica de entrega muestra variabilidad entre iteraciones (por ejemplo, caída de `rollout_delivery` de 0,727 a 0,600 entre las iteraciones 1 y 30), y el pico de `approx_kl` de 0,173 en la iteración 30 supera ampliamente el `max_kl=0.01` configurado, lo que indica desviaciones puntuales de la política respecto a la referencia.
- El repositorio ocupa 0,0 GB según el Hub, coherente con un checkpoint de menos de un millón de parámetros, pero no se detalla el contenido exacto de los archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-seed1
- Checkpoint base de clonado de comportamiento: https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
- Página del libro sobre VLA y PPO: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
