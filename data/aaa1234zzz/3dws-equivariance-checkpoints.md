# aaa1234zzz/3dws-equivariance-checkpoints

## Resumen

3dws-equivariance-checkpoints es un repositorio de checkpoints de investigación publicado por el usuario aaa1234zzz en Hugging Face. No contiene un modelo de lenguaje, sino una colección de pesos entrenados para un modelo de dinámica (dynamics model) de un world model denominado 3DWS, orientado a planificación robótica en tareas de empuje tipo PushT. El repositorio pesa 6,8 GB y aloja checkpoints `.pth` de múltiples variantes, junto con parámetros de normalización de acciones, listas de episodios de entrenamiento y ficheros de calibración cámara-robot.

La contribución principal es una variante con convoluciones de grupo C4 (equivarianza a rotaciones de 90°) que mantiene el rendimiento de planificación cuando la escena se gira, frente al modelo base original de 3DWS, que colapsa a IoU 0,00 en la misma condición. El repositorio incluye además ablaciones de eficiencia de datos, aumentación de rotaciones, cambios de VAE y comparaciones con frame averaging.

Es relevante ahora porque expone de forma reproducible la receta completa de entrenamiento (mismo presupuesto, mismos episodios y mismo VAE para todas las variantes) y scripts de planificación en un servidor, lo que permite evaluar empíricamente la ganancia de incorporar simetría rotacional en modelos de dinámica para robótica con pocos datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de grupo C4 (variante `c4_gconv_ours`) sobre un modelo de dinámica 3DWS; el repositorio incluye también el modelo base original, baselines con aumentación de rotaciones y frame averaging |
| Parametros totales | No disponible (el repositorio declara 6,8 GB de pesos totales en múltiples checkpoints, no por modelo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de dinámica orientado a horizontes de predicción open-loop de h=40 pasos en las métricas reportadas) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en formato `.pth` sin cuantización declarada) |
| Idiomas soportados | No aplica / no disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pth` (checkpoint con modelo y optimizador); `action_norm_params.npz` para normalización de acciones; `.json` para calibración y configuración |
| Dominio de aplicación | Modelos de dinámica latente para planificación robótica (PushT, push_t_3cam) |
| Datos de entrenamiento | 68 episodios reales push_t_3cam (y variantes con 5, 10, 17 y 34 episodios); simulation PushT con 25, 50 y 200 episodios |
| Presupuesto de entrenamiento | 200 épocas × 500 iteraciones, batch 4, mismo calendario de AR en todas las variantes comparadas |
| Métrica principal | IoU open-loop h=40 por encima de la mesa, en orientación original y girada 90° |

## Arquitectura y entrenamiento

El componente central es un modelo de dinámica latente que opera sobre latentes producidos por un VAE (`vae.pth`, `task.json`) y planifica en un servidor (`planning/server.py`). La variante propuesta sustituye las convoluciones estándar por convoluciones de grupo C4, de modo que la representación de la dinámica es eqivariante frente a rotaciones de 90° en el plano de la mesa. El modelo predice la evolución latente de la escena condicionada por acciones y se usa para planificación off-the-shelf con objetivo `X Y THETA_DEG`.

El entrenamiento se organiza de forma controlada: todas las variantes comparadas en `planning/` comparten exactamente el mismo VAE (rejilla cuadrada de celdas de 13,4 mm) y los mismos episodios (`train_episodes.txt`), y el mismo presupuesto de 200 épocas × 500 iteraciones con batch 4 y el mismo calendario de AR. La única diferencia es el modelo de dinámica. Las variantes de investigación fuera de `planning/` usan una rejilla no cuadrada antigua de 0,86 × 0,74 m, salvo las que se indican explícitamente. En los resultados reportados, la variante C4 con rotaciones aleatorias de hasta ±45° mantiene el IoU en 0,70 al girar la escena 90°, mientras el baseline cae de 0,63 a 0,00 con 68 episodios y de 0,38 a 0,00 con 17 episodios.

## Capacidades

- Predicción de dinámica latente de una escena robótica a partir de observaciones de cámara y acciones.
- Planificación de acciones hacia un objetivo posicional y angular (`X Y THETA_DEG`) mediante el servidor incluido.
- Equivariante a rotaciones de 90° en la variante `c4_gconv_ours`, lo que mantiene el rendimiento de planificación bajo giros de la escena.
- Robustez a rotaciones arbitrarias pequeñas (hasta ±45°) en la variante `c4_gconv_ours_rot_45deg`.
- Registro y comparación de ablaciones: aumentación de rotaciones (`rot_aug`, `baseline_rot_any_angle`), frame averaging (`frame_avg`), eficiencia de datos (5, 10, 17, 34 y 68 episodios) y sustitución de VAE (`vae_ablation`).
- Calibración cámara-robot incluida (`camera_to_robot_fused.json`) para push_t_3cam.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Planificación robótica con pares pocos datos: usar el checkpoint `planning/ours_c4_rot45deg/latest.pth` para planificar con el servidor incluido sobre un único objetivo X Y theta; el modelo mantiene IoU 0,70 incluso con 17 episodios de entrenamiento, por lo que es útil cuando no hay presupuesto para recopilar más datos reales.
- Robótica con orientación variable de la escena: la equivarianza C4 mantiene el rendimiento cuando la mesa o la pieza se gira 90°, lo que evita reentrenar el modelo de dinámica o introducir aumentación masiva de datos.
- Evaluación reproducible de métricas de planificación: el repositorio fija el mismo VAE, los mismos episodios y el mismo presupuesto de entrenamiento, de modo que se puede ejecutar el mismo comando cambiando solo el checkpoint y comparar resultados sin confundidores.
- Estudio de eficiencia de datos: la serie `real_pusht/data_efficiency/{5,10,17,34}ep` permite trazar la curva de rendimiento frente al número de episodios y decidir el punto de corte razonable para un despliegue.
- Investigación en world models para manipuladores: los checkpoints de dinámica permiten entrenar o ajustar el VAE y el modelo de dinámica por separado, y probar cambios en uno de los dos componentes mientras se mantiene el otro fijo (`vae_ablation`).
- Transferencia de simulación a realidad: los checkpoints `sim_pusht/{25,50,200}ep` permiten comparar la dinámica aprendida en simulación con la aprendida en push_t_3cam real, y decidir si conviene preentrenar en simulación antes de usar datos reales.
- Análisis comparativo de invarianzas: las variantes `rot_aug` frente a `c4_gconv_ours` permiten medir cuánto de la mejora bajo rotación proviene de la rigidez de la arquitectura frente a la simple aumentación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá de la métrica de IoU open-loop h=40 reportada en la model card, que se resume aquí:

| Dataset de entrenamiento | Modelo | IoU (orientación original) | IoU (girado 90°) |
|---|---|---|---|
| push_t_3cam, 68 episodios | baseline 3DWS | 0,63 | 0,00 |
| push_t_3cam, 68 episodios | ours (C4 + rot ±45°) | 0,70 | 0,70 |
| push_t_3cam, 17 episodios | baseline 3DWS | 0,38 | 0,00 |
| push_t_3cam, 17 episodios | ours (C4 + rot ±45°) | 0,67 | 0,67 |

La métrica se calcula sobre la región por encima de la mesa, en horizontal abierto h=40. No se reportan MMLU, HumanEval ni GSM8K por no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; el repositorio completo ocupa 6,8 GB, pero un único checkpoint (`latest.pth` con modelo y optimizador) es mucho menor.
- El servidor de planificación (`planning/server.py`) recibe el checkpoint y el directorio de tarea; no se especifica la GPU mínima requerida.
- Opción de despliegue: PyTorch mediante `models.dynamics_c4.load_dynamics(path, device)` y el servidor de planificación incluido; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, por no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Calibración requerida: `vae/real_pusht/camera_to_robot_fused.json` para push_t_3cam; sin este fichero, la planificación sobre datos reales no es utilizable.

## Comparativa con modelos similares

No disponible. El repositorio no documenta comparaciones frente a modelos de dinámica o world models externos; las comparaciones disponibles son internas y corresponden a las propias ablaciones (`baseline`, `rot_aug`, `frame_avg`, `c4_gconv_ours`), resumidas en la sección de benchmarks.

| Variante | Tipo de invarianza | Uso en `planning/` | Observación |
|---|---|---|---|
| baseline | ninguna | sí | modelo 3DWS original, sin equivarianza |
| rot_aug | aumentación con rotaciones de 90° | no | baseline entrenado con datos rotados |
| c4_gconv_ours | equvariante C4 por construcción | no (sí como `ours_c4_rot45deg` en `planning/`) | convolución de grupo C4 |
| frame_avg | averaging por marcos | no | presente en los runs de investigación |
| c4_gconv_ours_rot_45deg | C4 + rotaciones aleatorias hasta ±45° | sí | variante usada en `planning/ours_c4_rot45deg` |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generación de texto, código, tool calling, agentes ni capacidades multilingües. Cualquier evaluación con benchmarks de LLM no aplica.
- Licencia no declarada en el repositorio: no se puede asumir uso comercial sin verificar los términos en el repositorio de código asociado (`github.com/haonan16/ndf_world_model`, rama `3dws-equivariant-c4`) o contactar con el autor.
- Los checkpoints están vinculados a dominios concretos: PushT simulado y `push_t_3cam` real. No hay evidencia de transferencia a otras tareas, robots o configuraciones de cámara.
- La calibración cámara-robot y el VAE forman parte del pipeline: cambiar el VAE sin reentrenar la dinámica invalida las métricas (por eso existe la ablación `vae_ablation`).
- Las variantes de investigación fuera de `planning/` usan una rejilla no cuadrada de 0,86 × 0,74 m, distinta de la rejilla cuadrada de 13,4 mm de `planning/`, por lo que no son directamente comparables entre sí.
- El repositorio incluye un checkpoint de VAE de simulación en estado pausado (`vae/sim_pusht/vae_paused.pth`), lo que indica que ese entrenamiento no se completó.
- Riesgo de alucinación y sesgos: no aplica como en un modelo de lenguaje, pero las predicciones de dinámica latente pueden degradarse fuera de la distribución de entrenamiento; la métrica reportada es sobre una única tarea y un único horizonte (h=40), por lo que no se puede extrapolar su comportamiento a horizontes mayores o a escenas no vistas.
- El modelo no incluye mecanismos de seguridad ni de interpretabilidad; su uso en robótica real requiere supervisión externa y validación física.

## Enlaces

- Hugging Face: https://huggingface.co/aaa1234zzz/3dws-equivariance-checkpoints
- Código (rama indicada en la model card): https://github.com/haonan16/ndf_world_model (rama `3dws-equivariant-c4`)
- Scripts citados: `scripts/train_dynamics.py`, `models/dynamics_c4.py`, `planning/server.py` (dentro del repositorio de código)
- Carga de checkpoints: `models.dynamics_c4.load_dynamics(path, device)`
- Calibración push_t_3cam: `vae/real_pusht/camera_to_robot_fused.json`
