# chans/cvicrl-minigrid-seed0

## Resumen

cvicrl-minigrid-seed0 es un checkpoint de política de aprendizaje por refuerzo en contexto (in-context RL) para dos tareas de MiniGrid, publicado por el usuario chans como parte de una reproducción del artículo CV-ICRL (Context Value Informed In-Context Reinforcement Learning, arXiv 2509.23209). No son los pesos de los autores originales: el autor de este repositorio entrenó los checkpoints con el entrenador publicado por los autores (train_cv_minigrid.py --method cv, repositorio Bluixe/CV-ICRL) sobre los historiales de entrenamiento también publicados por los autores, como parte de la reproducción de la Tabla 11 del artículo.

El modelo es un transformer causal que juega una tarea que no ha visto previamente y mejora mientras juega, leyendo su propio historial reciente desde el contexto. Los pesos permanecen fijos durante el despliegue. Cada posición del contexto contiene la observación del agente (vista 7x7x3 de MiniGrid), la acción tomada y un token de valor: la estimación corriente del propio modelo sobre qué tal lo está haciendo. El modelo tiene dos cabezas: logits de acción y predicción de valor (el crítico).

La relevancia de esta publicación es doble: por un lado, los autores del artículo liberaron código, datos de entrenamiento y evaluador, pero no checkpoints entrenados, de modo que estos son los primeros checkpoints públicos de una política CV-ICRL; por otro, el repositorio incluye trazas de evaluación completas y un desglose por brazos de ablación del token de valor, lo que lo convierte en material útil para reproducir y auditar los resultados de la Tabla 11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con dos cabezas (logits de acción y predicción de valor), política de RL en contexto |
| Parametros totales | no disponible (el checkpoint contiene 66 tensores de estado del modelo; el recuento de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los historiales de entrenamiento son de 400 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | no aplica (modelo de control, sin entrada ni salida en lenguaje natural) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (dict con model_state_dict, model_config, method y epoch); cargable con torch.load(..., weights_only=True) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal que procesa secuencias de transiciones. En cada posición del contexto se concatenan la observación (vista 7x7x3 de MiniGrid), la acción ejecutada y un token de valor. El modelo emite dos salidas: logits sobre el espacio de acciones y una predicción escalar de valor. En despliegue, la predicción cruda del crítico v̂_t pasa por un máximo acumulado m_t = max(m_{t−1}, v̂_t) con m_{−1} = 0, y m_t se escribe de vuelta en el contexto como token de valor de la siguiente posición. Los pesos no se actualizan durante el episodio: el aprendizaje ocurre exclusivamente en el contexto.

El entrenamiento se realizó con el entrenador de los autores (train_cv_minigrid.py --method cv, commit 8b3b44e85ef652678691dba3c4c0a5912b8f1207) sobre los historiales de stage 2 liberados por los autores (datasets/bluixe/CV-ICRL, commit fefa021a1692670c991f3d63b80412ef2057babc). Cada fichero de datos contiene historiales de 400 pasos recolectados con los checkpoints de PPO de stage 1 del artículo, uno por tarea. El checkpoint publicado corresponde a la época 15 (epoch_15.pt) y se entrenó con semilla 0. No se declaran en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Control de agente en dos entornos MiniGrid: MiniGrid-SimpleCrossingS9N3-v0 y MiniGrid-BlockedUnlockPickup-v0.
- Aprendizaje en contexto: mejora el rendimiento dentro del propio episodio leyendo su historial reciente, sin actualizar pesos.
- Estimación de valor: la cabeza de crítico produce una predicción de retorno que se realimenta como token de valor en el contexto.
- Generalización a tareas no vistas durante el entrenamiento (la política se entrena sobre historiales y se evalúa en la tarea objetivo).
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües: es un modelo de control, no un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni etiquetas think; la "reflexión" se implementa mediante el token de valor realimentado.

## Casos de uso

- Reproducción de resultados académicos: cargar los checkpoints y ejecutar el evaluador de los autores para verificar la Tabla 11 del artículo CV-ICRL en las dos tareas MiniGrid, comparando los brazos de ablación del token de valor.
- Investigación en in-context RL: usar los checkpoints como línea base para estudiar cómo el mecanismo de write-back del token de valor afecta al rendimiento, gracias a las métricas AER normal, zero, frozen y frozen_final ya registradas.
- Desarrollo de agentes que aprenden en línea: servir como punto de partida para experimentos con políticas que deben adaptarse a entornos nuevos sin reentrenamiento, en dominios de rejilla y navegación.
- Docencia y divulgación: el repositorio incluye un explicador para audiencia general y trazas de sesión, útiles para enseñar RL en contexto con un caso concreto y verificable.
- Auditoría de reproducibilidad: los ficheros SHA-256 y la correspondencia byte a byte con el dataset de trazas permiten validar pipelines de evaluación y detección de deriva.
- Benchmarking de infraestructura de evaluación: al ser checkpoints pequeños (repo de 0,1 GB) y con formato PyTorch simple, sirven para probar harness de evaluación de RL y comparar métricas entre ejecuciones.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre las dos tareas MiniGrid, con media de 20 flujos y desviación estándar poblacional entre paréntesis:

| Tarea | AER normal | AER zero | AER frozen | AER frozen_final |
|---|---|---|---|---|
| MiniGrid-SimpleCrossingS9N3-v0 | 0,942 (0,019) | 0,079 (0,138) | 0,293 (0,289) | 0,950 (0,016) |
| MiniGrid-BlockedUnlockPickup-v0 | 0,945 (0,015) | 0,054 (0,094) | 0,264 (0,239) | 0,943 (0,017) |

No se han publicado en la información disponible resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior); no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, con margen amplio dado el tamaño del repositorio.
- Opciones de despliegue: PyTorch nativo con torch.load(..., weights_only=True); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Licencia | Checkpoints públicos |
|---|---|---|---|---|
| cvicrl-minigrid-seed0 (este) | Transformer causal, in-context RL | SimpleCrossingS9N3, BlockedUnlockPickup | cc-by-4.0 | Sí (reproducción, no autores) |
| Políticas PPO de stage 1 del artículo CV-ICRL | PPO | Mismas tareas MiniGrid | según repositorio de los autores | No publicados como checkpoints en la información disponible |
| Políticas CV-ICRL de los autores | Transformer causal, in-context RL | Mismas tareas MiniGrid | según repositorio de los autores | No publicados en la información disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No son los pesos de los autores: cualquier comparación con los resultados del artículo debe tener en cuenta que estos checkpoints provienen de un reentrenamiento con semilla 0.
- Dominio muy restringido: solo dos tareas MiniGrid; no generaliza a otros entornos sin reentrenamiento.
- Métricas no verificadas (verified: false en el model-index); deben tratarse como declaraciones del autor.
- Alta varianza en algunos brazos de ablación (por ejemplo, AER zero con desviación 0,138 y AER frozen con 0,289 en SimpleCrossingS9N3), lo que limita la interpretación de diferencias pequeñas.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas, porque el modelo no procesa lenguaje natural.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene revisar los términos del repositorio de los autores y del dataset para usos derivados.
- No apto para producción en aplicaciones de lenguaje: es un artefacto de investigación en RL.

## Enlaces

- Hugging Face: https://huggingface.co/chans/cvicrl-minigrid-seed0
- Artículo: https://arxiv.org/abs/2509.23209
- Repositorio de los autores: https://github.com/Bluixe/CV-ICRL
- Dataset de entrenamiento: https://huggingface.co/datasets/bluixe/CV-ICRL
- Write-up de reproducción: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-repro-2509.23209
- Explicador divulgativo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cvicrl-explainer
- Checkpoints con trazas de evaluación: https://huggingface.co/datasets/chans/cvicrl-minigrid-table11-repro
- Código y logs de reproducción: https://github.com/goodboychan/hf-neurips-repro/tree/main/papers/2509.23209-cv-icrl
- Traza de la sesión de Claude Code: https://huggingface.co/datasets/chans/neurips26-repro-traces/blob/main/dd6129c0.jsonl
