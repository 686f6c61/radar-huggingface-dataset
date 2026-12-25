# huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_beta10_l23_c3init_fmax04_full_b64_60k

## Resumen

vwam_robodojo_c1_hist2_actcon_attn_fm_beta10_l23_c3init_fmax04_full_b64_60k es un modelo de accion-mundo (world-action model) de tipo video-diffusion para robotica, publicado por el usuario huiwon. Forma parte de la familia RLDX-2-VWAM y constituye un baseline C1 sobre el conjunto de datos RoboDojo, con acciones de efector final (EEF) expresadas en el marco de la camara, historial de dos pasos (History 2) y particion completa (full split).

El modelo se distingue por sustituir el termino de autodestilacion FRED por un termino contrastivo basado en distancia entre acciones (`fred_sd_mode=action_contrast`). En concreto, esta ejecucion aplica `action_contrast_beta=10.0`, de modo que la distribucion objetivo es `softmax(-10 x distancia)`, concentrando el peso en las trayectorias mas cercanas. El estudiante es el propio forward de entrenamiento de video, y las representaciones de la capa 23 del backbone sobre los cuatro latentes futuros pasan por una cabeza de attention-pool.

La relevancia es limitada pero especifica: el repositorio ocupa 96,1 GB y solo registra 3 descargas y 0 likes, por lo que se trata de un checkpoint de investigacion reciente (creado el 25 de diciembre de 2026) orientado a reproducir y evaluar una variante concreta del baseline en RoboDojo. Se publica unicamente el checkpoint final (`iter_000060000`), sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; world-action model de video-diffusion con backbone de capas (se menciona la capa 23) y cabeza de attention-pool |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el modelo usa History 2 (dos latentes de historial del cliente) y cuatro latentes futuros |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | Torch DistributedCheckpoint (4 rangos), arbol `checkpoints/iter_000060000/` con `model/` (net + net_ema), `scheduler/` y `trainer/` |

## Arquitectura y entrenamiento

La arquitectura es un world-action model de difusion de video (video-diffusion) para control robotico. El forward de entrenamiento de video actua como estudiante (`fred_sd_student=fm`). Las representaciones de la capa 23 del backbone, tomadas sobre los cuatro latentes futuros, se procesan mediante una cabeza de attention-pool. El profesor es `net_ema`, evaluado sobre otra perturbacion de color (colour jitter) del mismo clip con el mismo sigma y el mismo ruido. La cabeza contrastiva permanece en el checkpoint pero no se utiliza en inferencia.

El objetivo de entrenamiento es un termino contrastivo por distancia entre acciones sobre el lote y una cola de 8.192 elementos, con tau 0,1, beta 1 y peso 1,0; en esta ejecucion se fija `action_contrast_beta=10.0` (`model.config.action_expert.action_contrast_beta=10.0`), de modo que la distancia media de un par (2) queda practicamente descartada y el peso se concentra en las trayectorias mas proximas. No se emplea autodestilacion FRED. El entrenamiento se realizo sobre 4 GPU H200 con lote global 64 (16 clips por rango) durante 60.000 iteraciones, usando la rama `huiwon/actcon-20261218` en el commit eb6abe6f, sobre `release/2026-11` en 36659a2. Se desconoce el numero total de tokens o clips del dataset, su composicion detallada y si se aplicaron RLHF o DPO.

## Capacidades

- Prediccion de video y acciones para robotica (world-action modeling) en el marco de la camara con acciones de efector final (EEF).
- Generacion condicionada por historial: utiliza dos latentes de historial del cliente (History 2) y produce cuatro latentes futuros.
- Control multi-paso implicito mediante el esquema de evaluacion `C3_VIDEO_THEN_ACTION=2:10`.
- Aprendizaje contrastivo entre trayectorias, usado durante el entrenamiento (la cabeza no interviene en inferencia).
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso generico: no disponibles; el uso previsto es control robotico.
- Capacidades multilingues: no disponibles; el modelo no procesa texto de forma documentada.
- Capacidades especiales: no se documentan modos de pensamiento, vision general ni audio.

## Casos de uso

- Evaluacion de baselines en RoboDojo: el checkpoint sirve para reproducir la comparativa C1 con `export_eval_camera_eef.sh` seguido de `eval_robodojo.sh` usando `C3_VIDEO_THEN_ACTION=2:10` y los dos latentes de historial del cliente.
- Estudio de objetivos contrastivos en world-action models: permite comparar `beta=1` (ejecucion base `..._beta10_...` sin el factor 10) frente a `beta=10` en la misma particion full y el mismo presupuesto de 60.000 iteraciones.
- Reanudacion de entrenamiento: el arbol `checkpoints/iter_000060000/` con `model/`, `scheduler/` y `trainer/` se puede cargar apuntando la raiz de salida del lanzador a un directorio que contenga `checkpoints/`; al no incluir estado del optimizador, la reanudacion exacta del optimizador no es posible.
- Control de brazo robotico con efector final en espacio de camara: el modelo condiciona acciones EEF en el marco de la camara, adecuado para tareas de manipulacion donde la camara esta fija respecto a la escena.
- Analisis de sensibilidad al historial: al fijar History 2, permite aislar el efecto de dos latentes de historial frente a configuraciones con mas o menos contexto.
- Investigacion sobre destilacion alternativa: sirve como referencia para evaluar si un termino contrastivo por distancia de acciones puede reemplazar la autodestilacion FRED en el pipeline VWAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 96,1 GB e incluye `net` y `net_ema` en el checkpoint, pero no se detalla el numero de parametros ni la precision de los pesos, por lo que no se puede derivar una cifra fiable.
- GPU recomendadas: el entrenamiento se realizo en 4 x H200; no se especifican requisitos de inferencia.
- Encaje en GPU de consumo: no disponible; con un repo de 96,1 GB es improbable que quepa en GPU de consumo sin cuantizacion, pero no hay datos confirmados.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo indicado es el exportador del repositorio (`vwam/eval/export_eval_camera_eef.sh`) y el script de evaluacion `eval_robodojo.sh` con un checkout de la rama en 59869a6c o posterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / historial | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`..._beta10_...`) | No disponible | History 2, cuatro latentes futuros | No disponible | other | Hugging Face, repo de 96,1 GB, 3 descargas |
| `huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k` (base, beta=1) | No disponible | History 2, cuatro latentes futuros | No disponible | other | Hugging Face (referenciado en la model card) |
| Otros modelos de robotica de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay datos de benchmarks, parametros, cuantizacion ni idiomas; cualquier evaluacion de calidad requiere ejecutar el pipeline de RoboDojo.
- El checkpoint contiene `net` y `net_ema` y no incluye el estado del optimizador, lo que impide reanudar el entrenamiento de forma exacta.
- La cabeza contrastiva esta presente en el checkpoint pero no se usa en inferencia; cargarla sin filtrarla puede provocar avisos o errores segun el loader.
- La evaluacion exige un checkout de la rama `huiwon/actcon-20261218` en el commit 59869a6c o posterior; versiones anteriores pueden no reproducir los resultados.
- La licencia es `other` sin texto disponible en la informacion proporcionada: no se puede confirmar el permiso de uso comercial.
- El modelo esta especializado en acciones EEF en marco de camara con historial de dos pasos; no es un modelo de proposito general ni procesa texto.
- Riesgo de alucinacion en el sentido habitual de modelos de lenguaje: no aplica de forma directa, pero no hay informacion sobre tasas de error en prediccion de trayectorias.
- El repositorio tiene 96,1 GB y solo 3 descargas, lo que sugiere un artefacto de investigacion sin validacion externa extensa.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_beta10_l23_c3init_fmax04_full_b64_60k
- Modelo base referenciado: `huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k` (no se proporciona URL completa en la informacion disponible)
- Rama de entrenamiento: `huiwon/actcon-20261218`, commits eb6abe6f y 36659a2; commit de evaluacion 59869a6c
- Scripts de evaluacion citados en la model card: `vwam/eval/export_eval_camera_eef.sh` y `eval_robodojo.sh` (repositorio no enlazado en la informacion disponible)
- Papers, blogs, demos y repositorios adicionales: no disponibles
