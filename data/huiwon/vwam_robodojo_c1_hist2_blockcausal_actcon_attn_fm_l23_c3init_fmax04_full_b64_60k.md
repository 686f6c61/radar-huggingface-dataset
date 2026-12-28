# huiwon/vwam_robodojo_c1_hist2_blockcausal_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k

## Resumen

El modelo `vwam_robodojo_c1_hist2_blockcausal_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k`, publicado por el usuario `huiwon`, es un modelo de mundo y accion (`world-action-model`) orientado a robotica, entrenado sobre el banco de pruebas RoboDojo. Se encuadra en la familia RLDX-2-VWAM como baseline C1, con acciones EEF expresadas en el marco de la camara, un historial de dos pasos y el split completo. La tarea que aborda es conjunta: predecir latentes de video futuro y chunks de accion de 32 pasos, de modo que el modelo pueda servir tanto de generador de video condicionado por instruccion como de politica de control.

La variante concreta anade atencion causal por bloques en el backbone de video (`video_block_causal=True`): cada token de un fotograma latente atiende al texto, a su propio fotograma y a fotogramas anteriores, nunca a posteriores, en todos los pases (entrenamiento, profesor EMA e inferencia). Ademas sustituye el termino de autodestilacion FRED por un termino contrastivo basado en distancia de accion (`fred_sd_mode=action_contrast`), que compara el estudiante con el profesor EMA sobre dos aumentos de color distintos del mismo clip.

Su relevancia radica en que demuestra una modificacion arquitectonica minima y reproducible sobre un baseline ya definido, entrenada a escala real: 4 GPU H200, batch global 64 y 60.000 iteraciones. El repositorio ocupa 96,1 GB y solo contiene el checkpoint final en formato de DistributedCheckpoint de PyTorch, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de video con experto de accion acoplado; atencion por bloques causal en el backbone de video |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de 2 latentes de video como contexto condicional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento por texto, idioma sin especificar) |
| Licencia | other (licencia personalizada no detallada en la model card) |
| Formato de pesos | DistributedCheckpoint de PyTorch (`model/` con `net` y `net_ema`, mas `scheduler/` y `trainer/`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema VWAM (video world-action model) de RLDX-2: un backbone de difusion de video que genera latentes de fotogramas futuros condicionados por texto y un experto de accion que produce un chunk de 32 pasos con poses relativas al inicio del chunk. La innovacion principal de esta ejecucion es la atencion causal por bloques en el backbone de video, activada mediante `CAMERA_VIDEO_BLOCK_CAUSAL=1` y `model.config.action_expert.video_block_causal=True`. Los tokens de cada fotograma latente atienden al texto, a su propio fotograma y a los anteriores, pero no a los posteriores, lo que impone una direccion temporal coherente con la generacion autoregresiva de fotogramas y se aplica de forma identica en entrenamiento, en el profesor EMA y en inferencia.

El segundo cambio respecto al baseline es el reemplazo de la autodestilacion FRED por un termino contrastivo (`action_contrast`). El estudiante es el propio pase de entrenamiento de video; los tokens de la capa 23 del backbone sobre los cuatro latentes futuros pasan por una cabeza de attention pooling que produce una fila por clip. El profesor es `net_ema` evaluado sobre otro aumento de jitter de color del mismo clip, con el mismo sigma y el mismo ruido. El objetivo es `softmax(-distancia)` calculada sobre el batch mas una cola de 8.192 entradas, con temperatura 0,1, beta 1 y peso 1,0; la distancia se mide sobre los 32 pasos del chunk de accion como poses relativas al inicio del chunk.

El entrenamiento se ejecuto en 4 GPU H200 con batch global 64 (16 clips por rango), durante 60.000 iteraciones, y sufrio varias preempciones con reanudacion desde checkpoints cada 3.000 pasos, restaurando modelo, EMA, optimizador y scheduler (la ultima reanudacion fue desde la iteracion 42.000). El repositorio solo publica el checkpoint final `checkpoints/iter_000060000/` tal como lo escribio el entrenador, sin estado del optimizador; incluye `config.yaml` con la configuracion resuelta y `launch_info.yaml` con la linea de comandos.

## Capacidades

- Generacion de latentes de video futuro condicionada por instruccion de texto.
- Prediccion de chunks de accion de 32 pasos en el marco de la camara, con poses relativas al inicio del chunk.
- Modelado conjunto de mundo y politica: el mismo modelo sirve de generador de video y de cabeza de control.
- Atencion temporal causal por bloques, coherente entre entrenamiento e inferencia.
- Termino contrastivo de distancia de accion para alinear representaciones del backbone de la capa 23 con la estructura del chunk de accion.
- Condicionamiento por historial de dos latentes de video previos.
- Evaluacion integrada mediante los scripts `vwam/eval/export_eval_camera_eef.sh` y `eval_robodojo.sh` con `C3_VIDEO_THEN_ACTION=2:10`.
- No se documentan capacidades de tool calling, agentes, vision generica, audio ni modo de razonamiento explicito.

## Casos de uso

- Politica de manipulacion en entornos RoboDojo: el modelo genera chunks de accion de 32 pasos condicionados por texto y por dos latentes de historial, adecuado como baseline de referencia reproducible en el split completo.
- Generacion de video de rollout condicionada por instruccion: la cabeza de video produce cuatro latentes futuros que pueden decodificarse para inspeccionar la trayectoria prevista antes de ejecutar la accion.
- Investigacion en atencion temporal causal: al estar el flag `video_block_causal` en `config.yaml`, se puede exportar y servir sin opciones extra, lo que facilita comparar atencion bidireccional frente a causal por bloques en el mismo baseline.
- Estudio de objetivos contrastivos: el termino de distancia de accion con cola de 8.192 y temperatura 0,1 sirve como ablacion frente a la autodestilacion FRED original sobre el mismo dataset y presupuesto de pasos.
- Evaluacion comparativa de lineas base: el checkpoint esta pensado para evaluarse con los scripts C1 del proyecto (`C3_VIDEO_THEN_ACTION=2:10` y dos latentes de historial en el cliente), util como punto de partida en tablas comparativas internas.
- Reentrenamiento y reanudacion: al apuntar la raiz de salida del lanzador a un directorio que contenga este arbol `checkpoints/`, se puede continuar el entrenamiento desde las 60.000 iteraciones o exportar el modelo para servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas de RoboDojo, tareas de manipulacion, ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 96,1 GB y contiene `net` y `net_ema` en precision de entrenamiento, por lo que la inferencia exigira como minimo cargar un conjunto de pesos equivalente en GPU de gran memoria.
- GPU recomendadas: el entrenamiento se realizo en 4 GPU NVIDIA H200; para inferencia no se especifica hardware objetivo.
- Compatibilidad con GPU de consumo: no se documenta; el tamano del checkpoint (96,1 GB en `model/`, `scheduler/` y `trainer/`) hace improbable el despliegue directo en tarjetas de consumo sin conversion o reempaquetado previo.
- Opciones de despliegue: el flujo documentado es exportar con `vwam/eval/export_eval_camera_eef.sh` y servir con `eval_robodojo.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito de version del codigo: es imprescindible un checkout de la rama a partir de `b03d23bd`; versiones anteriores no reconocen `video_block_causal` y ejecutarian atencion bidireccional, lo que invalidaria los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `huiwon/vwam_robodojo_c1_hist2_blockcausal_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k` | no disponible | no disponible | video + accion (EEF, chunk de 32 pasos) | other | Hugging Face, 0 descargas, 0 likes |
| `huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k` (base) | no disponible | no disponible | video + accion, atencion bidireccional | other | Hugging Face |
| Otros world models roboticos publicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al checkpoint base de la misma familia: esta ejecucion adopta exactamente la misma configuracion salvo la adicion de atencion causal por bloques en el backbone de video.

## Limitaciones y advertencias

- Licencia `other` sin texto de licencia en la model card: es necesario consultar los terminos del repositorio antes de cualquier uso comercial.
- Solo se publica el checkpoint final, sin estado del optimizador, lo que impide reanudar el entrenamiento en sentido estricto aunque si se puede continuar desde el modelo.
- El repositorio pesa 96,1 GB e incluye `net`, `net_ema`, `scheduler` y `trainer`; no es un formato listo para inferencia ligera.
- Riesgo de incompatibilidad silenciosa: con codigo anterior al commit `b03d23bd`, el modelo ejecuta atencion bidireccional en lugar de la atencion causal por bloques con la que se entreno, produciendo resultados incorrectos sin error.
- La cabeza contrastiva permanece en el checkpoint pero no se usa en inferencia; no debe interpretarse su salida como prediccion de accion.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; la evaluacion de robustez fuera de RoboDojo no esta disponible.
- El entrenamiento sufrio preempciones y reanudaciones desde checkpoints cada 3.000 pasos, circunstancia que conviene tener en cuenta al reproducir la ejecucion.
- No hay metricas publicadas que respalden mejoras cuantitativas frente al baseline sin atencion causal por bloques.
- El modelo no dispone de descargas ni likes, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_blockcausal_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k
- Checkpoint base (sin atencion causal por bloques): `huiwon/vwam_robodojo_c1_hist2_actcon_attn_fm_l23_c3init_fmax04_full_b64_60k`
- Rama de trabajo `huiwon/actcon-20261218` (commit `7a23ca5f`) y rama `release/2026-11` (commit `36659a2`)
- Commit minimo de evaluacion: `b03d23bd`
