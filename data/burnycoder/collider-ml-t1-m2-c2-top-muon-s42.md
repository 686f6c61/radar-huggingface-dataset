# BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42

## Resumen

`BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42` es un modelo de clasificación de jets para física de colisiones de alta energía, publicado por Libor "Burny" Burian (Hypercurious Lab) dentro de su estudio de simulación Track 1 sobre *jet tagging*. La tarea concreta es distinguir jets de QCD (etiqueta 0) de jets de top hadrónico (etiqueta 1) sobre el *Top Tagging Reference Dataset*, tomando como entrada características derivadas de los cuadrimomentos de las partículas constituyentes.

Se trata de una red de 2.327.284 parámetros (2.310.900 entrenables; 2.327.284 totales según el informe de entrenamiento), no de un modelo de lenguaje: no genera texto ni soporta tool calling, sino que produce una probabilidad binaria por jet. Su relevancia radica en que es un ejemplo reproducible y de bajo coste computacional (2,246 GiB de pico en PyTorch, 6,115 h de tiempo de entrenamiento) de clasificador Lorentz-equivariante frente a las arquitecturas GATr de referencia, con una AUC de validación completa de 0,986262 en el checkpoint seleccionado (paso 75.000).

El modelo se publica en el marco de la colección *collider-physics-ml-hillclimbing*, con código, paper, informes de revisión independiente y comparativas emparejadas en repositorios públicos. Está asociado al preprint arXiv:2512.17011 de Petitjean et al., cuya arquitectura L-GATr-slim sirve de referencia de comparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal Lorentz-equivariante tipo GATr: 12 bloques, 8 cabezas, 32 canales vectoriales y 96 canales escalares, acoplamiento escalar-vectorial y sesgo de pares en marco en reposo (variante M2v2) |
| Parametros totales | 2.327.284 |
| Parametros activos | No aplica (no es MoE); parámetros entrenables: 2.310.900 |
| Longitud de contexto | No disponible (no es un modelo de lenguaje); entrada de hasta 128 partículas por jet |
| Tipos de cuantizacion | No disponible (entrenamiento y pesos en FP32) |
| Idiomas soportados | No aplica (clasificador binario de jets) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint binario); el repositorio de Hugging Face ocupa 0,0 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de arquitecturas *Lorentz-equivariant GATr* aplicadas a *jet tagging*. La variante M2v2 emplea 12 bloques con 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, sin dropout. Incorpora normalización conjunta y un token global, más *hard floors* sobre las características de pares. La equivarianza se refiere a la acción conjunta prevista sobre las partículas retenidas y los vectores de referencia; en precisión finita, la selección y las referencias fijas limitan la simetría efectiva. Cada jet se representa con un máximo de 128 partículas constituyentes derivadas de sus cuadrimomentos.

El entrenamiento se realizó en FP32 con entropía cruzada, semilla 42, optimizador SplitBlockMuon con tasa 0,0005 y decaimiento 0,01, más AdamW auxiliar con tasa 0,0003 y decaimiento 0,01. El tamaño de micro-lote fue 32 × 4 lotes acumulados, con calentamiento lineal durante 1.000 actualizaciones y planificación coseno prevista hasta 200.000 pasos. La validación se hizo cada 5.000 pasos sobre los primeros 64.000 jets de validación; el AUC registrado más alto se alcanzó en el paso 75.000, mientras que el último guardado fue el 100.000. El tiempo registrado de entrenamiento fue de 22.015,42 s (6,115 h) y el pico de asignación de PyTorch fue de 2,246 GiB. El autor advierte explícitamente de que el checkpoint almacenado como mejor precede al último estado y de que la pérdida de validación final fue superior a valores previos.

## Capacidades

- Clasificación binaria de jets: QCD (etiqueta 0) frente a top hadrónico (etiqueta 1).
- Procesamiento de hasta 128 partículas constituyentes por jet, con entradas derivadas de cuadrimomentos.
- Equivarianza de Lorentz aproximada bajo la acción conjunta sobre partículas y vectores de referencia.
- Cálculo de probabilidad calibrada por jet (se reportan NLL, Brier y ECE, con y sin temperatura).
- Evaluación reproducible mediante código e informes del repositorio de GitHub.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües, visión ni audio: es un clasificador de dominio específico.
- No dispone de modo de razonamiento (no aplica etiquetas think).

## Casos de uso

- Etiquetado offline de top en análisis de física experimental: el modelo produce una puntuación por jet sobre muestras de Top Tagging Reference Dataset, útil para estudios de selección y supremacía de señal frente a QCD en simulaciones Monte Carlo.
- Estudios metodológicos de equivarianza: sirve como punto de partida reproducible (semilla 42, hiperparámetros documentados) para comparar diseños Lorentz-equivariantes frente a baselines GATr en tareas de clasificación de jets.
- Validación de pipelines de datos de jets: la reproducibilidad del pipeline (hasta 128 partículas por jet, derivación desde cuadrimomentos) permite auditar preprocesados y detectar solapamientos entre particiones de entrenamiento y test.
- Docencia e investigación en ML para física de altas energías: con 2,3 M de parámetros y 2,246 GiB de pico, es viable reproducir el entrenamiento completo o parcial en un servidor de investigación modesto.
- Benchmark de optimizadores en dominios científicos: el uso de SplitBlockMuon con AdamW auxiliar y la documentación de registros de entrenamiento permiten comparar trayectorias de optimización en un problema pequeño y bien delimitado.
- Evaluación de controles de fuga de datos: el autor documenta 4.727 de 404.000 jets de test que coinciden con entradas de entrenamiento y una exclusión filtrada que deja 396.909 jets, lo que convierte el modelo en un caso de estudio para medir el impacto de duplicados en métricas de test.

## Benchmarks y rendimiento

Resultados sobre la muestra completa de test de Top, frente a B2 (variante prior ensanchada en canales escalares). Las diferencias restan el modelo derecho al izquierdo; la exactitud se mide en puntos porcentuales (pp).

| Metrica | M2v2 (ours, earlier) | B2 (prior, widened here) | Left − right | Rango emparejado 95% | Direccion favorable |
|---|---:|---:|---:|---:|---:|
| Accuracy ↑ | 94,197% | 94,168% | +0,028 pp | [-0,015 pp, +0,071 pp] | Sin resolver |
| AUC ↑ | 0,986742 | 0,986720 | +0,000022 | [-0,000064, +0,000104] | Sin resolver |
| NLL ↓ | 0,146988 | 0,145948 | +0,001040 | [+0,000526, +0,001552] | B2 |
| NLL(T) ↓ | 0,145119 | 0,144969 | +0,000150 | [-0,000291, +0,000589] | Sin resolver |
| R50 ↑ | 487,71 | 531,35 | -43,64 | [-86,36, +1,30] (100.000 extracciones: [-86,43, +1,39]) | Sin resolver |
| R30 ↑ | 1999,15 | 2294,48 | -295,33 | [-701,59, +56,61] (100.000 extracciones: [-700,63, +58,81]) | Sin resolver |
| Brier ↓ | 0,042995 | 0,043110 | -0,000115 | [-0,000270, +0,000042] | Sin resolver |
| ECE ↓ | 0,007747 | 0,007426 | +0,000321 | [-0,000052, +0,000791] | Descriptivo |
| ECE(T) ↓ | 0,002549 | 0,001386 | +0,001162 | [+0,000118, +0,001985] | Descriptivo |
| Tiempo ↓ | 6,115 h | 4,589 h | +1,527 h | — | Descriptivo |

En validación completa, el checkpoint seleccionado (paso 75.000) obtuvo AUC 0,986262. El autor advierte de que M2v2 y M2v3 reiniciaron a mitad de pasada, mientras que B1 y B2 se ejecutaron de forma continua, y de que presupuestos iguales de entrenamiento no garantizan la misma distribución de visitas a filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de asignación registrado durante entrenamiento (micro-lote 32) es de 2,246 GiB en PyTorch. La inferencia secuencial con lotes pequeños debería situarse muy por debajo de esa cifra.
- GPU recomendadas: no disponibles. Con 2,3 M de parámetros y 2,246 GiB de pico de entrenamiento, cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo no requiere A100/H100.
- Compatibilidad con GPUs de consumo: sí, cabe holgadamente en cualquier RTX GPU con ≥4 GB (por ejemplo RTX 3050, 3060, 4060, 4090) y muy probablemente en inferencia en CPU.
- Opciones de despliegue: no disponibles de forma explícita en la información proporcionada; no hay versiones GGUF ni soporte documentado de vLLM, TGI, llama.cpp u Ollama. El despliegue se haría mediante PyTorch directo con los checkpoints del repositorio de GitHub.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento documentado (22.015,42 s para 100.000 pasos con micro-lote 32 × 4 acumulados) indica un coste bajo, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (entrada) | Rendimiento en Top test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M2v2 (este modelo) | 2.327.284 | hasta 128 partículas | Accuracy 94,197%; AUC 0,986742; NLL 0,146988; R50 487,71; tiempo 6,115 h | MIT | Hugging Face + GitHub (colección collider-physics-ml-hillclimbing) |
| B2 (prior, widened here) | No disponible | hasta 128 partículas | Accuracy 94,168%; AUC 0,986720; NLL 0,145948; R50 531,35; tiempo 4,589 h | No disponible | Repositorio del autor (variante local) |
| B1 (prior) | No disponible | hasta 128 partículas | No detallado (se menciona como backbone prior) | No disponible | Repositorio del autor |
| L-GATr-slim (Petitjean et al.) | No disponible | No disponible | Referencia de la tarea (arXiv:2512.17011) | No disponible | Paper arXiv |

## Limitaciones y advertencias

- El autor advierte de que los resultados son exploratorios y corresponden a un único checkpoint seleccionado; no se demostró efecto arquitectónico confirmado, sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.
- La pérdida final registrada fue superior a valores previos y el mejor checkpoint precede al último estado guardado; interpretarlo como memoria de entrenamiento o atribuir mejoras al *hard floor* de características de pares exigiría controles adicionales.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre las particiones de Top y falló un control de etiquetas aleatorizadas.
- En la muestra de test de 404.000 jets, 4.727 coinciden con entradas de entrenamiento; la partición filtrada deja 396.909 jets, por lo que las métricas pueden estar algo infladas si no se aplica esa exclusión.
- La equivarianza de Lorentz es aproximada: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría.
- El tamaño del repositorio de Hugging Face figura como 0,0 GB, por lo que conviene verificar la disponibilidad de los pesos antes de intentar descargarlos.
- Licencia MIT, sin restricciones específicas de uso comercial señaladas; no obstante, no hay documentación de aplicación a datos reales de detector.
- No es un modelo de lenguaje: no aplica evaluación de sesgos lingüísticos ni riesgo de alucinación en el sentido habitual; los errores se manifiestan como puntuaciones mal calibradas por jet (ECE ≈ 0,007747 sin temperatura).

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42
- Colección: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Repositorio GitHub: https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Dataset Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Definiciones de entradas y particiones: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Detalles del modelo: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro de la ejecución: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_m2_c2_top_muon_s42.json
- Logs de entrenamiento e identificadores de checkpoint: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Todas las comparativas emparejadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusiones más estrictas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Preprint de referencia (Petitjean et al.): https://arxiv.org/abs/2512.17011
