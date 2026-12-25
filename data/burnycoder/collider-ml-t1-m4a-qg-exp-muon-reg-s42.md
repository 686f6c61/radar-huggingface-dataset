# BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42

## Resumen

`BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42` es un modelo de aprendizaje profundo para etiquetado de jets (jet tagging) en fisica de altas energias, desarrollado por Libor "Burny" Burian (Hypercurious Lab). Se trata de una red neuronal con simetria de Lorentz aproximada (lorentz-equivariant) que clasifica jets ligeros simulados de Pythia en dos clases: gluon (0) y quark (1), incorporando identidades de particula y carga como entradas.

El modelo tiene 2.327.860 parametros (2.311.476 entrenables), 12 bloques, 8 cabezas de atencion y 32 canales vectoriales mas 96 canales escalares, con un maximo de 128 particulas por jet. No es un modelo de lenguaje: es un clasificador especializado de fisica de particulas, disenado para estudiar si una arquitectura equivariante bajo Lorentz con acoplamiento escalar-vectorial y sesgo de pares en reposo mejora frente a la linea base L-GATr-slim de Petitjean et al. (arXiv:2512.17011).

Su relevancia es metodologica: forma parte de un estudio de simulacion (Track 1) que compara recetas de entrenamiento y arquitecturas en una tarea concreta de QG (quark/gluon) tagging, con resultados publicados y evaluacion estadistica mediante bootstrap emparejado. Los resultados son exploratorios y el propio autor advierte de que no se ha confirmado ningun efecto arquitectonico ni generalizacion a detectores reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante bajo Lorentz (tipo L-GATr con acoplamiento escalar-vectorial y sesgo de pares en reposo), 12 bloques, 8 cabezas, 32 canales vectoriales y 96 escalares, dropout 0.05 |
| Parametros totales | 2.327.860 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de hasta 128 particulas por jet) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de fisica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (entrenado en PyTorch; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es una red equivariante bajo Lorentz con 12 bloques y 8 cabezas de atencion, operando sobre 32 canales vectoriales y 96 canales escalares, con dropout de 0.05. La equivariancia se refiere a la accion conjunta pretendida sobre las particulas retenidas y los vectores de referencia; el autor advierte de que la precision finita, la seleccion y las referencias fijas limitan la simetria real. Las entradas incluyen cuadrimomentos aproximadamente sin masa, identidades de particula groseras y carga, con un maximo de 128 particulas por jet.

El entrenamiento se realizo en FP32 con entropia cruzada, semilla 42, optimizador SplitBlockMuon con tasa 0.0005 y decaimiento 0.15, mas AdamW auxiliar con tasa 0.0003 y decaimiento 0.01. Se uso microbatch de 32 con 4 lotes acumulados, warmup lineal durante 1.000 actualizaciones y schedule coseno planificado a 100.000 pasos. La validacion se ejecuto cada 5.000 pasos sobre los primeros 64.000 jets de validacion; el mejor AUC de validacion registro se selecciono en el paso 90.000 y el ultimo checkpoint guardado fue el paso 100.000. El checkpoint seleccionado obtuvo 0.913598 AUC en la validacion completa. Tiempo de entrenamiento registrado: 21.205,19 s; asignacion pico de memoria: 2,296 GiB. Los datos provienen de jets ligeros de Pythia (Zenodo record 3164691) sobre una particion local de ficheros.

## Capacidades

- Clasificacion binaria de jets ligeros simulados: gluon (0) frente a quark (1).
- Entrada con cuadrimomentos, identidades de particula y carga electrica.
- Procesamiento de hasta 128 particulas por jet.
- Equivariancia aproximada bajo Lorentz sobre particulas retenidas y vectores de referencia.
- Inferencia en PyTorch (FP32).
- No soporta tool calling, agentes, generacion de texto, vision, audio ni capacidades multilingues: es un clasificador especializado, no un modelo generativo.

## Casos de uso

- Etiquetado quark/gluon en simulacion de colisiones: el modelo clasifica jets ligeros de Pythia con 84,3% de accuracy y 0,9145 AUC en el conjunto de test, adecuado para estudios de rendimiento de algoritmos de tagging en entornos simulados.
- Estudio de arquitecturas equivariantes: sirve como punto de comparacion reproducible frente a L-GATr-slim en la misma tarea y con las mismas entradas de identidad de particula, util para investigacion metodologica en ML para fisica.
- Evaluacion de calibracion de clasificadores: al publicar NLL, Brier y ECE con y sin temperatura, el modelo permite analizar la calibracion de redes equivariantes en tareas de fisica.
- Pruebas de transferencia entre generadores: el autor evalua con pesos congelados sobre jets de Herwig (71,4% accuracy, 0,8092 AUC), lo que permite estudiar la sensibilidad a cambios de generador de simulacion.
- Analisis de robustez y controles de fuga de datos: el modelo se acompana de protocolos de filtrado de duplicados y control de etiquetas barajadas, util como caso de estudio de buenas practicas de evaluacion.
- Docencia e investigacion en ML para altas energias: con 2,3 M de parametros y 2,3 GiB de pico de memoria, es ligero enough para reproducir experimentos en una GPU de consumo.

## Benchmarks y rendimiento

Resultados en jets de test de Pythia (comparacion frente a L-GATr-slim, con intervalos de confianza del 95% por bootstrap emparejado):

| Metrica | M4a (ours) | L-GATr-slim (prior) | Diferencia (izq - der) | Rango 95% | Favor |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | 84,301% | **84,309%** | -0,008 pp | [-0,076 pp; +0,058 pp] | No resuelto |
| AUC ↑ | 0,914528 | **0,914699** | -0,000171 | [-0,000372; +0,000013] | No resuelto |
| NLL ↓ | 0,370976 | **0,370019** | +0,000957 | [+0,000538; +0,001411] | L-GATr-slim |
| NLL(T) ↓ | 0,370205 | **0,369864** | +0,000341 | [-0,000046; +0,000752] | No resuelto |
| R50 ↑ | 41,88 | **42,00** | -0,12 | [-0,96; +0,71] | No resuelto |
| R30 ↑ | 105,15 | **109,29** | -4,14 | [-7,72; -0,56] | L-GATr-slim |
| Brier ↓ | 0,114686 | **0,114503** | +0,000182 | [+0,000020; +0,000351] | L-GATr-slim |
| ECE ↓ | 0,011986 | **0,006288** | +0,005698 | [+0,004773; +0,006229] | Descriptivo |
| ECE(T) ↓ | 0,003101 | **0,002675** | +0,000427 | [-0,001022; +0,001501] | Descriptivo |

Resultados en jets de test de Herwig con pesos congelados:

| Metrica | M4a (ours) | L-GATr-slim (prior) | Diferencia (izq - der) | Rango 95% | Favor |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | **71,376%** | 71,310% | +0,066 pp | [-0,019 pp; +0,145 pp] | No resuelto |
| AUC ↑ | 0,809190 | **0,809370** | -0,000181 | [-0,000499; +0,000122] | No resuelto |
| NLL ↓ | 0,610429 | **0,603566** | +0,006863 | [+0,006260; +0,007466] | L-GATr-slim |
| NLL(T) ↓ | **0,596302** | 0,596615 | -0,000314 | [-0,000882; +0,000255] | No resuelto |
| R50 ↑ | 12,92 | **12,93** | -0,01 | [-0,18; +0,13] | No resuelto |
| R30 ↑ | 39,11 | **39,79** | -0,68 | [-1,62; +0,16] | No resuelto |
| Brier ↓ | 0,200418 | **0,199314** | +0,001105 | [+0,000897; +0,001321] | L-GATr-slim |
| ECE ↓ | 0,102902 | **0,098744** | +0,004158 | [+0,003560; +0,005187] | Descriptivo |
| ECE(T) ↓ | **0,091409** | 0,092838% | -0,001429 | [-0,002046; -0,000424] | Descriptivo |

Nota: la tabla de resultados de test en el README original aparece truncada; los datos de la tabla de Pythia y Herwig son los publicados integramente en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento registro un pico de 2,296 GiB, por lo que la inferencia en FP32 con 2,3 M de parametros deberia ser muy inferior a 1 GiB.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos ~2 GiB de VRAM es suficiente.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (por ejemplo GTX 1060 o superior) puede alojarlo.
- Opciones de despliegue: PyTorch (formato nativo); no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (AUC Pythia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M4a (ours) | 2.327.860 | Hasta 128 particulas por jet | 0,914528 | MIT | Hugging Face (BurnyCoder) |
| L-GATr-slim (Petitjean et al.) | no disponible | Hasta 128 particulas por jet | 0,914699 | no disponible | arXiv:2512.17011 |
| B1 (prior) | no disponible | no disponible | no disponible | no disponible | Estudio local del autor |
| B2 (prior, widened) | no disponible | no disponible | no disponible | no disponible | Estudio local del autor |

El modelo se compara principalmente con L-GATr-slim, que obtiene resultados practicamente indistinguibles en accuracy y AUC (diferencias no resueltas por los intervalos de confianza), aunque L-GATr-slim muestra mejor NLL, R30 y Brier en Pythia. En Herwig con pesos congelados, M4a obtiene mejor accuracy y NLL(T), pero peor NLL y Brier. El autor senala que las diferencias entre papers y entrenamientos separados no miden transferencia ni ganancia arquitectonica.

## Limitaciones y advertencias

- Resultados exploratorios de un unico checkpoint seleccionado; el autor indica que no se sigue ningun efecto arquitectonico confirmado, sensibilidad a detectores reales ni generalizacion a otras semillas de entrenamiento.
- El estudio original examino resultados de test durante el desarrollo, encontro entradas repetidas entre particiones de Top y fallo un control de etiquetas barajadas.
- La equivariancia bajo Lorentz es solo aproximada: la precision finita, la seleccion de particulas y las referencias fijas limitan la simetria.
- El modelo solo clasifica jets ligeros simulados (gluon frente a quark) con un maximo de 128 particulas; no es aplicable a otras tareas sin reentrenamiento.
- No hay datos sobre sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque no es un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero el modelo es una herramienta de investigacion en simulacion; no hay validacion en datos de detector real.
- El repositorio ocupa 0.0 GB y no se documenta el formato de pesos ni si los pesos entrenados estan efectivamente publicados en el repositorio.
- No se documentan tipos de cuantizacion ni opciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42
- Repositorio del proyecto (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Coleccion en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Documentacion de datasets: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Documentacion de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Revision independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Protocolo de comparacion QG: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-comparison.md
- Dataset Pythia light-flavor jets: https://zenodo.org/records/3164691
- Paper L-GATr-slim (Petitjean et al.): https://arxiv.org/abs/2512.17011
