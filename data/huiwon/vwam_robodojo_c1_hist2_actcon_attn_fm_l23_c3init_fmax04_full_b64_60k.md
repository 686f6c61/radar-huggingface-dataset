# huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k

## Resumen

`vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k` es un modelo de accion-mundo (world-action model) para robotica desarrollado por el usuario huiwon, construido como un fine-tune de Cosmos3-Nano sobre el conjunto de datos RoboDojo. El modelo combina un backbone de difusion de video con un cabezal de accion en el marco de camara (C1, EEF) y anade un termino contrastivo de distancia de acciones (FRED self-distillation con profesor EMA) sobre los tokens futuros de la capa 23 del backbone.

La relevancia tecnica reside en su enfoque de entrenamiento: el estudiante ejecuta el propio forward de entrenamiento de video a la sigma muestreada por el schedule, mientras que el profesor (`net_ema`) genera objetivos a la misma sigma y con el mismo ruido. Las etiquetas son `softmax(-distance)` sobre las trayectorias de accion (poses comandadas de ambos brazos relativas a la pose de inicio del chunk, en 8 instantes de un chunk de 32 pasos, con puntos de pinza a 0,10 m y rotacion cordal, tau 0,1). El cabezal contrastivo no se usa en inferencia.

El checkpoint publicado corresponde a la iteracion 60.000 de un entrenamiento de 60K iteraciones con batch global 64 sobre 4 GPU H200, y el repositorio ocupa 96,1 GB. No se ha publicado informacion sobre idiomas, benchmarks ni parametros del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con backbone de difusion de video (Cosmos3-Nano) y cabezal de accion; fine-tune con termino contrastivo de distancia de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (4 rangos); `config.yaml` y `launch_info.yaml` incluidos |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Cosmos3-Nano y se somete a un fine-tune especifico sobre RoboDojo en el marco de camara EEF (C1), con historial de 2 observaciones (`hist2`) y split completo. La rama de entrenamiento es `huiwon/actcon-20261218`, lanzada con `examples/launch_camera_eef.sh ft robodojo C1` y las variables `CAMERA_FRED_SD=1`, `CAMERA_FRED_SD_MODE=action_contrast`, `CAMERA_FRED_SD_STUDENT=fm`.

La innovacion principal es el termino contrastivo FRED: los tokens futuros de la capa 23 del backbone se agregan mediante un cabezal de atencion con una unica query aprendida en una fila, y se entrenan contra las filas que genera un profesor EMA a partir de un segundo color jitter de los mismos clips. El estudiante usa el propio forward de entrenamiento de video a la sigma que sortea el schedule (dos forwards de backbone por paso); el profesor usa `net_ema` a la misma sigma y con el mismo ruido. Los objetivos son `softmax(-distance)` sobre los clips del paso y una cola de 8.192, con distancia entre trayectorias de accion (poses comandadas de ambos brazos relativas a la pose de inicio del chunk en 8 de los 32 pasos, puntos de pinza a 0,10 m, rotacion cordal), tau 0,1 y peso 1,0 frente a la escala de la perdida de video de 10.

El entrenamiento se realizo en 4 x H200 con batch global 64 (16 clips por rango) durante 60K iteraciones. Solo se publica el checkpoint final `checkpoints/iter_000060000/` tal como lo escribio el entrenador (torch DistributedCheckpoint, 4 rangos), con `model/` (net + net_ema), `scheduler/` y `trainer/`; el estado del optimizador no se incluye.

## Capacidades

- Generacion de video condicionada a acciones en el marco de camara (world model).
- Prediccion de acciones EEF (C1) para manipulacion robotica con dos brazos.
- Razonamiento multi-paso sobre chunks de 32 pasos con historial de 2 observaciones.
- Aprendizaje contrastivo de representaciones de accion via FRED self-distillation con profesor EMA.
- Evaluacion con `C3_VIDEO_THEN_ACTION=2:10` y los dos latentes de historial del cliente.
- No hay informacion disponible sobre soporte de tool calling, agentes, capacidades multilingues, vision general, audio ni modos de pensamiento.

## Casos de uso

- Planificacion de manipulacion robotica en laboratorio: el modelo predice acciones EEF (C1) condicionadas a observaciones de camara con historial de 2 pasos, adecuado para tareas de RoboDojo con chunks de 32 pasos.
- Generacion de video de rollout para simulacion: el backbone de difusion de video permite generar futuros visuales condicionados a la trayectoria de accion, util para validar politicas antes de ejecutarlas en hardware.
- Investigacion en world-action models: el checkpoint permite reproducir el fine-tune con termino contrastivo FRED y comparar frente al baseline `huiwon/vwam_robodojo_c1_hist2_nofred_c3init_fmax04_full_b64_60k`.
- Evaluacion comparativa de tecnicas de self-distillation: el modelo sirve como referencia para medir el efecto del termino contrastivo de distancia de acciones sobre el rendimiento en RoboDojo.
- Entrenamiento de politicas downstream: las representaciones de la capa 23 agregadas por el cabezal de atencion pueden usarse como features para tareas auxiliares de robotica.
- Reanudacion de entrenamiento: el checkpoint incluye `scheduler/`, `trainer/`, `config.yaml` y `launch_info.yaml`, lo que permite reanudar o evaluar apuntando el output root del launcher a un directorio con el arbol `checkpoints/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 96,1 GB en disco, lo que da una cota inferior orientativa del peso en memoria.
- GPU recomendadas: el entrenamiento se realizo en 4 x H200; no se especifican requisitos de inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: evaluacion mediante `vwam/eval/export_eval_camera_eef.sh` y `eval_robodojo.sh` con `C3_VIDEO_THEN_ACTION=2:10` y los dos latentes de historial del cliente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k` | no disponible | no disponible | no disponible | other | Hugging Face (0 descargas, 1 like) |
| `huiwon/vwam_robodojo_c1_hist2_nofred_c3init_fmax04_full_b64_60k` (baseline) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Cosmos3-Nano (pesos base) | no disponible | no disponible | no disponible | no disponible | referenciado como origen de pesos |

El baseline se diferencia por no incluir el termino FRED de self-distillation; el resto de la configuracion (C1, History 2, split completo) es identica.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del repositorio y la de Cosmos3-Nano.
- Solo se publica el checkpoint final en formato torch DistributedCheckpoint de 4 rangos; no hay pesos en safetensors ni GGUF, ni estado del optimizador.
- El cabezal contrastivo no se usa en inferencia, por lo que su utilidad fuera del entrenamiento no esta documentada.
- El modelo esta especializado en RoboDojo con acciones C1 (EEF en marco de camara) e historial de 2; no hay informacion sobre generalizacion a otros robots o tareas.
- No se han publicado benchmarks, metricas de exito ni evaluaciones de sesgo o alucinacion.
- El repositorio tiene 0 descargas y 1 like, sin validacion externa conocida.
- No hay informacion sobre idiomas soportados ni sobre riesgos de alucinacion en generacion de video.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k
- Baseline: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_nofred_c3init_fmax04_full_b64_60k
- Rama de entrenamiento referenciada en la model card: `huiwon/actcon-20261218` (sin URL publica en la informacion disponible)
