# ML4CO/ML4MILP-Bench

## Resumen
ML4MILP-Bench es un conjunto de 32 modelos preentrenados (ocho algoritmos de aprendizaje distintos, un checkpoint por cada una de las cuatro tareas) para resolver problemas de programación lineal entera mixta (MILP) mediante heurísticas primales neuronales. Lo publica el grupo ML4CO en colaboración con Thinklab-SJTU, y el trabajo asociado ("Unify ML4MILP: Disentangle, Recombine, and Reevaluate to Benchmark Neural Primal Heuristics with Solver-Backed Search") fue aceptado en ICLR 2027.

Los modelos representan un MILP como un grafo bipartito variable-restricción sobre el que aprenden a puntuar variables; después un módulo enforcer construye una asignación y un refiner mejora la solución factible. Cada learner tiene checkpoints específicos para las tareas set covering (SC), maximum independent set (MIS), combinatorial auction (CA) y capacitated facility location (CFL), lo que permite comparar predicciones variable a variable o emparejarlas con el mismo solver para medir cómo cambia la búsqueda.

Su relevancia radica en la unificación de ocho learners heterogéneos (supervisados, refuerzo, generativos con difusión, GBDT sobre embeddings) bajo un mismo protocolo de evaluación con métrica FQS que premia simultáneamente factibilidad y brecha de objetivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo bipartito variable-restricción con learner, enforcer y refiner; siete learners con redes neuronales (checkpoint Lightning) y uno con encoder neuronal + cabeza GBDT |
| Parametros totales | no disponible (varía por learner; no se publica recuento en la información ofrecida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el tamaño de instancia lo define el grafo de cada MILP) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelos para optimización, no para texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ckpt` (Lightning checkpoint) para 7 learners; `.pkl` (scikit-learn 1.8.0) para OPTFM |
| Numero de checkpoints | 32 (8 learners × 4 tareas: `_sc`, `_mis`, `_ca`, `_cfl`) |
| Tamano del repositorio | 0,2 GB |
| Frameworks | PyTorch Lightning (inferencia por defecto en CUDA, con opción `DEVICE = "cpu"`) |

## Arquitectura y entrenamiento
El framework unifica la representación del MILP como grafo bipartito entre variables y restricciones. Un learner asigna puntuaciones a las variables (cada uno entrenado con su propia familia de algoritmos: Base-SL, PS-SL, ConPaS, CoCo-MILP, OPTFM, DiffILO, DDIM y FMIP). A continuación, un enforcer transforma esas puntuaciones en una asignación entera factible y un refiner la mejora localmente. Los ocho learners son comparables bajo el mismo contrato de entrada/salida, lo que permite evaluaciones controladas.

Detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se especifican en la información disponible. Se menciona que cada learner se entrena por tarea (SC, MIS, CA y CFL) y que hay checkpoints independientes por tarea. OPTFM se distingue por usar un encoder neuronal cuya salida alimenta una cabeza de árboles potenciados por gradiente, necesitando scikit-learn 1.8.0 para cargar los `.pkl`.

## Capacidades
- Predicción de variable values para instancias MILP mediante heurísticas primales neuronales.
- Generación de soluciones factibles a través del módulo enforcer y su refino posterior.
- Cuatro tareas de optimización combinatoria: set covering, maximum independent set, combinatorial auction y capacitated facility location.
- Evaluación controlada mediante la métrica FQS (feasible quality score), que combina fracción de instancias factibles y brecha de objetivo.
- Compatibilidad con solver-backed search: los modelos se pueden emparejar con un solver para medir cómo cambia la búsqueda.
- Dos modos de extracción de solución: rounding y sampling.
- Inferencia en CUDA (por defecto) o CPU (cambiando `DEVICE`).
- No está orientado a texto: no tiene capacidades de generación lingüística, tool calling ni agentes conversacionales.

## Casos de uso
- Benchmark reproducido de heurísticas primales: comparar los 32 checkpoints sobre las 100 instancias de test por tarea usando el mismo protocolo y métrica FQS, lo que permite evaluar learners sin confundir efecto del solver y efecto del learner.
- Selección de learner por tarea en producción: consultar los mejores checkpoints publicados (por ejemplo, DDIM con sampling alcanza 96,35 % FQS en CA) y elegir el modelo adecuado para cada instancia MILP antes de integrarlo en un solver.
- Investigación en optimización combinatoria: usar el repositorio como base para entrenar nuevos learners sobre las cuatro tareas y comparar sus predicciones con los 8 baselines ya publicados.
- Emparejamiento con solvers (SCIP, Gurobi, HiGHS) para medir el impacto de las heurísticas aprendidas en el tiempo de búsqueda; el release está diseñado explícitamente para pairwise solver-backed evaluation.
- Aplicaciones logísticas y de subastas: los checkpoints `_cfl` y `_ca` sirven para instancias reales de localización de instalaciones y subastas combinatorias, aunque con la cautela de que las métricas publicadas son sobre el split de test.
- Educación y formación: el framework proporciona una implementación de referencia con script de evaluación (`test_scripts/sl/test_sl_ca_raw.py`) útil para ilustrar cómo integrar heurísticas neuronales en un solver MILP.
- Experimentación con OPTFM: usar el learner basado en encoder + GBDT como baseline tabular dentro del mismo protocolo para comparar con arquitecturas puramente neuronales.

## Benchmarks y rendimiento
Se publican resultados de FQS sobre 100 instancias de test por tarea, sin búsqueda respaldada por solver ni refiner. El valor más alto es mejor.

| Tarea | Mejor FQS con rounding (%) | Mejor FQS con sampling (%) |
|---|---:|---:|
| Set covering (SC) | DDIM · 74,57 | FMIP · 94,69 |
| Maximum independent set (MIS) | DDIM · 99,68 | FMIP · 99,71 |
| Combinatorial auction (CA) | DDIM · 87,43 | DDIM · 96,35 |
| Capacitated facility location (CFL) | DiffILO · 57,28 | DiffILO · 63,39 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni métricas de lenguaje, dado que el release no es un modelo lingüístico.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada; el repositorio entero pesa 0,2 GB, repartido en 32 checkpoints, lo que sugiere huellas por checkpoint pequeñas (aproximadamente 6-7 MB de media), compatibles con GPU de consumo.
- GPU recomendadas: no se indican modelos concretos; la inferencia usa CUDA por defecto, lo que apunta a GPUs NVIDIA.
- Compatibilidad con GPU de consumidor: muy probablemente sí, dado el tamaño del release y el hecho de que la evaluación por defecto es en CUDA; sin embargo, no se publica requisito oficial.
- Opciones de despliegue: no se menciona vLLM, Ollama ni TGI; el despliegue se hace mediante los scripts del repositorio GitHub, con botón de cambio a CPU (`DEVICE = "cpu"`) y uso de PyTorch Lightning.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se ha publicado una comparativa con modelos externos a la información disponible. Dentro del propio release, los ocho learners actúan como baselines mutuos y la FQS por tarea recogida en la tabla de benchmarks sirve como referencia interna.

| Modelo | Tarea | FQS (sampling, %) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| FMIP | SC | 94,69 | Apache 2.0 | Hugging Face (este repo) |
| DDIM | CA | 96,35 | Apache 2.0 | Hugging Face (este repo) |
| DDIM | MIS | 99,71 (empate con FMIP) | Apache 2.0 | Hugging Face (este repo) |
| DiffILO | CFL | 63,39 | Apache 2.0 | Hugging Face (este repo) |

No se dispone de tablas con modelos externos (por ejemplo, otras librerías como PyTorch Geometric MILP baselines) en la información proporcionada.

## Limitaciones y advertencias
- Solo se publican resultados FQS sobre 100 instancias de test por tarea; no hay datos de generalización a instancias out-of-distribution ni a otras familias MILP.
- Las métricas FQS no son directamente comparables con las de papers externos que no usen el mismo protocolo (feasible quality score con rounding/sampling y enforcer/refiner).
- Los checkpoints están entrenados por tarea; usar un checkpoint `_sc` sobre una instancia CA o CFL no es el uso previsto y probablemente dé resultados pobres.
- La evaluación con solver-backed search no está cubierta en la información disponible; el script de evaluación pública (`test_sl_ca_raw.py`) es para un único learner y una única tarea (Base-SL sobre CA).
- OPTFM requiere scikit-learn 1.8.0 exactamente para cargar los `.pkl`; versiones distintas pueden romper la carga.
- El formato `.ckpt` no es portable a runtimes no PyTorch (no hay GGUF, ONNX ni safetensors publicados en este release).
- No hay datos sobre sesgos, idiomas ni riesgos de alucinación relevantes: no es un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero no hay información sobre patentes implicadas en el framework.
- El release es muy reciente (creado el 22 de diciembre de 2026) y con 0 descargas y 0 likes, por lo que el ecosistema de terceros y los tutoriales son previsiblemente escasos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ML4CO/ML4MILP-Bench
- Dataset asociado: https://huggingface.co/datasets/ML4CO/ML4MILP-Bench
- Código en GitHub: https://github.com/Thinklab-SJTU/ML4MILP-Bench
- Paper (OpenReview forum): https://openreview.net/forum?id=sksqZDvupj
- Paper (PDF): https://openreview.net/pdf?id=sksqZDvupj
- Figura de resultados (learner FQS): https://github.com/Thinklab-SJTU/ML4MILP-Bench/blob/2b415edcb41ca62fda175607984141b55a0d419d/assets/learner_fqs.png
- Figura del framework: https://raw.githubusercontent.com/Thinklab-SJTU/ML4MILP-Bench/2b415edcb41ca62fda175607984141b55a0d419d/assets/fig1_framework.png
- Script de evaluación Base-SL/CA con rounding: https://github.com/Thinklab-SJTU/ML4MILP-Bench/blob/main/test_scripts/sl/test_sl_ca_raw.py
