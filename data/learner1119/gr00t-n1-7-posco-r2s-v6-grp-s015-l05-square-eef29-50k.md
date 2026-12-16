# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-square-eef29-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-s015-l05-square-eef29-50k` es un checkpoint de politica robotica de una sola tarea derivado de GR00T N1.7 (NVIDIA), publicado por el usuario `learner1119`. El modelo aprende a colocar el "square saggar" con el brazo y la mano derechos sobre la bandeja derecha, dentro de un conjunto de tareas de manipulacion del proyecto POSCO v6 (TP vs MP vs GRP).

Se trata de un ajuste fino de la variante de 3.000 millones de parametros del VLM de GR00T N1.7, con el backbone VLM congelado, entrenado sobre datos sinteticos de MuJoCo con perturbaciones gaussianas de trayectoria (sigma 0,15 rad, escala de longitud 0,5 s) y 50.000 pasos de entrenamiento sobre una NVIDIA B200. El horizonte de accion es de 30 pasos y la representacion de estado/accion es `eef29` (pose de la palma en `arm_base_link` como xyz mas las dos primeras filas de la rotacion, mas 20 articulaciones de la mano).

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto experimental de investigacion sobre politicas de imitacion con vision-lenguaje-accion (VLA) entrenadas con datos simulados. El repositorio ocupa 12,6 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM + cabeza de accion), backbone congelado durante el ajuste fino |
| Parametros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se indica cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA: un modelo vision-lenguaje-accion (VLA) compuesto por un VLM como backbone y una cabeza de prediccion de acciones. En este checkpoint el VLM se mantiene congelado y solo se ajusta la parte de politica de accion, con horizonte de accion 30, tasa de aprendizaje 1e-4 y tamano de lote 32. La configuracion usada es `gr00t_ffw_sh5_posco_task_eef29_h30_config.py` junto con un `modality.json` depositado en el directorio `meta/` del dataset.

Los datos de entrenamiento son episodios sinteticos de MuJoCo del conjunto MP_MuJoCo_GRP v6: los episodios MP v6 ejecutados con una banda aleatoria gaussiana alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 0,5 s, con banda lejana y banda cercana al agarre), con la etiqueta siendo el comando ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y el saggar recogido en el marco del brazo, mas los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl real_episode`); se reservan 10 layouts reales por tarea como conjunto de evaluacion. Las camaras son la de cabeza y la de la muneca operativa, renderizadas en MuJoCo.

La representacion de estado y accion es `eef29`: pose del sitio de la palma operativa (`lpalm`/`rpalm`) en `arm_base_link` como xyz mas las dos primeras filas de la matriz de rotacion (cinematica directa de las articulaciones medidas para el estado y de las comandadas para la accion, sobre el modelo `rim_v6 ffw_sh5`), mas las 20 articulaciones de la mano operativa. En inferencia, los objetivos articulares se recuperan mediante la cinematica inversa de `rim_v6`. El entrenamiento se realizo con semilla 42, 50.000 pasos y un checkpoint cada 10.000 pasos, en una unica NVIDIA B200.

## Capacidades

- Generacion de acciones de manipulacion robotica de una sola tarea: colocar el square saggar con el brazo y la mano derechos sobre la bandeja derecha.
- Prediccion de trayectorias de horizonte 30 a partir de observaciones de camara de cabeza y de muneca.
- Control de extremidad efectora en espacio de pose (`eef29`) con conversion a objetivos articulares mediante IK.
- Control de mano articulada de 20 articulaciones.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingue; el modelo es una politica VLA especializada.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion en politicas de imitacion VLA: sirve como punto de partida para reproducir el ajuste fino de GR00T N1.7 sobre datos sinteticos de MuJoCo con perturbaciones gaussianas de trayectoria.
- Evaluacion de robustez a variaciones de trayectoria: al entrenarse con bandas gaussianas alrededor del plan (sigma 0,15 rad, escala 0,5 s), permite medir la generalizacion de la politica a desviaciones respecto al camino nominal.
- Estudio comparativo de esquemas de datos (TP vs MP vs GRP): el checkpoint pertenece a la serie POSCO v6 y se puede comparar con los otros brazos experimentales del mismo estudio.
- Validacion en simulacion antes de transferencia a real: los 10 layouts reales reservados por tarea permiten evaluar la brecha sim-a-real de la politica.
- Integracion en pipelines de aprendizaje por imitacion: el checkpoint (50.000 pasos, guardado cada 10.000) se puede usar para analizar curvas de aprendizaje y seleccion de checkpoints intermedios.
- Banco de pruebas de representaciones de accion: al usar `eef29` con IK `rim_v6`, es util para comparar representaciones de espacio de tarea frente a espacio articular en tareas de colocacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 12,6 GB en safetensors; el modelo base tiene 3.000 millones de parametros, por lo que la inferencia en precision completa requiere del orden de 6-12 GB de VRAM solo para pesos, mas memoria para las observaciones de camara y el estado.
- Entrenamiento documentado en una NVIDIA B200; no se indica el tiempo total de entrenamiento.
- GPU recomendadas: no disponible de forma explicita; por tamano, cabria en GPUs de 16-24 GB en cuantizacion o precision reducida, y en A100/H100/B200 sin problema.
- Cabe en GPU de consumo (por ejemplo RTX 4090 de 24 GB) en principio por el tamano de pesos, aunque no se documenta ninguna prueba.
- Opciones de despliegue: no disponible; al ser un checkpoint GR00T N1.7, requeriria el stack de inferencia de GR00T y el entorno MuJoCo/IK `rim_v6` para la conversion de acciones a objetivos articulares.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-square-eef29-50k` | 3B (base GR00T N1.7) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (referenciado en la model card) |
| Otros checkpoints POSCO v6 del mismo autor | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base citado en la model card; no se dispone de datos de rendimiento ni de licencia para ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- Politica de una sola tarea: no generaliza a otras tareas ni objetos fuera de la colocacion del square saggar en la bandeja derecha.
- Entrenada exclusivamente con datos sinteticos de MuJoCo; el rendimiento en el mundo real no esta documentado y puede degradarse por la brecha sim-a-real.
- Depende de un pipeline especifico: camaras de cabeza y muneca, representacion `eef29`, modelo `rim_v6 ffw_sh5` e IK `rim_v6`; usarla fuera de ese entorno requiere adaptaciones.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion.
- Sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- No se documentan sesgos, idiomas ni riesgos de alucinacion en el sentido de modelos de lenguaje, al no ser una politica de generacion de texto.
- El checkpoint corresponde al paso 50.000; no se indica cual de los checkpoints intermedios (cada 10.000 pasos) ofrece mejor rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-square-eef29-50k
- Modelo base citado: https://huggingface.co/nvidia/GR00T-N1.7-3B
