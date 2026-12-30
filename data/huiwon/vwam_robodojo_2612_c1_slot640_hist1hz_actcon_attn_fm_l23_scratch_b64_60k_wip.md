# huiwon/vwam_robodojo_2612_c1_slot640_hist1hz_actcon_attn_fm_l23_scratch_b64_60k_wip

## Resumen

`vwam_robodojo_2612_c1_slot640_hist1hz_actcon_attn_fm_l23_scratch_b64_60k_wip` es un checkpoint intermedio de un modelo de accion-mundo (world-action model, VWAM) denominado RLDX-2-VWAM, desarrollado por el usuario `huiwon` en el ecosistema del proyecto RLWRLD. El modelo combina difusion sobre video con un experto de acciones, orientado a tareas de robotica, y se ha entrenado sobre datos del conjunto RoboDojo con el repositorio de entrenamiento `RLWRLD/RLDX-2-VWAM`.

El repositorio contiene un estado de entrenamiento sin finalizar, respaldado desde el clúster MLXP para poder reanudarlo en otro clúster. Solo se conservan los dos checkpoints más recientes (el último visible es `iter_000039000`), junto con el optimizador, el scheduler, la configuracion resuelta, el comando de lanzamiento y el entorno del trabajo. El tamaño del repositorio es de 189,1 GB.

No es un modelo pensado para evaluacion ni para uso directo en produccion: la propia model card indica explicitamente "Not an evaluation target". Su relevancia es de tipo experimental y de reproducibilidad de entrenamiento de modelos de robotica open source, no como herramienta lista para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | world-action model (VWAM) con difusion de video y experto de acciones; backbone de tipo transformer con atencion (segun los identificadores del run: `attn`, `fm`, `l23`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el identificador indica `slot640` y `hist1hz`, sin detalle en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | DistributedCheckpoint de PyTorch (4 ranks); directorios `model/` (net y net_ema), `optim/`, `scheduler/` y `trainer/` |

## Arquitectura y entrenamiento

La model card describe el modelo como un RLDX-2-VWAM, con etiquetas `robotics`, `world-action-model` y `video-diffusion`. El identificador del run sugiere un backbone de atencion multicapa (`attn`, `fm_l23`) entrenado desde cero (`scratch`), con un lote de 64 (`b64`) durante 60.000 iteraciones (`60k`), un entrenamiento en 4 GPU (`4gpu`) y un historial muestreado a 1 Hz (`hist1hz`) con acciones condicionadas (`actcon`) y una configuracion `slot640`.

El entrenamiento se realizo en el cluster MLXP mediante el repositorio `RLWRLD/RLDX-2-VWAM`, rama `huiwon/release-2026-12-actcon`. Los datos de entrenamiento corresponden a RoboDojo (`robodojo`), aunque no se detallan numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. No se describen innovaciones tecnicas adicionales en la informacion disponible.

## Capacidades

- Generacion de trayectorias y acciones para robotica en el marco de un world-action model con componente de difusion de video.
- Condicionamiento por historial de observaciones a 1 Hz (`hist1hz`).
- Condicionamiento por acciones (`actcon`) segun la nomenclatura del run.
- Capacidades de generacion de video/prediccion visual derivadas de `video-diffusion`.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, multilingue ni audio/vision generalistas en la model card.
- El estado conserva pesos del modelo, EMA, optimizador, scheduler y estado del trainer, lo que permite reanudar el entrenamiento.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: a partir de los checkpoints `iter_000039000`, `config.yaml`, `launch_info.yaml` y `job_env.yaml`, un equipo puede reanudar exactamente la ejecucion en otra infraestructura usando la misma orden de lanzamiento.
- Investigacion en world-action models: sirve como referencia para estudiar la combinacion de difusion de video con un experto de acciones en un dataset de robotica como RoboDojo.
- Evaluacion interna de la rama `huiwon/release-2026-12-actcon`: util para validar cambios del repositorio `RLWRLD/RLDX-2-VWAM` a partir del hito 5f507e54 o posterior.
- Analisis de curvas de entrenamiento: al conservar `optim/`, `scheduler/` y `trainer/`, permite inspeccionar el estado del optimizador y del scheduler en la iteracion 39.000.
- Comparativas de configuracion: los parametros `b64`, `60k`, `slot640`, `hist1hz`, `actcon`, `attn` y `fm_l23` documentan un punto concreto dentro de una matriz de experimentos sobre robotica.
- Base para fine-tuning posterior: si el equipo de investigacion decide continuar el entrenamiento, puede partir del checkpoint mas reciente indicado por `checkpoints/latest_checkpoint.txt`.
- Archivado y auditoria de experimentos: el repositorio actua como respaldo (189,1 GB) con trazabilidad de entorno y comandos, util para revisiones de reproducibilidad interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que este modelo no es un objetivo de evaluacion y que se trata de una ejecucion de entrenamiento sin finalizar, por lo que no aporta metricas de rendimiento.

## Requisitos de hardware

- El entrenamiento se lanzo en 4 GPU (`4gpu`) y con un lote de 64, segun el identificador y la model card; no se especifica el modelo de GPU empleado.
- VRAM estimada para inferencia: no disponible (no se indica numero de parametros ni cuantizacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card no menciona vLLM, llama.cpp, Ollama ni TGI; unicamente describe el flujo de reanudacion con el launcher de `RLWRLD/RLDX-2-VWAM`.
- Latencia y throughput: no disponible.
- Tamanio de almacenamiento del repositorio: 189,1 GB, requisito relevante para descargarlo y reanudar el entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|---|
| `vwam_robodojo_2612_c1_slot640_hist1hz_actcon_attn_fm_l23_scratch_b64_60k_wip` (huiwon) | World-action model con difusion de video | no disponible | no disponible | other | WIP (sin finalizar) | Hugging Face (repo de 189,1 GB) |
| Otros VWAM de la rama `huiwon/release-2026-12-actcon` | World-action model | no disponible | no disponible | other | no disponible | Repositorio `RLWRLD/RLDX-2-VWAM` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado inacabado: la model card lo marca como "work in progress" y "Not an evaluation target". No es adecuado para produccion ni para evaluacion comparativa como modelo final.
- Reservado para reanudacion: su proposito principal es continuar el entrenamiento en otro cluster; usarlo fuera de ese contexto no esta avalado por el autor.
- Licencia `other`: no se detallan los terminos exactos, por lo que el uso comercial requiere consultar con los responsables del proyecto RLWRLD.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion en el sentido de generacion de acciones o video plausible pero incorrecto: no disponible como dato empirico; la propia naturaleza de difusion sobre video hace que no se reporte garantia de fidelidad fisica en la model card.
- Limitaciones de idioma y contexto: no disponibles.
- Sin benchmarks: no hay evidencia cuantitativa de rendimiento en tareas de robotica en la informacion proporcionada.
- Requisitos de almacenamiento elevados (189,1 GB) y estructura de checkpoint distribuido (4 ranks), lo que implica compatibilidad con las utilidades de DistributedCheckpoint de PyTorch.
- Dependencia de codigo: reanudar exige la rama `huiwon/release-2026-12-actcon` en el commit 5f507e54 o posterior de `RLWRLD/RLDX-2-VWAM`; el estado no se carga con herramientas independientes del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_2612_c1_slot640_hist1hz_actcon_attn_fm_l23_scratch_b64_60k_wip
- Repositorio de entrenamiento: `RLWRLD/RLDX-2-VWAM` (rama `huiwon/release-2026-12-actcon`, commit 5f507e54 o posterior)
- Comando de lanzamiento y entorno: `clusters/mlxp/huiwon_jobs/huiwon_rldx2_2612_c1_slot640_1hz_actcon_b64_60k_4gpu_bg.yaml` y `clusters/mlxp/huiwon_jobs/README.md` dentro del repositorio anterior
- Otros enlaces relevantes (papers, blogs, demos): no disponibles en la informacion proporcionada
