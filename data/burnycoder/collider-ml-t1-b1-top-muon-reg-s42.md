# BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42

## Resumen

B1 (prior) es un modelo de clasificación de jets de colisiones de partículas de alta energía, desarrollado por Libor "Burny" Burian (Hypercurious Lab) como línea base de un estudio de simulación sobre arquitecturas Lorentz-equivariantes. Concretamente, clasifica jets como QCD (etiqueta 0) o top hadrónico (etiqueta 1) a partir de los cuadrimomentos de las partículas constituyentes, usando el conjunto Top Tagging Reference Dataset.

Arquitecturalmente es un L-GATr-slim (grafo de atención Lorentz-equivariante) con 12 bloques, 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares. El modelo tiene 2.030.626 parámetros totales (2.014.210 entrenables), opera en FP32 y procesa como máximo 128 partículas por jet. Su relevancia actual radica en que sirve como comparación controlada frente a variantes de la misma familia bajo recetas de entrenamiento idénticas, lo que permite aislar el efecto de cambios arquitectónicos en tareas de jet tagging.

La información disponible no proporciona datos sobre contexto en tokens, cuantizaciones ni idiomas, dado que se trata de un modelo de visión/geometría de partículas, no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim (grafo de atención Lorentz-equivariante), 12 bloques, 8 cabezas, 32 canales vectoriales, 96 escalares, dropout 0.05 |
| Parametros totales | 2.030.626 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de grafos, máximo 128 partículas por jet) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; se mencionan checkpoints en PyTorch) |

## Arquitectura y entrenamiento

El modelo es una implementación L-GATr-slim: una red de atención sobre grafos con equivarianza Lorentz, que procesa conjuntos de partículas representadas por sus cuadrimomentos y vectores de referencia. La entrada se construye con los cuadrimomentos de los constituyentes del jet, con un máximo de 128 partículas por jet. La equivarianza se refiere a la acción conjunta sobre las partículas retenidas y los vectores de referencia; la precisión finita, los criterios de selección y el uso de referencias fijas limitan la simetría efectiva.

El entrenamiento emplea entropía cruzada en FP32 con semilla 42, optimizador SplitBlockMuon a 0.0005 con decaimiento 0.15 y un AdamW auxiliar a 0.0003 con decaimiento 0.01. Se usó micro-lote de 32 × 4 lotes acumulados, calentamiento lineal durante 1.000 actualizaciones y un plan de coseno sobre 100.000 pasos. La validación se ejecutaba cada 5.000 pasos sobre los primeros 64.000 jets de validación; el mejor AUC registrado seleccionó el paso 95.000 y el último guardado fue el 100.000. El checkpoint seleccionado obtuvo 0.986315 de AUC en validación completa. El tiempo de entrenamiento registrado fue 15.932,77 s y el pico de asignación PyTorch fue de 1,681 GiB.

## Capacidades

- Clasificación binaria de jets (QCD frente a top hadrónico) a partir de cuadrimomentos de partículas constituyentes.
- Procesamiento de grafos de hasta 128 partículas por jet.
- Equivarianza Lorentz en la acción conjunta sobre partículas y vectores de referencia (con limitaciones por precisión finita y referencias fijas).
- Inferencia en PyTorch; no hay pipeline declarado en Hugging Face.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Etiquetado de jets en análisis de física de altas energías: clasificación de jets candidatos a top hadrónico frente a jets de QCD en conjuntos de simulación, como paso de selección en estudios de reconstrucción offline.
- Línea base reproducible para comparación arquitectónica: al compartir receta de entrenamiento (SplitBlockMuon + AdamW auxiliar, semilla 42) con variantes como M2v3, permite aislar el efecto de cambios estructurales con comparaciones emparejadas.
- Validación de pipelines de ingesta de datos: verificar que una cadena de preparación de jets (cuadrimomentos, selección de hasta 128 partículas, vectores de referencia) produce predicciones coherentes antes de escalar a modelos mayores.
- Estudio de calibración probabilística: sus métricas de ECE (0,007067) y NLL facilitan análisis de calibración en modelos de física experimental.
- Control negativo en estudios de equivarianza: cuantificar cuánta ganancia aporta realmente la simetría Lorentz frente a modelos no equivariantes bajo presupuesto de cómputo comparable.
- Docencia y experimentación en ML geométrico: modelo pequeño (≈2 M parámetros) y de entrenamiento rápido (≈4,4 h registradas) adecuado para reproducir experimentos de grafos de atención equivariantes.

## Benchmarks y rendimiento

Resultados del modelo B1 (prior) en la muestra completa de test de Top Tagging, comparados con M2v3 del mismo estudio (diferencias siempre M2v3 − B1; en negrita, el mejor valor observado):

| Metrica | M2v3 | B1 (prior) | Diferencia | Rango emparejado 95% | Favor |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | **94,295 %** | 94,177 % | +0,118 pp | [+0,079 pp, +0,160 pp] | M2v3 |
| AUC ↑ | **0,987298** | 0,986817 | +0,000481 | [+0,000409, +0,000553] | M2v3 |
| NLL ↓ | **0,142859** | 0,145382 | −0,002523 | [−0,002927, −0,002137] | M2v3 |
| NLL(T) ↓ | **0,141886** | 0,144473 | −0,002587 | [−0,002941, −0,002238] | M2v3 |
| R50 ↑ | **573,62** | 537,01 | +36,61 | [−10,47, +81,40] | No resuelto |
| R30 ↑ | **2347,84** | 2148,02 | +199,82 | [−165,47, +665,65] | No resuelto |
| Brier ↓ | **0,042175** | 0,042977 | −0,000801 | [−0,000929, −0,000669] | M2v3 |
| ECE ↓ | 0,007588 | **0,007067** | +0,000521 | [+0,000109, +0,000891] | Descriptivo |
| ECE(T) ↓ | 0,001435 | **0,001165** | +0,000269 | [−0,000389, +0,000864] | Descriptivo |
| Tiempo ↓ | 6,573 h | **4,426 h** | +2,147 h | — | Descriptivo |

Notas de validez: el modelo se seleccionó con un checkpoint concreto; el estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre splits de Top y falló un control con etiquetas mezcladas. De 404.000 jets de test de Top, 4.727 coinciden con entradas de entrenamiento; excluyéndolos queda un subconjunto filtrado de 396.909 jets. B1 tiene menos parámetros y menos tiempo de entrenamiento que M2v3, pero las recetas de entrenamiento y los pesos ajustados son locales al estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el pico de asignación PyTorch durante el entrenamiento fue de 1,681 GiB, por lo que la inferencia en FP32 debería caber holgadamente en GPUs de consumo, aunque no se reportan cifras de inferencia.
- GPU recomendadas: no disponible; por tamaño (≈2 M parámetros) cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, con alta probabilidad (el propio entrenamiento usó menos de 2 GiB de pico de asignación), aunque no hay medición directa de inferencia.
- Opciones de despliegue: PyTorch (framework declarado); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | AUC (test completo) | Accuracy | Licencia | Entrenamiento |
|---|---|---|---|---|---|---|
| B1 (prior) | 2.030.626 | Jet tagging Top vs QCD | 0,986817 | 94,177 % | MIT | 4,426 h |
| M2v3 (mismo estudio) | no disponible detallado | Jet tagging Top vs QCD | 0,987298 | 94,295 % | no disponible en la info | 6,573 h |
| B2 (prior, ensanchado localmente, canales escalares ampliados) | no disponible | Jet tagging Top vs QCD | no disponible | no disponible | no disponible en la info | no disponible |
| L-GATr-slim original (Petitjean et al., arXiv:2512.17011) | no disponible | Jet tagging Top vs QCD | no disponible (resultados del paper no incluidos) | no disponible | no disponible en la info | no disponible |

B1 (prior) y B2 (prior, ensanchado) usan el backbone previo; M2v3 añade acoplamiento escalar-vector y sesgo de pares en reposo. Las métricas de B2 y de la reproducción exacta del paper no están presentes en la información proporcionada.

## Limitaciones y advertencias

- Resultado exploratorio de un único checkpoint seleccionado; no se ha confirmado efecto arquitectónico, sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.
- Riesgo de sobreajuste al conjunto de test: el estudio original examinó resultados de test durante el desarrollo y encontró solapamiento de entradas entre splits (4.727 de 404.000 jets de test coinciden con entrenamiento con redondeo a 0,0001 GeV). La filtración no puede revertir el entrenamiento ni la selección del checkpoint ya realizados.
- El control con etiquetas mezcladas falló en el estudio original, lo que cuestiona la validez de las conclusiones sobre arquitectura.
- La equivarianza Lorentz es imperfecta en la práctica por precisión finita, selección de partículas y vectores de referencia fijos.
- Límite duro de 128 partículas por jet; jets con más constituyentes requieren selección previa.
- Licencia MIT, por lo que no hay restricciones de uso comercial conocidas; aun así, el modelo es un baseline experimental, no validado para producción ni para física de detectores reales.
- No es un modelo de lenguaje: no soporta prompts, tool calling ni generación abierta; cualquier uso en ese sentido está fuera de su diseño.
- El repositorio pesa 0,0 GB, lo que puede implicar que los pesos no están subidos directamente a Hugging Face y deban obtenerse desde el repositorio GitHub del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42
- Repositorio del proyecto (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Conjunto Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Documentación de datasets y splits: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Documentación de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro de la ejecución: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_b1_top_muon_reg_s42.json
- Procedencia y checkpoints: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones emparejadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Solapamiento de fuentes de test: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Paper de referencia L-GATr-slim (Petitjean et al.): https://arxiv.org/abs/2512.17011
