# BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42

## Resumen

Collider ML T1 M2 C2 Top Muon S42 (denominado M2v2 en la documentación del autor) es una red neuronal de clasificación de jets de partículas para física de altas energías, desarrollada por Libor "Burny" Burian en Hypercurious Lab. El modelo distingue entre jets de QCD (clase 0) y jets de top hadrónico (clase 1) a partir de las cuadromomentos de los constituyentes, con un diseño pretendidamente equivariante bajo Lorentz.

Se trata de un modelo compacto de 2.327.284 parámetros (2.310.900 entrenables) con 12 bloques, 8 cabezas de atención y 32 canales vectoriales más 96 canales escalares. Acepta como máximo 128 partículas por jet y se entrenó sobre el Top Tagging Reference Dataset con FP32 y entropía cruzada, usando SplitBlockMuon como optimizador principal.

Su relevancia ahora es metodológica: forma parte de un estudio de simulación que compara arquitecturas equivariantes frente a la variante L-GATr-slim de Petitjean et al. (arXiv:2512.17011). Los resultados son exploratorios y el propio autor advierte de que no se confirma sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo transformer con atención sobre partículas, bloques acoplados (coupled GLU), bias de pares en sistema de reposo y equivarianza bajo Lorentz pretendida |
| Parametros totales | 2.327.284 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 partículas por jet (límite de entrada, no es contexto de secuencia de lenguaje) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP32 según la model card) |
| Idiomas soportados | No disponible (modelo numérico para física de partículas, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente (framework PyTorch; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura consta de 12 bloques con 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, sin dropout. El entrenamiento usa entropía cruzada en FP32 con semilla 42, optimizador SplitBlockMuon con tasa de aprendizaje 0,0005 y decaimiento 0,01, complementado con AdamW auxiliar a 0,0003 y decaimiento 0,01. El batch efectivo es de 32 × 4 (microbatch con acumulación), calentamiento lineal durante 1.000 pasos y programación coseno prevista para 200.000 pasos.

La validación se realiza cada 5.000 pasos sobre los primeros 64.000 jets de validación. El checkpoint con mejor AUC registrado fue el paso 75.000, con 0,986262 de AUC en la validación completa; el último paso guardado es el 100.000. El tiempo de entrenamiento registrado fue de 22.015,42 segundos y el pico de asignación de memoria en PyTorch fue de 2,246 GiB. La model card indica que la pérdida de validación final registrada fue mayor que valores anteriores y que el mejor checkpoint precede al último estado guardado.

La innovación técnica destacada es la combinación de acoplamiento escalar–vectorial y un bias de pares en sistema de reposo con suelos duros sobre características de pares. La model card advierte de que la equivarianza es pretendida bajo la acción conjunta sobre partículas retenidas y vectores de referencia, y que la precisión finita, los cortes de selección y las referencias fijas limitan la simetría real.

## Capacidades

- Clasificación binaria de jets: distingue QCD (0) de top hadrónico (1) a partir de cuadromomentos de constituyentes.
- Procesamiento de hasta 128 partículas por jet como entrada.
- Equivarianza bajo Lorentz pretendida sobre las partículas retenidas y vectores de referencia.
- Acoplamiento escalar–vectorial mediante bloques GLU acoplados.
- Bias de pares en sistema de reposo con suelos duros sobre características de pares.
- Inferencia en PyTorch en FP32 con un pico de memoria medido de 2,246 GiB durante entrenamiento.
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas simbólicas, visión, audio, tool calling ni agentes.

## Casos de uso

- Investigación en física de altas energías: el modelo sirve como línea base para estudiar si el acoplamiento escalar–vectorial y el bias de pares mejoran la discriminación de top frente a QCD en el Top Tagging Reference Dataset.
- Reproducción de experimentos: los repositorios del autor documentan ficheros de procedencia, registros de entrenamiento y comparaciones pareadas, lo que permite reproducir la configuración con semilla 42 y el checkpoint del paso 75.000.
- Comparación de arquitecturas equivariantes: se puede contrastar frente a la variante L-GATr-slim de Petitjean et al. (arXiv:2512.17011) bajo métricas de accuracy, AUC, NLL, R50, R30, Brier y ECE.
- Desarrollo de herramientas de análisis de jets: dado su tamaño reducido y su pico de memoria de 2,246 GiB en FP32, puede ejecutarse en GPU de gama media para prototipos de pipelines de clasificación de jets.
- Validación de controles metodológicos: el modelo se ofrece como caso de estudio para comprobar cómo afectan las coincidencias entre particiones (4.727 jets del split de test coinciden con entradas de entrenamiento) y los controles de etiquetas barajadas.
- Base para estudios de calibración: las métricas ECE y ECE(T) publicadas (0,007747 y 0,002549) permiten analizar la calibración de clasificadores en física de partículas.

## Benchmarks y rendimiento

Resultados en la muestra completa de test de Top frente a la variante B2 (prior, widened here). La flecha indica la dirección mejor; las diferencias restan el modelo derecho al izquierdo y usan intervalos de confianza emparejados.

| Metrica | M2v2 (ours, earlier) | B2 (prior, widened here) | Left − right | Rango emparejado 95% | Favorabilidad |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | **94,197%** | 94,168% | +0,028 pp | [-0,015 pp, +0,071 pp] | No resuelto |
| AUC ↑ | **0,986742** | 0,986720 | +0,000022 | [-0,000064, +0,000104] | No resuelto |
| NLL ↓ | 0,146988 | **0,145948** | +0,001040 | [+0,000526, +0,001552] | B2 |
| NLL(T) ↓ | 0,145119 | **0,144969** | +0,000150 | [-0,000291, +0,000589] | No resuelto |
| R50 ↑ | 487,71 | **531,35** | -43,64 | [-86,36, +1,30] | No resuelto |
| R30 ↑ | 1999,15 | **2294,48** | -295,33 | [-701,59, +56,61] | No resuelto |
| Brier ↓ | **0,042995** | 0,043110 | -0,000115 | [-0,000270, +0,000042] | No resuelto |
| ECE ↓ | 0,007747 | **0,007426** | +0,000321 | [-0,000052, +0,000791] | Descriptivo |
| ECE(T) ↓ | 0,002549 | **0,001386** | +0,001162 | [+0,000118, +0,001985] | Descriptivo |
| Tiempo ↓ | 6,115 h | **4,589 h** | +1,527 h | — | Descriptivo |

AUC de validación completa del checkpoint seleccionado (paso 75.000): 0,986262. De los 404.000 jets de test de Top, 4.727 coinciden con entradas de entrenamiento; tras excluir coincidencias quedan 396.909 jets en el conjunto filtrado.

## Requisitos de hardware

- VRAM estimada para inferencia: el pico de asignación de memoria en entrenamiento FP32 registrado es de 2,246 GiB; no se publica una medición específica de inferencia.
- GPU recomendadas: no disponibles en la documentación; el entrenamiento se ejecutó en PyTorch con entropía cruzada en FP32.
- Compatibilidad con GPU de consumo: plausible dado el tamaño de 2,3 M de parámetros y el pico de 2,246 GiB durante entrenamiento, pero no consta una prueba publicada en GPU concretas.
- Opciones de despliegue: PyTorch (framework declarado en los tags); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo consta el tiempo total de entrenamiento (22.015,42 s) y la duración de la ejecución comparada (6,115 h).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M2v2 (este modelo) | 2.327.284 (2.310.900 entrenables) | Hasta 128 partículas por jet | Accuracy 94,197%, AUC 0,986742 | MIT | Hugging Face |
| B2 (prior, widened here) | No disponible | No disponible | Accuracy 94,168%, AUC 0,986720 | No disponible | Repositorio del autor |
| B1 (prior) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Repositorio del autor |
| L-GATr-slim (Petitjean et al., arXiv:2512.17011) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Equivarianza limitada: la model card aclara que la precisión finita, la selección y las referencias fijas restringen la simetría real; no debe asumirse equivarianza exacta.
- Resultados exploratorios: el autor indica que los resultados conciernen a un único checkpoint seleccionado y que no se confirmó ningún efecto arquitectónico ni sensibilidad a detectores reales.
- Control fallido: el estudio encontró entradas repetidas entre particiones de Top y falló un control con etiquetas barajadas, lo que impide afirmar memorización ni atribuir las ganancias al suelo de características de pares sin nuevos controles.
- Fuga de datos: 4.727 de los 404.000 jets de test de Top coinciden con entradas de entrenamiento, por lo que las métricas brutas deben interpretarse con cautela.
- Pérdida de validación creciente: la pérdida final registrada fue mayor que valores anteriores y el mejor checkpoint (paso 75.000) precede al último estado guardado (paso 100.000).
- Entrenamiento reiniciado: M2v2 y M2v3 reiniciaron a mitad de pasada, mientras B1 y B2 corrieron de forma continua; presupuestos de entrenamiento iguales no implican la misma distribución de visitas a filas.
- Generalización no demostrada: no se establece generalización a otras semillas de entrenamiento («a other training seeds»).
- Alcance de tarea: solo clasificación binaria de jets; no es apta como modelo de lenguaje y no tiene capacidades multilingües ni de generación de texto.
- Licencia MIT: permite uso comercial siempre que se respeten las condiciones de atribución del texto de la licencia; no se indican restricciones adicionales en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42
- Colección Collider Physics ML Hillclimbing: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Repositorio Track 1: https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Definiciones de entradas y particiones: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Detalles de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro de ejecución: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_m2_c2_top_muon_s42.json
- Registro de procedencia y checkpoints: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones pareadas completas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusiones estrictas de solapamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Paper de referencia L-GATr-slim (Petitjean et al.): https://arxiv.org/abs/2512.17011
