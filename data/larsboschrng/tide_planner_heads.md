# larsboschrng/TIDE_planner_heads

## Resumen

TIDE_planner_heads es un repositorio de pesos de cabezas de planificación ("planner heads") desarrollado por el usuario larsboschrng como parte del proyecto TIDE. No es un modelo de lenguaje, sino un conjunto de componentes entrenados que leen características de un modelo de vídeo congelado (`larsboschrng/TIDE_wan_pretrain`) y producen trayectorias ego de conducción: 8 waypoints a intervalos de 0,5 s en el marco del vehículo (x, y, heading). El repositorio agrupa 192 ejecuciones de entrenamiento y 515 checkpoints, con un tamaño total de 34,5 GB.

El componente principal es `IntentPredictor` (`ip`), un planificador entrenado únicamente con trayectorias expertas de conducción. Los resultados reportados por el autor en NAVSIM v1 (PDMS sobre 12.146 escenas, cámara frontal única, top-1 del planificador) alcanzan 89,55–90,79 puntos en las ejecuciones principales, y hasta 91,07 al promediar dos planificadores. El paquete Python que construye, entrena y ejecuta estos módulos (`tide`) no está incluido en el repositorio.

La relevancia de este repositorio es de investigación: documenta una curva de escalado de planificadores sobre características de vídeo congeladas, ablaciones de funciones de pérdida, preentrenamiento con trayectorias pseudoetiquetadas de vídeos web de conducción y variantes de recuperación con muestras completadas por el modelo de vídeo. No hay model card estándar con licencia, idiomas ni pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de planificación (IntentPredictor, ActionExpert, readout, vge_top) sobre características de un modelo de vídeo congelado (Wan) |
| Parametros totales | no disponible (el repositorio contiene 192 ejecuciones y 515 checkpoints; no se indica el tamaño de cada cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch) |
| Idiomas soportados | no disponible (tarea de conducción autónoma, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`heads.pt` con diccionario `{module name: {"cfg": dict, "state": state_dict}}`), `state.json`, `run_config.json`, anclas en `.npz` |

## Arquitectura y entrenamiento

El planificador principal (`ip`, `tide.heads.IntentPredictor`) consume características de un modelo de vídeo congelado de `larsboschrng/TIDE_wan_pretrain` y predice trayectorias ego mediante anclas de trayectoria obtenidas por k-means sobre las trayectorias expertas de NAVSIM navtrain (`anchors_navtrain_k128.npz` y `anchors_navtrain_k512.npz`). Los módulos auxiliares incluyen `ae` (`tide.heads.ActionExpert`), `readout`, `vge_top` (capas superiores no congeladas del modelo de vídeo, para experimentos) y `lora` (LoRA de texto, en el repositorio complementario). Los checkpoints añadidos el 2026-12-01 incluyen además `ip_ema`, una media móvil exponencial de los pesos del planificador.

El entrenamiento se organiza en familias de ejecuciones: `ip_*` (83, planificador principal), `ae_*` (36, ejecuciones de análisis supervisadas con subpuntuaciones del simulador PDM, fuera del método principal), `grpo_*` (18) y `gj_*` (21) (postentrenamiento GRPO con recompensas del simulador NAVSIM, solo análisis), `joint_*` (1) y `readout_*` (1). El planificador principal se entrena desde cero durante 36k pasos (12k + 12k + 12k, con reinicio del contador en cada continuación) o con preentrenamiento de 24k pasos sobre trayectorias pseudoetiquetadas de vídeos web de conducción seguido de fine-tuning de 12k pasos. La función de pérdida nueva incluye un término de trayectoria esperada (`ip_exp_w`), peso adicional del error lateral (`lat_w`) y ponderación de waypoints tardíos. Los estados del optimizador (`optim.pt`) para continuar el entrenamiento están en `larsbackup/TIDE_planner_optim_states`.

## Capacidades

- Predicción de trayectorias ego: 8 waypoints a pasos de 0,5 s en marco ego (x, y, heading).
- Decodificación top-1 por ancla o decodificación por trayectoria esperada (media ponderada por probabilidad de las anclas).
- Planificación entrenada con trayectorias expertas de conducción (NAVSIM) y con trayectorias pseudoetiquetadas de vídeos web.
- Variantes con muestras de recuperación completadas por el modelo de vídeo (`rec`, `rf10`, `rf20`, `rec_web*`).
- Aumento por flip izquierda-derecha (`mff`).
- Postentrenamiento GRPO con recompensas del simulador (solo análisis, no forma parte del método).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de planificadores en NAVSIM: cargar `ip_mf_path_s2/step_0012000` y ejecutar `tide.infer_planner` sobre características del modelo de vídeo `adapted/from_steps_032000` para reproducir el PDMS de 90,79 con decodificación por trayectoria esperada.
- Investigación en escalado de planificadores: comparar la curva `ip_wan`, `ip_S6` ... `ip_S0` (PDMS 79,62 para Wan sin modificar y 87,03 para el snapshot de 8,19M ventanas) para estudiar el efecto de la calidad de las características de vídeo.
- Ablaciones de función de pérdida: usar las ejecuciones `ip_x1m_*` (6 ejecuciones de 4k pasos) para medir el impacto del peso del término de trayectoria esperada, del error lateral y de la ponderación de waypoints tardíos.
- Preentrenamiento con datos web: reproducir el flujo `ip_mp_*` (12k pasos de preentrenamiento) seguido de `ip_mf*` (12k o 24k pasos de fine-tuning en NAVSIM) para evaluar la transferencia de trayectorias pseudoetiquetadas.
- Análisis de robustez con datos de recuperación: usar `ip_rc_*`, `ip_rf10_*`, `ip_rf20_*` para medir el efecto de mezclar un 10 % o 20 % de muestras de recuperación en el batch; el autor reporta navhard two-stage EPDMS de 34,94 frente a 29,95 en `ip_pre24_rec`.
- Estudio de postentrenamiento con simulador: emplear `grpo_*` y `gj_*` como línea base de análisis de recompensas PDMS y EPDMS (w03 = 0,3 × PDMS + 0,7 × EPDMS), sin integrarlos en el método principal.
- Reproducción de checkpoints intermedios: los 515 checkpoints permiten analizar la evolución del entrenamiento paso a paso y comparar `ip` con `ip_ema`.

## Benchmarks y rendimiento

Resultados reportados por el autor en NAVSIM v1 PDMS sobre 12.146 escenas, cámara frontal única, top-1 del planificador, sin scorer ni señal del simulador. Son resultados de una sola semilla y se ofrecen como comprobación de sanidad para una reejecución.

| Ejecución | Checkpoint | Descripción | Modelo de vídeo | PDMS navtest |
|---|---|---|---|---|
| `ip_S1a_cont2` | `step_0012000` | Planificador desde cero, 36k pasos totales | `adapted/from_steps_032000` | 89,55 |
| `ip_pre_ovo24k_ft` | `step_0012000` | Preentrenamiento 24k + fine-tuning 12k | `adapted/from_steps_032000` | 89,95 |
| `ip_pre24_ctrl` | `step_0004000` | 4k pasos adicionales solo con datos reales | `adapted/from_steps_032000` | 89,98 |
| `ip_pre24_rec` | `step_0004000` | 4k pasos con 30 % de muestras de recuperación | `adapted/from_steps_032000` | 89,73 (navhard two-stage EPDMS 34,94) |
| `ip_scl_S0_pre` / `ip_scl_S0_ft` | `step_0024000` / `step_0012000` | Mismo flujo con el modelo de vídeo mayor (8,19M ventanas) | `adapted/from_steps_064000` | 90,08 |
| `ip_wan` | `step_0012000` | Planificador de 12k pasos sobre Wan sin modificar | `from_base_wan` | 79,62 |
| `ip_S0` | `step_0012000` | Planificador de 12k pasos sobre snapshot de 8,19M ventanas | `steps_NNNNNN` | 87,03 |
| `ip_wana` | `step_0012000` | 12k pasos sobre características adaptadas de Wan | `adapted/...` | 85,04 |
| `ip_S1a` | `step_0012000` | 12k pasos sobre características adaptadas `S1a` | `adapted/...` | 87,50 |
| `ip_mf_path_s2` | `step_0012000` | Planificador principal, pérdida nueva completa, decodificación por trayectoria esperada | `adapted/from_steps_032000` | 90,79 |
| `ip_mf_path_s2` + `ip_mf_orig_path` | `step_0012000` | Promedio de dos planificadores | `adapted/from_steps_032000` | 91,07 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 34,5 GB, pero cada checkpoint individual (`heads.pt`) es una fracción; el requisito real depende del modelo de vídeo congelado `TIDE_wan_pretrain`, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponibles. El autor no indica hardware de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica que la inferencia se realiza con el paquete Python `tide` (`tide.infer_planner`), no incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Almacenamiento: se recomienda descargar también `larsbackup/TIDE_planner_optim_states` en el mismo directorio si se va a continuar el entrenamiento; el repositorio incluye `environment/requirements.txt` y `manifest.json` con hashes sha256.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros planificadores de conducción autónoma (por ejemplo, planificadores basados en modelos de lenguaje o en modelos de vídeo de otros proyectos). Las únicas referencias comparativas internas son las propias ejecuciones del proyecto: la curva de escalado (`ip_wan` 79,62 → `ip_S0` 87,03 → `ip_scl_S0_ft` 90,08) y la comparación entre planificadores entrenados desde cero (89,55) frente a preentrenados con vídeos web (89,95–90,79).

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Planificador TIDE principal (`ip_mf_path_s2`) | no disponible | no disponible | 90,79 PDMS | no disponible | Hugging Face, público |
| Planificador TIDE desde cero (`ip_S1a_cont2`) | no disponible | no disponible | 89,55 PDMS | no disponible | Hugging Face, público |
| Planificador sobre Wan sin modificar (`ip_wan`) | no disponible | no disponible | 79,62 PDMS | no disponible | Hugging Face, público |
| Otros planificadores de conducción | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye el código `tide` necesario para construir, entrenar o ejecutar los planificadores; sin ese paquete los pesos no son utilizables directamente.
- No se declara licencia, por lo que el uso comercial queda sin autorización explícita.
- Los resultados son de una sola semilla y el propio autor los presenta como comprobaciones de sanidad, no como resultados definitivos.
- Las ejecuciones `ae_*`, `grpo_*` y `gj_*` son de análisis y no forman parte del método principal; usarlas como planificadores de producción sería incorrecto.
- La supervisión principal proviene únicamente de trayectorias expertas de NAVSIM; no hay evaluación en otros conjuntos de datos ni en condiciones fuera de distribución más allá de navhard.
- Los planificadores dependen de un modelo de vídeo congelado concreto (`adapted/from_steps_032000`, `adapted/from_steps_064000` o `from_base_wan` según ejecución); usar el checkpoint con el modelo de vídeo equivocado invalida los resultados.
- No hay información sobre sesgos, alucinación, idiomas ni robustez fuera de la tarea de conducción simulada.
- El tamaño del repositorio (34,5 GB) y los 515 checkpoints hacen inviable una descarga y evaluación rápida sin filtrar por ejecución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larsboschrng/TIDE_planner_heads
- Modelo de vídeo base (referenciado en la model card): https://huggingface.co/larsboschrng/TIDE_wan_pretrain
- Estados del optimizador (referenciado en la model card): https://huggingface.co/larsbackup/TIDE_planner_optim_states
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
