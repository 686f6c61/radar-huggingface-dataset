# larsbackup/TIDE_planner_heads

## Resumen

TIDE_planner_heads es un repositorio de pesos de cabezas de planificacion (planner heads) perteneciente al proyecto TIDE, desarrollado por el usuario larsbackup. No es un modelo de lenguaje generativo al uso, sino un conjunto de modulos entrenados (`heads.pt`) que se montan sobre las caracteristicas de un modelo de video congelado (`larsboschrng/TIDE_wan_pretrain`) para predecir trayectorias del ego vehiculo en conduccion autonoma. La salida son 8 waypoints con pasos de 0,5 s en marco ego (x, y, heading).

El repositorio agrupa 192 ejecuciones de entrenamiento con 515 checkpoints, aproximadamente 32 GiB en total. Las ejecuciones principales (`ip_*`) se entrenaron solo con trayectorias expertas de conduccion, mientras que las familias `ae_*`, `grpo_*` y `gj_*` son ejecuciones de analisis que utilizan sub-puntuaciones del simulador (PDM) como supervision y no forman parte del metodo principal. El componente central es `tide.heads.IntentPredictor`, que almacena los anclajes de trayectoria (k-means sobre las trayectorias expertas de NAVSIM navtrain) dentro de su state_dict.

La relevancia actual radica en que documenta una curva de escalado completa sobre caracteristicas de video congeladas, con resultados de PDMS en NAVSIM v1 (12.146 escenas, camara frontal unica) que alcanzan 91,07 en la mejor combinacion reportada. El codigo que construye, entrena y ejecuta estos modulos es el paquete Python `tide`, que no se incluye en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de planificacion (IntentPredictor, ActionExpert, readout, vge_top) sobre caracteristicas de un modelo de video congelado (Wan) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de conduccion, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | `heads.pt` (PyTorch state_dict con estructura `{module name: {"cfg": dict, "state": state_dict}}`), anclajes en `.npz` |
| Tamano del repositorio | 34,5 GB (192 ejecuciones, 515 checkpoints) |
| Salida | 8 waypoints a pasos de 0,5 s en marco ego (x, y, heading) |

## Arquitectura y entrenamiento

Las cabezas se montan sobre las caracteristicas de un modelo de video congelado de la familia Wan, disponible en `larsboschrng/TIDE_wan_pretrain` en distintas versiones (`from_base_wan`, `steps_NNNNNN`, `adapted/from_steps_032000`, `adapted/from_steps_064000`). Cada checkpoint contiene modulos `ip` (IntentPredictor, el planificador principal), `ae` (ActionExpert), `readout`, `vge_top` (capas superiores del modelo de video descongeladas en experimentos) y, en el repositorio complementario, `lora` (LoRA de texto). Los checkpoints anadidos el 2026-12-01 incluyen tambien `ip_ema` (media movil exponencial de los pesos del planificador).

El entrenamiento del planificador principal usa exclusivamente trayectorias expertas de conduccion. Se documentan varias fases: preentrenamiento sobre pseudo-trayectorias derivadas de videos de conduccion web (24k pasos), ajuste fino sobre NAVSIM (12k o 24k pasos), y pasos adicionales con muestras de recuperacion completadas por el modelo de video. Se introduce una nueva funcion de perdida con termino de trayectoria esperada (decodificacion por media ponderada de anclajes en lugar de top-1), peso de error lateral x3 y ponderacion extra en waypoints tardios. Las ejecuciones `grpo_*` y `gj_*` aplican post-entrenamiento GRPO con recompensas del simulador NAVSIM, pero se marcan explicitamente como analisis y no forman parte del metodo. Los estados del optimizador para continuar el entrenamiento estan en `larsbackup/TIDE_planner_optim_states`.

## Capacidades

- Prediccion de trayectorias del ego vehiculo: 8 waypoints a 0,5 s en marco ego (x, y, heading).
- Planificacion de conduccion autonoma a partir de caracteristicas de video de camara frontal unica.
- Decodificacion top-1 de anclajes o decodificacion por trayectoria esperada (media ponderada por probabilidad de los anclajes).
- Modulos auxiliares: ActionExpert, readout y capas superiores descongeladas del modelo de video para experimentos.
- Anclajes de trayectoria precalculados (k-means sobre NAVSIM navtrain, k=128 y k=512).
- No dispone de capacidades linguisticas, de vision general, tool calling ni agentes; su dominio es exclusivamente la planificacion de trayectorias.

## Casos de uso

- Planificacion de trayectorias en conduccion autonoma: el modelo consume caracteristicas de un modelo de video congelado y produce 8 waypoints a 0,5 s que un controlador de bajo nivel puede seguir. Es adecuado porque se entrena con trayectorias expertas reales de NAVSIM.
- Evaluacion de investigacion en NAVSIM: permite reproducir la curva de escalado y las ablaciones documentadas (pooling, capas, datos de recuperacion, semillas) sobre 12.146 escenas de navtest con metrica PDMS.
- Preentrenamiento sobre pseudo-trayectorias de videos web: las ejecuciones `ip_pre_ovo24k_ft` y `ip_mp_*` muestran como preentrenar con pseudo-etiquetas derivadas de videos de conduccion antes de ajustar en datos reales.
- Generacion de datos de recuperacion: las ejecuciones `ip_rec_*` usan el modelo de video para completar muestras de recuperacion, utiles para aumentar la cobertura de escenarios dificiles (navhard EPDMS 34,94 frente a 29,95).
- Estudio de funciones de perdida: las ejecuciones `ip_x1m_*` y `ip_mf_*` permiten analizar el efecto del termino de trayectoria esperada, el peso del error lateral y la ponderacion de waypoints tardios.
- Analisis con recompensas de simulador: las familias `grpo_*` y `gj_*` sirven para estudiar post-entrenamiento con recompensas PDMS/EPDMS, aunque no forman parte del metodo principal.
- Investigacion comparativa de modelos de video congelados: las ejecuciones `ip_wan`, `ip_S6`...`ip_S0` documentan el rendimiento del planificador sobre distintas instantaneas del modelo de video (PDMS 79,62 para Wan base, 87,03 para la instantanea de 8,19M ventanas).

## Benchmarks y rendimiento

Resultados de PDMS en NAVSIM v1 (navtest, 12.146 escenas, camara frontal unica, planificador top-1, sin scorer ni senal de simulador). Son resultados de una sola semilla del registro del proyecto y se ofrecen como comprobacion de re-ejecucion.

| Ejecucion | Checkpoint | Descripcion | Modelo de video | PDMS navtest |
|---|---|---|---|---|
| `ip_S1a_cont2` | `step_0012000` | Planificador desde cero, 36k pasos totales | `adapted/from_steps_032000` | 89,55 |
| `ip_pre_ovo24k_ft` | `step_0012000` | Preentrenado 24k pasos con pseudo-trayectorias web, ajustado 12k | `adapted/from_steps_032000` | 89,95 |
| `ip_pre24_ctrl` | `step_0004000` | 4k pasos adicionales solo con datos reales | `adapted/from_steps_032000` | 89,98 |
| `ip_pre24_rec` | `step_0004000` | 4k pasos adicionales con 30% muestras de recuperacion | `adapted/from_steps_032000` | 89,73 (navhard EPDMS 34,94 frente a 29,95) |
| `ip_scl_S0_pre` / `ip_scl_S0_ft` | `step_0024000` / `step_0012000` | Mismo preentrenamiento y ajuste con modelo de video mayor (8,19M ventanas) | `adapted/from_steps_064000` | 90,08 |
| `ip_wan` | `step_0012000` | Planificador 12k pasos sobre Wan sin modificar | `from_base_wan` | 79,62 |
| `ip_S0` | `step_0012000` | Planificador 12k pasos sobre instantanea de 8,19M ventanas | `steps_NNNNNN` | 87,03 |
| `ip_wana` | `step_0012000` | Planificador 12k pasos sobre caracteristicas adaptadas de Wan | `adapted/...` | 85,04 |
| `ip_S1a` | `step_0012000` | Planificador 12k pasos sobre caracteristicas adaptadas S1a | `adapted/...` | 87,50 |
| `ip_mf_path_s2` | `step_0012000` | Planificador principal con nueva perdida y decodificacion de trayectoria esperada | `adapted/from_steps_032000` | 90,79 |
| `ip_mf_path_s2` + `ip_mf_orig_path` | `step_0012000` | Promedio de ambos | `adapted/from_steps_032000` | 91,07 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el repositorio completo ocupa 34,5 GB, pero cada checkpoint individual es un subconjunto y requiere ademas las caracteristicas del modelo de video congelado `TIDE_wan_pretrain`, cuyo tamano no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el paquete Python `tide` (no incluido en el repositorio) es el que construye, entrena y ejecuta los modulos; `tide.infer_planner` lee `state.json` para los valores por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica comparacion interna es la curva de escalado sobre distintas instantaneas del modelo de video:

| Modelo de video base | PDMS navtest (planificador 12k pasos) |
|---|---|
| Wan sin modificar (`from_base_wan`) | 79,62 |
| Instantanea 8,19M ventanas (`steps_NNNNNN`) | 87,03 |
| Wan con caracteristicas adaptadas (`adapted/...`) | 85,04 |
| S1a con caracteristicas adaptadas | 87,50 |
| `adapted/from_steps_032000` (planificador principal) | 90,79 - 91,07 |

## Limitaciones y advertencias

- Los resultados son de una sola semilla y provienen del registro del proyecto; el propio autor los presenta como comprobaciones de re-ejecucion, no como resultados definitivos.
- El repositorio contiene pesos de cabezas de planificacion, no un modelo completo: requiere el modelo de video `larsboschrng/TIDE_wan_pretrain` y el paquete Python `tide` (no incluido) para funcionar.
- Las ejecuciones `ae_*`, `grpo_*` y `gj_*` son de analisis y no forman parte del metodo principal; no deben usarse como planificador de referencia.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El dominio es exclusivamente conduccion autonoma con camara frontal unica; no hay soporte linguistico ni multilingue.
- Los anclajes de trayectoria se calcularon con k-means sobre NAVSIM navtrain, lo que puede limitar la generalizacion a distribuciones de trayectorias distintas.
- El repositorio pesa 34,5 GB y contiene 515 checkpoints; la seleccion del checkpoint y la gestion del almacenamiento son relevantes en produccion.
- Los estados del optimizador estan en un repositorio separado (`larsbackup/TIDE_planner_optim_states`) y deben descargarse en el mismo directorio para continuar el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/TIDE_planner_heads
- Modelo de video base: https://huggingface.co/larsboschrng/TIDE_wan_pretrain
- Estados del optimizador: https://huggingface.co/larsbackup/TIDE_planner_optim_states
