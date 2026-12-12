# learner1119/gr00t-n1.7-posco-r2s-grp-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-grp-round-joint27-50k` es un fine-tuning de política robótica de una sola tarea sobre el modelo base GR00T N1.7 de NVIDIA (variante de 3B parámetros). Lo publica el usuario `learner1119` y está orientado a una tarea industrial concreta de manipulación: colocar con el brazo y la mano izquierdos una bandeja redonda (round saggar) sobre la bandeja izquierda, en un contexto de fabricación de POSCO. El modelo no es un LLM conversacional, sino una política visuomotora que mapea observaciones (cámaras de cabeza y muñeca) y estado articular a acciones articulares absolutas.

Técnicamente se apoya en GR00T N1.7, la arquitectura de NVIDIA para robots humanoides que combina un backbone VLM congelado con un módulo de acción; aquí el VLM se mantiene congelado durante el entrenamiento y solo se ajusta la cabeza de acción. La representación de estado y acción es `joint27`: 7 articulaciones del brazo activo más 20 de la mano activa, con objetivos articulares absolutos y un horizonte de acción de 30 pasos.

Su relevancia es acotada: se trata de un checkpoint de investigación de una tarea única, con 50.000 pasos de entrenamiento sobre una NVIDIA B200, sin métricas publicadas ni licencia declarada. Resulta útil como referencia de transferencia real2sim (datos motion-planned en MuJoCo combinados con episodios reales) para quien trabaje en políticas de manipulación con GR00T, pero no es un modelo listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone VLM congelado + módulo de acción) |
| Parámetros totales | 3B (modelo base nvidia/GR00T-N1.7-3B); parámetros del checkpoint no disponibles |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción: 30 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | política robótica de una sola tarea (picking/placement) |
| Espacio de estado/acción | joint27: 7 articulaciones de brazo + 20 de mano, objetivos absolutos |
| Cámaras de entrada | cabeza + muñeca del brazo activo (render MuJoCo) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Tamaño del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 (nvidia/GR00T-N1.7-3B), una arquitectura de política para robots que empareja un backbone de tipo VLM con un módulo generador de acciones. En este fine-tuning el VLM permanece congelado y el ajuste se concentra en la cabeza de acción, con un horizonte de 30 pasos, tasa de aprendizaje 1e-4 y tamaño de lote 32. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en el directorio `meta/` del dataset.

Los datos combinan episodios real2sim generados por planificación de movimiento en un modelo MuJoCo (cada mano planificada con su propio brazo, dataset `posco_square_round_tray_mp_real2sim_mujoco`) con los episodios reales de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`). Se reservan 10 layouts reales por tarea como conjunto de evaluación. El entrenamiento se ejecutó con semilla 42 durante 50.000 pasos en una única NVIDIA B200. No se documentan técnicas de RLHF/DPO ni datos de preentrenamiento del modelo base en la información disponible.

## Capacidades

- Ejecución de una política visuomotora de una sola tarea: colocar una bandeja redonda (round saggar) con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Control articular de 27 grados de libertad (7 del brazo + 20 de la mano) con objetivos articulares absolutos.
- Percepción a partir de dos cámaras: cabeza y muñeca del brazo activo (renderizadas desde MuJoCo en el pipeline de datos).
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Generalización limitada a los layouts de entrenamiento; no se declaran capacidades de tool calling, agentes, multilingüismo ni razonamiento simbólico.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de colocación de piezas en línea de fabricación: el modelo ejecuta el pick-and-place de la bandeja redonda sobre la bandeja izquierda en el layout de POSCO, adecuado porque está entrenado específicamente sobre esa geometría y esos estados iniciales.
- Investigación en transferencia real2sim: sirve como referencia para evaluar cómo los episodios motion-planned en MuJoCo complementan datos reales en el ajuste de políticas GR00T.
- Benchmark interno de manipulación bimanual asimétrica: útil para comparar configuraciones de horizonte de acción o de congelación del VLM frente a este checkpoint de referencia.
- Validación de pipelines de datos robóticos: el par `config.py` + `modality.json` documenta el formato de estado/acción joint27 y puede reutilizarse para entrenar tareas análogas.
- Pruebas de robustez ante variación de layout: los 10 layouts reales reservados permiten medir degradación al cambiar la disposición física del entorno.
- Base para fine-tuning de tareas cercanas: al ser un checkpoint intermedio (cada 10.000 pasos), puede reutilizarse como inicialización para tareas de colocación similares en el mismo banco de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 12,6 GB en safetensors, lo que sugiere que la inferencia en FP16/BF16 requiere del orden de 8-16 GB de VRAM, aunque no se confirma en la documentación.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se recomienda una GPU con al menos 16-24 GB (A100, H100, L40S, RTX 4090) para evitar cuantización.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en BF16, aunque no está verificado en la información disponible.
- Opciones de despliegue: no se documentan; al ser una política GR00T, requeriría el stack de NVIDIA para GR00T N1.7 (no confirmado en la ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-grp-round-joint27-50k | base 3B | horizonte 30 | una tarea (colocación bandeja) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3B | no disponible | política generalista | no disponible en la información | Hugging Face (referenciado) |
| Otros fine-tunes de GR00T N1.7 | no disponible | no disponible | tareas específicas | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación fuera de la colocación de la bandeja redonda descrita.
- Entrenado sobre layouts concretos; los 10 layouts reservados indican que la generalización a disposiciones nuevas es limitada y no se cuantifica.
- Sin licencia declarada: no se puede asumir uso comercial; es necesario contactar con el autor o consultar la licencia del modelo base GR00T N1.7.
- Sin métricas publicadas: no hay evidencia de tasa de éxito ni de robustez en producción.
- Riesgo de sobreajuste al simulador: parte de los datos proviene de MuJoCo (real2sim), lo que puede introducir un desfase sim-a-real no medido.
- Repo con 0 descargas y 0 likes: sin validación comunitaria ni retroalimentación.
- No apto para tareas de lenguaje, visión general o agentes; es exclusivamente una política robótica.
- El checkpoint tiene 50.000 pasos con checkpoints intermedios cada 10.000; no se especifica cuál es el mejor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-grp-round-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset referenciado en la model card: `posco_square_round_tray_mp_real2sim_mujoco` (no se proporciona URL)
- Configuración referenciada: `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json` (incluidos en el repo, no se proporciona URL directa)
