# BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42

## Resumen

B2 (prior, widened here) es un modelo de clasificación de jets para física de colisiones de alta energía, desarrollado por Libor "Burny" Burian (Hypercurious Lab) como línea base dentro de un estudio de simulación sobre arquitecturas Lorentz-equivariantes. La tarea concreta es jet tagging binario sobre el Top Tagging Reference Dataset: distinguir jets de QCD (clase 0) de jets de top hadrónico (clase 1) a partir de las cuadrimomentos de las partículas constituyentes.

El modelo es una variante ensanchada de L-GATr-slim (Petitjean et al., arXiv:2512.17011): 12 bloques, 8 cabezas de atención, 32 canales vectoriales y 104 canales escalares, con 2.339.042 parámetros totales (2.322.626 entrenables). Su interés radica en que sirve como control experimental: mantiene fija la receta de optimización, el horizonte de entrenamiento y las características de entrada del modelo acoplado M2v3, y solo incrementa el ancho escalar para aproximar el recuento de parámetros, permitiendo aislar si la capacidad por sí sola explica las diferencias de rendimiento observadas.

El resultado principal del estudio es que el ensanchamiento no iguala el AUC de M2v3: B2 alcanza 0,986720 de AUC frente a 0,987298 de M2v3 en el conjunto de test completo, con una diferencia de +0,000578 a favor de M2v3 cuyo intervalo bootstrap pareado del 95 % excluye el cero. El modelo es de código abierto bajo licencia MIT y su peso es muy reducido (2,3 M de parámetros), por lo que se entrena e infiere en GPU de consumo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim ensanchado (transformer Lorentz-equivariante con atención sobre partículas y vectores de referencia) |
| Parametros totales | 2.339.042 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128 partículas por jet (límite de entrada, no ventana de texto) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP32 según la model card) |
| Idiomas soportados | No disponible (modelo numérico, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente; framework PyTorch |

## Arquitectura y entrenamiento

El modelo sigue el backbone L-GATr-slim de Petitjean et al. (arXiv:2512.17011), una arquitectura de atención Lorentz-equivariante diseñada para datos de colisionadores. La configuración concreta de esta variante es de 12 bloques transformer con 8 cabezas de atención, 32 canales vectoriales y 104 canales escalares, con dropout de 0,05. La equivariancia se refiere a la acción conjunta pretendida sobre las partículas retenidas y los vectores de referencia; según el autor, la precisión finita, la selección de partículas y el uso de referencias fijas limitan la simetría efectiva. Las entradas derivan de las cuadrimomentos de los constituyentes del jet, con un máximo de 128 partículas por jet.

El entrenamiento usa entropía cruzada en FP32 con semilla 42, optimizador SplitBlockMuon con tasa 0,0005 y decaimiento 0,15, más AdamW auxiliar con 0,0003 y decaimiento 0,01. El microbatch es de 32 × 4 lotes acumulados, con warmup lineal durante 1.000 actualizaciones y schedule coseno planificado para 100.000 pasos. La validación se realiza cada 5.000 pasos sobre los primeros 64.000 jets de validación, y el checkpoint seleccionado fue el de paso 100.000 (último guardado), con AUC de 0,986193 en validación completa. El tiempo de entrenamiento registrado es de 16.519,68 s (4,589 h) con una asignación de memoria pico de 1,733 GiB. El autor advierte que los resultados son exploratorios, que el estudio original examinó resultados de test durante el desarrollo, detectó entradas repetidas entre splits de Top y falló un control de etiquetas barajadas.

## Capacidades

- Clasificación binaria de jets: QCD (0) frente a top hadrónico (1) a partir de cuadrimomentos de constituyentes.
- Procesamiento de hasta 128 partículas por jet como conjunto no ordenado.
- Equivariancia Lorentz pretendida sobre las partículas y los vectores de referencia.
- Entrada numérica de características derivadas de cuadrimomentos; no procesa texto ni imágenes.
- No dispone de tool calling, function calling, modo agente ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni decodificación generativa: es un clasificador, no un modelo generativo.

## Casos de uso

- Etiquetado de jets en análisis de física de partículas: el modelo clasifica jets como QCD o top hadrónico con hasta 128 constituyentes, adecuado para estudios de señal frente a fondo en canales con tops.
- Línea base reproducible en estudios de arquitectura: sirve como control de capacidad (mismo recuento de parámetros que M2v3) para aislar el efecto de la geometría de representación y optimización.
- Validación de métodos Lorentz-equivariantes: permite comparar implementaciones propias de L-GATr-slim frente a la referencia de Petitjean et al. con receta de entrenamiento local.
- Docencia e investigación en ML para altas energías: con 2,3 M de parámetros y 1,733 GiB de pico de memoria, es viable en una GPU de consumo para experimentos de aula o laboratorio.
- Evaluación de sesgos de dataset: el autor documenta solapamientos entre splits de Top y controles de etiquetas barajadas, por lo que el modelo puede usarse para estudiar cómo el emparejamiento de entradas infla métricas de validación.
- Prototipado de pipelines de selección de eventos: aunque no sustituye a modelos validados con detectores reales, permite probar integraciones de features y métricas de calibración (ECE, Brier) en un entorno ligero.

## Benchmarks y rendimiento

Resultados en el conjunto de test completo de Top Tagging, comparados con M2v3 (modelo acoplado del mismo autor). Las flechas indican la dirección mejor; las diferencias restan el modelo derecho del izquierdo y la última columna indica si el intervalo pareado del 95 % excluye el cero.

| Métrica | M2v3 (ours) | B2 (prior, widened here) | Left − right | Rango pareado 95 % | Favor |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | 94,295 % | 94,168 % | +0,127 pp | [+0,087 pp, +0,166 pp] | M2v3 |
| AUC ↑ | 0,987298 | 0,986720 | +0,000578 | [+0,000506, +0,000648] | M2v3 |
| NLL ↓ | 0,142859 | 0,145948 | -0,003089 | [-0,003481, -0,002686] | M2v3 |
| NLL(T) ↓ | 0,141886 | 0,144969 | -0,003083 | [-0,003430, -0,002721] | M2v3 |
| R50 ↑ | 573,62 | 531,35 | +42,27 | [+0,00, +84,35] / 100.000 draws [+3,01, +84,67] | Sin resolver / M2v3 |
| R30 ↑ | 2347,84 | 2294,48 | +53,36 | [-335,91, +506,96] / 100.000 draws [-336,96, +496,02] | Sin resolver |
| Brier ↓ | 0,042175 | 0,043110 | -0,000934 | [-0,001071, -0,000803] | M2v3 |
| ECE ↓ | 0,007588 | 0,007426 | +0,000162 | [-0,000229, +0,000551] | Descriptivo |
| ECE(T) ↓ | 0,001435 | 0,001386 | +0,000049 | [-0,000522, +0,000719] | Descriptivo |
| Tiempo ↓ | 6,573 h | 4,589 h | +1,984 h | — | Descriptivo |

Resultados de test de B2 con exclusiones de solapamiento con entrenamiento (de 404.000 jets de test, 4.727 coinciden con entradas de entrenamiento; el conjunto filtrado deja 396.909 jets):

| Métrica | Full | IC 95 % Full | Exclude train | Filtered | IC 95 % Filtered |
|---|---:|---:|---:|---:|---:|
| Accuracy | 0,941683 | [0,940938, 0,942391] | 0,941646 | 0,941659 | [0,940964, 0,942395] |
| AUC | 0,986720 | [0,986447, 0,986980] | 0,98 (truncado en la fuente) | No disponible | No disponible |

El autor señala que B2 no iguala el AUC de M2v3, que un recuento de parámetros similar no equipara representación, geometría de optimización, throughput ni esfuerzo de ajuste, y que estos resultados no establecen un efecto arquitectónico confirmado ni generalización a otras semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explícita; el pico de asignación durante entrenamiento con microbatch 32 × 4 fue de 1,733 GiB, lo que sitúa la inferencia muy por debajo de esa cifra.
- GPU recomendadas: cualquier GPU con soporte PyTorch y al menos unos pocos GiB de VRAM; no requiere A100 ni H100.
- GPU de consumo: cabe con holgura en RTX 4090, RTX 3090, RTX 4080 y similares; con 2,3 M de parámetros también es viable en GPU integradas o CPU para lotes pequeños.
- Opciones de despliegue: PyTorch como framework nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos generativos de lenguaje y no aplican a este clasificador).
- Latencia y throughput: no disponibles. El tiempo de entrenamiento registrado es de 4,589 h para 100.000 pasos con microbatch 32 × 4 acumulados.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto / entrada | AUC en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| B2 (prior, widened here) | 2.339.042 | L-GATr-slim ensanchado | Hasta 128 partículas | 0,986720 | MIT | Hugging Face (BurnyCoder) |
| M2v3 (ours) | Similar (aproximado por diseño) | L-GATr con acoplamiento escalar-vector y sesgo de par en reposo | Hasta 128 partículas | 0,987298 | No disponible | Estudio del mismo autor |
| B1 (prior) | No disponible | Backbone prior L-GATr-slim sin ensanchar | Hasta 128 partículas | No disponible | No disponible | Estudio del mismo autor |
| L-GATr-slim (Petitjean et al.) | No disponible | L-GATr-slim original | Hasta 128 partículas | No disponible en la información | No disponible | arXiv:2512.17011 |

## Limitaciones y advertencias

- Los resultados son exploratorios y se basan en un único checkpoint seleccionado; no se establece generalización a otras semillas de entrenamiento.
- El estudio original examinó resultados de test durante el desarrollo, lo que puede introducir sesgo de selección.
- Se detectaron entradas repetidas entre splits de Top (4.727 de 404.000 jets de test coinciden con entrenamiento) y el control de etiquetas barajadas falló; el filtrado posterior no revierte el entrenamiento ni la selección del checkpoint original.
- No hay evidencia de sensibilidad a detectores reales ni de efecto arquitectónico confirmado; las métricas provienen de un dataset simulado.
- La equivariancia Lorentz es solo pretendida: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría efectiva.
- El modelo es un clasificador binario específico de jet tagging; no es un modelo de lenguaje y no debe usarse fuera de esa tarea.
- Licencia MIT: permite uso comercial con atribución; no obstante, las advertencias metodológicas del autor desaconsejan su uso en producción sin validación independiente.
- La comparación con M2v3 no equipara representación, geometría de optimización, throughput ni esfuerzo de ajuste, por lo que no debe interpretarse como una conclusión definitiva sobre capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42
- Repositorio del proyecto: https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Dataset Top Tagging Reference: https://zenodo.org/records/2603256
- Definiciones de entradas y splits: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Detalles de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones pareadas completas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusiones estrictas y solapamiento de fuentes: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Paper de L-GATr-slim (Petitjean et al.): https://arxiv.org/abs/2512.17011
