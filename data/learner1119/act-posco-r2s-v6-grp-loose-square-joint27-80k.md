# learner1119/act-posco-r2s-v6-grp-loose-square-joint27-80k

## Resumen

`act-posco-r2s-v6-grp-loose-square-joint27-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4. El modelo aprende a ejecutar una tarea concreta de manipulación: coger el saggar cuadrado (una bandeja refractaria) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha. Lo publica el usuario de Hugging Face `learner1119` dentro de una serie de experimentos denominada POSCO v6, que compara configuraciones de entrenamiento (TP, MP y GRP).

El interés técnico del checkpoint reside en su pipeline de datos: los episodios de demostración se generaron en MuJoCo aplicando una banda de ruido gaussiano sobre la trayectoria (sigma de 0,15 rad, longitud de correlación de 1 s) excepto durante el cierre y la apertura de la mano, de modo que la pose de agarre varía entre episodios (apertura de palma medida de 1 a 2 cm) y solo se conservan los episodios con éxito limpio. El modelo consume estado y acción en espacio de 27 articulaciones (7 del brazo operativo y 20 de la mano) y dos cámaras (cabeza y muñeca operativa), con imágenes de 192 x 336 píxeles y un horizonte de predicción de 30 pasos.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, por lo que su uso en producción requeriría validación adicional y aclaración de la licencia con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, pesos + estadísticas) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`) |
| Espacio de estado/acción | joint27: 7 articulaciones de brazo + 20 de mano, objetivos absolutos |
| Entradas visuales | 2 cámaras (cabeza + muñeca operativa), 192 x 336 px |
| Normalización | media/desviación estándar |
| Entrenamiento | AdamW 5e-5, batch 32, seed 42, 80.000 pasos, checkpoint cada 10.000 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Tamaño del repo | 1,0 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de imitación basada en transformer que predice un bloque (chunk) de acciones futuras en lugar de una única acción, lo que reduce el error de acumulación en tareas de manipulación de precisión. En esta configuración el chunk es de 30 pasos y la política toma como entrada el estado de 27 articulaciones junto con las imágenes de las cámaras de cabeza y muñeca, produciendo objetivos absolutos de articulación.

El entrenamiento se realizó durante 80.000 pasos con AdamW a tasa 5e-5, batch 32 y semilla 42, guardando checkpoints cada 10.000 pasos. Los datos provienen del conjunto `MP_MuJoCo_GRP loose v6`: episodios de la configuración MP v6 ejecutados en MuJoCo con una banda aleatoria gaussiana de trayectoria (sigma 0,15 rad, longitud de correlación 1 s) aplicada durante todo el episodio salvo en el cierre y la apertura de la mano. La etiqueta es el comando ejecutado (`posco_square_round_tray_mp_grp_loose_real2sim_mujoco_v6`). Se usaron los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) y los episodios cuadrados de los layouts compartidos de entrenamiento; se reservaron 10 layouts reales por tarea como conjunto de evaluación. No se reporta en la información disponible si hubo fases de RLHF, DPO u otro ajuste posterior.

## Capacidades

- Ejecución de una única tarea de manipulación: coger el saggar cuadrado con brazo y mano derechos y colocarlo sobre la bandeja derecha.
- Control de un brazo de 7 articulaciones y una mano de 20 articulaciones mediante objetivos absolutos de articulación.
- Política visuomotora: integra dos cámaras (cabeza y muñeca operativa) con el estado propioceptivo.
- Predicción de chunks de acción de 30 pasos, que aporta robustez frente a variaciones de trayectoria.
- Tolerancia a variación en la pose de agarre (apertura de palma de 1 a 2 cm entre episodios).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es un modelo de control robótico, no un modelo de lenguaje.

## Casos de uso

- Automatización de una celda de manipulación con saggares: el modelo se carga como política de imitación en LeRobot y se ejecuta en bucle cerrado sobre el robot real, prediciendo chunks de 30 objetivos de articulación a partir de las cámaras de cabeza y muñeca.
- Transferencia sim-to-real de una tarea de pick-and-place: al haberse entrenado con episodios MuJoCo aumentados con ruido de trayectoria y con layouts reales v6, el checkpoint sirve como punto de partida para validar la transferencia de la política al robot físico.
- Evaluación comparativa de configuraciones de entrenamiento (TP vs MP vs GRP): el checkpoint es uno de los brazos del estudio POSCO v6, por lo que se usa para medir el efecto de la banda de ruido gaussiana sobre la tasa de éxito en los 10 layouts reales reservados.
- Generación de datos sintéticos aumentados: la política entrenada puede rodar en MuJoCo para producir episodios adicionales con variaciones de agarre que alimenten iteraciones posteriores del dataset.
- Investigación en robustez al ruido de trayectoria: permite estudiar cómo varía la precisión de colocación cuando la apertura de palma en el agarre oscila entre 1 y 2 cm.
- Prototipado de pipelines de robótica con LeRobot 0.4.4: sirve como ejemplo reproducible de entrenamiento ACT con normalización media/desviación, checkpoints cada 10.000 pasos y configuración de dos cámaras a 192 x 336.
- Benchmark interno de precisión de colocación en bandeja: los 10 layouts reales retenidos permiten medir de forma consistente el éxito de la tarea antes de desplegar la política en un entorno productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 1,0 GB, lo que da una cota superior del peso en disco del checkpoint, pero no se detalla el consumo en GPU.
- GPU de entrenamiento utilizada: 1 x NVIDIA B200 (80.000 pasos, batch 32).
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint (1,0 GB) es plausible que quepa en GPUs de consumo, pero no hay dato confirmado.
- Opciones de despliegue: el checkpoint está en formato PyTorch (`model.pt` con pesos y estadísticas) y se integra con LeRobot 0.4.4; no se mencionan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-grp-loose-square-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 pasos | no disponible | Hugging Face, 0 descargas |
| Otros checkpoints POSCO v6 (TP, MP) | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 pasos | no disponible | no disponible en la información |
| Políticas ACT estándar de LeRobot | ACT | no disponible | variable | según repositorio | ecosistema LeRobot |
| Políticas de difusión (Diffusion Policy) | Diffusion Policy | no disponible | variable | según repositorio | ecosistema LeRobot |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas de éxito ni detalles de parámetros de los checkpoints hermanos de la serie POSCO v6 en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos distintos del saggar cuadrado.
- Sin licencia declarada: no se especifica si se permite uso comercial, modificación o redistribución; es imprescindible contactar con el autor antes de cualquier uso productivo.
- Sin métricas publicadas: no hay tasas de éxito, curvas de entrenamiento ni evaluación en los 10 layouts reales retenidos, por lo que el rendimiento real es desconocido.
- Dependencia fuerte del entorno de entrenamiento: las cámaras, layouts y espacio de articulaciones (joint27) están fijados a la configuración POSCO v6; cambios de calibración, iluminación o montaje pueden degradar la política.
- Riesgo de sobreajuste a las poses de agarre del dataset: la apertura de palma solo cubre el rango de 1 a 2 cm observado en los episodios exitosos.
- Sin soporte de lenguaje ni de razonamiento simbólico: no es adecuado para tareas que requieran planificación textual o interacción con usuarios.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni de validación independiente.
- El checkpoint está en PyTorch y depende de LeRobot 0.4.4; versiones distintas del framework pueden requerir adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-loose-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
