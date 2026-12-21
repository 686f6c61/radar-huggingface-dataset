# aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9

## Resumen

`aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9` es un modelo de tipo VLA (Vision-Language-Action) desarrollado por Aegean AI, consistente en un ajuste fino mediante PPO (Proximal Policy Optimization) de la política base PicoVLA-D sobre la tarea de simulación "clawgrab". El modelo parte de un checkpoint de behavioral cloning (`aegean-ai/picovla-d-clawgrab-bc@v3`) y se entrena contra una recompensa dispersa de entrega ("sparse delivery reward") con un factor de descuento gamma de 0,9.

Se trata de un artefacto de investigación publicado como parte de un curso o libro sobre VLA y RL (enlace a la página de la lección en la model card). Con tan solo 58 descargas y 0 likes, es un modelo de nicho orientado a experimentación académica y reproducción de resultados, no a despliegue en producción. El repositorio ocupa 0,0 GB en el Hub y los metadatos registran 915.853 parámetros de pesos completos, lo que lo sitúa en la categoría de modelos ultrapequeños.

La relevancia actual radica en su valor como ejemplo reproducible de un pipeline de RL (PPO) aplicado a políticas VLA con métricas de entrenamiento publicadas, útil para investigadores que quieran estudiar la dinámica de entrenamiento o comparar variantes (por ejemplo, distintos valores de gamma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action); arquitectura interna no disponible |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de la política `aegean-ai/picovla-d-clawgrab-bc@v3` mediante PPO, un algoritmo de aprendizaje por refuerzo on-policy. La configuración de entrenamiento publicada indica: `clip=0.2`, `gamma=0.9`, `lam=0.95`, `lr=3e-05`, `epochs=4`, `minibatch=1024`, `n_envs=128`, `horizon=64`, `iters=60`, `max_kl=0.01`, `critic_warmup=5`, `detach_critic=True`, `temp=0.5` y `seed=0`. El entrenamiento se realizó contra una recompensa dispersa de entrega ("sparse delivery reward") en el entorno de simulación clawgrab.

La historia de entrenamiento registrada cada 10 iteraciones muestra una métrica `rollout_delivery` que parte de 0,688 en la iteración 1 y desciende hasta 0,49 en la iteración 60, con `greedy_delivery` bajando de 0,692 a 0,452 en el mismo tramo. La KL aproximada se mantiene controlada por debajo de 0,04 en todos los puntos registrados (máximo 0,037 en la iteración 20), lo que sugiere que el recorte de KL y el `max_kl=0.01` limitaron la deriva de la política. No se dispone de información sobre la arquitectura interna del backbone VLA, el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Control de políticas en entornos simulados de manipulación (tarea clawgrab de entrega de objetos).
- Toma de decisiones secuenciales con horizonte de 64 pasos.
- Política entrenada con PPO sobre recompensa dispersa, apta para evaluación greedy o estocástica (temperatura 0,5 durante entrenamiento).
- No se ha documentado soporte de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni capacidades multilingües.
- No se ha documentado modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de RL: el modelo permite reproducir el pipeline PPO descrito en la lección asociada, comparando la curva de `rollout_delivery` y `greedy_delivery` con los valores publicados.
- Estudio de sensibilidad a gamma: al ser la variante con gamma 0,9, sirve como punto de comparación frente a otras variantes del mismo entrenamiento con distinto factor de descuento.
- Benchmark de políticas VLA en simulación: puede evaluarse en el entorno clawgrab para medir la tasa de éxito de entrega de la política ajustada frente al checkpoint de behavioral cloning.
- Docencia y formación: útil como ejemplo didáctico de ajuste fino con PPO de una política de imitación, con hiperparámetros y métricas completamente documentados.
- Análisis de estabilidad de KL: los registros de `approx_kl` permiten estudiar el efecto del recorte de KL y del `max_kl` en la evolución del entrenamiento.
- Punto de partida para nuevos ajustes: al estar bajo licencia Apache 2.0, puede servir como inicialización para experimentos posteriores de RL o de fine-tuning en tareas relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas internas de entrenamiento:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.692 | 4.19e-09 |
| 10 | 0.648 | 0.65 | 0.0304 |
| 20 | 0.656 | 0.664 | 0.037 |
| 30 | 0.667 | 0.59 | 0.0127 |
| 40 | 0.601 | 0.656 | 0.00939 |
| 50 | 0.582 | 0.612 | 0.00987 |
| 60 | 0.49 | 0.452 | 0.00994 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 915.853 parámetros, el modelo es lo suficientemente pequeño para caber en cualquier GPU consumer, aunque no se especifica el formato de ejecución ni el runtime.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (incluso integradas) sería suficiente en teoría.
- Cabe en GPU consumer: sí, por el reducido número de parámetros, aunque no se documenta el entorno de ejecución.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia interna es el checkpoint base `aegean-ai/picovla-d-clawgrab-bc@v3`, del que este modelo es un ajuste fino con PPO.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minivla-clawgrab-ppo-60it-gamma0p9 | 915.853 | no disponible | rollout_delivery 0,49 (it. 60) | apache-2.0 | Hugging Face |
| picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento de entrega decae durante el entrenamiento: `rollout_delivery` baja de 0,688 a 0,49 y `greedy_delivery` de 0,692 a 0,452 entre la iteración 1 y la 60, lo que sugiere que el ajuste PPO no mejora la política base en esta configuración.
- Modelo de nicho con 58 descargas y 0 likes; no hay evidencia de validación externa ni de uso en producción.
- No se documenta la arquitectura interna, el dataset de entrenamiento ni el entorno de ejecución, lo que dificulta la reproducibilidad completa.
- No se especifican idiomas soportados ni capacidades de lenguaje natural; no debe asumirse que el modelo sea un LLM general.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible; al ser una política de control en simulación, no aplica el concepto de alucinación de texto, pero sí el de generalización fuera de distribución.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo está entrenado para una tarea concreta (clawgrab) y no se garantiza su funcionamiento fuera de ese entorno.
- El repositorio ocupa 0,0 GB, lo que puede indicar que los pesos no están completamente subidos o que el tamaño es despreciable; conviene verificar la integridad de los archivos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9
- Página de la lección (libro): https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Checkpoint base referenciado: aegean-ai/picovla-d-clawgrab-bc@v3 (no se proporciona URL directa)
