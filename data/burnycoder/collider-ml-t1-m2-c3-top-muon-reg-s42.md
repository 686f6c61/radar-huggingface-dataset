# BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42

## Resumen

M2v3 (collider-ml-t1-m2-c3-top-muon-reg-s42) es un modelo de clasificación de jets para física de colisionadores, desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un estudio comparativo de arquitecturas Lorentz-equivariantes. Resuelve una tarea binaria de etiquetado de jets sobre el Top Tagging Reference Dataset: distingue jets de QCD (clase 0) de jets de top hadrónico (clase 1) a partir de los cuadrimomentos de las partículas constituyentes, con un máximo de 128 partículas por jet.

El modelo tiene 2.327.284 parámetros (2.310.900 entrenables), se implementa en PyTorch y se distribuye con licencia MIT. Su relevancia es experimental: la model card lo presenta como una variante de "hill climbing" arquitectónico sobre el backbone L-GATr-slim de Petitjean et al. (arXiv:2512.17011), añadiendo acoplamiento escalar-vectorial (GLU conjunto) y un sesgo de pares suave en el sistema de reposo. El autor documenta explícitamente que los resultados son exploratorios y que no se ha confirmado un efecto arquitectónico real.

No es un modelo de lenguaje: no genera texto, no soporta tool calling y no tiene ventana de contexto en el sentido habitual de los LLM. El repo de Hugging Face ocupa 0,0 GB, lo que sugiere que los pesos no están publicados en la plataforma y remiten al repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Lorentz-equivariante con acoplamiento escalar-vectorial (GLU conjunto) y sesgo de pares en sistema de reposo; 12 bloques, 8 cabezas, 32 canales vectoriales y 96 canales escalares, dropout 0,05 |
| Parametros totales | 2.327.284 |
| Parametros activos | No aplica (no es MoE); 2.310.900 entrenables |
| Longitud de contexto | No disponible (no es un LLM; entrada limitada a 128 partículas por jet) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | No disponible (entrenado y guardado en FP32 con PyTorch; el repo de HF ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El modelo es una red neuronal Lorentz-equivariante de 12 bloques con 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, y dropout de 0,05. Sobre el backbone de referencia L-GATr-slim (Petitjean et al., arXiv:2512.17011) añade dos cambios: un GLU (gated linear unit) conjunto que acopla las componentes vectorial y escalar, y un sesgo de pares suave calculado en el sistema de reposo. La equivariancia se refiere a la acción conjunta pretendida sobre las partículas retenidas y los vectores de referencia; la model card advierte que la precisión finita, la selección de partículas y las referencias fijas limitan la simetría real.

El entrenamiento se hizo en FP32 con entropía cruzada, semilla 42, optimizador SplitBlockMuon con tasa 0,0005 y decaimiento 0,15, más AdamW auxiliar con 0,0003 y decaimiento 0,01. Microbatch de 32 con 4 acumulaciones, warmup lineal de 1.000 actualizaciones y planificación coseno para 100.000 pasos. Se validó cada 5.000 pasos sobre los primeros 64.000 jets de validación y se seleccionó el paso 100.000, que obtuvo AUC de 0,986785 sobre la validación completa. El tiempo de entrenamiento registrado fue de 23.662,05 s (6,573 h) con un pico de asignación de PyTorch de 2,314 GiB. El proceso se reinició a mitad de pasada (mid-pass restart), a diferencia de las líneas base, lo que el autor señala como factor de confusión.

## Capacidades

- Clasificación binaria de jets: QCD (0) frente a top hadrónico (1) a partir de cuadrimomentos de partículas constituyentes.
- Tratamiento de hasta 128 partículas por jet como entrada.
- Equivariancia Lorentz pretendida bajo acción conjunta sobre partículas y vectores de referencia.
- Inferencia en PyTorch con pesos en FP32.
- Estimación de probabilidad calibrada (la model card reporta ECE de 0,007588 y Brier de 0,042175).
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Etiquetado de jets de top en análisis de física de altas energías: el modelo asigna una probabilidad de jet de top hadrónico frente a QCD, útil como clasificador rápido en estudios de selección de señal con hasta 128 constituyentes por jet.
- Prototipado de arquitecturas equivariantes: sirve como referencia reproducible para comparar el efecto de GLU vectorial-escalar y sesgos de pares en el sistema de reposo frente al backbone L-GATr-slim.
- Estudio de calibración de clasificadores en HEP: al reportar ECE y Brier junto a métricas de rechazo (R50, R30), permite analizar el compromiso entre discriminación y calibración en modelos pequeños.
- Docencia e investigación en ML para física de partículas: el proyecto incluye documentación de arquitectura, datasets y revisión independiente, lo que facilita su uso como caso de estudio sobre reproducibilidad y controles de etiquetas permutadas.
- Replicación de experimentos con presupuesto pequeño de cómputo: con 2,31 M de parámetros y ~2,3 GiB de pico de memoria, es viable reentrenarlo en una GPU de consumo para validar metodologías de entrenamiento (Muon, AdamW auxiliar, planificaciones).
- Análisis de rechazo de fondo: las métricas R50 (573,62) y R30 (2347,84) permiten evaluar su idoneidad como filtro de fondo en estudios de selección, siempre teniendo en cuenta que las comparativas de rechazo resultan no concluyentes frente a la línea base.

## Benchmarks y rendimiento

Resultados sobre la muestra completa de test de Top Tagging. Las diferencias restan el modelo de la derecha al de la izquierda; las precisiones en puntos porcentuales (pp).

| Métrica | M2v3 (ours) | B2 (prior, widened here) | Izquierda − derecha | Rango pareado 95% | Favorabilidad |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | 94,295% | 94,168% | +0,127 pp | [+0,087; +0,166] | M2v3 |
| AUC ↑ | 0,987298 | 0,986720 | +0,000578 | [+0,000506; +0,000648] | M2v3 |
| NLL ↓ | 0,142859 | 0,145948 | -0,003089 | [-0,003481; -0,002686] | M2v3 |
| NLL(T) ↓ | 0,141886 | 0,144969 | -0,003083 | [-0,003430; -0,002721] | M2v3 |
| R50 ↑ | 573,62 | 531,35 | +42,27 | [+0,00; +84,35] / 100.000 sorteos [+3,01; +84,67] | No concluyente / M2v3 |
| R30 ↑ | 2347,84 | 2294,48 | +53,36 | [-335,91; +506,96] / 100.000 sorteos [-336,96; +496,02] | No concluyente |
| Brier ↓ | 0,042175 | 0,043110 | -0,000934 | [-0,001071; -0,000803] | M2v3 |
| ECE ↓ | 0,007588 | 0,007426 | +0,000162 | [-0,000229; +0,000551] | Descriptivo |
| ECE(T) ↓ | 0,001435 | 0,001386 | +0,000049 | [-0,000522; +0,000719] | Descriptivo |
| Tiempo ↓ | 6,573 h | 4,589 h | +1,984 h | — | Descriptivo |

Validación: AUC de 0,986785 en el conjunto completo de validación en el paso 100.000. Frente a B1 (prior) las comparativas de rechazo y R30 siguen siendo no concluyentes según la model card. Los intervalos se obtuvieron con 2.000 remuestreos bootstrap pareados por clase y, para rechazo, con 100.000 sorteos.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento registró un pico de asignación de PyTorch de 2,314 GiB; la inferencia con 2,31 M de parámetros en FP32 debe situarse muy por debajo de ese valor, aunque el dato exacto de inferencia no está publicado.
- GPU recomendadas: cualquier GPU con ~3-4 GiB de VRAM libre es suficiente para entrenamiento según el pico medido; no hay recomendación explícita del autor.
- Cabe en GPU de consumo: sí, con alta probabilidad en tarjetas como RTX 3060, 4060 o superiores, dado el reducido tamaño del modelo y el pico de memoria registrado (el dato concreto de inferencia no está disponible).
- Opciones de despliegue: PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Se conoce solo el tiempo de entrenamiento (6,573 h para 100.000 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Accuracy test | AUC test | Tiempo de entrenamiento |
|---|---|---|---:|---:|---:|---:|
| M2v3 (ours) | 2,31 M entrenables | Jet tagging top vs QCD | MIT | 94,295% | 0,987298 | 6,573 h |
| B2 (prior, widened here) | No disponible | Jet tagging top vs QCD | No disponible | 94,168% | 0,986720 | 4,589 h |
| L-GATr-slim (Petitjean et al.) | No disponible en la info | Jet tagging top vs QCD | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Resultados exploratorios: el autor indica que no se deduce ningún efecto arquitectónico confirmado, ni sensibilidad a detectores reales, ni generalización a otras semillas de entrenamiento.
- Un solo seed (42): impide atribuir las diferencias observadas al cambio de arquitectura.
- Confusión por cambios combinados: M2v3 introduce simultáneamente GLU escalar-vectorial y sesgo de pares, además de un reinicio a mitad de pasada ausente en las líneas base y selección post hoc del checkpoint.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre los splits de Top y falló un control de etiquetas permutadas.
- Las comparativas de rechazo (R50, R30) son no concluyentes frente a B2 y B1 en varios casos; un punto estimado mejor no implica significancia.
- La equivariancia Lorentz es solo aproximada: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría.
- Coste de entrenamiento mayor que la línea base B2 (+1,984 h), lo que puede no compensar la mejora medido en accuracy/AUC.
- Modelo de dominio muy específico (física de colisionadores, Top Tagging Reference Dataset); no es reutilizable como modelo de lenguaje ni fuera de esta tarea binaria.
- El repo de Hugging Face no contiene los pesos (0,0 GB); hay que remitirse al repositorio de GitHub y a los identificadores de checkpoint registrados en `_provenance.json`.
- No hay información sobre cuantización, sesgos demográficos ni uso comercial más allá de la licencia MIT.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42
- Colección del proyecto: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Repositorio GitHub: https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Documentación de datasets y splits: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Documentación de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro del run: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_m2_c3_top_muon_reg_s42.json
- Logs y checkpoints: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparativas pareadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusiones estrictas (solapamiento de fuentes): https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Paper de referencia L-GATr: https://arxiv.org/abs/2512.17011
