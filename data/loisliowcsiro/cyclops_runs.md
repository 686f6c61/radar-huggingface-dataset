# loisliowcsiro/cyclops_runs

## Resumen

`loisliowcsiro/cyclops_runs` no es un modelo de lenguaje, sino un repositorio de artefactos de entrenamiento (registros de TensorBoard y checkpoints de política) para una tarea de manipulación diestra en robótica: la reorientación de un objeto tipo jaula ("cage") con una mano articulada, entrenada mediante aprendizaje por refuerzo en MuJoCo. El autor es `loisliowcsiro` y el repositorio se publica bajo licencia Apache 2.0, con un tamaño total de 3,1 GB.

El contenido principal es un estudio de ablación sobre los pesos de la función de recompensa del entorno `cyclops_finger`, ejecutado con PPO (configuración `rsl_rl/ppo.py`) y lanzado mediante trabajos SLURM. Se documentan 18 ejecuciones agrupadas en tres estudios: el estudio original sobre la rama `experiment/without_fingerpad_tip_collision_geom`, un segundo estudio con recompensa de contacto en la yema del dedo (`Fingertip_Contact_Target_Reward`) y un tercer estudio de escalado curricular de la recompensa de éxito.

Su relevancia es de trazabilidad experimental: permite reproducir y comparar configuraciones de recompensa (orientación, penalización de escape de la jaula, deslizamiento de la punta, colisiones entre dedos) junto con sus curvas de entrenamiento y sus checkpoints, lo que resulta útil para investigar el ajuste de recompensas en manipulación diestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de aprendizaje por refuerzo para control robótico; no se especifica si es MLP, transformer u otra) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (`.pt`, p. ej. `model_17497.pt`, `model_11950.pt`, `model_4500.pt`) y registros de TensorBoard |

## Arquitectura y entrenamiento

El repositorio aloja ejecuciones de entrenamiento de una política de control para una mano robótica en el simulador MuJoCo, dentro del entorno `cyclops_finger`. El algoritmo de optimización es PPO, configurado en `config/cyclops_finger/rsl_rl/ppo.py`. En el estudio original se ajustaron hiperparámetros de exploración: `entropy_coef` de 0,001 a 0,01, `min_std` de 0,2 a 0,4 e `init_std` de 0,5 a 0,6. No se detalla en la información disponible la arquitectura concreta de la red de política ni el número de parámetros.

La función de recompensa tiene diez términos con pesos por defecto: `orientation_alignment` (30,0), `hand_pose` (0,2), `action_rate` (-0,5), `torque` (0), `tip_slide` (-0,3), `cage_escape` (-100,0), `finger_collision` (-1,0), `hold_escalation` (11,4), `palm_detach` (0,5) y `contact_count` (0,0). El criterio de éxito es un umbral de orientación de 0,2 rad (aproximadamente 11,5 grados), con 5 pasos de mantenimiento (`hold steps`) y un retardo de cambio de objetivo de 20 pasos. En el segundo estudio se modificaron las geometrías de contacto (`UNDESIRED_OBJECT_CONTACT_BODIES`, `SELF_COLLISION_GEOMS`, `TIP_Collision_Geoms`) y se añadió la recompensa `Fingertip_Contact_Target_Reward`. En el tercer estudio, `orientation_alignment` y `cage_escape` escalan con `success_curriculum` (`curriculum_min=0,3`) y la recompensa de éxito usa crédito parcial graduado con `count_threshold=2` en lugar de un umbral binario.

## Capacidades

- Control robótico de manipulación diestra: reorientación de un objeto tipo jaula dentro de la mano articulada.
- Políticas entrenadas con PPO en MuJoCo, evaluables en el entorno `cyclops_finger`.
- Registro completo de curvas de entrenamiento en TensorBoard para cada ejecución.
- Checkpoints parciales y finales por ejecución (por ejemplo, `model_17497.pt` en la ejecución 07).
- Barrido sistemático de pesos de recompensa: 18 ejecuciones con variaciones de `orientation_alignment`, `cage_escape`, `action_rate`, `tip_slide`, `hold_escalation` y `contact_count`.
- Soporte de currículo de éxito con crédito parcial graduado en la rama `experiment/curriculum_reorient`.
- No dispone de capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de RL: el repositorio permite relanzar las 18 configuraciones documentadas con sus pesos de recompensa exactos y comparar curvas de TensorBoard, lo que facilita validar resultados de ablación en manipulación diestra.
- Ajuste de funciones de recompensa: los pares de ejecuciones con `cage_escape` entre -5,0 y -100,0 y `orientation_alignment` entre 30,0 y 150,0 sirven para estudiar el compromiso entre precisión de orientación y estabilidad del agarre.
- Análisis de colapso de entrenamiento: las ejecuciones marcadas como TIMEOUT (11 y 15) y `learning plateaued` (13) permiten diagnosticar regímenes de recompensa que degradan la convergencia.
- Punto de partida para políticas de reorientación: el checkpoint final de la ejecución 07 (`model_17497.pt`) puede cargarse como inicialización para nuevas variantes de recompensa o de geometría de contacto.
- Estudio de recompensas de contacto: el segundo estudio, con `Fingertip_Contact_Target_Reward` y `contact_count` a 2,0, sirve para investigar cómo el contacto en la yema del dedo afecta a la tasa de éxito.
- Integración en pipelines de simulación a gran escala: los artefactos están organizados por trabajos SLURM, lo que facilita su incorporación a flujos de barrido de hiperparámetros en clústeres de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta estados de ejecución (COMPLETED, TIMEOUT, FAILED, RUNNING, `learning plateaued`), sin métricas numéricas de tasa de éxito ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de la política, que no se especifica.
- GPU recomendadas: no disponible. El entrenamiento se ejecutó en un clúster gestionado con SLURM, sin detallar el tipo de acelerador.
- Cabe en GPU de consumo: no disponible, aunque el tamaño del repositorio (3,1 GB) corresponde a logs y checkpoints acumulados, no al peso de una única política.
- Opciones de despliegue: carga de checkpoints `.pt` en PyTorch; visualización de curvas con TensorBoard; ejecución del entorno en MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otros repositorios de políticas de reorientación diestra ni a entornos comparables con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: cualquier expectativa de generación de texto, visión o tool calling es inaplicable.
- No se documenta la arquitectura de la política ni el número de parámetros, lo que impide estimar requisitos de cómputo para inferencia.
- Varias ejecuciones no finalizaron correctamente: la 11 y la 15 terminaron por TIMEOUT, la 13 alcanzó una meseta de aprendizaje, la 16 falló con código de salida 127 por un error de prefijo `--` en los overrides de línea de comandos, y la 17 y la 18 figuraban como RUNNING en el momento de la documentación.
- Los resultados de éxito no se reportan numéricamente, por lo que no es posible afirmar qué configuración de recompensa es superior.
- El entrenamiento depende de una configuración específica de MuJoCo y de las ramas `experiment/without_fingerpad_tip_collision_geom` y `experiment/curriculum_reorient`; cambios en geometrías de colisión o en grupos de contacto pueden invalidar la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantía sobre el rendimiento de las políticas resultantes en un robot físico.
- No se especifican sesgos ni riesgos de alucinación por tratarse de un artefacto de RL y no de un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loisliowcsiro/cyclops_runs
- Registros de TensorBoard y checkpoints: https://huggingface.co/loisliowcsiro/cyclops_runs (misma URL indicada en la model card)
