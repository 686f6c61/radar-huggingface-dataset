# jibaoyuan/GraRe-Models

## Resumen

GraRe-Models es el repositorio oficial de pesos del proyecto GraRe (Grasp Candidate Re-Ranking), un conjunto de nueve checkpoints preentrenados destinados a reordenar candidatos de agarre (grasp re-ranking) generados por cinco detectores 6-DoF congelados. El desarrollo corre a cargo de Jibao Yuan, Yuhui Zhao, Yinzhen Lv, Chao Xu, Shun Li, Chenxi Deng y Shaofei Chen, en el marco de un articulo arXiv (2608.00946, clase cs.RO). El problema que resuelve es concreto: los detectores de agarre existentes producen listas de candidatos con puntuaciones ruidosas, y GraRe aprende a reordenarlas para que el agarre finalmente ejecutado por el robot sea el mejor de la lista.

El repositorio se publica con fecha de agosto de 2026 y contiene 0,9 GB de pesos en PyTorch (`best.pt`), junto con historiales de entrenamiento, resumenes y resultados de evaluacion por escena sobre el dataset GraspNet-1Billion. No es un modelo de lenguaje, sino un modulo de vision 3D para robotica de manipulacion: los checkpoints se asocian a pares detector-camara (RealSense y Kinect) y se integran en un pipeline de inferencia especifico documentado en el repositorio de GitHub del proyecto.

Su relevancia radica en que actua como capa de mejora agnostica al detector: los cinco detectores (GraspNet-Baseline, Scale-Balanced-Grasp, EconomicGrasp, HGGD y RNGNet) permanecen congelados y GraRe solo aprende el re-ranking, con pesos de fusion lambda que varian entre 0,5 y 1,0 segun el caso. Para equipos que ya despliegan un detector 6-DoF en produccion, esto ofrece una mejora incremental sin reentrenar la red de deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modulo de re-ranking de candidatos de agarre sobre detectores 6-DoF congelados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tarea de vision 3D, no aplica contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |
| Tamano del repositorio | 0,9 GB |
| Numero de checkpoints | 9 |
| Entrada / dataset de referencia | GraspNet-1Billion |
| Camaras soportadas | RealSense, Kinect |
| Detectores de base | GraspNet-Baseline, Scale-Balanced-Grasp, EconomicGrasp, HGGD, RNGNet |
| Peso de fusion (lambda) | 1.0 (GraspNet-Baseline), 0.8 (SBG, EconomicGrasp, HGGD), 0.5 (RNGNet) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modulo de re-ranking: no se especifica si usa un transformer, una red de grafos o un MLP sobre caracteristicas de agarre, ni el numero de parametros. Lo que si se documenta es su punto de integracion: los detectores 6-DoF se mantienen congelados y GraRe actua como segunda etapa que reordena los candidatos producidos por el detector. Existen nueve checkpoints, uno por combinacion detector-camara; Scale-Balanced-Grasp solo tiene variante RealSense, mientras que los otros cuatro detectores tienen variantes RealSense y Kinect.

El entrenamiento y la evaluacion se realizan sobre GraspNet-1Billion, con resultados por escena almacenados en `evaluation/<detector>_<camera>/per_scene_raw.json` y ficheros `history.json` y `summary.json` por checkpoint. No se indican en la informacion disponible el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modulo; todo ello requiere consultar el paper arXiv 2608.00946.

## Capacidades

- Re-ranking de candidatos de agarre 6-DoF generados por detectores congelados sobre GraspNet-1Billion.
- Compatibilidad con cinco detectores de referencia: GraspNet-Baseline, Scale-Balanced-Grasp, EconomicGrasp, HGGD y RNGNet.
- Soporte para dos configuraciones de camara: RealSense y Kinect.
- Integracion en pipeline de evaluacion con resultados por escena (`per_scene_raw.json`).
- Herramientas de linea de comandos documentadas: `grare-fetch` para descargar checkpoints y `grare-run` con ficheros YAML de configuracion.
- Capacidad de reanudar el pipeline desde la etapa de re-ranking (`--start-from rerank`).
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes, vision generica ni multilingues: el modelo es especifico de robotica.

## Casos de uso

- Manipulacion robotica con GraspNet-Baseline: reordenar los candidatos del detector base antes de ejecutar el agarre, usando el checkpoint `gn_realsense` o `gn_kinect` con lambda=1.0 para obtener la lista final sin modificar el detector.
- Despliegue con camaras de bajo coste: usar los checkpoints Kinect (`eg_kinect`, `hggd_kinect`, `rngnet_kinect`) para pipelines que trabajan con sensores Kinect, donde la calidad del candidato inicial es menor y el re-ranking aporta mas valor.
- Mejora de detectores economicos en produccion: combinar EconomicGrasp (lambda=0.8) con GraRe para reducir falsos positivos en agarres sin reentrenar la red de deteccion.
- Evaluacion comparativa de detectores: emplear los ficheros `per_scene_raw.json` para analizar el rendimiento por escena de cada detector antes y despues del re-ranking en experimentos de laboratorio.
- Integracion en pipelines ROS/robotica: invocar `grare-run` desde el nodo de planificacion de agarres para seleccionar el mejor candidato en cada ciclo de percepcion.
- Investigacion sobre grasp ranking: usar los nueve checkpoints y el dataset GraRe-Datasets como linea base reproducible para comparar nuevos metodos de re-ranking.
- Prototipado academico: validar rapidamente si el re-ranking mejora un detector dado antes de invertir en datos propios de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluacion sobre GraspNet-1Billion estan en los ficheros `per_scene_raw.json` del repositorio y en el paper arXiv 2608.00946, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio completo ocupa 0,9 GB, pero el tamano de cada checkpoint individual no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada. La evaluacion sobre GraspNet-1Billion con detectores 6-DoF suele requerir GPU con CUDA; se recomienda consultar el README de GitHub del proyecto.
- Cabe en GPU de consumo: no disponible, aunque el tamano total del repositorio (0,9 GB para nueve checkpoints) sugiere que cada checkpoint es pequeno y probablemente cabe en GPUs de consumo con memoria suficiente para el detector base.
- Opciones de despliegue: inferencia PyTorch con los scripts `grare-fetch` y `grare-run` del repositorio GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraRe-Models | Re-ranking de agarre 6-DoF | no disponible | no aplica | no disponible | Hugging Face (`jibaoyuan/GraRe-Models`) |
| GraspNet-Baseline | Detector 6-DoF | no disponible en la informacion | no aplica | no disponible en la informacion | Referencia en paper GraspNet-1Billion |
| HGGD | Detector 6-DoF | no disponible en la informacion | no aplica | no disponible en la informacion | Referencia en paper |
| RNGNet | Detector 6-DoF | no disponible en la informacion | no aplica | no disponible en la informacion | Referencia en paper |

No se dispone de otros modelos de re-ranking de agarre comparables en la informacion proporcionada; la comparativa detallada con detectores base debe extraerse del paper arXiv 2608.00946.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos especificos del modulo ni del dataset GraspNet-1Billion en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido textual, pero si existe riesgo de reordenar mal candidatos cuando la distribucion de objetos o de camaras difiere de GraspNet-1Billion.
- Limitaciones de contexto o idioma: el modelo no es linguistico; sus entradas son nubes de puntos y candidatos de agarre. La generalizacion fuera de RealSense y Kinect no esta documentada.
- Restricciones de licencia: la licencia no esta indicada en la informacion disponible, por lo que no se puede asumir uso comercial sin verificarla en el repositorio o en el paper.
- Caveats para produccion: significa un riesgo anade una dependencia adicional al pipeline de agarre (detector congelado + modulo GraRe + dependencias del repositorio GitHub); la compatibilidad con otros detectores no listados no esta documentada; no se informan latencias ni throughput en tiempo real.
- El proyecto es reciente (creado en agosto de 2026) y con pocas descargas (0) y likes (1) en el momento de la consulta, por lo que la madurez comunitaria es baja.

## Enlaces

- Hugging Face: https://huggingface.co/jibaoyuan/GraRe-Models
- Paper: https://arxiv.org/abs/2608.00946
- Project page: https://minakanmi-yuki.github.io/GraRe/
- GitHub: https://github.com/Minakanmi-Yuki/GraRe
- Dataset: https://huggingface.co/datasets/jibaoyuan/GraRe-Datasets
- Video demo: https://youtu.be/aIWcI7FvMZw
