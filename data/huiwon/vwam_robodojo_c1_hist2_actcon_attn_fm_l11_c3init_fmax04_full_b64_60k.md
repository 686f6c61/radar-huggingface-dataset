# huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l11_c3init_fmax04_full_b64_60k

## Resumen

`vwam_robodojo_c1_hist2_actcon_attn_fm_l11_c3init_fmax04_full_b64_60k` es un modelo de difusion de video para robotica desarrollado por el usuario huiwon, etiquetado como world-action model (WAM) dentro del framework RLDX-2-VWAM. Se trata de un baseline de la categoria C1 entrenado sobre el conjunto RoboDojo, con acciones de efector final (EEF) expresadas en el marco de la camara y un historial de 2 pasos.

El modelo resuelve el problema de predecir acciones futuras y "futuros latentes" de video a partir de observaciones y una condicion de accion, mediante un backbone de difusion de video. El articulo diferencial frente al baseline `l23` es que el termino contrastivo (en lugar de la autodestilacion FRED) se situa en la capa 11 en vez de en la 23, de modo que el gradiente del termino contrastivo solo alcanza los bloques 0 a 11 y el pase de profesor se detiene en esa capa.

El entrenamiento se realizo sobre 4 GPUs H200 con batch global 64 (16 clips por rango) y 60.000 iteraciones. El repositorio ocupa 96,1 GB, con solo 0 descargas y 0 likes en el momento de la consulta, y la informacion disponible sobre arquitectura interna, parametros y benchmark es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de difusion de video (world-action model) con modulo de accion; detalles de trasformer no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de 2 fotogramas/latentes de observacion y chunk de accion de 32 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en formato DistributedCheckpoint; sin versiones GGUF ni cuantificadas publicadas) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural; entrada multimodal de video/condicion) |
| Licencia | other (licencia no estandar; restricciones no detalladas en la informacion) |
| Formato de pesos | torch DistributedCheckpoint (4 rangos): `model/` (net + net_ema), `scheduler/`, `trainer/` |

## Arquitectura y entrenamiento

La arquitectura es un modelo de difusion de video para accion ("world-action model") aplicado a robotica de manipulacion. La descripcion del repro indica que el estudiante del termino contrastivo es el propio pase de entrenamiento de video (`fred_sd_student=fm`): los tokens de capa 11 sobre los cuatro latentes futuros pasan por una cabeza de attention-pooling que produce una fila por clip; el profesor es `net_ema` evaluado sobre otra variante de color jitter del mismo clip con el mismo sigma y ruido, y el objetivo es `softmax(-distance)` sobre el batch y una cola de 8.192 elementos (tau 0,1, beta 1, peso 1,0). La distancia se mide sobre los 32 pasos del chunk de accion, como poses relativas al inicio del chunk.

La innovacion de esta variante es la profundidad de la capa a la que se aplica el termino contrastivo: `CAMERA_FRED_SD_LAYERS=[11]` (un tercio de la profundidad) frente a la capa 23 en el baseline `l23`, con `fred_sd_mode=action_contrast`. Nada mas difiere del modelo base `huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k`. El entrenamiento fue interrumpido por preemption una vez y se reanudo desde el checkpoint de 12.000 pasos (clase de job en segundo plano), restaurando modelo, EMA, optimizador y scheduler. Se entrenaron 60.000 iteraciones en 4 x H200 con batch 64 (16 clips por rango). El checkpoint final es `checkpoints/iter_000060000/`; el estado del optimizador no se incluye. La categoria C1 corresponde a baseline sobre RoboDojo con acciones EEF en marco de camara, History 2, sin autodestilacion FRED y split completo.

## Capacidades

- Prediccion de acciones roboticas de manipulacion (chunks de 32 pasos de poses EEF en el marco de la camara).
- Generacion de futuros latentes de video condicionada por observacion y accion (difusion de video).
- Modelado world-action: co-prediccion de video y acciones.
- Evaluacion via script del autor (`vwam/eval/export_eval_camera_eef.sh` y `eval_robodojo.sh` con `C3_VIDEO_THEN_ACTION=2:10` y los dos latentes de historial del cliente).
- No soporta texto ni tool calling ni agentes; no es un LLM.

## Casos de uso

- **Baseline de investigacion en world-action models**: sirve como punto de comparacion C1 frente a la variante `l23` y otras configuraciones del framework RLDX-2-VWAM; permite aislar el efecto de mover el termino contrastivo de la capa 23 a la capa 11.
- **Reproduccion experimental de RoboDojo**: mediante los checkpoints `checkpoints/iter_000060000/`, la configuracion resuelta (`config.yaml`) y la linea de comandos (`launch_info.yaml`), es posible relanzar evaluacion o reanudar entrenamiento apuntando el output root del launcher a un directorio que contenga el arbol `checkpoints/`.
- **Generacion de trayectorias de efector final**: el modelo produce chunks de 32 poses EEF relativas al inicio, utilizables en tareas de manipulacion con observacion camara.
- **Prediccion de video futuro condicionada por accion**: la cabeza de difusion genera cuatro latentes futuros de video, util para analisis cualitativo de la dinamica aprendida.
- **Ablation de profundidad del termino contrastivo**: al restringir el gradiente a los bloques 0-11 y detener el pase de profesor en la capa 11, sirve para estudiar el coste/beneficio entre capas bajas y profundas en entrenamiento.
- **Reentrenamiento en cluster de 4 H200**: el paquete de configuracion e informacion de lanzamiento permite reconstruir el pipeline de entrenamiento (batch 64, 60K iteraciones) en infraestructura equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas numericas (exito de tarea, errores de pose EEF, etc.); la evaluacion se describe solo en terminos de scripts a ejecutar.

## Requisitos de hardware

- Entrenamiento documentado: 4 x NVIDIA H200, batch global 64 (16 clips por rango), 60.000 iteraciones. De la gordura del repo (96,1 GB) se deduce que el checkpoint pesa decenas de GB; no hay datos de VRAM de inferencia.
- Inferencia: VRAM estimada no disponible. Dado el tamano del checkpoint (net + net_ema) y la ausencia de versiones cuantizadas, se espera requisito de VRAM de gama alta, no confirmable con la informacion disponible.
- No se indica compatibilidad con GPUs consumer; no disponible.
- Opciones de despliegue: no identificadas en la informacion. La evaluacion usa los scripts `vwam/eval/export_eval_camera_eef.sh` y `eval_robodojo.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (acordes a modelos de texto).
- Latencia y throughput de inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vwam_robodojo_c1_hist2_actcon_attn_fm_l11_...` | no disponible | no disponible (historial 2, chunk 32) | sin benchmarks | other | Hub, 96,1 GB, 0 descargas |
| `vwam_robodojo_c1_hist2_actcon_attn_fm_l23_...` (base) | no disponible | no disponible | sin benchmarks | other | Hub (referenced) |
| No disponible | - | - | - | - | - |

La unica comparacion directa documentada es con el modelo base `l23`, que difiere exclusivamente en la capa del termino contrastivo (`fred_sd_layers=[23]` frente a `[11]`).

## Limitaciones y advertencias

- Licencia `other`: no se detallan condiciones de uso comercial ni redistribution en la informacion; no asumir permisos para produccion sin consultar con el autor.
- No es un modelo de lenguaje: no soporta texto, conversacion ni tool calling; no aplica contexto text-prompt ni multilingue.
- Riesgo de alucinacion en sentido generativo (difusion de video): la generacion de latentes futuros puede producir dinamica no fisica; no hay metricas publicadas de fidelidad.
- El estado del optimizador no se incluye en el checkpoint, por lo que una reanudacion pura tras 60.000 pasos no reproduce el estado completo; solo el checkpoint de 12.000 pasos se uso para reanudar el run original.
- La evaluacion precisa una version del codigo igual o posterior a `7a23ca5f`; versiones anteriores no reconocen todas las claves de `config.yaml`.
- La cabeza contrastiva permanece en el checkpoint pero no se usa en inferencia.
- Tamano del repo 96,1 GB; sin descargas ni likes publicados, lo que sugiere un estado experimental en fecha de 28-12-2026.
- El modelo se entrena con acciones EEF en marco de camara y historial de 2 pasos; su uso fuera de estas condiciones no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l11_c3init_fmax04_full_b64_60k
- Baseline (referenciado): huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k
- Scripts de evaluacion mencionados: `vwam/eval/export_eval_camera_eef.sh`, `eval_robodojo.sh`
- Repositorios de codigo, papers y demos: no disponibles en la informacion proporcionada.
