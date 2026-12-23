# BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42

## Resumen

M2v2 (denominado en el repositorio como "collider-ml-t1-m2-c2-top-muon-s42") es un modelo de clasificación binaria de jets de partículas para física de altas energías, desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un estudio de simulación sobre arquitecturas Lorentz-equivariantes. La tarea concreta es el etiquetado de jets ("jet tagging") sobre el Top Tagging Reference Dataset: distinguir jets de QCD (clase 0) de jets de top hadrónico (clase 1) a partir de los cuadrimomentos de las partículas constituyentes, con un máximo de 128 partículas por jet.

El modelo es una red neuronal en PyTorch de 2.327.284 parámetros totales (2.310.900 entrenables), con 12 bloques, 8 cabezas de atención y 32 canales vectoriales más 96 canales escalares. Incorpora acoplamiento escalar-vectorial y un sesgo de pares en el sistema de reposo, además de un "hard pair floor" en las características de pares. Se entrenó en FP32 con entropía cruzada, semilla 42 y el optimizador SplitBlockMuon.

Su relevancia radica en que forma parte de una comparación controlada frente a L-GATr-slim (Petitjean et al., arXiv:2512.17011) y frente a variantes propias (B1, B2), con intervalos de confianza por bootstrap pareado y análisis explícito de fugas de datos entre particiones. El autor advierte que los resultados son exploratorios y que no se ha confirmado ningún efecto arquitectónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal Lorentz-equivariante con 12 bloques de atención, 8 cabezas, 32 canales vectoriales y 96 escalares, con acoplamiento escalar-vectorial (GLU) y sesgo de pares en sistema de reposo |
| Parametros totales | 2.327.284 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de hasta 128 partículas por jet |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | No disponible (modelo de clasificación numérica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 0.0 GB; pesos en PyTorch según los tags) |

## Arquitectura y entrenamiento

La arquitectura es una red Lorentz-equivariante de tipo transformer con atención sobre las partículas constituyentes del jet, representadas mediante cuadrimomentos. Cada bloque combina atención con 8 cabezas y canales escalares (96) y vectoriales (32), con acoplamiento escalar-vectorial (GLU acoplado) y un sesgo de pares calculado en el sistema de reposo. La equivariancia se refiere a la acción conjunta prevista sobre las partículas retenidas y los vectores de referencia; el autor señala que la precisión finita, la selección de partículas y las referencias fijas limitan la simetría real.

El entrenamiento usó entropía cruzada en FP32 con semilla 42, optimizador SplitBlockMuon con tasa 0.0005 y decaimiento 0.01, más AdamW auxiliar con tasa 0.0003 y decaimiento 0.01. Microbatch de 32 con 4 acumulaciones. Calentamiento lineal durante 1.000 actualizaciones y planificación coseno prevista para 200.000 pasos. Validación cada 5.000 pasos sobre los primeros 64.000 jets de validación; el mejor AUC registrado se seleccionó en el paso 75.000 y el último guardado fue el 100.000. Tiempo de entrenamiento registrado: 22.015,42 s (6,115 h) con asignación máxima de 2,246 GiB. El checkpoint seleccionado obtuvo 0,986262 de AUC en validación completa. El autor advierte que la pérdida de validación final fue mayor que valores anteriores y que el mejor checkpoint precede al último estado guardado.

## Capacidades

- Clasificación binaria de jets (QCD frente a top hadrónico) a partir de cuadrimomentos de constituyentes.
- Procesamiento de hasta 128 partículas por jet.
- Equivariancia Lorentz aproximada bajo la acción conjunta sobre partículas y vectores de referencia.
- Inferencia en PyTorch en FP32.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Etiquetado de jets en estudios de simulación de física de colisionadores: el modelo clasifica jets del Top Tagging Reference Dataset con AUC de 0,986742 en el conjunto de test completo, adecuado para experimentos de metodología en aprendizaje automático aplicado a física.
- Comparación de arquitecturas equivariantes: sirve como punto de referencia ("M2v2, earlier") frente a L-GATr-slim y variantes B1/B2 en experimentos controlados con bootstrap pareado.
- Análisis de calibración de clasificadores: sus métricas ECE (0,007747) y Brier (0,042995) permiten estudiar la fiabilidad de las probabilidades en tareas de selección de eventos.
- Investigación sobre fugas de datos en conjuntos de física: el autor documenta 4.727 jets de test que coinciden con entradas de entrenamiento sobre 404.000, útil como caso de estudio de metodología de evaluación.
- Evaluación de optimizadores alternativos: el uso de SplitBlockMuon con AdamW auxiliar permite estudiar su efecto en redes equivariantes pequeñas.
- Prototipado académico de modelos de visión por conjuntos de partículas: con 2,3 M de parámetros y 2,246 GiB de pico de memoria, es viable en una GPU de gama media para experimentos de investigación.

## Benchmarks y rendimiento

Resultados en el conjunto de test completo del Top Tagging Reference Dataset, comparados con B2 (variante previa ensanchada):

| Metrica | M2v2 (ours, earlier) | B2 (prior, widened here) | Diferencia (izq. − der.) | Rango pareado 95% | Favor |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | 94.197% | 94.168% | +0.028 pp | [-0.015 pp, +0.071 pp] | No resuelto |
| AUC ↑ | 0.986742 | 0.986720 | +0.000022 | [-0.000064, +0.000104] | No resuelto |
| NLL ↓ | 0.146988 | 0.145948 | +0.001040 | [+0.000526, +0.001552] | B2 |
| NLL(T) ↓ | 0.145119 | 0.144969 | +0.000150 | [-0.000291, +0.000589] | No resuelto |
| R50 ↑ | 487.71 | 531.35 | -43.64 | [-86.36, +1.30] | No resuelto |
| R30 ↑ | 1999.15 | 2294.48 | -295.33 | [-701.59, +56.61] | No resuelto |
| Brier ↓ | 0.042995 | 0.043110 | -0.000115 | [-0.000270, +0.000042] | No resuelto |
| ECE ↓ | 0.007747 | 0.007426 | +0.000321 | [-0.000052, +0.000791] | Descriptivo |
| ECE(T) ↓ | 0.002549 | 0.001386 | +0.001162 | [+0.000118, +0.001985] | Descriptivo |
| Tiempo ↓ | 6.115 h | 4.589 h | +1.527 h | — | Descriptivo |

Resultados de test con distintos filtrados de solapamiento con entrenamiento:

| Metrica | Full | IC 95% Full | Exclude train | Filtered | IC 95% Filtered |
|---|---:|---:|---:|---:|---:|
| Accuracy | 0.941965 | [0.941267, 0.942713] | 0.941902 | 0.941891 | [0.941163, 0.942607] |
| AUC | 0.986742 | [0.986473, 0.987016] | No disponible | No disponible | No disponible |

De 404.000 jets de test, 4.727 coinciden con entradas de entrenamiento; tras excluir coincidencias con validación y copias posteriores de test quedan 396.909 jets.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de asignación durante el entrenamiento fue de 2,246 GiB, por lo que la inferencia en FP32 debería caber holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: no disponible; por tamaño (2,3 M de parámetros) es viable en GPU de consumo como RTX 3060, RTX 4090 o superiores, así como en GPU de centro de datos (A100, H100).
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | AUC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M2v2 (ours, earlier) | 2.327.284 | Top tagging | 0.986742 | MIT | Hugging Face (BurnyCoder) |
| B2 (prior, widened here) | No disponible | Top tagging | 0.986720 | No disponible | Estudio local del autor |
| L-GATr-slim (Petitjean et al.) | No disponible | Top tagging | No disponible | No disponible | arXiv:2512.17011 |

El autor indica que su implementación añade acoplamiento escalar-vectorial y sesgo de pares en sistema de reposo respecto a L-GATr-slim, y que las recetas de entrenamiento y pesos ajustados son locales.

## Limitaciones y advertencias

- Los resultados son exploratorios y proceden de un único checkpoint seleccionado; el autor no confirma ningún efecto arquitectónico.
- La pérdida de validación final fue superior a valores anteriores; el mejor checkpoint precede al último estado guardado.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre particiones de Top y falló un control de etiquetas aleatorizadas.
- No se demuestra sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.
- La equivariancia Lorentz es aproximada: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría.
- El conjunto de test contiene 4.727 jets coincidentes con entrenamiento sobre 404.000; el filtrado no puede revertir el entrenamiento ni la selección de checkpoint originales.
- Las comparaciones con B2 muestran intervalos pareados que no excluyen cero en accuracy, AUC, R50, R30 y Brier; solo NLL favorece claramente a B2.
- Licencia MIT: permite uso comercial, pero el modelo no está validado para producción ni para física real.
- No hay información sobre sesgos, idiomas ni cuantización, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42
- Repositorio GitHub: https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Documentación de datasets: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Documentación de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones pareadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusiones estrictas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Paper de referencia (Petitjean et al.): https://arxiv.org/abs/2512.17011
