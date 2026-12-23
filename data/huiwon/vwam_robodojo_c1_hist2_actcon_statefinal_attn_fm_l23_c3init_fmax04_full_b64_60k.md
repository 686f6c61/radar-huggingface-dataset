# huiwon/vwam_robodojo_c1_hist2_actcon_statefinal_attn_fm_l23_c3init_fmax04_full_b64_60k

## Resumen

`vwam_robodojo_c1_hist2_actcon_statefinal_attn_fm_l23_c3init_fmax04_full_b64_60k` es un modelo de accion-mundo (world-action model) para robotica desarrollado por el usuario `huiwon`, entrenado sobre el conjunto de datos RoboDojo con acciones de efector final en el marco de la camara (camera-frame EEF actions). La variante corresponde a la linea base C1 del proyecto RLDX-2-VWAM, con historial de 2 pasos, sin autodestilacion FRED y sobre la particion completa del dataset.

La innovacion principal de esta ejecucion concreta es la sustitucion del termino de autodestilacion por un termino contrastivo basado en la distancia de accion (`fred_sd_mode=action_contrast`). A diferencia de la ejecucion base, que medía la distancia entre dos clips sobre 8 puntos a lo largo del fragmento de 32 pasos, esta version (`CAMERA_ACTION_CONTRAST_TRAJECTORY=state_final`) mide la distancia unicamente en el estado final: la pose y el gripper al termino del fragmento de 32 pasos respecto al inicio del mismo. Dos clips que terminan en el mismo lugar tienen distancia 0 independientemente de la trayectoria seguida.

El modelo se distribuye unicamente como checkpoint final de entrenamiento (iteracion 60.000) en formato DistributedCheckpoint de PyTorch, con un tamano de repositorio de 96,1 GB. No incluye estado del optimizador. La cabeza contrastiva permanece en el checkpoint pero no se utiliza en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video para accion-mundo (world-action model), con backbone tipo transformer y cabeza de attention-pool sobre la capa 23 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de 2 pasos segun el nombre del modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | other |
| Formato de pesos | DistributedCheckpoint de PyTorch (torch DistributedCheckpoint, 4 rangos); sin GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de un world-action model basado en difusion de video. El estudiante es el propio forward de entrenamiento de video (`fred_sd_student=fm`): los tokens de la capa 23 del backbone sobre los cuatro latentes futuros pasan por una cabeza de attention-pool. El profesor es `net_ema` aplicado sobre otro color jitter del mismo clip, con el mismo sigma y el mismo ruido. El objetivo contrastivo es `softmax(-distance)` sobre el batch y una cola de 8.192 elementos, con tau 0,1, beta 1 y peso 1,0.

La diferencia respecto a la ejecucion base es que la distancia entre dos clips se mide sobre un unico punto (pose y gripper al final del fragmento de 32 pasos, relativo al inicio del fragmento) en lugar de sobre 8 puntos a lo largo del fragmento. En este dataset `action[r]` es igual a `state[r+1]`, por lo que la trayectoria de accion de la ejecucion base coincide con la trayectoria de estado.

El entrenamiento se realizo sobre 4 GPU H200 con batch global de 64 (16 clips por rango) durante 60.000 iteraciones. La rama de codigo es `huiwon/actcon-20261218` en el commit 59869a6c, sobre `release/2026-11` en el commit 36659a2.

## Capacidades

- Generacion de video condicionada a acciones para prediccion de dinamica en robotica (world model).
- Prediccion de acciones de efector final en el marco de la camara (camera-frame EEF actions).
- Modelado de trayectorias de estado con pose y estado del gripper.
- Aprendizaje contrastivo a nivel de estado final (pose y gripper al termino del fragmento de 32 pasos).
- Historial de 2 pasos como contexto de observacion.
- No dispone de capacidades linguisticas, de vision general ni de tool calling; su dominio es exclusivamente robotico.

## Casos de uso

- Evaluacion de lineas base en RoboDojo: el modelo sirve como referencia C1 para comparar variantes de world-action models sobre la particion completa del dataset, usando `eval_robodojo.sh` con `C3_VIDEO_THEN_ACTION=2:10` y los dos latentes de historial del cliente.
- Planificacion de trayectorias de efector final: al predecir la dinamica condicionada a acciones, permite simular el resultado de un fragmento de 32 pasos y evaluar si la pose y el gripper finales son los deseados.
- Investigacion en aprendizaje contrastivo para robotica: la cabeza contrastiva basada en estado final permite estudiar como afecta la definicion de distancia (estado final frente a trayectoria completa) al rendimiento del world model.
- Generacion de datos sinteticos de video robotico: el modelo de difusion de video puede generar rollouts condicionados a acciones para aumentar datos de entrenamiento.
- Analisis de sensibilidad a la trayectoria: al medir distancia solo en el estado final, es util para estudiar si el modelo aprende representaciones invariantes al camino recorrido.
- Reproduccion de experimentos: el checkpoint incluye `config.yaml` y `launch_info.yaml`, lo que permite reanudar o evaluar el entrenamiento apuntando el launcher a un directorio con el arbol `checkpoints/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 96,1 GB e incluye `net` y `net_ema` (dos copias de pesos) mas scheduler y trainer; el estado del optimizador no esta incluido.
- GPU de entrenamiento documentadas: 4 x H200 con batch global de 64.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint esta en formato DistributedCheckpoint de PyTorch (4 rangos) y requiere el codigo de la rama `huiwon/actcon-20261218` (commit 59869a6c o posterior). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vwam_robodojo_c1_hist2_actcon_statefinal_attn_fm_l23_c3init_fmax04_full_b64_60k` | no disponible | no disponible | no disponible | other | Hugging Face (checkpoint final, 96,1 GB) |
| `huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k` (ejecucion base) | no disponible | no disponible | no disponible | other | Hugging Face |
| Otros modelos de robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a la ejecucion base, que difiere en la definicion de la distancia contrastiva (8 puntos a lo largo del fragmento frente a un unico punto final).

## Limitaciones y advertencias

- Licencia `other`: no se especifican los terminos de uso comercial; es necesario consultar la licencia del autor antes de cualquier uso en produccion.
- El checkpoint no incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde la iteracion 60.000.
- El checkpoint esta en formato DistributedCheckpoint de PyTorch con 4 rangos, lo que complica su carga fuera del entorno de entrenamiento original.
- La cabeza contrastiva permanece en el checkpoint pero no se usa en inferencia; debe tenerse en cuenta al cargar los pesos.
- El modelo esta entrenado sobre RoboDojo con acciones de efector final en el marco de la camara; su generalizacion a otros dominios roboticos no esta documentada.
- No hay datos publicados de sesgos, riesgo de alucinacion ni metricas de rendimiento.
- El modelo no procesa lenguaje ni imagenes generales; no es adecuado para tareas fuera de robotica.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_statefinal_attn_fm_l23_c3init_fmax04_full_b64_60k
- Ejecucion base: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
