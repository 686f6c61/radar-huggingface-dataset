# learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoiseonly-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-mp-statenoiseonly-square-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA), publicado por el usuario `learner1119`. El modelo aprende a coger un "square saggar" con el brazo y la mano derechos y depositarlo sobre la bandeja derecha, entrenado sobre episodios generados en un modelo MuJoCo de real2sim a partir de layouts y estados iniciales reales (POSCO v6).

Se trata de un ajuste fino sobre `nvidia/GR00T-N1.7-3B` con el VLM congelado, horizonte de acción 30, estado y acción en `joint27` (7 articulaciones del brazo activo + 20 de la mano activa, objetivos absolutos) y ruido gaussiano (sigma 0,005 rad) aplicado solo a las articulaciones del brazo en el estado, lejos de las fases de agarre y colocación. Es relevante como ejemplo de entrenamiento real2sim con motion planning y de política de imitación con espacio de acciones conjunto brazo-mano.

El repositorio ocupa 12,6 GB en formato safetensors, con 50.000 pasos de entrenamiento (checkpoints cada 10.000) en una NVIDIA B200, semilla 42, lr 1e-4 y batch 32. No hay información pública sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM congelado + cabeza de acción; base `nvidia/GR00T-N1.7-3B`) |
| Parametros totales | No disponible (modelo base de 3B; el número exacto de parámetros entrenables no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | `joint27`: 7 articulaciones del brazo activo + 20 de la mano activa, objetivos absolutos |
| Horizonte de acción | 30 |
| Entradas visuales | Cámara de cabeza + cámara de muñeca activa (render MuJoCo) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Configuración | `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` + `modality.json` en `meta/` del dataset |
| Hiperparámetros | lr 1e-4, batch 32, seed 42, VLM congelado |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 (`nvidia/GR00T-N1.7-3B`), un modelo fundacional de robótica que combina un VLM congelado con una cabeza de acción para generar trayectorias de articulaciones a partir de observaciones visuales y de estado. En este ajuste se congela el VLM y se entrena la política sobre el espacio de acción `joint27` con horizonte 30, usando objetivos absolutos de articulaciones. Las entradas visuales son dos cámaras: cabeza y muñeca del brazo activo, renderizadas en MuJoCo.

Los datos provienen de MP_MuJoCo v6: episodios planificados por movimiento en un modelo MuJoCo real2sim construido a partir de los mismos layouts y estados iniciales reales, con cada mano planificada por su propio brazo (`posco_square_round_tray_mp_real2sim_mujoco_v6`). Los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) incluyen bandejas y el saggar a coger en el marco del brazo. Se añade ruido gaussiano (sigma 0,005 rad) a las articulaciones del brazo en el estado, lejos de agarre y colocación, manteniendo imágenes y acciones sin cambios. Se usan los episodios cuadrados de los layouts compartidos (`meta/episodes.jsonl real_episode`) y se reservan 10 layouts reales por tarea. El entrenamiento se realizó en una NVIDIA B200 durante 50.000 pasos.

## Capacidades

- Política de imitación de una sola tarea: coger el square saggar con brazo y mano derechos y depositarlo en la bandeja derecha.
- Generación de trayectorias de articulaciones en espacio `joint27` (brazo 7 + mano 20) con horizonte 30 y objetivos absolutos.
- Condicionamiento multimodal: imágenes de cámara de cabeza y de muñeca activa, más estado de articulaciones.
- Robustez parcial a ruido en el estado del brazo (entrenado con sigma 0,005 rad fuera de agarre y colocación).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni visión genérica fuera del dominio robótico.

## Casos de uso

- Ejecución de la tarea de pick-and-place en simulación MuJoCo: el modelo se usa como política para controlar el brazo y la mano derechos en el entorno real2sim donde fue entrenado, aprovechando que el espacio de acción `joint27` coincide con el del simulador.
- Evaluación de políticas real2sim: sirve como referencia para medir la brecha sim-a-real antes de desplegar en hardware, dado que los layouts y estados iniciales provienen de datos reales.
- Generación de datos sintéticos aumentados: al ejecutar la política en MuJoCo se pueden recolectar trayectorias adicionales para entrenar políticas más generales o para validar el pipeline de motion planning.
- Estudio de robustez a ruido de estado: el entrenamiento con ruido gaussiano en las articulaciones del brazo permite analizar cómo degrada la precisión de agarre y colocación al aumentar la incertidumbre de estado.
- Benchmark interno de checkpoints: los checkpoints cada 10.000 pasos permiten comparar curvas de aprendizaje y seleccionar el mejor punto de parada para la tarea.
- Prototipado de control conjunto brazo-mano: el espacio `joint27` con objetivos absolutos es útil para probar controladores que coordinan brazo y mano en una sola política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 12,6 GB en safetensors, lo que da una cota inferior del orden de 13 GB en precisión de almacenamiento, más overhead de activaciones y del VLM congelado.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (12,6 GB) sugiere que puede requerir GPUs de gama alta o cuantización para caber en GPUs de consumo.
- Opciones de despliegue: no disponibles; al ser un checkpoint de GR00T N1.7, el despliegue típico sería mediante el stack de GR00T/NVIDIA Isaac, pero no se documenta en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información recibida.

## Limitaciones y advertencias

- Política de una sola tarea: solo cubre el square saggar con brazo y mano derechos hacia la bandeja derecha; no generaliza a otras tareas, objetos o layouts fuera de los vistos.
- Entrenada principalmente en simulación (MuJoCo real2sim): el rendimiento en hardware real no está documentado y puede degradarse por la brecha sim-a-real.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia de la base `nvidia/GR00T-N1.7-3B` y del checkpoint antes de producción.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de trayectorias inválidas o colisiones fuera de la distribución de entrenamiento.
- Dependencia de calibración de cámaras y de la definición exacta de `joint27` y `modality.json`; cambios en el espacio de estado/acción invalidan la política.
- Solo se reservaron 10 layouts reales por tarea para validación, lo que limita la evidencia de generalización.
- No hay información sobre sesgos, idiomas ni contexto, al no ser un modelo de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoiseonly-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
