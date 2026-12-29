# BurnyCoder/collider-ml-qg-slim-followup-s42

## Resumen

`collider-ml-qg-slim-followup-s42` es un modelo neuronal de clasificación de jets (jet tagging) desarrollado por Libor "Burny" Burian (Hypercurious Lab) para distinguir jets de quark ligero de jets de gluón en simulaciones de colisiones de partículas. Se basa en la arquitectura L-GATr slim, una red de atención de grafos Lorentz-equivariante descrita en el paper arXiv:2512.17011, y se entrenó desde cero con semilla 42 y 100.000 actualizaciones del optimizador.

El modelo tiene 2.014.786 parámetros entrenables (2.031.202 totales) y procesa hasta 128 constituyentes por jet, usando momentos sin masa, categorías de partícula, carga y vectores fijos de haz y tiempo. La salida son dos logits (gluón = 0, quark = 1) interpretables mediante softmax y, alternativamente, mediante la diferencia entre el segundo y el primer logit.

Es relevante como baseline reproducible y de bajo coste computacional para estudios de machine learning en física de colisiones: el autor publica evidencia de validación, intervalos de remuestreo al 95 % y comparativas frente a su extensión M4a y frente a jets generados con Herwig, además de todo el código de entrenamiento y reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr slim (red de atención de grafos Lorentz-equivariante); arquitectura original descrita en arXiv:2512.17011 |
| Parametros totales | 2.031.202 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de hasta 128 constituyentes por jet |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico para física de partículas, sin entrada de texto) |
| Licencia | No disponible en la información proporcionada; el material de jets adaptado de Komiske, Metodiev y Thaler y de Pathak et al. está bajo CC BY 4.0 |
| Formato de pesos | PyTorch state dictionary (`model_weights.pt`, SHA-256 `758d5316e08624c40fa1e75be82173d0df52f02539d9f324aa15742faa87ddad`) junto con `config.yaml` |

## Arquitectura y entrenamiento

El modelo es una instancia de la arquitectura L-GATr slim, una red de atención de grafos con equivariancia de Lorentz aplicada a nubes de constituyentes de jets. La entrada combina momentos sin masa de los constituyentes, categorías de partícula y carga, junto con vectores fijos de haz y tiempo; se conservan como máximo 128 constituyentes por jet. La cabeza de salida emite dos logits cuya softmax da la probabilidad bruta de quark, y la puntuación de quark también puede calcularse como la diferencia entre el segundo logit y el primero.

El entrenamiento se realizó desde cero con pérdida de entropía cruzada, semilla 42 y 100.000 actualizaciones del optimizador. El paso 95.000 maximizó el AUC de validación (0,913104) sobre los primeros 64.000 jets de validación. Los datos proceden de una muestra de sabor ligero de Pythia 8.226, dividida localmente por archivo, donde las etiquetas gluón = 0 y quark = 1 son etiquetas de simulación. El autor documenta una interrupción por reinicio de la aplicación antes de la primera validación: el último paso registrado fue 2.400 tras 392,91 segundos de entrenamiento, y la reproducción desde la inicialización coincidió en los 9 campos comprobados de las 13 entradas de log a la precisión registrada.

## Capacidades

- Clasificación binaria de jets en dos clases: gluón (0) y quark ligero (1), con probabilidad obtenible por softmax o por la diferencia entre logits.
- Procesamiento de hasta 128 constituyentes por jet con sus momentos sin masa, categorías de partícula y carga.
- Incorporación de información global del evento mediante vectores fijos de haz y tiempo.
- Evaluación de calibración y métricas de rechazo (R50, R30, Brier, ECE, NLL) mediante los readouts publicados por el autor.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades de agente, visión, audio ni multilingüismo, por tratarse de un modelo numérico específico de física de partículas.

## Casos de uso

- Estudios de jet tagging en simulación: clasificar muestras de Pythia 8.226 en jets de quark ligero frente a gluón para validar metodologías de aprendizaje en física de altas energías, con un coste de entrenamiento muy bajo (2 millones de parámetros).
- Baseline reproducible para comparativas de arquitecturas: sirve como referencia misma anchura frente a extensiones como M4a en evaluaciones con pérdida NLL, AUC, Brier y ECE documentadas.
- Análisis de transferencia entre generadores: medir la degradación de la pérdida al aplicar los mismos pesos a jets de Herwig frente a Pythia, útil para estudiar sesgos de simulador.
- Investigación sobre calibración de clasificadores: las métricas ECE y Brier publicadas permiten usar el modelo para probar técnicas de calibración en problemas de física.
- Prototipado de pipelines de entrenamiento: el repositorio incluye `config.yaml`, `fit.json`, `examples.json` y la implementación de entrenamiento para validar flujos de reproducción estricta del state dictionary.
- Educación y divulgación: ejemplo de uso de redes equivariantes de Lorentz aplicadas a datos de colisionador, con casos de validación mostrados fila a fila en la model card.
- Detección de deriva entre generadores: comparar el intervalo de pérdida M4a menos slim entre Pythia y Herwig para cuantificar cambios de brecha entre modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre jets de Pythia y Herwig (200.000 jets para la comparativa de pérdida; resto según tabla del autor):

| Generador | Modelo | Accuracy | AUC | NLL | NLL(T) | R50 | R30 | T | Brier | ECE | ECE(T) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Pythia | M4a | 0,843015 | 0,914528 | 0,370976 | 0,370205 | 41,88 | 105,15 | 1,078389 | 0,114686 | 0,011986 | 0,003101 |
| Pythia | Slim | 0,843090 | 0,914699 | 0,370019 | 0,369864 | 42,00 | 109,29 | 1,039211 | 0,114503 | 0,006288 | 0,002675 |
| Herwig | M4a | 0,713760 | 0,809190 | 0,610429 | 0,596302 | 12,92 | 39,11 | 1,078389 | 0,200418 | 0,102902 | 0,091409 |
| Herwig | Slim | 0,713100 | 0,809370 | 0,603566 | 0,596615 | 12,93 | 39,79 | 1,039211 | 0,199314 | 0,098744 | 0,092838 |

Diferencias reportadas por el autor:

- Pythia, M4a menos slim: +0,000957 [+0,000538, +0,001411] nats por jet en pérdida bruta; el resultado observado contradice la predicción direccional y favorece a slim.
- Cambio de M4a al pasar de Pythia a Herwig: +0,239453 [+0,234955, +0,243910] nats.
- Herwig, M4a menos slim: +0,006863 [+0,006260, +0,007466] nats; el cambio de brecha entre generadores fue +0,005906 [+0,005161, +0,006631] nats.
- Los corchetes son intervalos de remuestreo puntuales al 95 % para clasificadores fijos; omiten variabilidad de entrenamiento e incertidumbre sobre la concordancia de los simuladores con jets reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2,03 millones de parámetros y hasta 128 constituyentes por jet, el modelo es de tamaño muy reducido y probablemente cabe en memoria de cualquier GPU consumer moderna, pero no hay cifras publicadas.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el entrenamiento y la inferencia son compatibles con GPUs de gama consumer, aunque no se declara hardware de referencia.
- Cabe en GPU consumer: no cuantificado; por número de parámetros, sí es compatible con GPUs consumer estándar.
- Opciones de despliegue: el autor indica usar `model_weights.pt` con `config.yaml` y la implementación de PyTorch del repositorio de entrenamiento para restaurar el state dictionary de forma estricta. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (Pythia AUC / NLL) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| collider-ml-qg-slim-followup-s42 (slim) | 2,03 M | Hasta 128 constituyentes | 0,914699 / 0,370019 | No disponible | Hugging Face, 180 descargas |
| M4a (misma familia, extensión del autor) | No disponible en la información | No disponible | 0,914528 / 0,370976 | No disponible | Referenciado en la model card |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso previsto solo para estudios de simulación; no hay validación sobre datos reales de detector.
- Un único seed no permite medir la variabilidad de entrenamiento.
- Los resultados de test de Pythia para M4a eran conocidos antes del estudio, lo que puede introducir sesgo en la comparativa.
- El rendimiento depende de los priors de clase, la selección de eventos, el generador, la definición de entradas y la respuesta del detector; Herwig muestra una caída notable de AUC (en torno a 0,809 frente a 0,914 en Pythia).
- Los intervalos de confianza son de remuestreo puntual y omiten variabilidad de entrenamiento y la incertidumbre sobre la concordancia de los simuladores con datos reales.
- La licencia del modelo no está indicada en la información proporcionada; el material de jets adaptado de Komiske, Metodiev y Thaler y de Pathak et al. está bajo CC BY 4.0.
- No se distribuye estado del optimizador; la reproducción estricta requiere el commit concreto del repositorio de entrenamiento.
- Limitaciones de contexto o idioma: no aplican, ya que no se trata de un modelo de lenguaje.
- Riesgo de alucinación: no aplica en el sentido habitual; sí existe riesgo de generalización incorrecta a generadores o condiciones distintas de las de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-qg-slim-followup-s42
- Colección Collider Physics ML Hillclimbing: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Estudio (repositorio principal): https://github.com/BurnyCoder/collider-physics-machine-learning
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Método y resultados de comparativa qg: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-comparison.md
- Reproducibilidad: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/reproducibility.md
- Readouts emparejados: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/paired-readouts.md
- Evidencia de recuperación tras interrupción: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/qg-precheckpoint.md
- Implementación de entrenamiento (commit): https://github.com/BurnyCoder/collider-physics-machine-learning/tree/bc10096241620177e6103325a7f476c589f97310
- Arquitectura original (arXiv): https://arxiv.org/abs/2512.17011
- Upstream L-GATr: https://github.com/heidelberg-hepml/lgatr
- Pythia 8.226 (Zenodo): https://doi.org/10.5281/zenodo.3164691
- Material de jets Komiske, Metodiev y Thaler (Zenodo): https://doi.org/10.5281/zenodo.3066475
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
