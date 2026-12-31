# BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42

## Resumen

B2 (widened) es un modelo de clasificación de jets para física de altas energías desarrollado por Libor "Burny" Burian (Hypercurious Lab) como baseline dentro de un estudio de simulación sobre arquitecturas Lorentz-equivariantes. Concretamente, es un L-GATr-slim ensanchado: se aumentó el número de canales escalares ocultos para aproximar el recuento total de parámetros de su modelo acoplado (M2v3) manteniendo fijos la receta de optimización, el horizonte de entrenamiento y las características de entrada.

La tarea abordada es el etiquetado de jets (jet tagging): distinguir jets QCD (clase 0) de jets de top hadrónico (clase 1) a partir de los cuadrimomentos de las partículas constituyentes, con un máximo de 128 partículas por jet. El modelo se entrena sobre el Top Tagging Reference Dataset y sirve como referencia controlada para aislar el efecto de la capacidad del modelo frente a cambios en el sesgo inductivo (acoplamiento escalar-vector y sesgo de pares en reposo).

Es relevante ahora porque forma parte de una comparativa estadísticamente rigurosa (intervalos bootstrap pareados, controles con etiquetas permutadas, revisión independiente) publicada junto a un paper de referencia sobre L-GATr-slim (arXiv:2512.17011). El resultado principal del estudio es que, con un recuento de parámetros comparable, el ensanchamiento del baseline no alcanza el AUC observado por M2v3 (0,986720 frente a 0,987298), aunque el propio autor advierte de que esto no descarta la capacidad como explicación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim ensanchado (Lorentz Group Equivariant Transformer, variante de 12 bloques con canales escalares ampliados) |
| Parametros totales | 2.339.042 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de hasta 128 partículas por jet; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | no disponible (modelo de clasificacion numérica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible en la model card (entrenado con PyTorch; el repo registra 0.0 GB) |

Hiperparámetros adicionales de arquitectura: 12 bloques, 8 cabezas de atención, 32 canales vectoriales y 104 canales escalares, dropout de 0,05. Parámetros entrenables: 2.322.626.

## Arquitectura y entrenamiento

El modelo es un transformer equivariante bajo el grupo de Lorentz (L-GATr), una familia diseñada para procesar nubes de puntos de partículas respetando la acción conjunta de las transformaciones de Lorentz sobre las partículas retenidas y los vectores de referencia. Esta versión concreta parte del backbone de L-GATr-slim de Petitjean et al. y amplía el ancho de los canales escalares ocultos respecto al baseline B1 (prior) para igualar aproximadamente el total de parámetros del modelo acoplado M2v3, que añade acoplamiento escalar-vector y un sesgo de pares en el sistema de reposo. Las entradas derivan de los cuadrimomentos de las partículas constituyentes y la tarea es una clasificación binaria (QCD = 0, top hadrónico = 1).

El entrenamiento usa entropía cruzada en FP32 con semilla 42, optimizador SplitBlockMuon con tasa 0,0005 y decaimiento 0,15, acompañado de un AdamW auxiliar con tasa 0,0003 y decaimiento 0,01. El microbatch es 32 con 4 acumulaciones. Se aplica calentamiento lineal durante 1.000 actualizaciones y un esquema coseno planificado para 100.000 pasos, validando cada 5.000 pasos sobre los primeros 64.000 jets de validación. El checkpoint seleccionado (mejor AUC de validación registrado) corresponde al paso 100.000. El tiempo de entrenamiento registrado fue de 16.519,68 s (4,589 h) y el pico de asignación de memoria de PyTorch fue de 1,733 GiB. A diferencia de los modelos M2, B1 y B2 se entrenaron de forma continua, sin reinicios a mitad de pasada.

## Capacidades

- Clasificación binaria de jets de colisionador (QCD frente a top hadrónico) a partir de cuadrimomentos de constituyentes.
- Procesamiento de nubes de puntos de hasta 128 partículas por jet.
- Equivariancia Lorentziana sobre las partículas retenidas y vectores de referencia (limitada por precisión finita, selección y referencias fijas).
- Salida de probabilidad calibrada (el modelo reporta ECE y ECE con temperatura).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es un clasificador numérico de propósito específico.

## Casos de uso

- Etiquetado offline de jets en análisis de física de partículas: el modelo puntúa jets reconstruidos (hasta 128 constituyentes) como QCD o top hadrónico, para reutilizar en selecciones de señal sobre conjuntos del Top Tagging Reference Dataset o datos simulados equivalentes.
- Baseline de estudio de ablación: sirve para comparar el efecto de la capacidad (ancho escalar) frente a cambios de sesgo inductivo (acoplamiento escalar-vector) con receta de entrenamiento idéntica, un escenario habitual en metodología de aprendizaje geométrico.
- Generación de métricas de rechazo de fondo: sus salidas de probabilidad permiten construir curvas de rechazo (R50, R30) para justificar umbrales de selección en simulaciones de estudio.
- Validación de pipelines de ML científico: al tener trazabilidad completa (semilla, checkpoint, registros de entrenamiento y revisión independiente), es útil como caso de prueba reproducible para pipelines con controles de fugas entre particiones.
- Evaluación de calibración probabilística: con ECE y ECE(T) reportados, puede usarse como referencia en estudios de calibración de clasificadores sobre datos de física.
- Control negativo en estudios de solapamiento de datos: dado que el estudio documentó duplicados entre particiones del Top Tagging, sirve como ejemplo de análisis de sensibilidad mediante exclusiones "Exclude train" y "Filtered".

## Benchmarks y rendimiento

Resultados en el conjunto de test completo de Top Tagging (muestra completa). Las diferencias restan el modelo de la derecha al de la izquierda; la accuracy en puntos porcentuales. Los rangos son intervalos bootstrap pareados del 95% con 2.000 remuestreos por clase (100.000 extracciones donde se indica).

| Metrica | M2v3 (autor) | B2 (este modelo) | Izq. − Der. | Rango 95% pareado | Favor |
| --- | ---: | ---: | ---: | ---: | ---: |
| Accuracy ↑ | 94,295% | 94,168% | +0,127 pp | [+0,087 pp, +0,166 pp] | M2v3 |
| AUC ↑ | 0,987298 | 0,986720 | +0,000578 | [+0,000506, +0,000648] | M2v3 |
| NLL ↓ | 0,142859 | 0,145948 | -0,003089 | [-0,003481, -0,002686] | M2v3 |
| NLL(T) ↓ | 0,141886 | 0,144969 | -0,003083 | [-0,003430, -0,002721] | M2v3 |
| R50 ↑ | 573,62 | 531,35 | +42,27 | [+0,00, +84,35]; 100k: [+3,01, +84,67] | No resuelto / M2v3 |
| R30 ↑ | 2.347,84 | 2.294,48 | +53,36 | [-335,91, +506,96]; 100k: [-336,96, +496,02] | No resuelto |
| Brier ↓ | 0,042175 | 0,043110 | -0,000934 | [-0,001071, -0,000803] | M2v3 |
| ECE ↓ | 0,007588 | 0,007426 | +0,000162 | [-0,000229, +0,000551] | Descriptivo |
| ECE(T) ↓ | 0,001435 | 0,001386 | +0,000049 | [-0,000522, +0,000719] | Descriptivo |
| Tiempo de entrenamiento ↓ | 6,573 h | 4,589 h | +1,984 h | — | Descriptivo |

Otros datos: AUC del checkpoint seleccionado sobre la validación completa: 0,986193. Sobre 404.000 jets de test, 4.727 coinciden con entradas de entrenamiento; tras excluirlos y filtrar coincidencias con validación y copias posteriores quedan 396.909 jets. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el pico de asignación de PyTorch durante el entrenamiento fue de 1,733 GiB con microbatch 32, por lo que la inferencia en FP32 de un lote pequeño cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre en FP32; modelos como RTX 4090, A100 o H100 son sobredimensionados para este tamaño, pero válidos para lotes grandes.
- Cabe en GPU consumer: sí (por tamaño de parámetros, 2,34 M). No hay datos de perfilado específico en consumer.
- Opciones de despliegue: no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de nubes de puntos); el despliegue implica cargar los pesos PyTorch y ejecutar el backbone L-GATr del repositorio.
- Latencia y throughput: no disponibles. El único dato temporal es el tiempo de entrenamiento (4,589 h) y el pico de memoria (1,733 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUC test | Accuracy test | Licencia | Disponibilidad |
| --- | ---: | --- | ---: | ---: | --- | --- |
| B2 (este modelo) | 2.339.042 | Hasta 128 particulas/jet | 0,986720 | 94,168% | MIT | Hugging Face (BurnyCoder) |
| M2v3 (autor, acoplado) | No disponible (comparable por diseno) | Hasta 128 particulas/jet | 0,987298 | 94,295% | MIT (proyecto) | Hugging Face (BurnyCoder) |
| B1 (prior, L-GATr-slim original) | No disponible en la informacion | Hasta 128 particulas/jet | No disponible en la informacion | No disponible | MIT (proyecto) | Hugging Face (BurnyCoder) |
| L-GATr-slim (Petitjean et al.) | No disponible en la informacion | Hasta 128 particulas/jet | No disponible en la informacion | No disponible | No disponible | Paper arXiv:2512.17011 |

## Limitaciones y advertencias

- Sesgos conocidos: el estudio detectó entradas repetidas entre particiones del Top Tagging y falló un control con etiquetas permutadas, lo que cuestiona la validez experimental de las comparativas.
- Riesgo de alucinacion: no aplica en el sentido lingüístico, pero sí existe riesgo de sobreinterpretar probabilidades como evidencia física; el autor advierte que no se deduce sensibilidad a detectores reales ni generalización a otras semillas.
- Limitaciones de contexto o idioma: no procesa texto ni idiomas; la entrada está limitada a 128 partículas por jet y la equivariancia Lorentziana solo es aproximada (precisión finita, selección de partículas y vectores de referencia fijos).
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial. No obstante, el dataset de origen (Top Tagging Reference Dataset) tiene sus propias condiciones que deben revisarse.
- Caveats para producción: los resultados provienen de un único checkpoint seleccionado en un estudio exploratorio; el autor señala que los resultados de test se examinaron durante el desarrollo, que la comparativa no iguala representación, geometría de optimización, throughput ni esfuerzo de ajuste, y que el repositorio tiene 49 descargas y 0 likes, indicando bajo uso comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42
- Repositorio del proyecto (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección de modelos: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Definiciones de entradas y particiones: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Detalles de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro de la ejecución: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_b2_c2_matched_muon_reg_s42.json
- Logs de entrenamiento y checkpoints: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones pareadas completas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusión estricta de solapamientos: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Paper de L-GATr-slim (Petitjean et al.): https://arxiv.org/abs/2512.17011
