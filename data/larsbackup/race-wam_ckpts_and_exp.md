# larsbackup/RACE-WAM_ckpts_and_exp

## Resumen

RACE-WAM es un proyecto de investigación sobre modelos del mundo aplicados a conducción autónoma, desarrollado entre septiembre y octubre de 2026 y detenido el 22 de octubre de ese año. El repositorio `larsbackup/RACE-WAM_ckpts_and_exp` no contiene un modelo listo para usar, sino los pesos entrenados y los registros de experimentos de un sistema que acopla un módulo a un modelo de conducción congelado para predecir cómo responderán otros usuarios de la vía a las trayectorias candidatas del vehículo ego. El mecanismo central es la recuperación de experiencia de intervenciones emparejadas: el mismo estado inicial con distintas acciones del ego, a partir del cual se predicen los futuros de los demás agentes y se puntúan las candidatas con esa predicción.

El repositorio ocupa 25,4 GB y agrupa 10.110 ficheros en 26,55 GB según la model card, organizados en las rutas originales del proyecto (`RACE-WAM/ckpts/...`, `RACE-WAM/exp/...`, `RACE-WAM/cache/...`). Los pesos se reparten en 63 carpetas de ejecución: un adaptador de actor sobre tokens de imagen congelados de SimLingo, etapas iniciales de entrenamiento del modelo reactivo, rankers de candidatas y, sobre todo, los modelos del mundo condicionados por acción basados en predictores latentes V-JEPA 2.1, que concentran 23,85 GB en 38 ejecuciones.

Es relevante ahora porque documenta un enfoque poco habitual: en lugar de entrenar un modelo de conducción extremo a extremo desde cero, se añade un módulo de predicción de reacciones sociales sobre un backbone congelado, evaluado en CARLA 0.9.15 y en rutas públicas de Bench2Drive. No obstante, el repositorio es un volcado de artefactos de investigación: el código, los documentos y los planes del proyecto no están incluidos, y los tags de las ejecuciones solo tienen sentido con los scripts originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Predictores latentes condicionados por acción basados en V-JEPA 2.1 (ViT-L/16); adaptador de actor sobre tokens de imagen de SimLingo (backbone InternVL2); rankers de candidatas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `best.pt` / `last.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo orientado a percepción y predicción en simulación de conducción, no a texto) |
| Licencia | other (uso de investigación, "provided as is"; los modelos base de terceros no se incluyen) |
| Formato de pesos | PyTorch (`.pt`); bancos de memoria en `memory_bank.pt`; anclas en `.json` / `.npy` |

## Arquitectura y entrenamiento

El sistema se compone de varias piezas entrenadas por etapas. Un adaptador de actor opera sobre tokens de imagen congelados de SimLingo (cuyo backbone es InternVL2), seguido de etapas de entrenamiento del modelo reactivo y de rankers de candidatas. El núcleo son los modelos del mundo condicionados por acción, construidos como predictores latentes sobre V-JEPA 2.1 ViT-L/16: reciben el estado y una acción candidata del ego y predicen el futuro de los demás agentes en el espacio latente. La variante con recuperación incorpora un banco de memoria (`memory_bank.pt`) que almacena experiencia de intervenciones emparejadas, es decir, el mismo estado inicial con acciones del ego distintas, para puntuar las trayectorias candidatas según la reacción predicha del entorno.

Los datos de entrenamiento son propios, generados en simulación con CARLA 0.9.15, y se publican por separado en el repositorio complementario `larsbackup/RACE-WAM_carla_data`; las características codificadas están en `larsbackup/RACE-WAM_features`. La evaluación en lazo cerrado utiliza las rutas públicas de Bench2Drive. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla y el código del proyecto no forma parte del repositorio. Los entornos Python originales se conservan en `larsbackup/rng_envs`, carpeta `RACE-WAM/`.

## Capacidades

- Predicción del futuro de otros agentes de tráfico condicionada por la acción del vehículo ego, en espacio latente.
- Puntuación de trayectorias candidatas del ego mediante la reacción predicha del entorno (rankers de candidatas).
- Recuperación de experiencia de intervenciones emparejadas para mejorar la predicción de reacciones sociales.
- Adaptación de un modelo de conducción congelado (SimLingo) mediante un adaptador de actor sobre sus tokens de imagen.
- Evaluación en lazo cerrado en simulador CARLA y en rutas de Bench2Drive.
- No se documentan capacidades de generación de texto, tool calling, agentes conversacionales, multilingüismo ni visión generalista; el alcance es específicamente conducción autónoma en simulación.

## Casos de uso

- Investigación en modelos del mundo para conducción: servir como base reproducible para estudiar predicción latente condicionada por acción sobre V-JEPA 2.1, reutilizando los pesos y las métricas de las 38 ejecuciones de `wam/`.
- Evaluación de planificadores de trayectorias: usar los rankers y el modelo del mundo para puntuar candidatas de un planificador existente sin reentrenar el modelo de conducción subyacente.
- Estudio de interacción social en tráfico simulado: analizar cómo cambian las predicciones de los demás agentes ante intervenciones del ego, gracias a los pares de experiencia recuperada del banco de memoria.
- Reproducción de experimentos en CARLA: los registros de `exp/carla/` (817 ficheros) y `exp/closed_loop/` (8.736 ficheros) permiten reconstruir y comparar ejecuciones en lazo cerrado sobre rutas de Bench2Drive.
- Análisis comparativo de variantes y semillas: los `config.json` y `metrics.json` de cada ejecución en `exp/` permiten contrastar configuraciones (tags `v3...`, `v3z...`, `v4d384...`) y seleccionar checkpoints según métricas.
- Desarrollo de módulos de predicción de reacciones sobre backbones congelados: el adaptador de actor y las etapas de `train/` sirven de punto de partida para prototipos que no pueden permitirse reentrenar el modelo completo.
- Docencia y divulgación: el conjunto de pesos y métricas es material didáctico para explicar arquitecturas de modelos del mundo aplicadas a conducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la existencia de tablas de análisis y benchmark en `exp/analysis/` y `exp/bench/`, y de ejecuciones en lazo cerrado en `exp/closed_loop/`, pero no incluye cifras concretas (por ejemplo, de conducción en Bench2Drive o de la comprobación `gate0` sobre escenas NAVSIM). No se inventan valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (25,4 GB) incluye 63 ejecuciones y no equivale al peso de un único modelo desplegable.
- GPU recomendadas: no disponible en la información proporcionada. Por el uso de V-JEPA 2.1 ViT-L/16 y SimLingo/InternVL2, cabría esperar GPUs de centro de datos (A100, H100) para entrenamiento y evaluación, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? No disponible; depende del checkpoint concreto y de si se ejecuta solo el predictor latente o también el backbone de codificación.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; los pesos son ficheros PyTorch (`.pt`) pensados para cargarse con los scripts originales del proyecto, que no se incluyen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos del mundo para conducción ni con alternativas de la misma categoría, y no se dispone de métricas publicadas de este repositorio que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Repositorio de artefactos, no un modelo empaquetado: faltan el código, los documentos y los planes del proyecto, por lo que los tags de ejecución y la lógica de uso no son interpretables sin los scripts originales.
- Entrenado y evaluado exclusivamente en simulación (CARLA 0.9.15 y rutas Bench2Drive); no hay evidencia de transferencia a conducción real.
- Proyecto detenido el 22 de octubre de 2026; no cabe esperar mantenimiento ni correcciones.
- Los modelos base de terceros (V-JEPA 2.1 ViT-L/16 y SimLingo con backbone InternVL2) no se incluyen y tienen sus propias licencias, que condicionan cualquier uso derivado.
- Licencia "other" con provisión "as is" para uso de investigación; no se especifican términos de uso comercial, por lo que debe asumirse que no están concedidos.
- Muchos ficheros de texto y argumentos serializados en los checkpoints contienen rutas absolutas del servidor original; son solo procedencia y pueden requerir saneado antes de reutilizarlos.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento fuera de las condiciones simuladas; en un modelo de predicción de agentes, los fallos se manifestarían como predicciones de reacción erróneas y, en consecuencia, puntuaciones de trayectoria poco fiables.
- El banco de memoria y las anclas de trayectoria (`anchors_k64_seed0`) están ligados a la configuración concreta de los experimentos; su reutilización fuera de ese contexto no está validada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larsbackup/RACE-WAM_ckpts_and_exp
- Datos de simulación CARLA: https://huggingface.co/larsbackup/RACE-WAM_carla_data
- Características codificadas: https://huggingface.co/larsbackup/RACE-WAM_features
- Entornos Python: https://huggingface.co/larsbackup/rng_envs
- Licencia CARLA: https://carla.org/ (assets CARLA 0.9.15)
- Bench2Drive: https://github.com/Thinklab-SJTU/Bench2Drive
- V-JEPA 2.1: no disponible enlace específico en la información proporcionada
- SimLingo: no disponible enlace específico en la información proporcionada
