# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-round-eef29-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-s015-l05-round-eef29-50k` es un checkpoint de ajuste fino de una politica robotica de una sola tarea, derivada del modelo base NVIDIA GR00T-N1.7-3B (familia de modelos vision-language-action, VLA, para control de robots). El autor, el usuario de Hugging Face `learner1119`, lo entrena para una tarea concreta de manipulacion: colocar con el brazo y la mano izquierdos el "round saggar" (una pieza tipo bandeja circular) sobre la bandeja izquierda, en un entorno simulado en MuJoCo.

El modelo toma como entrada observaciones de camara (cabeza y muneca activa, renderizadas en MuJoCo) mas un estado del efector final de 29 dimensiones (`eef29`: pose xyz y las dos primeras filas de la matriz de rotacion de la palma en el sistema `arm_base_link`, obtenidas por cinematica directa, mas 20 articulaciones de la mano activa) y produce una accion con horizonte de 30 pasos. Las consignas articulares se recuperan en inferencia mediante cinematica inversa (IK) del modelo `rim_v6`.

Es relevante como ejemplo de ajuste fino de un VLA de 3.000 millones de parametros sobre datos simulados con aumentacion de trayectorias (banda gaussiana alrededor de la trayectoria planificada) y como referencia para quien quiera replicar politicas de manipulacion de una tarea con GR00T N1.7. El repositorio ocupa 12,6 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en NVIDIA GR00T-N1.7-3B; VLM congelado durante el ajuste fino |
| Parametros totales | 3B (modelo base GR00T-N1.7-3B; no se detalla el desglose del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Otras especificaciones declaradas en la model card:

| Parametro | Valor |
|---|---|
| Horizonte de accion | 30 pasos |
| Dimension del estado/accion | eef29 (pose xyz + 2 filas de R = 9, mas 20 articulaciones de la mano) |
| Entradas de camara | Cabeza + muneca activa (render MuJoCo) |
| Configuracion | `gr00t_ffw_sh5_posco_task_eef29_h30_config.py` + `modality.json` en `meta/` del dataset |
| Entrenamiento | 50.000 pasos, lr 1e-4, batch 32, semilla 42, checkpoint cada 10.000 pasos, una NVIDIA B200 |
| Modelo cinematica | `rim_v6` (FK para estado, IK para consignas articulares) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7-3B, un VLA que combina un modelo de vision-lenguaje (VLM) congelado con un modulo de accion que predice secuencias de acciones de horizonte 30. El autor congela el VLM y entrena solo la parte de accion sobre un dataset de una tarea. La representacion de estado y accion es `eef29`: posicion xyz de la palma en el marco `arm_base_link`, las dos primeras filas de la matriz de rotacion (9 valores en total) y las 20 articulaciones de la mano activa. La cinematica directa se calcula sobre las articulaciones medidas para el estado y sobre las comandadas para la accion, usando el modelo `rim_v6 ffw_sh5`; en inferencia las consignas articulares se obtienen con IK de `rim_v6`.

Los datos provienen de `MP_MuJoCo_GRP v6`: episodios de movimiento planificado (MP) ejecutados en MuJoCo con una banda de trayectoria gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 0,5 s, con banda lejana y banda cercana al agarre). La etiqueta es el comando ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y la pieza recogida en el marco del brazo, y los episodios "round" de los layouts compartidos de entrenamiento (`meta/episodes.jsonl real_episode`). Se reservan 10 layouts reales por tarea como conjunto de evaluacion. El entrenamiento se ejecuto en una sola NVIDIA B200 durante 50.000 pasos con batch 32.

## Capacidades

- Prediccion de acciones de manipulacion robotica de una sola tarea: colocar el round saggar sobre la bandeja izquierda con brazo y mano izquierdos.
- Generacion de secuencias de accion con horizonte 30 en representacion `eef29` (pose de palma + articulaciones de mano).
- Consumo de observaciones visuales de dos camaras (cabeza y muneca activa) renderizadas en MuJoCo.
- Conversion de acciones a consignas articulares mediante IK (`rim_v6`).
- Generalizacion limitada a variaciones de trayectoria dentro de la banda gaussiana de entrenamiento (sigma 0,15 rad, escala 0,5 s).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingue, vision general, audio ni modo de pensamiento; el modelo esta especializado en control motor.

## Casos de uso

- Politica de agarre y colocacion en simulacion: usar el checkpoint como politica de referencia en MuJoCo para la tarea de colocar el round saggar en la bandeja izquierda, evaluando robustez frente a variaciones de layout con los 10 layouts reales reservados.
- Generacion de datos sinteticos con perturbacion de trayectoria: emplear el modelo para ejecutar rollouts dentro de la banda gaussiana y ampliar el dataset de entrenamiento de otras politicas.
- Estudio de ajuste fino de VLA: replicar el pipeline (GR00T N1.7-3B con VLM congelado, `eef29`, horizonte 30, lr 1e-4, batch 32) en una B200 para comparar hiperparametros y semillas.
- Validacion de pipeline FK/IK: comprobar la consistencia entre la cinematica directa sobre articulaciones medidas y la IK de `rim_v6` al convertir acciones `eef29` en consignas articulares.
- Benchmark interno de politicas de una tarea: usar el checkpoint como linea base de 50.000 pasos frente a otros checkpoints de la misma serie (cada 10.000 pasos) en los layouts reservados.
- Pruebas de sim-a-real en laboratorio: como punto de partida para transferir la politica a un brazo con mano de 20 articulaciones, siempre que la cinematica y el espacio de acciones coincidan con `eef29`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El modelo base tiene 3B parametros; en precision completa (fp16/bf16) el peso ronda los 6 GB, pero no se confirma el tipo de precision del checkpoint ni el coste del modulo de accion.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; no se indica hardware minimo de inferencia.
- Cabe en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: no disponible; el checkpoint es safetensors y requiere el stack de GR00T N1.7 y el entorno MuJoCo con `rim_v6` para FK/IK.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-round-eef29-50k` | 3B (base) | no disponible | Politica VLA de una tarea (colocar saggar en bandeja) | no disponible | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B (`nvidia/GR00T-N1.7-3B`) | 3B | no disponible | VLA generalista base | no disponible en esta ficha | Hugging Face (referenciado en la model card) |
| Otros checkpoints de la serie `gr00t-n1.7-posco-*` | 3B (base) | no disponible | Variantes de la misma tarea (p. ej. TP, MP, GRP) | no disponible | no disponible |

La comparativa se limita al modelo base y a variantes de la misma serie mencionadas en la model card; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Es una politica de una sola tarea: no generaliza a otras tareas ni a otros objetos fuera del round saggar y la bandeja izquierda.
- Entrenada exclusivamente en simulacion (MuJoCo); no hay evidencia de transferencia a robot real.
- La generalizacion se limita a la banda gaussiana de entrenamiento (sigma 0,15 rad, escala 0,5 s); trayectorias fuera de esa banda no estan cubiertas.
- Depende de la cinematica `rim_v6` y de la representacion `eef29`; cualquier cambio en el robot, la mano o el marco de referencia invalida el modelo.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y a la licencia del modelo base.
- Sin descargas ni likes, sin pipeline declarado y sin resultados de evaluacion publicados; el estado de validacion es bajo.
- El checkpoint corresponde al paso 50.000; no se documenta cual de los checkpoints intermedios (cada 10.000 pasos) ofrece mejor rendimiento.
- Riesgo de alucinacion no aplica en el sentido habitual de texto, pero si el riesgo de acciones fuera de distribucion sin senal de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-round-eef29-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
