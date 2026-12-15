# learner1119/gr00t-n1.7-posco-r2s-v6-tp-mujocodr-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-tp-mujocodr-round-joint27-50k` es un fine-tuning de la política robótica GR00T N1.7 de NVIDIA (modelo base `nvidia/GR00T-N1.7-3B`) publicado por el usuario `learner1119`. Se trata de una política de una sola tarea: transportar con el brazo y la mano izquierdos un "round saggar" (una pieza cerámica de horno) hasta la bandeja izquierda, en un entorno de manipulación simulado en MuJoCo.

El modelo parte de datos de teleoperación real (episodios del 12-09) replicados en un modelo real2sim de MuJoCo con domain randomization, y se entrena sobre representaciones de estado/acción de 27 articulaciones (7 del brazo + 20 de la mano) con objetivos absolutos de articulación y un horizonte de acción de 30 pasos. El resultado es un checkpoint de 50.000 pasos de entrenamiento (con checkpoints cada 10.000) orientado a control robótico de precisión, no a generación de texto.

Su relevancia es acotada: es un artefacto experimental de investigación en manipulación robótica con aprendizaje por imitación, sin métricas publicadas ni licencia declarada, y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (política robótica basada en VLM congelado + cabeza de acción; detalles internos no disponibles) |
| Parametros totales | ~3B (modelo base `nvidia/GR00T-N1.7-3B`); parámetros entrenados del adaptador no disponibles |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 27,8 GB |
| Entrada de estado/acción | joint27: 7 articulaciones del brazo + 20 de la mano, objetivos absolutos de articulación |
| Horizonte de accion | 30 |
| Camaras | head + muñeca operativa (render MuJoCo con domain randomization) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000), seed 42 |
| Hiperparametros | lr 1e-4, batch 32, VLM congelado |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de GR00T N1.7 sobre el base de 3B, con el VLM congelado y una cabeza de acción entrenada para predecir objetivos de articulación a un horizonte de 30 pasos. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en `meta/` del dataset.

Los datos provienen de `TP_MuJoCo_DR v6`: episodios de teleoperación real del 12-09 reproducidos en el modelo real2sim de MuJoCo (`posco_square_round_tray_tp_real2sim_mujoco_dr_v6`), con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), bandejas y la pieza recogida en el marco del brazo. Las imágenes se re-renderizan en MuJoCo con domain randomization (colores e iluminación del dataset Isaac DR), mientras que estado y acción son idénticos a los datos MuJoCo v6. Se incluyen los episodios "round" de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de evaluación. No se especifica el número total de tokens, episodios ni composición exacta del dataset.

## Capacidades

- Control robótico de manipulación de una sola tarea: transporte de un "round saggar" con brazo y mano izquierdos a la bandeja izquierda.
- Predicción de acciones en espacio de articulaciones (joint27) con objetivos absolutos.
- Política condicionada por visión (cámaras head y muñeca) y estado propioceptivo.
- Horizonte de acción de 30 pasos, apto para control a frecuencia de política.
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no soporta agentes conversacionales ni capacidades multilingües.
- No se documentan capacidades de visión general, audio ni modo "thinking".

## Casos de uso

- Investigación en aprendizaje por imitación real2sim: usar el checkpoint como referencia de política entrenada sobre datos teleoperados replicados en MuJoCo con domain randomization.
- Evaluación de transferencia sim-a-real: el modelo se entrenó con renders DR y 10 layouts reales reservados, por lo que sirve para medir la brecha entre simulación y realidad en una tarea de precisión.
- Benchmark interno de manipulación de una mano articulada de 20 GDL: útil para comparar estrategias de representación de acción (joint27 absoluto frente a otras).
- Base para fine-tuning posterior en tareas de pick-and-place cerámico: el checkpoint de 50k puede servir como inicialización para variantes de layout o de pieza.
- Estudio de sensibilidad a domain randomization: al haberse re-renderizado las imágenes con colores e iluminación del dataset Isaac DR, permite analizar el impacto del DR en el rendimiento.
- Reproducción experimental: al estar documentados seed, lr, batch, pasos y hardware (B200), es replicable como punto de partida en pipelines de entrenamiento GR00T N1.7.
- Integración en un bucle de control simulado en MuJoCo para validar políticas antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo ocupa 27,8 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16/fp32) y requiere al menos ~28 GB de VRAM para cargar el checkpoint completo en GPU.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en 1x NVIDIA B200. Para inferencia, una GPU con >=32 GB (A100 40GB, H100, L40S) es un punto de partida razonable, aunque no está confirmado por el autor.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) sin cuantización; no se documentan formatos cuantizados.
- Opciones de despliegue: no disponibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica GR00T).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. Como referencia de categoría, el modelo base `nvidia/GR00T-N1.7-3B` es el punto de partida, pero no se han proporcionado datos de rendimiento de ninguno de los dos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-tp-mujocodr-round-joint27-50k | ~3B (base) | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B (base) | ~3B | no disponible | no disponible | no disponible | Hugging Face |
| Otras políticas robóticas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a otras piezas, bandejas ni brazos sin reentrenamiento.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del modelo base GR00T N1.7.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de rendimiento en los 10 layouts reales reservados.
- Riesgo de sobreajuste a los layouts de entrenamiento y al render MuJoCo concreto; la brecha sim-a-real no está medida.
- Dependencia de la configuración exacta (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, `modality.json`, `layout_real_v6.json`): sin ellos la reproducibilidad se degrada.
- Repo de 27,8 GB: coste de almacenamiento y de carga elevado para experimentación rápida.
- Sin soporte de lenguaje, tool calling ni agentes: no es apto para casos de uso de IA generativa textual.
- Artefacto con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-mujocodr-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
