# csingh27/so101_lego_n17_rl_ppo_v5_best_step220

## Resumen

`so101_lego_n17_rl_ppo_v5_best_step220` es un checkpoint de política robótica publicado por el usuario csingh27 en Hugging Face, entrenado sobre la arquitectura GR00T N1.7 (Gr00tN1d7) mediante aprendizaje por refuerzo con PPO usando el framework RLinf. El modelo resuelve una tarea concreta de manipulación robótica: pick-and-place de piezas de LEGO con un brazo SO-101, con recompensa dispersa de éxito (sparse success). Se inicializa desde un checkpoint SFT (`so101/from5k/checkpoint-5000`) y corresponde al paso global 220 del run `v5_best`.

El interés de esta ficha es limitado pero técnico: no es un modelo de lenguaje generalista, sino un artefacto de investigación en robótica que ilustra un pipeline RL sobre un modelo fundacional de robótica (GR00T N1.7). El repo ocupa 6,9 GB y los metadatos del Hub indican 3.455.180.928 parámetros totales en formato safetensors. No hay información pública sobre licencia, idiomas ni benchmarks.

La relevancia actual radica en que GR00T N1.7 es una de las referencias open source para políticas de manipulación generalistas, y este checkpoint documenta un experimento reproducible de RL fino (value head eliminada, bf16) sobre una tarea de juguete. El autor advierte explícitamente de que hay que comprobar la puntuación Path A del run antes de asumir que supera al SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (Gr00tN1d7), política robótica basada en modelo fundacional |
| Parametros totales | 3.455.180.928 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bf16 según la model card) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `gr00t`) |

## Arquitectura y entrenamiento

El checkpoint se basa en GR00T N1.7, un modelo fundacional de robótica de la familia GR00T (NVIDIA), orientado a políticas de control visuomotoras para brazos manipuladores. La model card no detalla la arquitectura interna más allá de la etiqueta `Gr00tN1d7` y la librería `gr00t`; no se especifican capas, mecanismos de atención ni tamaño de ventana de observación.

El entrenamiento combina dos fases. Primero, un ajuste supervisado (SFT) desde `so101/from5k/checkpoint-5000`, con una puntuación Path A reportada de 0,83. Segundo, un ajuste por refuerzo con PPO gestionado por RLinf, con recompensa dispersa de éxito y el run identificado como `so101_lego_ppo_gr00t_n1d7_v5_best` (directorio `20261215-011636-v5_best`). El checkpoint publicado corresponde al `global_step_220` y se guardó con la value head eliminada (`add_value_head=false`) en precisión bf16. No se indica el número de episodios, la composición del dataset ni si hubo otras técnicas de ajuste.

## Capacidades

- Control de política para tareas de manipulación robótica pick-and-place sobre el brazo SO-101.
- Especialización en manipulación de piezas de LEGO (tarea `so101_lego`).
- Entrenamiento con recompensa dispersa de éxito (sparse success), lo que implica que la señal de recompensa solo aparece al completar la tarea.
- Checkpoint intermedio de RL (paso 220), pensado para evaluación o continuación del entrenamiento.
- No dispone de capacidades de generación de texto, visión general, código, matemáticas ni tool calling: no es un modelo de lenguaje.
- No hay información sobre capacidades multilingües ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Evaluación de políticas RL en robótica de manipulación: cargar el checkpoint en el entorno RLinf/GR00T y medir la tasa de éxito en la tarea SO-101 LEGO pick-and-place, comparándola con el SFT base (Path A 0,83).
- Reproducción de experimentos de PPO sobre modelos fundacionales de robótica: el run `so101_lego_ppo_gr00t_n1d7_v5_best` sirve como referencia para replicar el pipeline de RL con recompensa dispersa.
- Punto de partida para ajuste fino posterior: al estar en el paso 220 y con la value head eliminada, puede reanudarse el entrenamiento o servir de inicialización para otras variantes de la tarea LEGO.
- Estudio de la brecha SFT vs RL: permite analizar si el ajuste por refuerzo mejora o degrada la política supervisada en un entorno simulado o real con SO-101.
- Integración en bancos de pruebas de simulación: usar el checkpoint como política base en simuladores compatibles con GR00T para generar trayectorias de pick-and-place.
- Docencia e investigación en aprendizaje por refuerzo aplicado a robótica: ejemplo reproducible de PPO sobre un modelo fundacional con recompensa sparse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una puntuación Path A de 0,83 para el checkpoint SFT de partida (`so101/from5k/checkpoint-5000`), sin detallar la métrica ni el resultado del checkpoint RL publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.455.180.928 parámetros en bf16 (aproximadamente 6,9 GB de pesos) se requiere al menos ~7 GB solo para pesos, más overhead de runtime y observaciones.
- GPU recomendadas: no disponible; por tamaño de pesos, cabría en GPUs con 16 GB o más (RTX 4090, A100, H100) para inferencia en bf16.
- Cabe en consumer GPU: previsiblemente sí en RTX 4090 (24 GB) y GPUs de 16 GB, aunque no hay confirmación del autor.
- Opciones de despliegue: librería `gr00t` (según `library_name`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_lego_n17_rl_ppo_v5_best_step220 | 3.455.180.928 | no disponible | Path A SFT base 0,83; RL no reportado | no disponible | Hugging Face (csingh27) |
| GR00T N1.7 base | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| SFT `so101/from5k/checkpoint-5000` | no disponible | no disponible | Path A 0,83 | no disponible | referenciado en la model card |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (políticas robóticas open source como OpenVLA, Octo o π0); no disponible.

## Limitaciones y advertencias

- El autor advierte de que hay que comprobar la puntuación Path A del run antes de asumir que el checkpoint RL supera al SFT; el rendimiento del paso 220 no está verificado en la información disponible.
- Es un checkpoint intermedio (paso 220) de un run concreto, no un modelo final validado.
- La value head está eliminada (`add_value_head=false`), por lo que no puede usarse directamente para continuación de PPO sin reañadirla.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución.
- Sin información sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje.
- Entrenado para una tarea muy específica (SO-101 LEGO pick-and-place); no se espera generalización fuera de ese dominio.
- El repo ocupa 6,9 GB y no se documentan requisitos de runtime ni dependencias exactas más allá de la librería `gr00t`.

## Enlaces

- Hugging Face: https://huggingface.co/csingh27/so101_lego_n17_rl_ppo_v5_best_step220
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
