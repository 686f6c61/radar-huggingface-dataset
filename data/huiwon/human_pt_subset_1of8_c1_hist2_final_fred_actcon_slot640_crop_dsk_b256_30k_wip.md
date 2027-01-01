# huiwon/human_pt_subset_1of8_c1_hist2_final_fred_actcon_slot640_crop_dsk_b256_30k_wip

## Resumen

Este repositorio no contiene un modelo terminado, sino un respaldo intermedio de un entrenamiento en curso de RLDX-2-VWAM, un world-action model basado en difusion de video para robotica. Lo publica el usuario huiwon (repo asociado a RLWRLD) y su finalidad explicita es permitir reanudar la ejecucion en otro cluster de computacion, no servir como objeto de evaluacion ni de inferencia directa.

El contenido corresponde a una etapa de preentrenamiento con datos humanos ("human_pt") correspondiente a un subconjunto 1 de 8, con historial de 2 pasos, slot 640, recorte dsk y batch 256 durante 30k iteraciones. Solo se conservan los dos checkpoints mas recientes (iter_000003000 en formato DistributedCheckpoint de cuatro rangos) junto a la configuracion resuelta, el comando de lanzamiento y el entorno del job.

Su relevancia es limitada fuera del contexto del propio proyecto: no se publican resultados, no hay pesos convertidos a formatos de inferencia (safetensors o GGUF) y la licencia es "other", sin texto disponible. Resulta util unicamente como material de reanudacion para el autor y su equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con difusion de video (video-diffusion), segun los tags del repo; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre indica historial de 2 pasos, "hist2") |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | DistributedCheckpoint (4 rangos: model/net + net_ema, optim, scheduler, trainer); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Segun los metadatos, el modelo pertenece a la familia RLDX-2-VWAM y combina prediccion de acciones con generacion de video mediante difusion (world-action model). No se proporcionan el tipo de backbone, el numero de capas o dimensiones, el volumen de datos de entrenamiento ni si se empleo RLHF o DPO.

La configuracion de entrenamiento resuelta esta en `config.yaml` del repositorio, junto a `launch_info.yaml` y `job_env.yaml`. Segun la model card, el run se ejecuto con 4 rangos y checkpoints de tipo DistributedCheckpoint, guardando estado de modelo, EMA, optimizador y scheduler. El nombre del repo indica un preentrenamiento humano ("human_pt") sobre un octavo del dataset ("subset_1of8"), con ventana de historial de 2 pasos, resolucion de slot 640, recorte dsk, batch de 256 y 30.000 iteraciones, con el checkpoint mas reciente en iter_000003000. Todo ello es un "work in progress".

## Capacidades

- No es un modelo para inferencia directa; la model card indica explicitamente "Not an evaluation target".
- Generacion de video y acciones orientada a robotica (pipeline_tag: robotics), segun los tags.
- Soporte de tool calling, agentes, razonamiento o capacidades multilingues: no disponible.
- Capacidades especiales: no disponibles; el objetivo por ahora es reanudar el entrenamiento.

## Casos de uso

- Reanudacion de entrenamiento en otro cluster: copiar el repo en la ruta `<output root>/<project>/action_expert/human_pt_subset_1of8_c1_hist2_final_fred_actcon_slot640_crop_dsk_b256_30k/` y lanzar el entrenador con el mismo comando del job, que carga el estado desde `latest_checkpoint.txt`.
- Auditoria de configuracion: consultar `config.yaml`, `launch_info.yaml` y `job_env.yaml` para reproducir exactamente el entorno y los hiperparametros de la ejecucion.
- Arranque de experimentos derivados de RLDX-2-VWAM: usar como punto de partida de fine-tuning una vez completado el entrenamiento, en la rama `huiwon/release-2026-12-actcon` del repositorio RLWRLD/RLDX-2-VWAM.
- Trazabilidad de investigacion en world-action models: disponer de un checkpoint intermedio etiquetado de forma reproducible para comparar curvas de entrenamiento.
- Gestion de almacenamiento: el repo pesa 193,5 GB, por lo que un caso practico es la planificacion de espacio y transferencia antes de descargarlo.
- No se recomienda su uso en produccion, evaluacion de rendimiento ni demos, ya que el autor lo declara work in progress.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo contiene estados de entrenamiento en 4 rangos, no pesos listos para servir.
- GPU recomendadas: no disponibles. El job original se ejecuto en 4 GPU (`..._4gpu_nrm.yaml` segun la ruta del lanzamiento), pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; vLLM, llama.cpp, Ollama o TGI no soportan este formato de checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Este repo (RLDX-2-VWAM WIP) | World-action model, video-diffusion | no disponible | no disponible | other | Checkpoint intermedio, no servible |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables (parametros, contexto, licencia o benchmarks).

## Limitaciones y advertencias

- Es un entrenamiento inacabado ("work in progress") y el autor senala de forma explicita que no es un objetivo de evaluacion.
- Solo se conserva un checkpoint (iter_000003000) y los dos mas recientes, por lo que no hay trayectoria completa.
- El formato es DistributedCheckpoint de 4 rangos; no existen pesos en safetensors, GGUF ni ningun formato de inferencia tipico.
- No hay informacion sobre sesgos, idiomas, alucinacion ni evaluacion de calidad.
- Licencia "other": no se incluyen los terminos, por lo que el uso comercial no esta autorizado de forma clara.
- Tamano de 193,5 GB: requiere descarga y almacenamiento importantes.
- Requiere codigo externo (repositorio RLWRLD/RLDX-2-VWAM, rama `huiwon/release-2026-12-actcon` en el commit 5f507e54 o posterior) para cargar el estado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huiwon/human_pt_subset_1of8_c1_hist2_final_fred_actcon_slot640_crop_dsk_b256_30k
- Repositorio de codigo: RLWRLD/RLDX-2-VWAM, rama `huiwon/release-2026-12-actcon`, commit 5f507e54 o posterior (sin URL directa en la informacion disponible)
- Archivos de lanzamiento: `clusters/mlxp/huiwon_jobs/huiwon_rldx2_2612_smallpt_fred_actcon_b256_30k_4gpu_nrm.yaml` y `clusters/mlxp/huiwon_jobs/README.md` dentro del repositorio de codigo
- Paper, blog o demo: no disponibles
