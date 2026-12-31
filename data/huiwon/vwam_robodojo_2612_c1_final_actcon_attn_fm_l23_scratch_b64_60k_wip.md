# huiwon/vwam_robodojo_2612_c1_final_actcon_attn_fm_l23_scratch_b64_60k_wip

## Resumen

`vwam_robodojo_2612_c1_final_actcon_attn_fm_l23_scratch_b64_60k_wip` es un punto de control intermedio de un modelo de accion-mundo (world-action model) para robotica, desarrollado por el usuario huiwon sobre el proyecto RLDX-2-VWAM. Combina un modelo de difusion de video con un modulo de accion (action expert), una arquitectura orientada a aprender representaciones espacio-temporales del entorno y traducirlas en comandos de control para manipulado robotico.

El repositorio no es una version publicable ni evaluable: la propia model card lo declara "Not an evaluation target" y lo describe como una copia de seguridad de un entrenamiento inacabado rescatada del cluster MLXP para poder reanudarlo en otro cluster. Solo conserva los dos checkpoints mas recientes (iter_000009000 e iter_000012000) en formato DistributedCheckpoint de cuatro rangos, acompanados de optimizador, scheduler, configuracion resuelta, linea de comandos y entorno de ejecucion.

Su relevancia es, por tanto, puramente operativa para quien quiera retomar el run: el nombre indica un entrenamiento con atencion al contexto de accion, capa 23, desde inicializacion aleatoria (scratch), batch de 64 y 60.000 iteraciones previstas, sobre el dataset RoboDojo. No hay informacion publicada sobre evaluaciones, licencia de uso comercial ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (VWAM): difusion de video con modulo de accion ("action expert"); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (no detallada en la model card) |
| Formato de pesos | DistributedCheckpoint del trainer (4 rangos: `model/` con net y net_ema, `optim/`, `scheduler/`, `trainer/`) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un modelo de accion-mundo (`world-action-model`) basado en difusion de video, con un modulo de accion que consume representaciones de atencion hacia el contexto de accion (`actcon_attn`), operando en el nivel 23 (`l23`) del backbone. El entrenamiento parte de inicializacion aleatoria (`scratch`), con batch de 64 y un objetivo de 60.000 iteraciones, sobre el dataset RoboDojo (`robodojo_2612_c1`) y ejecutado en 4 GPU segun el nombre del job (`4gpu_bg`). No se publican datos sobre volumen de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales.

El estado del artifacto es el de un run en curso: el autor conserva unicamente `checkpoints/iter_000009000` e `checkpoints/iter_000012000`, con `checkpoints/latest_checkpoint.txt` senalando el mas reciente, ademas de `config.yaml`, `launch_info.yaml` y `job_env.yaml` para reproducir el entorno. El repositorio ocupa 756,4 GB.

## Capacidades

- Generacion de trayectorias motoras a partir de observaciones, mediante difusion condicionada en el espacio de video.
- Aprendizaje de dinamica del entorno y modelado de transiciones (world model) para planificacion robotica.
- Integracion de un modulo de accion con atencion al contexto de acciones previas.
- Pipeline declarado: `robotics`.
- Capacidades multi-turno, tool calling, agentes, vision generalista o multilingues: no disponibles.
- No hay soporte de thinking mode ni etiquetas think documentado.

## Casos de uso

- Reanudacion de entrenamiento en otro cluster: descargar el repositorio en `<output root>/<project>/action_expert/vwam_robodojo_2612_c1_final_actcon_attn_fm_l23_scratch_b64_60k/` y lanzar el mismo comando de `launch_info.yaml`; el launcher retoma modelo, EMA, optimizador y scheduler desde `latest_checkpoint.txt`.
- Recuperacion de configuracion: inspeccionar `config.yaml`, `launch_info.yaml` y `job_env.yaml` para replicar hiperparametros y entorno de ejecucion del run.
- Analisis de convergencia: comparar los checkpoints iteration 9.000 y 12.000 para estudiar la evolucion de las perdidas de difusion y de accion durante el entrenamiento.
- Audituar el estado del backbone de video: extraer las capas de atencion a nivel 23 para inspeccionar a que se atiende durante la prediccion de acciones en tareas de manipulado.
- Base para evaluaciones internas de world-action models en RoboDojo una vez completado el run, antes de cualquier despliegue.
- Investigacion sobre difusion de video aplicada a robotica: usar los checkpoints como punto de partida para experimentos de fine-tuning controlado sobre tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que este repositorio "not an evaluation target".

## Requisitos de hardware

- El entrenamiento se ejecuto en 4 GPU segun el nombre del job (`4gpu_bg`); el modelo y el optimizador se guardan como DistributedCheckpoint de 4 rangos.
- VRAM estimada para inferencia: no disponible (los parametros del modelo no se publican).
- GPU recomendadas: no disponible; el repositorio esta pensado para clusters con multiples GPU del entorno MLXP.
- Cabeza en GPU de consumo: no disponible; el tamano del repositorio (756,4 GB) incluye estados de optimizador, scheduler y EMA, y no permite estimar requisitos de inferencia.
- Opciones de despliegue: no disponible; no hay pesos en safetensors ni GGUF, solo el formato nativo del trainer.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables publicados con esta misma configuracion de world-action model para robotica.

## Limitaciones y advertencias

- El propio autor advierte que no es un objetivo de evaluacion: es un run de entrenamiento inacabado ("work in progress") con 12.000 de las 60.000 iteraciones previstas.
- Licencia "other" sin texto de licencia publicado: no se puede asumir ningun uso comercial o de redistribucion.
- El formato de pesos es el del trainer (DistributedCheckpoint a 4 rangos); no es directamente cargable en librerias de inferencia estandar.
- Reanudar requiere el codigo `RLWRLD/RLDX-2-VWAM`, rama `huiwon/release-2026-12-actcon` en el commit 5f507e54 o posterior; sin ese codigo los checkpoints no son utilizables.
- No hay metricas de rendimiento, ni informacion sobre sesgos, alucinacion o cobertura idiomatica; las evaluaciones de seguridad no estan documentadas.
- No existe garantia de que el run se complete; el repositorio solo conserva dos checkpoints, por lo que no hay historico completo para reproducir el entrenamiento desde cero.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_2612_c1_final_actcon_attn_fm_l23_scratch_b64_60k_wip
- Repositorio de codigo mencionado: `RLWRLD/RLDX-2-VWAM`, rama `huiwon/release-2026-12-actcon`, commit 5f507e54 o posterior
- Lanzamiento de referencia: `clusters/mlxp/huiwon_jobs/huiwon_rldx2_2612_c1_final_actcon_b64_60k_4gpu_bg.yaml`
- Documentacion de entorno: `clusters/mlxp/huiwon_jobs/README.md`
- Paper, blog o demo: no disponibles
