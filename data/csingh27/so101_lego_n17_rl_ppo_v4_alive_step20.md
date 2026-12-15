# csingh27/so101_lego_n17_rl_ppo_v4_alive_step20

## Resumen

`so101_lego_n17_rl_ppo_v4_alive_step20` es un checkpoint de política robótica entrenado mediante aprendizaje por refuerzo (PPO) sobre el modelo base GR00T N1.7, orientado a una tarea concreta de pick-and-place con bloques de Lego usando el brazo robot SO-101. Lo publica el usuario `csingh27` en Hugging Face bajo la librería `gr00t`, con fecha de creación en diciembre de 2026 y sin descargas ni valoraciones registradas.

El modelo parte de un checkpoint SFT previo (`so101/from5k/checkpoint-5000`, con una puntuación Path A de 0,83) y aplica un ajuste fino con RLinf PPO en modo sparse success (`v4_alive`) hasta el paso global 20. La cabeza de valor se elimina (`add_value_head=false`) y los pesos se almacenan en bf16. Con 3.455.180.928 parámetros totales y un repositorio de 6,9 GB, es un modelo de robótica de gran tamaño que hereda la arquitectura GR00T N1.7.

Su relevancia es acotada: se trata de un artefacto de investigación muy específico (una única tarea, un único brazo, un paso de entrenamiento temprano) y no de un modelo generalista. Resulta útil como referencia para reproducir pipelines de RL sobre GR00T o para estudiar la transición SFT→PPO en manipulación robótica, pero no está pensado para despliegue amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base de robótica; detalles internos no disponibles) |
| Parametros totales | 3.455.180.928 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 segun la model card) |
| Idiomas soportados | no disponibles (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | gr00t |
| Pipeline | robotics |
| Tamano del repositorio | 6,9 GB |

## Arquitectura y entrenamiento

El modelo se basa en GR00T N1.7, un modelo fundacional de robótica de NVIDIA (según la nomenclatura GR00T), aunque la model card no detalla la arquitectura interna ni el número de capas, cabezas de atención o mecanismos específicos. El checkpoint publicado corresponde a un ajuste por refuerzo con PPO gestionado por RLinf sobre una política inicial obtenida por SFT.

El entrenamiento parte del checkpoint `so101/from5k/checkpoint-5000` con una puntuación Path A de 0,83, y se ejecuta la variante `v4_alive` con recompensa sparse success hasta `global_step_20`. La cabeza de valor se elimina tras el entrenamiento (`add_value_head=false`) y los pesos se guardan en bf16. La model card advierte explícitamente de que hay que comprobar la puntuación Path A del run antes de asumir que supera al SFT de partida, lo que sugiere que el paso 20 es temprano y el rendimiento puede no haber mejorado aún.

## Capacidades

- Control de política robótica para tareas de pick-and-place con bloques de Lego sobre el brazo SO-101.
- Aprendizaje por refuerzo con PPO y recompensa sparse success (entorno RLinf).
- Inicialización desde un checkpoint SFT previo, lo que permite continuar el entrenamiento o comparar contra la línea base.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.
- No se documentan capacidades multimodales (visión, audio) en la información disponible, aunque GR00T N1.7 como base suele incorporar observaciones visuales.
- No se documenta soporte multilingüe ni agentes conversacionales.

## Casos de uso

- Reproducción de experimentos de RL sobre GR00T: sirve como punto de partida para verificar el pipeline RLinf PPO en la tarea `so101_lego_ppo_gr00t_n1d7_v4_alive` y comparar contra el SFT `so101/from5k/checkpoint-5000`.
- Estudio de la transición SFT→PPO: al conservar el paso global 20 y la configuración `add_value_head=false`, permite analizar cómo evoluciona la política en las primeras etapas de RL con recompensa sparse.
- Evaluación de robustez en manipulación de precisión: la tarea de Lego exige alineamiento fino; el checkpoint puede usarse como referencia en benchmarks internos de pick-and-place con SO-101.
- Base para ajuste fino adicional: al estar inicializado desde SFT y entrenado con PPO, puede continuarse con más pasos o con recompensas densas en el mismo entorno.
- Comparación de variantes `v4_alive` frente a otras configuraciones del mismo experimento, midiendo la puntuación Path A.
- Documentación y trazabilidad de experimentos: el repositorio incluye metadatos del run (`20261214-184306-v4_alive`) y la ruta de origen, útil para auditoría interna de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una puntuación Path A de 0,83 para el checkpoint SFT de partida (`so101/from5k/checkpoint-5000`) y advierte de que debe comprobarse la puntuación del run RL antes de asumir mejora; no se proporciona el valor concreto para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 3.455.180.928 parámetros en bf16, el peso bruto ronda los 6,9 GB (coincide con el tamaño del repositorio), por lo que se necesita al menos ese espacio más overhead de activaciones y observaciones.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs con 16 GB o más en bf16 (por ejemplo, RTX 4090, A100, H100), pero no se confirma en la documentación.
- Cabe en consumer GPU: previsiblemente sí en RTX 4090 (24 GB) en bf16, aunque no está verificado; en GPUs de 8-12 GB requeriría cuantización, que no se documenta.
- Opciones de despliegue: la librería declarada es `gr00t`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_lego_n17_rl_ppo_v4_alive_step20 | 3.455.180.928 | no disponible | Pick-and-place Lego SO-101 (RL PPO) | no disponible | Hugging Face (0 descargas) |
| so101/from5k/checkpoint-5000 (SFT base) | no disponible | no disponible | Pick-and-place Lego SO-101 (SFT) | no disponible | Referenciado en la model card |
| GR00T N1.7 (base) | no disponible | no disponible | Modelo fundacional de robótica | no disponible | No disponible en la información |

No se dispone de datos suficientes para comparar rendimiento numérico entre estos modelos; la única referencia cuantitativa es la puntuación Path A de 0,83 del SFT de partida.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo altamente especializado: entrenado para una única tarea (Lego pick-and-place con SO-101) y un único paso global (20), por lo que no generaliza a otras tareas sin reentrenamiento.
- Paso de entrenamiento temprano: la propia model card advierte de que hay que verificar la puntuación Path A antes de asumir que supera al SFT; el rendimiento puede ser inferior.
- Sin benchmarks publicados: no hay métricas de éxito, robustez ni generalización más allá de la referencia Path A del SFT.
- Sin documentación de sesgos, alucinación o limitaciones de contexto: al no ser un modelo de lenguaje, estas categorías no aplican directamente, pero tampoco se documentan fallos de política (por ejemplo, modos de fallo en agarre).
- Sin información sobre datos de entrenamiento, composición del dataset ni reproducibilidad del pipeline RLinf.
- Repositorio sin descargas ni valoraciones: no hay evidencia comunitaria de uso o validación independiente.
- El checkpoint se guarda sin cabeza de valor (`add_value_head=false`), lo que impide reanudar PPO directamente sin volver a añadirla.

## Enlaces

- Hugging Face: https://huggingface.co/csingh27/so101_lego_n17_rl_ppo_v4_alive_step20
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
