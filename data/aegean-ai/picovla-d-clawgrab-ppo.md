# aegean-ai/picovla-d-clawgrab-ppo

## Resumen

PicoVLA-D clawgrab PPO es un checkpoint de un modelo de vision-lenguaje-accion (VLA) para control robótico, publicado por aegean-ai bajo licencia Apache 2.0. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) durante 100 iteraciones sobre una recompensa dispersa de entrega ("sparse delivery reward"), partiendo de la política de clonación de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3`. El objetivo declarado es comparar el rendimiento de la política de imitación frente al aprendizaje por refuerzo en una tarea de agarre ("clawgrab") dentro del entorno PicoVLA-D.

El modelo forma parte de un material docente del autor sobre VLA (enlace a la lección "bc-vs-rl" en aegean.ai), por lo que su interés es principalmente educativo y de investigación: muestra cómo evoluciona la tasa de entrega a lo largo del entrenamiento con RL y qué hiperparámetros se usaron. Los metadatos del Hub indican 915.853 parámetros de pesos completos, un tamaño de repositorio de 0.0 GB y formato safetensors. No se dispone de información sobre arquitectura interna, longitud de contexto, idiomas ni pipeline en la información proporcionada.

La relevancia actual es limitada fuera del ámbito de la robótica simulada y la docencia: es un checkpoint pequeño, con 61 descargas y 0 likes en el momento de la consulta, creado el 10 de diciembre de 2026 y actualizado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA; detalles de red no publicados) |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de backbone visual, codificador de lenguaje ni cabeza de acciones). Lo que sí detalla es el procedimiento de entrenamiento: ajuste fino con PPO sobre una recompensa dispersa de entrega durante 100 iteraciones, partiendo de la política de clonación de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3`. Los hiperparámetros registrados son: clip 0.2, critic_warmup 5, epochs 4, gamma 0.99, horizon 64, lam 0.95, lr 3e-05, max_kl 0.01, minibatch 1024, n_envs 128, temp 0.5, log_every 10 y 100 iteraciones totales.

El historial de entrenamiento registra la métrica `rollout_delivery` y `greedy_delivery` cada 10 iteraciones. La métrica `greedy_delivery` parte de 0.692 en la iteración 1, alcanza 0.772 en la iteración 80 y termina en 0.82 en la iteración 100, con un mínimo de 0.642 en la iteración 50. La métrica `rollout_delivery` oscila entre 0.599 (iteración 60) y 0.807 (iteración 90), cerrando en 0.728. No se documenta el número de tokens, la composición del dataset ni si hubo otras fases de entrenamiento adicionales.

## Capacidades

- Control robótico en el entorno PicoVLA-D para la tarea "clawgrab" (agarre).
- Política de acciones entrenada mediante aprendizaje por refuerzo (PPO) con recompensa dispersa de entrega.
- Punto de partida de una política de clonación de comportamiento ya entrenada, por lo que hereda las capacidades de percepción y actuación de `picovla-d-clawgrab-bc@v3`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Docencia e investigación en aprendizaje por refuerzo para robótica: el checkpoint sirve para ilustrar la comparación entre clonación de comportamiento y PPO en una tarea concreta, tal como propone la lección enlazada en la model card.
- Reproducción de experimentos de PPO: los hiperparámetros y el historial de métricas permiten replicar el ajuste fino y analizar la curva de aprendizaje de la recompensa de entrega.
- Evaluación de políticas VLA en simulación: puede cargarse como política inicial o final para medir la tasa de entrega (`greedy_delivery` 0.82 al final del entrenamiento) en el entorno PicoVLA-D.
- Línea base para comparativas BC vs RL: al existir el checkpoint BC de partida, se puede medir la ganancia atribuible al ajuste con PPO en la misma tarea.
- Estudio de estabilidad del entrenamiento RL: el historial muestra oscilaciones notables (0.599 a 0.807 en `rollout_delivery`), útil para analizar varianza y ajuste de hiperparámetros.
- Integración en pipelines de investigación de robótica simulada: al ser un modelo de menos de un millón de parámetros, es ligero para ejecutar en entornos de experimentación con múltiples réplicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye el historial de entrenamiento con las métricas `rollout_delivery` y `greedy_delivery`:

| Iteracion | rollout_delivery | greedy_delivery |
|---|---|---|
| 1 | 0.688 | 0.692 |
| 10 | 0.703 | 0.750 |
| 20 | 0.777 | 0.762 |
| 30 | 0.707 | 0.732 |
| 40 | 0.621 | 0.668 |
| 50 | 0.703 | 0.642 |
| 60 | 0.599 | 0.692 |
| 70 | 0.628 | 0.694 |
| 80 | 0.707 | 0.772 |
| 90 | 0.807 | 0.812 |
| 100 | 0.728 | 0.820 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 915.853 parámetros, el peso en float32 ocupa aproximadamente 3,7 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se publican requisitos específicos.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del checkpoint.
- Opciones de despliegue: no se documentan; al estar en safetensors, requiere el código de inferencia del proyecto PicoVLA-D, que no se detalla en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El único punto de comparación documentado es el checkpoint de partida `aegean-ai/picovla-d-clawgrab-bc@v3` (política de clonación de comportamiento), frente al cual este checkpoint aplica 100 iteraciones de PPO y alcanza `greedy_delivery` de 0.82.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/picovla-d-clawgrab-ppo | 915.853 | no disponible | greedy_delivery 0.82 (iter. 100) | Apache 2.0 | Hugging Face |
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como punto de partida) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de control robótico en simulación, su comportamiento está acotado al entorno PicoVLA-D y a la tarea clawgrab.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo relevante es de fallo en la política de agarre/entrega fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se documentan idiomas ni longitud de contexto; el modelo no es un modelo de lenguaje general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: el historial de entrenamiento muestra oscilaciones significativas en la métrica de entrega (mínimo 0.599 en `rollout_delivery`), lo que sugiere varianza en la política; no se documenta evaluación fuera del entorno de entrenamiento ni robustez ante perturbaciones.
- El repositorio tiene tamaño 0.0 GB y 61 descargas, lo que indica un artefacto pequeño y de uso principalmente docente o experimental.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo
- Lección BC vs RL: https://aegean.ai/aiml-common/lectures/vla/bc-vs-rl
- Checkpoint de partida: https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
