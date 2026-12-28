# iFaz/urdf-graph-ik-v2-journal

## Resumen

URDF-conditioned Graph IK (repositorio `iFaz/urdf-graph-ik-v2-journal`) es un modelo de cinemática inversa (IK) aprendida para brazos robóticos, desarrollado por el usuario iFaz. A diferencia de los solvers clásicos, el modelo lee el fichero URDF de un robot como un grafo cinemático y resuelve la IK sin requerir el estado articular previo, lo que permite generalizar a brazos sobre los que no fue entrenado.

El repositorio incluye 15 experimentos (variantes principales `main_*`, ablaciones `abl_*` y experimentos `loro_*` sobre robots KUKA, ABB y Yaskawa), cada uno con `model.pt`, `config.json`, `metrics.json`, tablas en CSV/Markdown/LaTeX y vídeos. El modelo combina una red neuronal que propone configuraciones articulares con un refinador, alcanzando errores de posición del orden de 1e-5 mm y tasas de éxito estrictas superiores al 97 % tanto en robots vistos como no vistos.

Es relevante porque demuestra que una política condicionada por grafo puede sustituir o complementar solvers iterativos como TRAC-IK o PyBullet IK, con latencias de ~0,9 ms por consulta (frente a 25-43 ms de los solvers clásicos) y sin necesidad de conocer la configuración inicial. El tamaño del repositorio es de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre grafo cinemático derivado del URDF, con módulo de propuestas y refinador (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: grafo cinemático URDF y pose objetivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico/robótico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo trata el URDF de un robot como un grafo cinemático y aplica una red neuronal condicionada por esa estructura para predecir configuraciones articulares que satisfacen una pose objetivo (posición y orientación del efector final). La inferencia se compone de dos etapas: una red de propuestas (`ours_net_only`) y un refinador (`ours_refiner_only`), cuya combinación (`ours_full`) alcanza los mejores resultados. El repositorio incluye ablaciones que eliminan atención (`abl_no_attn`), conexiones locales (`abl_no_local`), datos sintéticos (`abl_no_synthetic`) y características de texto/URDF (`abl_no_text`), lo que indica que la arquitectura usa atención sobre el grafo, agregación local de vecinos y representaciones textuales del URDF.

El entrenamiento no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO no aplica). Los experimentos `loro_*` (leave-one-robot-out) sobre IRB2400, IRB5400, IRB6640 y KR16-2 sugieren un protocolo de generalización a robots no vistos. El modelo no requiere estado articular previo, a diferencia de solvers iterativos que parten de una semilla.

## Capacidades

- Resolución de cinemática inversa condicionada por URDF para brazos robóticos de 6+ grados de libertad.
- Generalización a robots no vistos durante el entrenamiento (succ_strict 0,971 en robots no vistos con `ours_full`).
- Predicción sin estado articular previo (no requiere semilla).
- Refinamiento iterativo de propuestas articulares.
- Salida numérica de configuración articular (posiciones de articulaciones).
- Integración con pipelines PyTorch.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Planificación de movimiento en brazos industriales: el modelo resuelve IK en ~0,9 ms por consulta, lo que permite evaluar miles de poses candidatas por segundo en un planificador (RRT, PRM) sin cuello de botella.
- Control en tiempo real de robots colaborativos: la ausencia de estado previo requerido simplifica el bucle de control y evita fallos por semillas mal inicializadas.
- Adaptación rápida a robots nuevos: al condicionarse por el URDF, se puede desplegar sobre un brazo no visto sin reentrenar, útil en integradores que cambian de hardware con frecuencia.
- Simulación y validación en gemelo digital: sustituir solvers iterativos lentos (PyBullet IK, 25-30 ms) por una inferencia de ~0,9 ms para acelerar barridos de espacio de trabajo.
- Generación de datasets de IK: producir configuraciones articulares a gran escala para entrenar otras políticas o validar controladores.
- Benchmarking de solvers: el repositorio incluye tablas comparativas frente a TRAC-IK, ikpy, PyBullet y DLS multistart, útil como referencia en evaluación de métodos de IK.
- Manipulación con restricciones de orientación: el modelo reporta errores de rotación de ~1e-6 grados en `ours_full`, adecuado para tareas que exigen alineación precisa del efector.

## Benchmarks y rendimiento

Resultados principales (`ours_full`, media ± desviación):

| Conjunto | pos_mm_med | pos_mm_p95 | rot_deg_med | succ_strict | succ_std | succ_loose |
|---|---|---|---|---|---|---|
| Robots vistos | 1,607e-05 | 0,0001263 | 8,932e-07 | 0,9902 | 0,9937 | 0,9946 |
| Variantes de robots vistos | 1,738e-05 | 0,0001333 | 9,25e-07 | 0,9884 | 0,9906 | 0,9924 |
| Robots no vistos | 2,98e-05 | 0,0001438 | 1,05e-06 | 0,9711 | 0,9779 | 0,9818 |
| Variantes de robots no vistos | 2,98e-05 | 0,0001568 | 1,063e-06 | 0,9728 | 0,9792 | 0,9823 |

Comparativa con baselines (succ_std y ms/query):

| Conjunto | Método | succ_std | pos_mm_med | ms/query |
|---|---|---|---|---|
| Robots vistos | ours_full | 0,9917 | 1,49e-05 | 0,9079 |
| Robots vistos | trac_ik | 0,9983 | 0,0003282 | 0,8173 |
| Robots vistos | pybullet_ik | 0,975 | 0,0001686 | 25,34 |
| Robots vistos | ikpy | 0,86 | 8,429e-05 | 42,95 |
| Robots vistos | dls_multistart_9 | 0,9625 | 2,985e-05 | 0,2572 |
| Robots no vistos | ours_full | 0,9783 | 2,98e-05 | 0,9098 |
| Robots no vistos | trac_ik | 0,9908 | 0,0004934 | 1,032 |
| Robots no vistos | pybullet_ik | 0,98 | 0,0001788 | 28,01 |
| Robots no vistos | ikpy | 0,8925 | 8,677e-05 | 47,3 |
| Robots no vistos | dls_multistart_9 | 0,9575 | 4,47e-05 | 0,2575 |

Ablaciones (fragmento disponible): en robots no vistos, `ours_net_only` obtiene succ_std ~0,47 y pos_mm_med ~4,8-5,0 mm, mientras que `ours_full` alcanza ~0,97 y ~3e-5 mm; `ours_proposals_only` cae a ~0,0008 de éxito en robots no vistos. Los datos completos de ablaciones están truncados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es de 0,5 GB, pero no se indica el número de parámetros ni la memoria de inferencia).
- GPU recomendadas: no disponibles; el modelo es PyTorch y de pequeño tamaño aparente, por lo que probablemente cabe en GPUs consumer, pero no se confirma en la información.
- Despliegue: el repositorio usa PyTorch (`model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo numérico de robótica).
- Latencia: ~0,91 ms por consulta para `ours_full`; ~0,13 ms para propuestas; ~0,26 ms para refinador (datos de la tabla de baselines).
- Throughput: no disponible explícitamente, aunque la latencia de 0,9 ms sugiere ~1.000 consultas/segundo por proceso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (robots no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| urdf-graph-ik-v2 (este) | GNN + refinador | no disponible | no aplica | succ_std 0,978, pos 2,98e-05 mm, 0,91 ms | no disponible | Hugging Face |
| TRAC-IK | Solver numérico | no aplica | no aplica | succ_std 0,991, pos 4,93e-04 mm, 1,03 ms | BSD (según proyecto original) | open source |
| PyBullet IK | Solver numérico | no aplica | no aplica | succ_std 0,98, pos 1,79e-04 mm, 28,0 ms | zlib (según proyecto original) | open source |
| ikpy | Solver numérico | no aplica | no aplica | succ_std 0,89, pos 8,68e-05 mm, 47,3 ms | Apache 2.0 (según proyecto original) | open source |

Nota: las licencias de TRAC-IK, PyBullet e ikpy se indican según sus proyectos originales y no aparecen en la información proporcionada; verifíquense antes de uso comercial.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- En robots no vistos, `ours_net_only` cae a ~47 % de éxito estricto; es imprescindible usar `ours_full` (red + refinador) para mantener el rendimiento.
- TRAC-IK supera ligeramente a `ours_full` en tasa de éxito (0,991 vs 0,978 en robots no vistos) con latencia similar (1,03 vs 0,91 ms); el modelo no domina de forma absoluta a los solvers clásicos.
- La precisión reportada (1e-5 mm) parece proceder de métricas sobre datos sintéticos o de refinamiento; conviene validar en hardware real antes de producción.
- No se especifican sesgos, idiomas ni riesgos de alucinación por tratarse de un modelo numérico.
- La información de ablaciones está truncada, por lo que no se pueden extraer conclusiones completas sobre la contribución de cada componente.
- No se indica el número de parámetros ni la VRAM necesaria, lo que dificulta dimensionar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/iFaz/urdf-graph-ik-v2-journal
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
