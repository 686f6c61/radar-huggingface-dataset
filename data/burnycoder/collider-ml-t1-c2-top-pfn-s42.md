# BurnyCoder/collider-ml-t1-c2-top-pfn-s42

## Resumen

C2 (prior, adapted here) es una implementación local de una Particle Flow Network (PFN) para etiquetado de jets (jet tagging) en física de altas energías, publicada por Libor "Burny" Burian (Hypercurious Lab) bajo el identificador `BurnyCoder/collider-ml-t1-c2-top-pfn-s42`. El modelo clasifica jets del Top Tagging Reference Dataset en dos clases: QCD (etiqueta 0) y top hadrónico (etiqueta 1), a partir de las componentes de cuatro-momento de hasta 128 partículas constituyentes por jet.

Se trata de un modelo pequeño (57.130 parámetros, todos entrenables) pensado como línea base dentro de un estudio de simulación que compara arquitecturas de redes neuronales aplicadas a datos de colisionador. No es un modelo de lenguaje ni un modelo generativo: es un clasificador binario de jets con arquitectura de red por partículas, suma enmascarada y red a nivel de jet.

Su relevancia es metodológica: sirve como referencia reproducible para comparar variantes arquitectónicas (como los modelos B1, B2 y M2v3 del mismo estudio) sobre una tarea estándar de física experimental, con métricas de clasificación (accuracy, AUC, NLL, R50, R30, Brier, ECE) y análisis de solapamiento entre particiones del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Particle Flow Network (PFN): red por partícula, suma enmascarada y red a nivel de jet |
| Parametros totales | 57.130 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación; entrada de hasta 128 partículas por jet) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio de Hugging Face ocupa 0.0 GB; no se indica el formato de los pesos) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de Particle Flow Network descrito por Komiske, Metodiev y Thaler (arXiv:1810.05165): una red neuronal por partícula con anchuras [100, 100, 128], seguida de una suma enmascarada sobre las partículas del jet y una red de lectura (readout) con anchuras [100, 100, 100]. La entrada deriva de los cuatro-momentos de las partículas constituyentes, con un máximo de 128 partículas por jet. El modelo tiene 57.130 parámetros, todos entrenables.

El entrenamiento usó entropía cruzada en FP32 con semilla 42, optimizador AdamW con tasa de aprendizaje 0.001 y decaimiento 0.0001, microbatch de 256 × 1 lotes acumulados, calentamiento lineal durante 1.000 actualizaciones y planificación coseno prevista para 30.000 pasos. La validación se realizó cada 3.000 pasos sobre los primeros 102.400 jets de validación, seleccionando el checkpoint con mayor AUC de validación registrado (paso 30.000). El checkpoint seleccionado obtuvo 0,970768 de AUC en la validación completa. El tiempo de entrenamiento registrado fue de 695,44 s (0,193 h) con una asignación máxima de memoria de 0,099 GiB.

## Capacidades

- Clasificación binaria de jets: distingue QCD (etiqueta 0) de top hadrónico (etiqueta 1) a partir de las componentes de cuatro-momento de hasta 128 partículas.
- Procesamiento de conjuntos de tamaño variable mediante suma enmascarada, lo que permite manejar jets con distinto número de constituyentes.
- Inferencia rápida y ligera: el modelo cabe en memoria trivial (asignación máxima de 0,099 GiB durante el entrenamiento) y se ejecuta en PyTorch.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo: es exclusivamente un clasificador de física de partículas.
- No se documentan capacidades especiales adicionales (modo de razonamiento, audio, etc.).

## Casos de uso

- Etiquetado de jets en análisis de física de colisionador: el modelo clasifica jets como QCD o top hadrónico usando las componentes de cuatro-momento de las partículas constituyentes, con hasta 128 partículas por jet, lo que lo hace adecuado para estudios de selección de eventos en simulaciones y datasets de física de altas energías.
- Línea base reproducible para comparación de arquitecturas: al ser un modelo pequeño (57.130 parámetros) con receta de entrenamiento documentada (semilla 42, AdamW, 30.000 pasos), sirve como referencia para medir el efecto de cambios arquitectónicos en la misma tarea, como hacen las comparaciones con B1, B2 y M2v3 del mismo estudio.
- Validación de pipelines de datos de física: el modelo permite verificar el preprocesado de cuatro-momentos, el enmascarado de partículas y las particiones de entrenamiento/validación/test del Top Tagging Reference Dataset, ya que el estudio documenta solapamientos entre particiones y controles con etiquetas barajadas.
- Experimentación docente o de investigación con redes de conjuntos: su arquitectura (red por partícula + suma enmascarada + readout) es un ejemplo didáctico de redes invariantes a permutaciones aplicadas a datos de detector, con un coste computacional mínimo (0,193 h de entrenamiento).
- Análisis de calibración de probabilidades: el modelo reporta métricas de calibración (ECE, ECE(T), Brier) además de accuracy y AUC, lo que permite estudiar la fiabilidad de las probabilidades predichas en clasificación binaria de jets.
- Evaluación de sensibilidad a solapamiento de datos: el estudio cuantifica el efecto de excluir jets de test que coinciden con entrenamiento (4.727 de 404.000) y de filtrar coincidencias con validación, lo que convierte al modelo en una herramienta para auditar la integridad de particiones en datasets de física.

## Benchmarks y rendimiento

Resultados en el conjunto de test completo del Top Tagging (404.000 jets), comparados con M2v3 del mismo estudio. Las diferencias se calculan restando el modelo de la derecha al de la izquierda; los intervalos son rangos pareados al 95 % con 2.000 remuestras bootstrap.

| Métrica | M2v3 (ours) | C2 (prior, adapted here) | Izquierda − derecha | Rango pareado 95 % |
|---|---:|---:|---:|---:|
| Accuracy ↑ | 94,295 % | 91,698 % | +2,597 pp | [+2,526 pp, +2,672 pp] |
| AUC ↑ | 0,987298 | 0,971725 | +0,015573 | [+0,015255, +0,015904] |
| NLL ↓ | 0,142859 | 0,204104 | −0,061244 | [−0,062341, −0,060123] |
| NLL(T) ↓ | 0,141886 | 0,204073 | −0,062187 | [−0,063213, −0,061135] |
| R50 ↑ | 573,62 | 94,80 | +478,82 | [+421,60, +543,73] |
| R30 ↑ | 2347,84 | 302,72 | +2045,12 | [+1640,82, +2671,96] |
| Brier ↓ | 0,042175 | 0,061356 | −0,019180 | [−0,019527, −0,018816] |
| ECE ↓ | 0,007588 | 0,001463 | +0,006125 | [+0,005205, +0,006512] |
| ECE(T) ↓ | 0,001435 | 0,001336 | +0,000099 | [−0,000828, +0,000887] |
| Tiempo ↓ | 6,573 h | 0,193 h | +6,380 h | — |

Resultados de C2 en test según el filtrado de coincidencias con entrenamiento y validación:

| Métrica | Full | Full IC 95 % | Exclude train | Filtered | Filtered IC 95 % |
|---|---:|---:|---:|---:|---:|
| Accuracy | 0,916978 | [0,916126, 0,917819] | 0,916979 | 0,916951 | — |
| AUC | 0,971725 | [0,971265, 0,972182] | 0,971725 | 0,971697 | — |
| NLL | 0,204104 | [0,202506, 0,205789] | 0,204081 | 0,204172 | — |
| NLL(T) | 0,204073 | [0,202504, 0,205724] | 0,204051 | 0,204140 | — |
| R50 | 94,80 | [90,83, 99,12] | 94,61 | 94,51 | — |
| R30 | 302,72 | [280,83, ...] | no disponible | no disponible | — |

Nota: el modelo card indica que su implementación local obtuvo menor accuracy y AUC de test y mayor log loss que B1 (prior) y B2 (prior, widened here), aunque los valores numéricos de esas comparaciones no se incluyen en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el entrenamiento registró una asignación máxima de 0,099 GiB (unos 101 MiB) con 57.130 parámetros en FP32.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA es suficiente, e incluso una CPU puede ejecutar la inferencia dado el tamaño del modelo.
- Cabe en cualquier GPU de consumo (por ejemplo, RTX 4090, RTX 3060 o inferiores) y en CPU.
- Opciones de despliegue: el modelo está implementado en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de este tipo).
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (695,44 s, 0,193 h) y la asignación máxima de memoria (0,099 GiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Accuracy (test) | AUC (test) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| C2 (prior, adapted here) | 57.130 | Clasificación QCD vs top | 91,698 % | 0,971725 | MIT | Hugging Face |
| M2v3 (ours) | no disponible | Clasificación QCD vs top | 94,295 % | 0,987298 | no disponible | mismo estudio |
| B1 (prior) | no disponible | Clasificación QCD vs top | superior a C2 según el model card (sin cifras) | superior a C2 según el model card (sin cifras) | no disponible | mismo estudio |
| B2 (prior, widened here) | no disponible | Clasificación QCD vs top | superior a C2 según el model card (sin cifras) | superior a C2 según el model card (sin cifras) | no disponible | mismo estudio |
| L-GATr-slim (Petitjean et al.) | no disponible | Clasificación QCD vs top | no disponible | no disponible | no disponible | arXiv:2512.17011 |

## Limitaciones y advertencias

- El model card advierte explícitamente de que esta implementación local obtuvo menor accuracy y AUC de test y mayor log loss que B1 (prior) y B2 (prior, widened here), y que no es una cota inferior ni una reproducción exacta del PFN publicado.
- Los resultados exploratorios proceden de un único checkpoint seleccionado; no se ha confirmado ningún efecto arquitectónico, sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre particiones de Top y falló un control con etiquetas barajadas; estas advertencias están documentadas en el model card.
- Solapamiento de datos: de 404.000 jets de test, 4.727 coinciden con entradas de entrenamiento; el filtrado adicional de coincidencias con validación deja 396.909 jets, pero el filtrado no puede revertir el entrenamiento original ni la selección de checkpoint.
- El modelo solo clasifica jets QCD frente a top hadrónico en el Top Tagging Reference Dataset; no es un modelo de lenguaje y no tiene capacidades de generación, razonamiento, código, visión ni multilingüismo.
- No se documentan sesgos conocidos más allá de los derivados del dataset y de las limitaciones estadísticas del estudio.
- Licencia MIT: permite uso comercial, pero el model card no ofrece garantías sobre el rendimiento en producción ni sobre la validez física de las predicciones.
- El repositorio de Hugging Face ocupa 0.0 GB y no se indica el formato de los pesos, por lo que la disponibilidad de artefactos descargables no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-c2-top-pfn-s42
- Colección del estudio: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Repositorio GitHub (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Documentación de datasets: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Documentación de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones pareadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Solapamiento de fuentes Top: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Paper de L-GATr-slim (Petitjean et al.): https://arxiv.org/abs/2512.17011
- Paper del Particle Flow Network (Komiske, Metodiev, Thaler): https://arxiv.org/abs/1810.05165
