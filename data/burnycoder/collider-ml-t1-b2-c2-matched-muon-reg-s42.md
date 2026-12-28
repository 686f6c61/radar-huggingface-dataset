# BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42

## Resumen

B2 (prior, widened here) es un modelo de jet tagging para física de altas energías desarrollado por Libor "Burny" Burian (Hypercurious Lab), dentro de un estudio de simulación sobre clasificación de jets en colisionadores. Es un baseline experimental dentro de una comparativa más amplia (Track 1) que evalúa variantes de la arquitectura L-GATr-slim de Petitjean et al. La tarea concreta es clasificar jets del Top Tagging Reference Dataset en dos clases: QCD (0) y top hadrónico (1), a partir de los cuadrimomentos de las partículas constituyentes.

El modelo es una red Lorentz-equivariante de tipo graph attention transformer (L-GATr-slim) con 12 bloques, 8 cabezas de atención, 32 canales vectoriales y 104 canales escalares, con un total de 2.339.042 parámetros (2.322.626 entrenables) y un máximo de 128 partículas por jet. Su relevancia es metodológica: sirve como control para comprobar si ampliar la anchura escalar hasta igualar el recuento de parámetros de un modelo acoplado reproduce su rendimiento observado. Los resultados indican que no lo hace, lo que apunta a que la capacidad bruta no explica por sí sola la mejora del modelo acoplado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim (graph attention transformer Lorentz-equivariante), 12 bloques, 8 cabezas, 32 canales vectoriales y 104 escalares, dropout 0.05 |
| Parametros totales | 2.339.042 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de hasta 128 partículas por jet |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | no disponible (modelo numérico, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (estado de PyTorch; el repo pesa 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es una variante "widened" del backbone L-GATr-slim propuesto por Petitjean et al. (arXiv:2512.17011). Mantiene la arquitectura base Lorentz-equivariante (atención sobre grafos de partículas con representaciones escalares y vectoriales bajo acción conjunta de Lorentz) y aumenta únicamente la anchura de los canales escalares (104) para aproximar el recuento de parámetros total del modelo acoplado M2v3. El objetivo del experimento es aislar el efecto de la capacidad paramétrica manteniendo fijo el recetario de optimización, el horizonte de entrenamiento y las características de entrada.

El entrenamiento usó entropía cruzada en FP32, semilla 42, optimizador SplitBlockMuon con tasa 0.0005 y decaimiento 0.15, complementado con AdamW auxiliar (0.0003, decaimiento 0.01). Microbatch 32 con 4 acumulaciones, warmup lineal durante 1.000 actualizaciones y esquema coseno planificado hasta 100.000 pasos. Validación cada 5.000 pasos sobre los primeros 64.000 jets de validación; se seleccionó el paso 100.000, que registró 0.986193 de AUC en validación completa. Tiempo de entrenamiento registrado: 16.519,68 s (4,589 h) y pico de asignación PyTorch de 1,733 GiB.

## Capacidades

- Clasificación binaria de jets de colisionador (QCD frente a top hadrónico) a partir de cuadrimomentos de partículas constituyentes.
- Equivariancia de Lorentz en la representación de entrada (con limitaciones por precisión finita, selección de partículas y referencias fijas).
- Procesamiento de hasta 128 partículas por jet mediante atención sobre grafos.
- Inferencia en PyTorch en FP32 con checkpoint entrenado.
- No dispone de generación de texto, tool calling, capacidades multimodales ni multilingües: es un modelo numérico de dominio específico.

## Casos de uso

- Etiquetado de jets en análisis de física de partículas: clasificar muestras simuladas de QCD y top hadrónico como paso previo en pipelines de selección de eventos; su entrenamiento específico sobre el Top Tagging Reference Dataset lo hace adecuado para esta tarea concreta.
- Baseline de comparación metodológica: servir como control en estudios que evalúan el efecto de la capacidad paramétrica frente a cambios arquitectónicos, dado que mantiene fijo el recetario de entrenamiento del estudio.
- Validación de implementaciones Lorentz-equivariantes: reproducir la arquitectura L-GATr-slim y comparar métricas (AUC, accuracy, NLL, ECE) frente a variantes propias.
- Estudio de calibración de probabilidades: el modelo reporta ECE y ECE(T) (0.007426 y 0.001386), útil en análisis que requieren probabilidades bien calibradas para pesos estadísticos.
- Prototipado de selección de jets en entornos de simulación con recursos limitados: el pico de memoria de 1,733 GiB permite ejecutarlo en GPU de consumo o incluso en estaciones de trabajo para pruebas exploratorias.
- Auditoría de datasets y controles de fuga: el estudio documenta solapamientos entre particiones del Top Tagging Reference Dataset (4.727 de 404.000 jets de test coinciden con entrenamiento), caso de uso metodológico para evaluar protocolos de partición.

## Benchmarks y rendimiento

Resultados del modelo B2 (prior, widened here) frente al modelo acoplado M2v3 del mismo estudio, sobre la muestra completa de test de Top Tagging. Las diferencias se calculan como M2v3 − B2; las flechas indican la dirección favorable.

| Metrica | M2v3 (ours) | B2 (widened) | Left − right | Rango pareado 95% |
|---|---:|---:|---:|---:|
| Accuracy ↑ | 94.295% | 94.168% | +0.127 pp | [+0.087, +0.166] pp |
| AUC ↑ | 0.987298 | 0.986720 | +0.000578 | [+0.000506, +0.000648] |
| NLL ↓ | 0.142859 | 0.145948 | −0.003089 | [−0.003481, −0.002686] |
| NLL(T) ↓ | 0.141886 | 0.144969 | −0.003083 | [−0.003430, −0.002721] |
| R50 ↑ | 573.62 | 531.35 | +42.27 | [+0.00, +84.35] |
| R30 ↑ | 2347.84 | 2294.48 | +53.36 | [−335.91, +506.96] |
| Brier ↓ | 0.042175 | 0.043110 | −0.000934 | [−0.001071, −0.000803] |
| ECE ↓ | 0.007588 | 0.007426 | +0.000162 | [−0.000229, +0.000551] |
| ECE(T) ↓ | 0.001435 | 0.001386 | +0.000049 | [−0.000522, +0.000719] |
| Time ↓ | 6.573 h | 4.589 h | +1.984 h | — |

## Requisitos de hardware

- VRAM estimada: el entrenamiento registró un pico de asignación PyTorch de 1,733 GiB (FP32, microbatch 32 con 4 acumulaciones). La inferencia con un solo jet o lotes pequeños requiere previsiblemente bastante menos, pero no se publican mediciones de inferencia.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo (2,3 M de parámetros) es viable en GPU de consumo, aunque esta inferencia no está verificada por datos del autor.
- Cabida en GPU de consumo: con 2,3 M de parámetros en FP32 (≈9,3 MB de pesos) cabe en cualquier GPU de consumo actual; el cuello de botella es la atención sobre hasta 128 partículas por jet.
- Despliegue: no se especifican herramientas (vLLM, llama.cpp, Ollama, TGI) por tratarse de un modelo numérico; la inferencia se realiza en PyTorch.
- Latencia y throughput: no disponible. Solo se documenta el tiempo de entrenamiento (4,589 h para B2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AUC (test) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| B2 (prior, widened here) | 2.339.042 | hasta 128 partículas | 0.986720 | MIT | Hugging Face (BurnyCoder) |
| M2v3 (ours) | ≈2,3 M (mismo orden) | hasta 128 partículas | 0.987298 | MIT | mismo estudio |
| B1 (prior) | no disponible | hasta 128 partículas | no disponible en la info | MIT | mismo estudio |
| L-GATr-slim (Petitjean et al.) | no disponible | hasta 128 partículas | no disponible en la info | artículo arXiv:2512.17011 | no disponible |

## Limitaciones y advertencias

- Los resultados son exploratorios y se refieren a un único checkpoint seleccionado; no se ha confirmado un efecto arquitectónico.
- El estudio original detectó entradas repetidas entre particiones del Top Tagging Reference Dataset (4.727 de 404.000 jets de test coinciden con entrenamiento) y falló un control de etiquetas permutadas, lo que compromete la validez de la configuración de evaluación.
- La ampliación de anchura no logró igualar la AUC observada de M2v3; con recuentos de parámetros similares persisten diferencias en representación, geometría de optimización, throughput y esfuerzo de ajuste.
- La equivariancia de Lorentz es solo aproximada: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría.
- No hay evidencia de sensibilidad real a detectores ni de generalización a otras semillas de entrenamiento.
- El informe independiente del repositorio señala que este modelo no está verificado (líneage de revisión en "independent-review.md").
- Licencia MIT permitida para uso comercial, pero el dominio de aplicación (física de partículas simulada) está alejado de usos industriales directos.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42
- Repositorio GitHub (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Documentación del dataset: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Documentación de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_b2_c2_matched_muon_reg_s42.json
- Provenance y checkpoints: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Petitjean et al. (L-GATr-slim): https://arxiv.org/abs/2512.17011
