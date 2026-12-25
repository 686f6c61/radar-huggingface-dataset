# BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42

## Resumen

B1 (prior) es un modelo de clasificación de jets para física de colisiones de alta energía, concretamente para la tarea de *top tagging* (discriminar jets hadrónicos procedentes de un quark top frente a jets de QCD). Lo desarrolla Libor "Burny" Burian (Hypercurious Lab) y se publica como *baseline* de un estudio comparativo denominado Track 1 dentro de una colección de experimentos de *hill-climbing* en aprendizaje automático para física de colisiones.

El modelo es una red neuronal con equivariancia de Lorentz de tipo L-GATr-slim (basada en la arquitectura L-GATr de Petitjean et al., arXiv:2512.17011), implementada en PyTorch. Recibe como entrada las cuatro-momentos de hasta 128 partículas constituyentes por jet y produce una probabilidad binaria (QCD = 0, top hadrónico = 1). Cuenta con 2.030.626 parámetros totales (2.014.210 entrenables) y se entrenó sobre el Top Tagging Reference Dataset.

Su relevancia es metodológica más que de producto: sirve como referencia con receta de optimización y regularización emparejada (SplitBlockMuon + AdamW auxiliar) frente a las variantes propias del autor (M2v2, M2v3), y documenta de forma explícita limitaciones del estudio original, como solapamiento de entradas entre particiones y el fallo de un control con etiquetas aleatorizadas. No es un modelo de lenguaje: no genera texto, no soporta *tool calling* ni dispone de ventana de contexto en el sentido habitual de los LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | L-GATr-slim (transformer equivariante a Lorentz, con bloques de atención sobre canales vectoriales y escalares) |
| Parámetros totales | 2.030.626 (2.014.210 entrenables) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de hasta 128 partículas por jet) |
| Tipos de cuantización | no disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | no disponible (modelo de física, no multilingüe) |
| Licencia | MIT |
| Formato de pesos | no disponible (se indica PyTorch; el tamaño del repositorio es 0.0 GB) |

Configuración interna declarada: 12 bloques, 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, *dropout* 0,05.

## Arquitectura y entrenamiento

La arquitectura es una red de atención sobre grafos con equivariancia de Lorentz en su variante *slim* (L-GATr-slim), tomada del trabajo de Petitjean et al. (arXiv:2512.17011). La entrada se construye a partir de los cuatro-momentos de los constituyentes del jet, con un máximo de 128 partículas. La equivariancia se refiere a la acción conjunta pretendida sobre las partículas retenidas y los vectores de referencia; el propio autor advierte que la precisión finita, la selección de partículas y el uso de referencias fijas limitan la simetría efectiva. B1 utiliza el *backbone* original sin las modificaciones propias del autor (acoplamiento escalar-vector y sesgo de pares en el sistema de reposo), que sí aparecen en los modelos extendidos.

El entrenamiento se realizó en FP32 con entropía cruzada, semilla 42, optimizador SplitBlockMuon con tasa 0,0005 y decaimiento 0,15, más AdamW auxiliar con tasa 0,0003 y decaimiento 0,01. Se usó un *microbatch* de 32 con 4 acumulaciones, *warmup* lineal de 1.000 actualizaciones y planificación coseno prevista para 100.000 pasos. La validación se ejecutó cada 5.000 pasos sobre los primeros 64.000 jets de validación; el mejor AUC registrado correspondió al paso 95.000, y el último *checkpoint* guardado fue el paso 100.000. Tiempo de entrenamiento registrado: 15.932,77 s (aproximadamente 4,426 h), con asignación máxima de memoria de 1,681 GiB. El *checkpoint* seleccionado obtuvo 0,986315 de AUC sobre la validación completa.

## Capacidades

- Clasificación binaria de jets: QCD (clase 0) frente a top hadrónico (clase 1).
- Procesamiento de conjuntos variables de hasta 128 constituyentes descritos por sus cuatro-momentos.
- Explotación de simetría de Lorentz mediante capas de atención equivariantes en canales vectoriales y escalares.
- Producción de una probabilidad calibrada utilizable para métricas de rechazo (R50, R30) y evaluaciones de calibración (ECE, Brier).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, *tool calling*, capacidades de agente ni soporte multilingüe.
- No dispone de modo de razonamiento ni etiquetas *think*.

## Casos de uso

- Etiquetado offline de jets en análisis de física de partículas: el modelo clasifica jets reconstruidos a partir de cuatro-momentos de constituyentes y puede aplicarse sobre muestras simuladas o de datos reales para separar señal de top del fondo QCD, con AUC de 0,986817 en el conjunto de test completo.
- Selección de eventos en estudios de física del quark top: las probabilidades del modelo permiten fijar umbrales de rechazo (por ejemplo, R50 ≈ 537 y R30 ≈ 2148 sobre el test) para reducir el volumen de eventos que pasan a etapas posteriores del análisis.
- Referencia de comparación metodológica: sirve como *baseline* con receta de optimización emparejada para medir el efecto de cambios arquitectónicos (acoplamiento escalar-vector, sesgo de pares en reposo) en variantes como M2v3, con intervalos de confianza *bootstrap* pareados.
- Estudio de calibración de clasificadores físicos: al reportar NLL, NLL con temperatura, Brier y ECE, el modelo se usa para evaluar la fiabilidad de las probabilidades antes de incorporarlas a un análisis estadístico.
- Auditoría de fugas de datos en conjuntos de física: el propio autor documenta que 4.727 de 404.000 jets de test coinciden con entradas de entrenamiento; el modelo y sus particiones sirven como caso de estudio para diseñar protocolos de exclusión y controles con etiquetas aleatorizadas.
- Docencia e investigación reproducible: al publicar pesos, semilla, hiperparámetros y registros de entrenamiento, el modelo permite reproducir el experimento en un entorno con menos de 2 GiB de memoria de GPU.
- Evaluación de arquitecturas equivariantes: se puede utilizar como punto de partida para probar sustituciones del *backbone* o del optimizador manteniendo fija la receta.

## Benchmarks y rendimiento

Resultados del modelo sobre el conjunto de test completo (404.000 jets), según la model card:

| Métrica | Valor | IC 95% |
|---|---:|---|
| Accuracy | 0,941770 | [0,941052, 0,942495] |
| AUC | 0,986817 | [0,986545, 0,987083] |
| NLL | 0,145382 | [0,143792, 0,146942] |

Tras excluir las entradas de test que coinciden con entrenamiento (4.727 filas): accuracy 0,941714, AUC 0,986823, NLL 0,145357. Tras el filtrado adicional (396.909 jets restantes): accuracy 0,941722, AUC 0,986818, NLL 0,145385.

Comparación directa frente a M2v3 (modelo propio del autor) sobre el test completo:

| Métrica | M2v3 | B1 (prior) | Diferencia (izq. − der.) | Rango pareado 95% |
|---|---:|---:|---:|---:|
| Accuracy ↑ | 94,295 % | 94,177 % | +0,118 pp | [+0,079, +0,160] pp |
| AUC ↑ | 0,987298 | 0,986817 | +0,000481 | [+0,000409, +0,000553] |
| NLL ↓ | 0,142859 | 0,145382 | −0,002523 | [−0,002927, −0,002137] |
| NLL(T) ↓ | 0,141886 | 0,144473 | −0,002587 | [−0,002941, −0,002238] |
| R50 ↑ | 573,62 | 537,01 | +36,61 | [−10,47, +81,40] (no resuelto) |
| R30 ↑ | 2347,84 | 2148,02 | +199,82 | [−165,47, +665,65] (no resuelto) |
| Brier ↓ | 0,042175 | 0,042977 | −0,000801 | [−0,000929, −0,000669] |
| ECE ↓ | 0,007588 | 0,007067 | +0,000521 | [+0,000109, +0,000891] (descriptivo) |
| ECE(T) ↓ | 0,001435 | 0,001165 | +0,000269 | [−0,000389, +0,000864] (descriptivo) |
| Tiempo ↓ | 6,573 h | 4,426 h | +2,147 h | — |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- Memoria durante el entrenamiento: asignación máxima registrada de 1,681 GiB, por lo que el entrenamiento cabe en cualquier GPU de consumo con al menos 4 GB de VRAM.
- Inferencia: el modelo tiene 2,03 M de parámetros en FP32 (del orden de 8 MB de pesos), de modo que la inferencia cabe en GPU de gama baja, GPU integrada e incluso en CPU.
- GPU recomendadas: no hay recomendaciones explícitas del autor; por tamaño, cualquier NVIDIA RTX 30/40, A100, H100 o T4 es sobradamente suficiente. El cuello de botella será el tamaño de los lotes de jets, no el modelo.
- Opciones de despliegue: no disponible en la model card. Se indica PyTorch como marco; el código del proyecto está en GitHub (ver enlaces). No hay referencias a vLLM, llama.cpp, Ollama o TGI, que además no aplican a un clasificador de este tipo.
- Latencia y *throughput*: no disponibles. Como referencia, el entrenamiento de 100.000 pasos con *microbatch* 32 × 4 acumulaciones tardó 15.932,77 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en test | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| B1 (prior) | 2.030.626 | hasta 128 partículas por jet | AUC 0,986817; accuracy 0,941770 | MIT | Hugging Face (BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42) |
| B2 (prior, ensanchado) | no disponible (más canales escalares) | hasta 128 partículas por jet | no disponible en la información proporcionada | no disponible | colección del autor |
| M2v3 (propio) | no disponible | hasta 128 partículas por jet | AUC 0,987298; accuracy 0,94295 | no disponible | colección del autor |
| L-GATr-slim (Petitjean et al.) | no disponible | no disponible | no disponible | no disponible | arXiv:2512.17011 |

## Limitaciones y advertencias

- Es un *baseline* con receta emparejada: tuvo menos parámetros y menos tiempo de entrenamiento que M2v3 (4,426 h frente a 6,573 h), por lo que las comparaciones de rendimiento no están igualadas en cómputo.
- La arquitectura y el preprocesamiento no reproducen el *pipeline* completo del artículo publicado; se trata de resultados exploratorios de un único *checkpoint* seleccionado.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre particiones de Top y falló un control con etiquetas aleatorizadas. De estos números no se deduce un efecto arquitectónico confirmado, sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.
- Fuga de datos: 4.727 de 404.000 jets de test coinciden con entradas de entrenamiento (coincidencia por momentos no ordenados redondeados a 0,0001 GeV). El filtrado no puede revertir el entrenamiento original ni la selección de *checkpoint*.
- La equivariancia de Lorentz es aproximada: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría efectiva.
- Entrada limitada a un máximo de 128 partículas por jet; los jets con más constituyentes requieren selección previa.
- No hay datos de sesgo, idioma ni alucinación aplicables, al no ser un modelo generativo; el riesgo relevante es de sobreajuste al conjunto Top Tagging y de calibración dependiente del conjunto.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías del autor sobre idoneidad en producción ni sobre generalización fuera del conjunto evaluado.
- El repositorio en Hugging Face figura con tamaño 0.0 GB, por lo que conviene verificar la disponibilidad efectiva de los pesos antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42
- Repositorio del proyecto: https://github.com/BurnyCoder/collider-physics-machine-learning
- Artículo (PDF): https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Documentación de conjuntos de datos: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Documentación de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones pareadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusión por solapamiento de fuentes: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Artículo L-GATr (Petitjean et al.): https://arxiv.org/abs/2512.17011
