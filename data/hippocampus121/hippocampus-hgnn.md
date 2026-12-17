# Hippocampus121/hippocampus-hgnn

## Resumen

hippocampus-hgnn es el repositorio de implementación oficial del artículo *A Hippocampus for a Driving Network: Brain-Faithful Memory as an Additional Input to a Hypergraph Planner* (en revisión), desarrollado por el usuario Hippocampus121. No es un modelo de lenguaje generativo, sino un sistema de planificación end-to-end para conducción autónoma que combina una red neuronal de hipergrafos (HGNN) con un módulo de memoria inspirado en el hipocampo biológico. El sistema procesa la cámara frontal de NAVSIM para producir registros por fotograma (detección, profundidad, seguimiento, apariencia y mapa) y los utiliza para construir celdas, conexiones y fuerzas de memoria que se inyectan como entrada adicional al planificador.

La relevancia del trabajo reside en que la memoria hipocampal se construye fotograma a fotograma y sigue aprendiendo durante la evaluación (incluso en el conjunto de test), lo que mejora de forma medible la métrica PDMS de NAVSIM: 85,91 en el mejor checkpoint frente a 84,41 del planificador HGNN sin memoria. El repositorio ocupa 10,0 GB e incluye el pipeline de percepción, la preparación de datos, el módulo de memoria, el planificador, la evaluación y los pesos entrenados. La licencia es "all-rights-reserved", lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de hipergrafos (HGNN) como planificador, con módulo de memoria hipocampal adicional (celdas, secuencia theta, conexiones CA3, actualización CA1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre secuencias de fotogramas de conducción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / all-rights-reserved |
| Formato de pesos | no disponible (el repositorio indica que los pesos entrenados se descargan desde weights/, sin detallar el formato) |

## Arquitectura y entrenamiento

El sistema se compone de dos bloques principales. El primero es un pipeline de percepción que transforma la cámara frontal de NAVSIM en registros por fotograma con detección de objetos, profundidad, seguimiento, apariencia y mapa. El segundo es el planificador HGNN, una red de hipergrafos que recibe esos registros y produce la trayectoria de conducción. Entre ambos se sitúa el módulo de memoria ("hipocampo", con nombre interno `M1` en el código), que construye celdas, conexiones y fuerzas a partir de los registros fotograma a fotograma, implementa una secuencia theta, conexiones CA3 y una actualización CA1, y sigue aprendiendo durante el conjunto de test.

El entrenamiento compara dos sistemas con idénticos datos, orden de lotes, pesos iniciales de las partes compartidas, calendario y función de pérdida; la única diferencia es la entrada del hipocampo. El sistema HGNN + hipocampo se entrenó hasta el paso 305.829, con el mejor checkpoint en el paso 260.521. El repositorio incluye ablaciones sobre cómo se conecta el hipocampo (leído solo por el coche, o por el coche y el decodificador) y los ficheros de puntuación de cada checkpoint evaluado. Los entrenamientos se realizaron en una GPU de 24 GB con tamaño de lote 32; el hipocampo y el scorer de NAVSIM se ejecutan en CPU con hasta 40 procesos.

## Capacidades

- Planificación end-to-end de trayectorias de conducción autónoma sobre el benchmark NAVSIM (navtest, métrica PDMS v1).
- Percepción a partir de cámara frontal: detección, profundidad, seguimiento, apariencia y mapa por fotograma.
- Memoria asociativa inspirada en el hipocampo con celdas, conexiones CA3 y actualización CA1, con aprendizaje continuo durante la evaluación.
- Integración de la memoria como entrada adicional a un planificador de hipergrafos (HGNN).
- Evaluación reproducible con el scorer oficial de NAVSIM y ficheros de puntuación por checkpoint.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en planificación end-to-end para conducción autónoma: el repositorio permite reproducir los resultados del artículo sobre NAVSIM navtest, incluyendo la comparación entre HGNN solo y HGNN con hipocampo, gracias a los scripts de percepción, preparación de datos, entrenamiento y evaluación incluidos.
- Estudio de memoria inspirada en el cerebro en sistemas de conducción: el módulo hipocampal (celdas, secuencia theta, CA3, CA1) se puede analizar y ablacionar de forma aislada, ya que el repositorio incluye las ablaciones sobre cómo se conecta la memoria al planificador.
- Evaluación reproducible de checkpoints: los ficheros de puntuación de cada checkpoint de cada ejecución están en `evaluation/scores/` y se reproducen con `python evaluation/all_runs_scores.py evaluation/scores`, lo que facilita auditorías de resultados.
- Desarrollo de pipelines de percepción para NAVSIM: el directorio `perception/` convierte la cámara frontal en registros por fotograma (detección, profundidad, seguimiento, apariencia, mapa) que pueden reutilizarse en otros experimentos de planificación.
- Aprendizaje continuo en test: el hipocampo sigue aprendiendo durante la evaluación, lo que permite estudiar adaptación en línea en escenarios de conducción sin reentrenar el planificador.
- Base para extensiones de planificación con memoria asociativa: el código del planificador HGNN y su entrenamiento (HGNN solo, HGNN + hipocampo y ablaciones) sirve como punto de partida para probar otras formas de inyectar memoria en planificadores de conducción.

## Benchmarks y rendimiento

Resultados en NAVSIM navtest (v1 PDMS), puntuados con el scorer oficial de NAVSIM. Ambos sistemas se entrenaron de forma idéntica; la única diferencia es la entrada del hipocampo. "Best" es el mejor checkpoint puntuado; "mean" es la media sobre los once checkpoints puntuados desde el paso 237.867 hasta el 305.829.

| Sistema | NC | DAC | TTC | Comf. | EP | PDMS best | PDMS mean |
|---|---|---|---|---|---|---|---|
| HGNN solo (paso 305.829) | 96.92 | 94.90 | 91.70 | 99.99 | 78.69 | 84.41 | 83.97 |
| HGNN + hipocampo (paso 260.521) | 97.39 | 95.69 | 92.80 | 100.0 | 79.95 | 85.91 | 85.49 |

NC: sin colisión imputable; DAC: cumplimiento de área transitable; TTC: tiempo hasta colisión; Comf.: confort; EP: progreso del ego. Las subpuntuaciones corresponden al mejor checkpoint.

Ablaciones sobre cómo se conecta el hipocampo (PDMS best / mean): el hipocampo leído solo por el coche obtiene 84,45 / 84,06; leído por el coche y el decodificador obtiene 84,53 / 84,06.

## Requisitos de hardware

- Entrenamiento y generación de envíos de navtest: una GPU con 24 GB de memoria y tamaño de lote 32 (configuración usada en los experimentos del artículo). La memoria exacta necesaria no se midió, por lo que una GPU menor podría funcionar.
- El hipocampo y el scorer de NAVSIM se ejecutan en CPU; los scripts usan hasta 40 procesos.
- No se detallan GPU concretas recomendadas (A100, H100, RTX 4090, etc.) ni latencia o throughput estimados.
- Despliegue: el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI; la ejecución se realiza mediante los scripts del propio repositorio sobre Linux, con el devkit de NAVSIM v1, el devkit de nuPlan y los datos OpenScene/NAVSIM (navtrain y navtest).
- El repositorio ocupa 10,0 GB; los pesos entrenados se descargan desde el directorio `weights/`.

## Comparativa con modelos similares

| Sistema | Memoria hipocampal | PDMS best | PDMS mean | Licencia |
|---|---|---|---|---|
| HGNN solo (run4) | No | 84.41 | 83.97 | all-rights-reserved |
| HGNN + hipocampo (run_m1s) | Sí | 85.91 | 85.49 | all-rights-reserved |
| HGNN + hipocampo (solo coche, ablación) | Sí | 84.45 | 84.06 | all-rights-reserved |
| HGNN + hipocampo (coche y decodificador, ablación) | Sí | 84.53 | 84.06 | all-rights-reserved |

No se dispone de comparación con otros planificadores externos de NAVSIM en la información proporcionada.

## Limitaciones y advertencias

- Licencia "all-rights-reserved": no se permite el uso comercial sin autorización expresa del autor.
- El artículo está en revisión; los resultados deben considerarse preliminares hasta su publicación.
- El sistema depende de los datos y el devkit de NAVSIM/nuPlan, sujetos a la licencia de NAVSIM; el repositorio no incluye datos de conducción.
- El hipocampo sigue aprendiendo durante el conjunto de test, lo que implica que la evaluación no es estrictamente estática y debe interpretarse con cautela.
- No se han publicado datos sobre sesgos, riesgo de alucinación (no es un modelo generativo de lenguaje), limitaciones de idioma ni parámetros totales del modelo.
- La memoria necesaria para el entrenamiento no se midió; el requisito de 24 GB de GPU es el observado, no un mínimo garantizado.
- No hay información sobre latencia, throughput ni formatos de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Hippocampus121/hippocampus-hgnn
- Licencia: https://huggingface.co/Hippocampus121/hippocampus-hgnn/blob/main/LICENSE
- Directorios del repositorio: `perception/`, `data_preparation/`, `hippocampus/`, `planner/`, `evaluation/`, `weights/` (cada uno con su propio README)
- Ficheros de puntuación: `evaluation/scores/`
- Script de reproducción de puntuaciones: `python evaluation/all_runs_scores.py evaluation/scores`
- Configuración del entorno: `requirements.txt`, `requirements_frozen.txt`, `navsim_commit.txt`
- Script de preparación del espacio de trabajo: `setup_workspace.sh`
