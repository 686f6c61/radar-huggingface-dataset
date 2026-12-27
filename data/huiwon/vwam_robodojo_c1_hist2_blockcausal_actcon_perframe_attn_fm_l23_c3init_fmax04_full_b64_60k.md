# huiwon/vwam_robodojo_c1_hist2_blockcausal_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k

## Resumen

vwam_robodojo_c1_hist2_blockcausal_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k es un world-action model (WAM) para robotica desarrollado por el usuario huiwon, publicado bajo el tag `robotics` y la familia `video-diffusion`. El modelo combina un backbone de difusion de video con un experto de acciones, y aprende a predecir tanto latentes futuros de video como una secuencia de 16 pasos de accion (en marco de camara, con acciones EEF) a partir de dos latentes de historia y condicionamiento textual.

La variante publicada aqui es un experimento del baseline C1 de RLDX-2-VWAM sobre el dataset RoboDojo (split completo) en el que se sustituye la autodestilacion FRED por un termino contrastivo de distancia de acciones, aplicado por cada latente futuro (`per-frame`) con atencion causal por bloques en el backbone de video. El repositorio pesa 96,1 GB y solo incluye el checkpoint final (`iter_000060000`) en formato DistributedCheckpoint de torch con 4 rangos, sin estado del optimizador.

Su relevancia es metodologica: documenta una ablacion concreta sobre como el enmascaramiento causal por bloques en un backbone de difusion de video alinea la representacion de cada latente futuro con el objetivo contrastivo que cubre exactamente ese intervalo temporal, evitando fuga de informacion de fotogramas posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de difusion de video con atencion causal por bloques (`video_block_causal=True`) y experto de accion (`action_expert`); base de RLDX-2-VWAM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se usan 2 latentes de historia y 4 latentes futuros; chunk de accion de 16 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual presente, idiomas no especificados) |
| Licencia | other (licencia no estandar, sin detalle de terminos en la model card) |
| Formato de pesos | DistributedCheckpoint de torch (4 rangos); carpeta `model/` con net y net_ema |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RLDX-2-VWAM y se construye sobre el baseline C1 (`huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k`). El backbone de video genera latentes futuros condicionados por texto y por dos latentes de historia. La innovacion de esta ejecucion es la atencion causal por bloques (`CAMERA_VIDEO_BLOCK_CAUSAL=1`, `model.config.action_expert.video_block_causal=True`): los tokens de un latente solo atienden al texto, a su propio fotograma y a fotogramas anteriores, nunca a posteriores. Este enmascaramiento se aplica en todos los pases (entrenamiento, profesor EMA e inferencia), con el objetivo de que la caracteristica del latente futuro k no haya visto los fotogramas posteriores a k, que es el intervalo que cubre su objetivo contrastivo.

El entrenamiento emplea un termino contrastivo de distancia de acciones en lugar de la autodestilacion FRED (`fred_sd_mode=action_contrast`, rama `actcon-20261218` en 7a23ca5f, sobre `release/2026-11` en 36659a2). El estudiante es el propio pase de entrenamiento de video (`fred_sd_student=fm`); los tokens de la capa 23 del backbone sobre los cuatro latentes futuros pasan por una cabeza de attention-pool; el profesor es `net_ema` sobre otro color jitter del mismo clip con el mismo sigma y ruido; y el objetivo es `softmax(-distance)` sobre el batch y una cola de 8.192 (tau 0,1, beta 1, peso 1,0). A diferencia de la base, el contraste se toma por latente futuro: cada uno de los cuatro latentes tiene sus 80 tokens agrupados por la misma cabeza en su propia fila, se compara en su propia cola y su distancia se mide sobre los cuatro puntos (cada 4 pasos) de los 16 pasos de accion que cubre ese latente, como poses relativas al inicio del chunk. La perdida es la media de los cuatro, de modo que la distancia abarca los 64 pasos del video en lugar de los 32 del chunk de accion. El entrenamiento se realizo en 4 x H200 con batch global de 64 (16 clips por rango) durante 60.000 iteraciones.

## Capacidades

- Generacion de latentes futuros de video condicionados por texto, historia y estado de la escena.
- Prediccion de acciones de robot: chunk de 16 pasos con acciones en marco de camara y efector final (EEF).
- Condicionamiento multimodal: texto, dos latentes de historia y ruido/sigma de difusion.
- Atencion causal por bloques sobre latentes de video: cada latente solo ve su propio fotograma y los anteriores.
- Aprendizaje contrastivo basado en distancia de acciones entre latentes futuros (`per-frame`, 4 latentes por chunk).
- Soporte de profesor EMA (`net_ema`) para evaluacion y destilacion.
- No se documenta soporte de tool calling, agentes, vision general ni audio en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de politicas de manipulacion robotica en marco de camara: el modelo predice el chunk de 16 pasos de acciones EEF condicionado por texto y dos latentes de historia, apropiado para tareas RoboDojo de manipulacion con efector final.
- Evaluacion de ablaciones de atencion causal en backbone de video: el checkpoint permite reproducir el protocolo `export_eval_camera_eef.sh` + `eval_robodojo.sh` con `C3_VIDEO_THEN_ACTION=2:10` para comparar atencion bidireccional frente a causal por bloques.
- Estudio de objetivos contrastivos temporales en world-action models: al medir la distancia de acciones sobre los cuatro puntos de cada latente futuro, sirve para investigar como se alinean las representaciones de video con el horizonte de accion.
- Reentrenamiento o continuacion del experimento: el repositorio conserva `config.yaml`, `launch_info.yaml`, `scheduler/` y `trainer/`, lo que permite reanudar o evaluar apuntando la raiz de salida a la carpeta `checkpoints/`.
- Integracion en bucle de planificacion por chunks: dado que genera 4 latentes futuros y 16 pasos de accion por inferencia, encaja en control receding-horizon sobre entornos RoboDojo.
- Investigacion de destilacion con profesor EMA: el checkpoint incluye `net_ema` y la cabeza de contraste, util para experimentos de destilacion o de analisis de representaciones en la capa 23.
- Comparativa de variantes del baseline C1: sirve como referencia controlada (mismo batch 64, mismas 60K iteraciones, 4 x H200) frente a las variantes sin atencion causal por bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento documentado: 4 x H200 con batch global 64 (16 clips por rango), 60.000 iteraciones.
- VRAM estimada para inferencia: no disponible; el repositorio pesa 96,1 GB y el checkpoint se distribuye en DistributedCheckpoint de torch, lo que sugiere carga en memoria de un backbone de difusion con `net` y `net_ema`.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento requiere H200 (4 GPUs). No se indica compatibilidad con A100, RTX 4090 ni consumer GPUs.
- Opciones de despliegue: exportacion mediante `vwam/eval/export_eval_camera_eef.sh` y servidor de evaluacion con `eval_robodojo.sh` (`C3_VIDEO_THEN_ACTION=2:10`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Requisito de version de codigo: rama en b03d23bd o posterior; versiones anteriores no conocen `video_block_causal` y ejecutarian atencion bidireccional, lo que no corresponde al modelo entrenado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `huiwon/vwam_robodojo_c1_hist2_blockcausal_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k` (este) | no disponible | no disponible | no publicado | other | HF, 0 descargas |
| `huiwon/vwam_robodojo_c1_hist2_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k` | no disponible | no disponible | no publicado | other | HF (base directa, sin atencion causal por bloques) |
| `huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k` | no disponible | no disponible | no publicado | other | HF (base comun, contraste sin separacion per-frame) |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos, por lo que no se puede confirmar el uso comercial sin revisar el archivo de licencia del repositorio.
- Repositorio de 96,1 GB en DistributedCheckpoint de torch con 4 rangos: la carga requiere codigo compatible con el formato y la configuracion de rangos, y no incluye estado del optimizador (no es reanudable el entrenamiento con el estado completo).
- Riesgo de extension incorrecta: evaluar con una version de codigo anterior a b03d23bd ejecuta atencion bidireccional en lugar de causal por bloques, lo que invalida los resultados.
- Dominio restringido: modelo entrenado sobre RoboDojo con acciones en marco de camara y EEF; no se documenta transferencia a otras morfologias o datasets.
- Sin datos de benchmarks, sesgos, tasas de alucinacion ni evaluaciones multilingues publicados en la informacion disponible.
- La cabeza de contraste esta incluida en el checkpoint pero no se usa en inferencia; el comportamiento de la misma en produccion no esta documentado.
- Idiomas y datos de entrenamiento (composicion del dataset, tokens) no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_blockcausal_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k
- Base directa (sin atencion causal por bloques): https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_perframe_attn_fm_l23_c3init_fmax04_full_b64_60k
- Base comun del baseline C1: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k
- Repositorio de codigo (referencia `vwam/eval/export_eval_camera_eef.sh`, `eval_robodojo.sh`): no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponibles
