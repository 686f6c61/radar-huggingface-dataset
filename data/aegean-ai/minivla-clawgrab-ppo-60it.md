# aegean-ai/minivla-clawgrab-ppo-60it

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, entrenado mediante aprendizaje por refuerzo con PPO (Proximal Policy Optimization) sobre una política inicial obtenida por clonación de comportamiento (behavioral cloning). La variante concreta, `minivla-clawgrab-ppo-60it`, corresponde al ajuste fino de 60 iteraciones con recompensa de entrega dispersa (sparse delivery reward) en la tarea "clawgrab", con hiperparámetros baseline (gamma 0.99, lambda 0.95, clip 0.2).

El modelo parte del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3` y ejecuta 60 iteraciones de PPO con 128 entornos en paralelo, horizonte de 64 pasos, minibatch de 1024 y tasa de aprendizaje de 3e-5. Los metadatos del Hub indican 915.853 parámetros de pesos completos y un tamaño de repositorio de 0.0 GB, lo que sugiere un modelo extremadamente compacto orientado a control robótico o simulación de manipulación.

Su relevancia radica en mostrar un pipeline completo de RL aplicado a políticas VLA pequeñas, con métricas de éxito de entrega (`rollout_delivery` y `greedy_delivery`) que oscilan entre aproximadamente 0.65 y 0.79 a lo largo del entrenamiento. La licencia Apache 2.0 facilita su reutilización y reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Lenguaje-Accion (VLA); detalles internos no disponibles |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una política VLA ajustada con PPO contra una recompensa de entrega dispersa en el entorno "clawgrab". El punto de partida es la política de clonación de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3`. La configuración de PPO emplea clip 0.2, gamma 0.99, lambda 0.95, 4 épocas por iteración, critic warmup de 5 pasos, `detach_critic=True`, horizonte de 64, 128 entornos paralelos, minibatch de 1024, learning rate 3e-5, `max_kl` 0.01 y temperatura 0.5. Se ejecutaron 60 iteraciones con semilla 0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la arquitectura interna exacta (backbone visual, encoder de lenguaje, cabeza de acción) ni sobre innovaciones técnicas adicionales más allá del propio pipeline de PPO con recompensa dispersa. La model card referencia una página de libro/lección en aegean.ai dedicada a PPO para VLA.

## Capacidades

- Control robótico o de manipulación en el entorno "clawgrab" mediante políticas de acción condicionadas por observación visual y, presumiblemente, instrucción en lenguaje (VLA).
- Generación de acciones secuenciales dentro de un horizonte de 64 pasos.
- Política entrenada con recompensa dispersa de entrega, orientada a completar tareas de agarre/entrega.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no documentado explícitamente; el bucle de control con horizonte 64 es el único mecanismo conocido.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no se documentan modos de razonamiento, visión general, audio ni otras.

## Casos de uso

- Investigación en RL para VLA: reproducir el pipeline PPO sobre una política BC y comparar curvas de éxito de entrega (`rollout_delivery` y `greedy_delivery`) frente a la política base.
- Simulación de manipulación robótica: emplear el modelo como política de control en el entorno "clawgrab" para tareas de agarre y entrega con recompensa dispersa.
- Benchmark de algoritmos de RL: usar el checkpoint como referencia baseline (gamma 0.99) para comparar variantes de PPO con distintos hiperparámetros o recompensas.
- Docencia y formación: la model card enlaza a una lección sobre PPO para VLA, por lo que el modelo sirve como ejemplo ejecutable de ese material.
- Estudio de estabilidad de PPO: las métricas de `approx_kl` (entre 4.19e-09 y 0.0159) y `max_kl` 0.01 permiten analizar el comportamiento del recorte de política en políticas VLA pequeñas.
- Prototipado de bajo coste: con ~916k parámetros y pesos en safetensors de tamaño despreciable, es viable ejecutarlo en CPU o GPU consumer para experimentos rápidos de simulación.
- Análisis de recompensa dispersa: evaluar cómo evoluciona la tasa de entrega cuando la señal de recompensa solo aparece al final de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de entrenamiento específicas del entorno "clawgrab":

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.692 | 4.19e-09 |
| 10 | 0.703 | 0.750 | 0.00839 |
| 20 | 0.744 | 0.776 | 0.011 |
| 30 | 0.792 | 0.768 | 0.00645 |
| 40 | 0.731 | 0.706 | 0.014 |
| 50 | 0.673 | 0.714 | 0.0159 |
| 60 | 0.656 | 0.710 | 0.00757 |

El mejor `rollout_delivery` se alcanza en la iteración 30 (0.792) y el mejor `greedy_delivery` en la iteración 20 (0.776). En la iteración 60 los valores son 0.656 y 0.710 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 915.853 parámetros en safetensors, la huella en memoria es mínima (del orden de unos pocos MB en fp32), aunque el tamaño real de inferencia depende del backbone visual y del entorno de simulación, no documentados.
- GPU recomendadas: no disponibles; por el tamaño del checkpoint, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para la política, siempre que el simulador lo permita.
- Cabe en GPU consumer: presumiblemente sí, dado el reducido número de parámetros.
- Opciones de despliegue: no documentadas; al estar en safetensors, sería compatible con frameworks de inferencia estándar de PyTorch, aunque no se especifica ninguno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna del propio autor, existe el checkpoint previo de clonación de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3`, del que este modelo parte, pero no se ofrecen métricas comparativas entre ambos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it | 915.853 | no disponible | Apache 2.0 | Hugging Face |
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en una única tarea ("clawgrab") y un único entorno; no se documenta generalización a otras tareas o dominios.
- Las métricas de entrega muestran degradación tras la iteración 30 (rollout_delivery baja de 0.792 a 0.656 en la iteración 60), lo que sugiere inestabilidad o sobreajuste al final del entrenamiento; conviene evaluar checkpoints intermedios.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución; al ser una política de control, el riesgo principal es de fallo en la tarea más que de alucinación textual.
- No se documentan idiomas soportados ni capacidades de lenguaje general; no debe asumirse competencia conversacional.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del entorno de simulación ni de los datos de entrenamiento.
- El tamaño del repositorio en el Hub es 0.0 GB, lo que puede indicar que los pesos no están realmente alojados o que el empaquetado es mínimo; conviene verificar la integridad de los archivos antes de usarlo en producción.
- No se dispone de pipeline declarado en el Hub, por lo que la integración requiere código propio.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it
- Página de lección sobre PPO para VLA: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
