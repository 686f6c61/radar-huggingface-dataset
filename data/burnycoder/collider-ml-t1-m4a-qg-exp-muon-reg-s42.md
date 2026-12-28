# BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42

## Resumen

M4a (ours) es un modelo de clasificación de jets para física de colisionadores desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro del estudio de simulación Track 1 del proyecto collider-physics-machine-learning. Su tarea es separar jets ligeros de quark y gluón (gluón = 0, quark = 1) a partir de cuatro-momentos aproximadamente sin masa, identidades de partícula gruesas y carga, con hasta 128 partículas por jet.

Arquitectura Lorentz-equivariante de tipo transformer sobre conjuntos de partículas: 12 bloques, 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, con dropout de 0,05. El modelo tiene 2.327.860 parámetros totales (2.311.476 entrenables) y se entrenó en FP32 con entropía cruzada, optimizador SplitBlockMuon y AdamW auxiliar.

Es relevante ahora porque forma parte de una comparación controlada frente a L-GATr-slim (Petitjean et al., arXiv:2512.17011) con el mismo protocolo y las mismas entradas, y porque todos los pesos, registros de entrenamiento y revisión independiente están publicados. Los resultados son exploratorios: el autor advierte explícitamente de que no se demuestra una ganancia arquitectónica, ni sensibilidad a detectores reales, ni generalización a otras semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Lorentz-equivariante sobre partículas (12 bloques, 8 cabezas, 32 canales vectoriales, 96 canales escalares) |
| Parametros totales | 2.327.860 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto; entrada de hasta 128 partículas por jet |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | No aplica (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (pesos locales publicados en el repositorio del proyecto; tamaño de repo en HF: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer equivariante bajo Lorentz sobre conjuntos de partículas. Cada bloque procesa simultáneamente representaciones escalares (96 canales) y vectoriales (32 canales) con 8 cabezas de atención, dropout de 0,05 y hasta 128 partículas por jet. La equivariancia se refiere a la acción conjunta prevista sobre las partículas retenidas y los vectores de referencia; la precisión finita, la selección de partículas y las referencias fijas limitan la simetría efectiva. La implementación añade acoplamiento escalar-vectorial y un sesgo de pares en el sistema de reposo respecto al backbone previo.

El entrenamiento usa entropía cruzada en FP32 con semilla 42, SplitBlockMuon con tasa 0,0005 y decaimiento 0,15, más AdamW auxiliar con tasa 0,0003 y decaimiento 0,01. Microbatch de 32 × 4 lotes acumulados, warmup lineal durante 1.000 actualizaciones y schedule coseno planificado a 100.000 pasos. Se validó cada 5.000 pasos sobre los primeros 64.000 jets de validación; el mejor AUC registrado seleccionó el paso 90.000 y el último guardado es el 100.000. El checkpoint seleccionado obtuvo 0,913598 de AUC en validación completa. Tiempo de entrenamiento registrado: 21.205,19 s; pico de asignación de PyTorch: 2,296 GiB.

Los datos proceden de Pythia (jets ligeros) según un split local de archivos, con identidades de partícula y carga como entradas adicionales. La comparación con generador usa Herwig con pesos congelados.

## Capacidades

- Clasificación binaria de jets ligeros: gluón (0) frente a quark (1) en eventos simulados de colisionadores.
- Procesamiento de conjuntos de hasta 128 partículas por jet con cuatro-momentos aproximadamente sin masa.
- Uso de identidades de partícula gruesas y carga como características de entrada.
- Equivariancia Lorentz aproximada en la acción conjunta sobre partículas y vectores de referencia.
- Inferencia en PyTorch en FP32 con pesos congelados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador numérico de dominio específico.

## Casos de uso

- Etiquetado de jets en estudios de simulación: separar quark y gluón en muestras de Pythia para análisis de física de sabor ligero, usando el checkpoint seleccionado en el paso 90.000 con AUC de validación de 0,913598.
- Línea base reproducible para investigación: comparar recetas de entrenamiento (Muon frente a AdamW) sobre el mismo split y las mismas entradas, dado que el proyecto publica logs, identificadores de checkpoint y registro de ejecución.
- Evaluación de transferencia entre generadores: aplicar los pesos congelados a jets de Herwig y medir la caída de precisión (71,376 % de accuracy y AUC 0,809190 en la tabla del autor) para estudiar la sensibilidad al generador.
- Estudio de calibración de probabilidades: analizar ECE y NLL con y sin reoptimización de temperatura (ECE 0,011986 y ECE(T) 0,003101 en Pythia) en pipelines de puntuación de jets.
- Análisis de umbrales de selección: transferir umbrales de validación de Pythia sin cambios a otra simulación para medir conteos de aprobados, útil en estudios de robustez de cortes.
- Docencia y prototipado en ML para física de altas energías: modelo pequeño (2,3 M de parámetros), entrenable con un pico de 2,296 GiB de memoria y 21.205 s de tiempo registrado, adecuado para reproducir un experimento completo en hardware modesto.
- Referencia frente a baselines Lorentz-equivariantes: usar el modelo como punto de comparación local frente a L-GATr-slim con las mismas entradas de identidad de partícula.

## Benchmarks y rendimiento

Métricas del autor en jets de test de Pythia (intervalos de 2.000 réplicas bootstrap estratificadas por clase, temperaturas fijas; las diferencias restan el modelo derecho al izquierdo):

| Metrica | M4a (ours) | L-GATr-slim (prior) | Diferencia | Rango pareado 95% | Favor |
|---|---:|---:|---:|---|---|
| Accuracy ↑ | 84,301 % | 84,309 % | -0,008 pp | [-0,076 pp, +0,058 pp] | Sin resolver |
| AUC ↑ | 0,914528 | 0,914699 | -0,000171 | [-0,000372, +0,000013] | Sin resolver |
| NLL ↓ | 0,370976 | 0,370019 | +0,000957 | [+0,000538, +0,001411] | L-GATr-slim |
| NLL(T) ↓ | 0,370205 | 0,369864 | +0,000341 | [-0,000046, +0,000752] | Sin resolver |
| R50 ↑ | 41,88 | 42,00 | -0,12 | [-0,96, +0,71] | Sin resolver |
| R30 ↑ | 105,15 | 109,29 | -4,14 | [-7,72, -0,56] | L-GATr-slim |
| Brier ↓ | 0,114686 | 0,114503 | +0,000182 | [+0,000020, +0,000351] | L-GATr-slim |
| ECE ↓ | 0,011986 | 0,006288 | +0,005698 | [+0,004773, +0,006229] | Descriptivo |
| ECE(T) ↓ | 0,003101 | 0,002675 | +0,000427 | [-0,001022, +0,001501] | Descriptivo |

Métricas en jets de test de Herwig con pesos congelados:

| Metrica | M4a (ours) | L-GATr-slim (prior) | Diferencia | Rango pareado 95% | Favor |
|---|---:|---:|---:|---|---|
| Accuracy ↑ | 71,376 % | 71,310 % | +0,066 pp | [-0,019 pp, +0,145 pp] | Sin resolver |
| AUC ↑ | 0,809190 | 0,809370 | -0,000181 | [-0,000499, +0,000122] | Sin resolver |
| NLL ↓ | 0,610429 | 0,603566 | +0,006863 | [+0,006260, +0,007466] | L-GATr-slim |
| NLL(T) ↓ | 0,596302 | 0,596615 | -0,000314 | No disponible | Sin resolver |

No se publican resultados de benchmarks de NLP (MMLU, HumanEval, GSM8K) por tratarse de un modelo de física de partículas.

## Requisitos de hardware

- VRAM para inferencia: el entrenamiento registró un pico de asignación de PyTorch de 2,296 GiB (contador de asignación, sin memoria reservada no usada). Para inferencia en FP32 con hasta 128 partículas por jet, el consumo es del orden de giB, aunque no se publica una medición específica de inferencia.
- GPU recomendadas: no disponible en la información proporcionada. Con 2,3 M de parámetros, cualquier GPU con unos pocos GiB de VRAM es suficiente; no hay recomendación oficial del autor.
- Cabe en GPU de consumo: sí, por tamaño del modelo y pico de memoria de entrenamiento de 2,296 GiB; no se especifican modelos concretos.
- Opciones de despliegue: PyTorch (formato de pesos del proyecto). No hay publicación de pesos en GGUF ni compilación para vLLM, llama.cpp, Ollama o TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el único tiempo publicado es el de entrenamiento (21.205,19 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (Pythia test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M4a (ours) | 2.327.860 | Hasta 128 partículas por jet | AUC 0,914528; accuracy 84,301 %; NLL 0,370976 | MIT | Pesos locales en el repositorio del proyecto; repo en HF con 0,0 GB |
| L-GATr-slim (prior) | No disponible en la información | Mismas entradas de identidad de partícula que M4a | AUC 0,914699; accuracy 84,309 %; NLL 0,370019 | No disponible en la información | Baseline refrescado en el mismo protocolo local |
| B1 (prior) | No disponible | No disponible | No disponible | No disponible | Backbone previo del estudio |
| B2 (prior, ampliado aquí) | No disponible; anchura de canales escalares ampliada | No disponible | No disponible | No disponible | Receta y pesos locales |
| B5a (prior, pausado) | No disponible | No disponible | Sin puntuación de test (detenido antes de la evaluación final) | No disponible | Pausado |

Diferencias metodológicas declaradas por el autor: el proyecto añade acoplamiento escalar-vectorial y sesgo de pares en reposo en los modelos extendidos; las recetas de entrenamiento y los pesos ajustados son locales; las diferencias entre papers y ejecuciones de entrenamiento independientes no miden transferencia ni ganancia arquitectónica.

## Limitaciones y advertencias

- Resultados exploratorios: el autor advierte de que no se deduce ningún efecto arquitectónico confirmado, ni sensibilidad a detectores reales, ni generalización a otras semillas de entrenamiento.
- Un único checkpoint seleccionado (paso 90.000 de 100.000) representa los resultados; el último guardado no es el evaluado.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre splits de Top y falló un control de etiquetas mezcladas.
- La equivariancia Lorentz es aproximada: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría.
- La reoptimización de temperatura en el análisis filtrado puede alterar las puntuaciones calibradas sin eliminar ningún jet; la comparación entre generadores mantiene fijas las temperaturas originales de Pythia.
- Los intervalos de confianza son estrechos y favorables al baseline en NLL, R30 y Brier en Pythia, y en NLL en Herwig; el modelo no supera claramente a L-GATr-slim.
- Entradas limitadas a jets ligeros simulados con hasta 128 partículas; no se documenta uso con datos de detector real ni con jets pesados.
- Licencia MIT, sin restricciones adicionales conocidas para uso comercial, pero sin garantías de validez física de las predicciones.
- Sin documentación de idiomas, cuantización ni pipeline de despliegue estándar.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42
- Repositorio del proyecto (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Documentación de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Definiciones de entradas y splits: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Comparación QG y protocolo: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-comparison.md
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registro de la ejecución: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_m4a_qg_exp_muon_reg_s42.json
- Logs e identificadores de checkpoint: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Pythia light-flavor jets (Zenodo): https://zenodo.org/records/3164691
- L-GATr-slim (Petitjean et al.): https://arxiv.org/abs/2512.17011
