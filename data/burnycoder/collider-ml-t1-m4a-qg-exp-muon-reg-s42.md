# BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42

## Resumen

M4a es un modelo de clasificación de jets (jet tagging) para física de colisiones de alta energía, desarrollado por Libor "Burny" Burian en Hypercurious Lab dentro de su estudio de simulación Track 1. Resuelve un problema binario concreto: separar jets de quark ligero (etiqueta 1) de jets de gluón (etiqueta 0) generados con Pythia, usando como entrada cuatro-momentos aproximados sin masa, identidades de partícula gruesas y carga eléctrica, con un máximo de 128 partículas por jet.

El modelo es una red neuronal equivariante de Lorentz implementada en PyTorch, con 12 bloques, 8 cabezas de atención y 32 canales vectoriales más 96 canales escalares. Cuenta con 2.327.860 parámetros totales (2.311.476 entrenables) y se entrenó en FP32 con entropía cruzada, optimizador SplitBlockMuon y semilla 42. Su relevancia es metodológica: sirve como punto de comparación frente al baseline L-GATr-slim de Petitjean et al. (arXiv:2512.17011) en una tarea distinta, con receta de entrenamiento y pesos locales.

El checkpoint seleccionado (step 90.000) alcanzó un AUC de 0,913598 en validación completa y un AUC de 0,914528 en el conjunto de test de Pythia. El propio autor advierte de que se trata de resultados exploratorios de una única semilla y que no se ha confirmado ningún efecto arquitectónico ni generalización a detectores reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante de Lorentz (transformer con atención y canales escalares/vectoriales), 12 bloques, 8 cabezas |
| Parametros totales | 2.327.860 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 128 partículas por jet |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (el repositorio ocupa 0.0 GB; no se detalla el fichero) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño L-GATr (Lorentz-equivariant Graph Attention Transformer): 12 bloques con 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, con dropout de 0,05. La equivarianza se refiere a la acción conjunta sobre las partículas retenidas y los vectores de referencia; el autor señala que la precisión finita, la selección de partículas y las referencias fijas limitan la simetría efectiva. Respecto a la implementación de referencia, esta versión añade acoplamiento escalar-vector y un sesgo de pares en el sistema de reposo en los modelos extendidos.

El entrenamiento se realizó en FP32 con entropía cruzada, semilla 42, microbatch de 32 × 4 lotes acumulados, calentamiento lineal durante 1.000 actualizaciones y esquema coseno planificado a 100.000 pasos. Se usó SplitBlockMuon con tasa 0,0005 y decaimiento 0,15, junto con AdamW auxiliar a 0,0003 con decaimiento 0,01. La validación se hacía cada 5.000 pasos sobre los primeros 64.000 jets de validación; el mejor AUC registrado seleccionó el paso 90.000 y el último guardado fue el 100.000. El tiempo de entrenamiento registrado fue de 21.205,19 s, con un pico de asignación de memoria en PyTorch de 2,296 GiB.

## Capacidades

- Clasificación binaria de jets: separa gluón (0) y quark ligero (1) en jets simulados de Pythia.
- Procesamiento de entradas de física de partículas: cuatro-momentos aproximados sin masa, identidades de partícula gruesas y carga eléctrica, hasta 128 partículas por jet.
- Equivarianza de Lorentz aproximada sobre las partículas retenidas y los vectores de referencia.
- Evaluación con métricas de clasificación calibrada: accuracy, AUC, NLL, NLL con temperatura reoptimizada, Brier, ECE, R50 y R30.
- Transferencia entre generadores: se evaluó con pesos congelados sobre jets de Herwig empleando las temperaturas de Pythia originales.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Etiquetado de jets en análisis de física de colisiones: el modelo clasifica jets simulados de quarks y gluones y permite aplicar umbrales de probabilidad en estudios de selección de eventos, con la ventaja de ser un baseline reproducible con receta de entrenamiento publicada.
- Comparación de arquitecturas equivariantes: sirve como referencia frente a L-GATr-slim usando la misma partición de datos y las mismas entradas, con intervalos de confianza por bootstrap aparcado estratificado por clase.
- Estudio de transferencia entre generadores: al evaluar con pesos congelados sobre Herwig, permite medir la degradación de accuracy (de 84,3 % en Pythia a 71,4 % en Herwig) y estudiar análisis de transferencia de cortes con umbrales fijos de Pythia.
- Validación de protocolos de evaluación: su comparación incluye métricas de calibración (ECE, Brier, NLL reoptimizado por temperatura), útil para diseñar protocolos de calibración en modelos de clasificación científica.
- Análisis de ablación de componentes: al variar el acoplamiento escalar-vector y el sesgo de pares en modelos extendidos (B1, B2), permite estudiar el efecto de componentes arquitectónicos concretos.
- Docencia y reproducción de investigación: los registros de entrenamiento, identificadores de checkpoints y logs de procedencia permiten reproducir el experimento en un entorno local con PyTorch.

## Benchmarks y rendimiento

Resultados en jets de test de Pythia (M4a frente a L-GATr-slim, con intervalos de confianza pareados al 95 %):

| Metrica | M4a (ours) | L-GATr-slim (prior) | Izquierda − derecha | Rango 95 % pareado | Favor |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | 84.301% | 84.309% | -0.008 pp | [-0.076, +0.058] | No resuelto |
| AUC ↑ | 0.914528 | 0.914699 | -0.000171 | [-0.000372, +0.000013] | No resuelto |
| NLL ↓ | 0.370976 | 0.370019 | +0.000957 | [+0.000538, +0.001411] | L-GATr-slim |
| NLL(T) ↓ | 0.370205 | 0.369864 | +0.000341 | [-0.000046, +0.000752] | No resuelto |
| R50 ↑ | 41.88 | 42.00 | -0.12 | [-0.96, +0.71] | No resuelto |
| R30 ↑ | 105.15 | 109.29 | -4.14 | [-7.72, -0.56] | L-GATr-slim |
| Brier ↓ | 0.114686 | 0.114503 | +0.000182 | [+0.000020, +0.000351] | L-GATr-slim |
| ECE ↓ | 0.011986 | 0.006288 | +0.005698 | [+0.004773, +0.006229] | Descriptivo |
| ECE(T) ↓ | 0.003101 | 0.002675 | +0.000427 | [-0.001022, +0.001501] | Descriptivo |

Resultados en jets de test de Herwig con pesos congelados (datos parciales disponibles en la información proporcionada):

| Metrica | M4a (ours) | L-GATr-slim (prior) | Izquierda − derecha | Rango 95 % pareado | Favor |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | 71.376% | 71.310% | +0.066 pp | [-0.019, +0.145] | No resuelto |
| AUC ↑ | 0.809190 | 0.809370 | -0.000181 | [-0.000499, +0.000122] | No resuelto |
| NLL ↓ | 0.610429 | 0.603566 | +0.006863 | [+0.006260, +0.007466] | L-GATr-slim |
| NLL(T) ↓ | 0.596302 | 0.596615 | -0.000314 | [-0.000046, +0.000552] | No disponible (dato truncado) |

Validación completa (checkpoint seleccionado, paso 90.000): AUC 0,913598. La métrica primaria de comparación declarada por el autor es log loss bruto.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento registró un pico de asignación de 2,296 GiB en PyTorch (FP32, sin memoria reservada); la inferencia en FP32 con lotes pequeños debe situarse en el orden de un gigabyte o menos.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 3 GB de VRAM libre en FP32 es suficiente en la práctica, aunque el modelo no está optimizado para hardware específico.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con holgura.
- Opciones de despliegue: inferencia directa en PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible; el autor solo publica el tiempo total de entrenamiento (21.205,19 s para 100.000 pasos).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto (particulas/jet) | AUC test Pythia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| M4a (ours) | L-GATr extendida (escalar-vector + sesgo de pares) | 2.327.860 | 128 | 0.914528 | MIT | Hugging Face + GitHub |
| L-GATr-slim (prior) | L-GATr-slim | No disponible | 128 | 0.914699 | No disponible | Baseline local del estudio (Petitjean et al., arXiv:2512.17011) |
| B1 (prior) | Backbone prior | No disponible | No disponible | No disponible | No disponible | Pesos locales del estudio |
| B2 (prior, ensanchado) | Backbone prior con más canales escalares | No disponible | No disponible | No disponible | No disponible | Pesos locales del estudio |
| B5a (prior, pausado) | No disponible | No disponible | No disponible | Sin puntuación de test | No disponible | Entrenamiento pausado |

El único baseline con resultados de test comparable es L-GATr-slim; las diferencias en accuracy y AUC no se resuelven con los intervalos pareados, mientras que L-GATr-slim obtiene mejor NLL, R30 y Brier en Pythia.

## Limitaciones y advertencias

- Resultados exploratorios: el autor indica explícitamente que no se confirma ningún efecto arquitectónico, sensibilidad en detectores reales ni generalización a otras semillas de entrenamiento.
- Semilla única (42): no hay evidencia de variabilidad entre ejecuciones.
- Estudio de desarrollo contaminado: el estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre particiones de Top y falló un control de etiquetas mezcladas.
- Degradación al transferir: sobre Herwig, la accuracy baja a 71,4 % y el NLL empeora de forma estadísticamente significativa.
- Equivarianza aproximada: la precisión finita, la selección de partículas y las referencias fijos limitan la simetría real del modelo.
- Reoptimización de temperatura en análisis filtrado: puede alterar ligeramente las puntuaciones calibradas aunque no se elimine ningún jet.
- Calibración inferior al baseline: ECE de 0,011986 frente a 0,006288 en L-GATr-slim (diferencia descriptiva, no inferida como significativa).
- Alcance no lingüístico: no es un modelo de lenguaje, no soporta generación de texto ni capacidades multilingües.
- Licencia MIT: permite uso comercial, pero no exime de citar el trabajo y de las advertencias metodológicas del autor.
- Tamaño del repositorio indicado como 0.0 GB: revisar la disponibilidad real de los pesos antes de integrarlo en producción.
- No apto para producción en análisis de física real sin validación adicional en datos experimentales.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42
- Repositorio GitHub: https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Documentación de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Definiciones de entradas y particiones: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Comparación QG (umbrales y recuentos de aprobados): https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-comparison.md
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registro de la ejecución de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_m4a_qg_exp_muon_reg_s42.json
- Logs de entrenamiento e identificadores de checkpoint: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Dataset Pythia light-flavor jets: https://zenodo.org/records/3164691
- Paper de L-GATr-slim (Petitjean et al.): https://arxiv.org/abs/2512.17011
