# larsbackup/TIDE_planner_heads

## Resumen

TIDE_planner_heads es un repositorio de pesos de componentes de planificación (planner heads) desarrollado en el marco del proyecto TIDE, que se construyen sobre modelos de vídeo para conducción autónoma. El autor es larsbackup (con referencias a larsboschrng en el modelo de vídeo base). No se trata de un modelo de lenguaje, sino de un conjunto de cabezas de planificación entrenadas que leen las características de un modelo de vídeo congelado (`larsboschrng/TIDE_wan_pretrain`) y producen trayectorias del ego en forma de 8 waypoints a intervalos de 0,5 s en el marco del vehículo (x, y, heading).

El repositorio contiene los pesos de 192 ejecuciones de entrenamiento y 515 checkpoints, con un tamaño total de aproximadamente 34,5 GB. Los componentes principales son el `IntentPredictor` (el planificador, módulo `ip`) y el `ActionExpert` (módulo `ae`), junto con módulos auxiliares de readout y capas superiores del modelo de vídeo. Solo se usaron trayectorias expertas de conducción para el planificador principal (`ip_*`); las ejecuciones `ae_*` son análisis con subpuntuaciones del simulador PDM como supervisión y no forman parte del método principal.

La relevancia de este repositorio es acotada: no es un modelo listo para usar, sino material de investigación reproducible. El código que construye, entrena y ejecuta estos componentes es el paquete Python `tide`, que no se incluye en el repositorio. Los resultados reportados se obtuvieron sobre NAVSIM v1 (PDMS sobre 12.146 escenas, cámara frontal única, top-1 del planificador, sin scorer ni señal del simulador).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planner heads sobre modelo de vídeo congelado (Wan); módulos `ip` (IntentPredictor), `ae` (ActionExpert), `readout`, `vge_top` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `heads.pt` (PyTorch, diccionario `{module name: {"cfg": dict, "state": state_dict}}`), `state.json`, `run_config.json`, anclas en `.npz` |
| Tamano del repositorio | 34,5 GB |
| Ejecuciones de entrenamiento | 192 |
| Checkpoints | 515 |
| Salida | 8 waypoints a 0,5 s en marco del ego (x, y, heading) |

## Arquitectura y entrenamiento

El planificador (`IntentPredictor`, módulo `ip`) opera sobre las características de un modelo de vídeo congelado del proyecto TIDE_wan_pretrain. La salida son trayectorias del ego codificadas como 8 waypoints a pasos de 0,5 s. Las anclas de trayectoria se calculan mediante k-means sobre las trayectorias expertas del conjunto navtrain de NAVSIM, con variantes de k=128 y k=512 almacenadas en `anchors/anchors_navtrain_k{128,512}.npz`. Los pesos del planificador se almacenan dentro del estado del módulo `ip`, incluyendo las anclas.

El entrenamiento combina preentrenamiento sobre pseudo-trayectorias derivadas de vídeos de conducción de la web y ajuste fino sobre NAVSIM. Se exploraron variantes de pérdida que incluyen un término de trayectoria esperada (media ponderada por probabilidad de las anclas, en lugar del top-1), peso de error lateral (`lat_w`) y ponderación extra en waypoints tardíos. También se probaron muestras de recuperación completadas por el modelo de vídeo y aumento por volteo izquierda-derecha. Las ejecuciones `grpo_*` y `gj_*` son análisis de postentrenamiento con GRPO usando recompensas del scorer del simulador NAVSIM y no forman parte del método principal, que usa únicamente trayectorias expertas. Los checkpoints añadidos el 2026-12-01 incluyen además `ip_ema` (media móvil exponencial de los pesos del planificador).

## Capacidades

- Predicción de trayectorias del ego: genera 8 waypoints a intervalos de 0,5 s en coordenadas del vehículo (x, y, heading).
- Planificación sobre características de vídeo congeladas: consume las features de un modelo de vídeo (Wan) sin modificarlo.
- Decodificación de trayectoria esperada: media ponderada por probabilidad de las anclas, alternativa al top-1.
- Preentrenamiento sobre pseudo-trayectorias de vídeos web y ajuste fino sobre datos reales de NAVSIM.
- Muestras de recuperación: variantes que mezclan muestras de recuperación completadas por el modelo de vídeo.
- Aumento por volteo izquierda-derecha en las ejecuciones `mff`.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en planificación para conducción autónoma: reproducir los experimentos del proyecto TIDE sobre NAVSIM v1 con cámara frontal única, usando los checkpoints y `run_config.json` para reconstruir cada configuración.
- Evaluación comparativa de planners: usar las ejecuciones de la curva de escala (`ip_wan`, `ip_S6`...`ip_S0`) para medir el efecto de las features del modelo de vídeo sobre el PDMS en navtest.
- Estudio de funciones de pérdida: las ejecuciones `ip_x1m_*` permiten analizar el peso del término de trayectoria esperada y del error lateral sobre el rendimiento del planificador.
- Análisis de datos de recuperación: las ejecuciones `ip_rc_*`, `ip_rf10_*`, `ip_rf20_*` y `ip_rec_*` permiten estudiar el impacto de mezclar muestras de recuperación en el ajuste fino.
- Ablaciones de arquitectura de heads: las ejecuciones de ablación (heads, pooling, capas) documentadas en `run_config.json` sirven para analizar decisiones de diseño del planificador.
- Análisis de postentrenamiento con RL: las ejecuciones `grpo_*` y `gj_*` permiten estudiar el efecto de recompensas del simulador (PDMS, EPDMS, puerta TTC, penalizaciones de velocidad), aunque no forman parte del método principal.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre NAVSIM v1 (PDMS en navtest, 12.146 escenas, cámara frontal única, top-1 del planificador, sin scorer ni señal del simulador). Son resultados de una sola semilla y se ofrecen como comprobación de sanidad para una re-ejecución.

| Ejecución | Checkpoint | Descripción | Modelo de vídeo | PDMS navtest |
|---|---|---|---|---|
| `ip_S1a_cont2` | `step_0012000` | planner desde cero, 36k pasos (12k+12k+12k) | `adapted/from_steps_032000` | 89,55 |
| `ip_pre_ovo24k_ft` | `step_0012000` | preentrenado 24k pasos en pseudo-trayectorias web, ajustado 12k | `adapted/from_steps_032000` | 89,95 |
| `ip_pre24_ctrl` | `step_0004000` | 4k pasos adicionales solo con datos reales | `adapted/from_steps_032000` | 89,98 |
| `ip_pre24_rec` | `step_0004000` | 4k pasos con 30% de muestras de recuperación | `adapted/from_steps_032000` | 89,73 (EPDMS navhard 34,94 frente a 29,95) |
| `ip_scl_S0_pre`, `ip_scl_S0_ft` | `step_0024000`, `step_0012000` | mismo preentrenamiento y ajuste con el modelo de vídeo mayor (8,19M ventanas) | `adapted/from_steps_064000` | 90,08 |
| `ip_wan` | `step_0012000` | planner de 12k pasos sobre features de Wan sin modificar | `from_base_wan` | 79,62 |
| `ip_S6`...`ip_S0` | `step_0012000` | curva de escala sobre snapshots | `steps_NNNNNN` | 87,03 (snapshot de 8,19M ventanas) |
| `ip_wana` | `step_0012000` | planner de 12k pasos sobre features adaptadas de Wan | `adapted/...` | 85,04 |
| `ip_S1a` | `step_0012000` | planner de 12k pasos sobre features adaptadas | `adapted/...` | 87,50 |
| `ip_mf_path_s2` | `step_0012000` | planificador principal, decodificación de trayectoria esperada | `adapted/from_steps_032000` | 90,79 |
| `ip_mf_path_s2` + `ip_mf_orig_path` (promedio) | `step_0012000` | promedio de dos planificadores | `adapted/from_steps_032000` | 91,07 |

No se han publicado resultados de benchmarks de otros dominios (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 34,5 GB, pero corresponde a 515 checkpoints de 192 ejecuciones, no a un único modelo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: requiere el paquete Python `tide` (no incluido en el repositorio) y el modelo de vídeo base de `larsboschrng/TIDE_wan_pretrain`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (planners sobre modelos de vídeo para conducción autónoma) con parámetros, contexto, rendimiento y licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo autónomo utilizable: requiere el paquete `tide` y el modelo de vídeo base `larsboschrng/TIDE_wan_pretrain`, ninguno de los cuales se incluye en el repositorio.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial es incierto y requiere consulta con el autor.
- Resultados de una sola semilla: los PDMS reportados son de una única semilla y el autor los presenta como comprobación de sanidad, no como resultados consolidados.
- Evaluación restringida: los resultados corresponden a NAVSIM v1 con cámara frontal única, sin scorer ni señal del simulador; no hay evidencia de generalización a otros conjuntos o condiciones.
- Riesgo de sobreajuste al benchmark: al ser un repositorio de ablaciones sobre el mismo conjunto (NAVSIM navtrain/navtest), los números pueden no transferirse a escenarios reales.
- Ejecuciones de análisis no metodológicas: `grpo_*` y `gj_*` usan recompensas del simulador y no forman parte del método principal; no deben interpretarse como el planificador de referencia.
- Sesgos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en planificación, el riesgo es generar trayectorias inválidas o inseguras fuera de la distribución de entrenamiento.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larsbackup/TIDE_planner_heads
- Modelo de vídeo base: https://huggingface.co/larsboschrng/TIDE_wan_pretrain
- Paquete Python `tide`: no disponible como enlace en la información proporcionada
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada
