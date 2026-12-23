# BurnyCoder/collider-ml-qg-slim-followup-s42

## Resumen

`collider-ml-qg-slim-followup-s42` es un modelo experimental de clasificación de jets (jet tagging) desarrollado por Libor "Burny" Burian (Hypercurious Lab) para distinguir entre jets de quarks ligeros y gluones en colisiones simuladas de física de partículas. Se trata de un clasificador binario basado en la arquitectura L-GATr-slim, una red de atención sobre grafos con simetría de Lorentz, entrenado desde cero sobre datos generados con Pythia 8.226.

El modelo tiene 2.014.786 parámetros entrenables (2.031.202 totales) y recibe como entrada las componentes de momento sin masa de hasta 128 constituyentes del jet, junto con categorías de partícula, carga y vectores fijos de haz y tiempo. La salida son dos logits que, tras aplicar softmax, proporcionan una probabilidad de que el jet provenga de un quark.

Su relevancia es metodológica: forma parte de un estudio de "hill climbing" que compara esta configuración slim con la variante M4a del mismo autor, documentando intervalos de confianza por remuestreo, evidencia de reproducibilidad y una evaluación cruzada con el generador Herwig. No es un modelo de propósito general ni está pensado para datos reales de detector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim (red de atención sobre grafos con simetría de Lorentz, variante de L-GATr) |
| Parametros totales | 2.031.202 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de hasta 128 constituyentes por jet |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico, sin capacidades de lenguaje) |
| Licencia | no disponible en los metadatos; el material de jets derivado se cita bajo CC BY 4.0 |
| Formato de pesos | PyTorch (`model_weights.pt`) con `config.yaml` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura L-GATr-slim, una red de atención sobre grafos diseñada para datos de física de altas energías con simetría de Lorentz, descrita en el artículo arXiv:2512.17011 y con implementación upstream en el repositorio `heidelberg-hepml/lgatr`. Cada jet se representa como un grafo de hasta 128 constituyentes con sus momentos sin masa, categorías de partícula y carga, más vectores fijos de haz y tiempo. La red produce dos logits y la probabilidad de quark se obtiene mediante softmax (el score de quark se ordena por el segundo logit menos el primero).

El entrenamiento se realizó desde cero con entropía cruzada, semilla 42 y 100.000 actualizaciones del optimizador sobre una muestra de sabor ligero de Pythia 8.226 dividida localmente por ficheros. El paso 95.000 maximizó el AUC de validación (0.913104) sobre los primeros 64.000 jets de validación. No se distribuye el estado del optimizador. El autor documenta una interrupción por reinicio de la aplicación antes de la primera validación (último paso registrado: 2.400 tras 392,91 segundos de entrenamiento) y evidencia de recuperación que reproduce 9 campos en 13 entradas de log.

## Capacidades

- Clasificación binaria de jets: distingue jets de quark ligero (etiqueta 1) frente a gluón (etiqueta 0) en muestras simuladas.
- Procesamiento de grafos de constituyentes: maneja hasta 128 partículas por jet con momento, categoría y carga.
- Salida probabilística calibrada: dos logits convertibles a probabilidad mediante softmax, con métricas de calibración (ECE, Brier) reportadas.
- Evaluación cruzada entre generadores: el autor reporta el comportamiento del modelo M4a sobre jets de Herwig, con una variación de pérdida de +0,239453 nats respecto a Pythia.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Estudios de etiquetado de jets en simulación: el modelo sirve como línea base reproducible para comparar arquitecturas de jet tagging sobre muestras de Pythia, con métricas de AUC, NLL y tasas de rechazo (R50, R30) ya documentadas.
- Validación de pipelines de entrenamiento en física de partículas: al incluir `config.yaml`, `fit.json` y evidencia de recuperación tras interrupción, es útil para verificar que un pipeline reproduce resultados a precisión registrada.
- Análisis de sensibilidad a la calibración: sus métricas ECE (0,006288) y ECE(T) (0,002675) permiten estudiar técnicas de calibración de clasificadores en datos de colisionador.
- Comparación entre generadores (Pythia frente a Herwig): el estudio asociado cuantifica el desplazamiento de la pérdida al aplicar pesos entrenados en Pythia sobre jets de Herwig, útil para evaluar robustez frente a cambios de generador.
- Investigación metodológica sobre intervalos de confianza: los intervalos por remuestreo punto a punto publicados sirven como ejemplo de evaluación estadística de clasificadores fijos.
- Docencia y prototipado en ML para física de altas energías: con 2 millones de parámetros y pesos en PyTorch, el modelo es ligero y adecuado para experimentos académicos de grafos con simetría de Lorentz.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 200.000 jets de Pythia (comparación M4a frente a slim):

| Pythia | Accuracy | AUC | NLL | NLL(T) | R50 | R30 | T | Brier | ECE | ECE(T) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M4a | 0.843015 | 0.914528 | 0.370976 | 0.370205 | 41.88 | 105.15 | 1.078389 | 0.114686 | 0.011986 | 0.003101 |
| Slim | 0.843090 | 0.914699 | 0.370019 | 0.369864 | 42.00 | 109.29 | 1.039211 | 0.114503 | 0.006288 | 0.002675 |

Diferencia de pérdida bruta M4a menos slim: +0,000957 [+0,000538, +0,001411] nats por jet (intervalos de remuestreo al 95 % puntuales para clasificadores fijos; excluyen incertidumbre de entrenamiento y de simulación). El autor señala que la pérdida observada menor para slim contradice la predicción direccional.

Evaluación cruzada con Herwig: aplicar los pesos de M4a a 200.000 jets de Herwig cambió la pérdida bruta en +0,239453 [+0,234955, +0,243910] nats respecto a Pythia. La evaluación de slim sobre Herwig está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,03 millones de parámetros en precisión simple, el modelo ocupa del orden de 8 MB en pesos, por lo que la memoria dominante será la de los datos de entrada (grafos de hasta 128 constituyentes por jet).
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch es suficiente por tamaño de modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con PyTorch, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: PyTorch con `model_weights.pt` y `config.yaml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUC (Pythia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| collider-ml-qg-slim-followup-s42 (slim) | 2.031.202 totales | hasta 128 constituyentes | 0.914699 | no disponible | Hugging Face, pesos PyTorch |
| M4a (mismo autor, extensión local) | no disponible en la información | hasta 128 constituyentes | 0.914528 | no disponible | Estudio del autor |
| L-GATr-slim (arquitectura upstream) | no disponible | grafos de constituyentes | no disponible | no disponible | Repositorio `heidelberg-hepml/lgatr` |

No se dispone de datos de otros clasificadores de jet tagging en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Modelo exclusivamente para estudios de simulación: no hay validación sobre datos reales de detector.
- Un solo seed (42): no permite medir la variabilidad del entrenamiento.
- Los resultados de test de Pythia para M4a eran conocidos antes de este estudio, lo que introduce un sesgo metodológico reconocido por el autor.
- Los priors de clase, la selección de eventos, el generador, las definiciones de entrada y la respuesta del detector pueden alterar el rendimiento.
- El desplazamiento de pérdida observado al pasar de Pythia a Herwig (+0,239453 nats) indica sensibilidad al generador de simulación.
- La evaluación de slim sobre Herwig está pendiente.
- Licencia no disponible en los metadatos; el material de jets derivado de Komiske, Metodiev y Thaler y de Pathak, Komiske, Metodiev y Schwartz se cita bajo CC BY 4.0, pero la licencia de los pesos no se especifica.
- No se distribuye el estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- Los intervalos de confianza publicados son de remuestreo puntual para clasificadores fijos y excluyen la incertidumbre de entrenamiento y de simulación.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, visión ni multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-qg-slim-followup-s42
- Colección del autor: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Estudio: https://github.com/BurnyCoder/collider-physics-machine-learning
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Método y resultados: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-comparison.md
- Reproducibilidad: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/reproducibility.md
- Implementación de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/tree/bc10096241620177e6103325a7f476c589f97310
- Evidencia de recuperación tras interrupción: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-precheckpoint.md
- Lecturas emparejadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/paired-readouts.md
- Arquitectura original (arXiv:2512.17011): https://arxiv.org/abs/2512.17011
- Repositorio upstream L-GATr: https://github.com/heidelberg-hepml/lgatr
- Pythia 8.226: https://doi.org/10.5281/zenodo.3164691
- Material de jets (Komiske, Metodiev y Thaler): https://doi.org/10.5281/zenodo.3164691
- Material de jets (Pathak, Komiske, Metodiev y Schwartz): https://doi.org/10.5281/zenodo.3066475
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
