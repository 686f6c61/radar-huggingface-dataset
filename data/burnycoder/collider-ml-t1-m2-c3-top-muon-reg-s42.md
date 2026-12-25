# BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42

## Resumen

M2v3 es un modelo de clasificación de jets para física de altas energías desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un estudio de simulación denominado Track 1. La tarea es *jet tagging* sobre el Top Tagging Reference Dataset: distinguir jets de QCD (clase 0) frente a jets de top hadrónico (clase 1) a partir de los cuadrimomentos de las partículas constituyentes.

Arquitectura de tipo transformer con bloques que combinan canales vectoriales y escalares (GLU conjunto vector–escalar) y un sesgo de pares suave en el sistema de reposo, con intención de equivarianza de Lorentz sobre las partículas retenidas y los vectores de referencia. Cuenta con 2.327.284 parámetros (2.310.900 entrenables), 12 bloques y 8 cabezas de atención, con un máximo de 128 partículas por jet.

Es relevante ahora porque forma parte de una comparación directa con L-GATr-slim de Petitjean et al. (arXiv:2512.17011) sobre el mismo dataset y con recetas de entrenamiento locales, publicando intervalos bootstrap pareados de las diferencias. El autor advierte explícitamente de que los resultados son exploratorios y no demuestran un efecto arquitectónico confirmado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con GLU vector–escalar acoplado y sesgo de pares en sistema de reposo (Lorentz-equivariant) |
| Parámetros totales | 2.327.284 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada máxima: 128 partículas por jet) |
| Tipos de cuantización | No disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | No aplica (modelo de clasificación numérica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos de PyTorch; el repositorio ocupa 0.0 GB) |

## Arquitectura y entrenamiento

El modelo consta de 12 bloques con 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, con dropout de 0,05. Las entradas derivan de los cuadrimomentos de las partículas constituyentes del jet. La equivarianza declarada se refiere a la acción conjunta prevista sobre las partículas retenidas y los vectores de referencia; el propio autor señala que la precisión finita, la selección de partículas y el uso de referencias fijas limitan esa simetría.

El entrenamiento utilizó entropía cruzada en FP32 con semilla 42, optimizador SplitBlockMuon a 0,0005 con decaimiento 0,15 y AdamW auxiliar a 0,0003 con decaimiento 0,01. Se empleó microbatch de 32 con 4 acumulaciones, calentamiento lineal durante 1.000 actualizaciones y planificación coseno prevista para 100.000 pasos, con validación cada 5.000 pasos sobre los primeros 64.000 jets de validación. El mejor AUC registrado seleccionó el paso 100.000, que fue también el último guardado. El tiempo de entrenamiento registrado fue de 23.662,05 s y la asignación máxima de memoria de 2,314 GiB. No se documenta RLHF, DPO ni otra etapa de ajuste por preferencias.

## Capacidades

- Clasificación binaria de jets: QCD (0) frente a top hadrónico (1).
- Puntuación continua utilizable para selección por umbral y rechazo (R50, R30) además de decisión binaria.
- Procesamiento de hasta 128 partículas por jet, con entradas derivadas de cuadrimomentos.
- Diseño orientado a equivarianza de Lorentz sobre partículas y vectores de referencia.
- Calibración de probabilidades, evaluada con Brier y ECE y con temperatura ajustada (ECE(T)).
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Evaluación de métricas de selección en análisis de física: el modelo permite comparar curvas de rechazo frente a eficiencia (R50, R30) usando la misma selección de datos y pesos que el resto del pipeline, lo que facilita atribuir diferencias a la arquitectura o a la receta de entrenamiento.
- Estudio de equivarianza y simetría: al incluir un sesgo de pares en el sistema de reposo y acoplamiento vector–escalar, sirve como banco de pruebas para medir cuánto aporta cada componente simétrico en una tarea con estructura geométrica conocida.
- Prototipado de clasificadores de jets con presupuesto reducido: con 2,3 M de parámetros y un pico de 2,314 GiB de memoria, el modelo puede entrenarse en una sola GPU de gama alta para comparativas internas en investigación.
- Reproducción de resultados en Linux/PyTorch: la licencia MIT y el código público permiten reentrenar y verificar la receta completa, incluyendo semilla y planificación de optimizador, dentro de un flujo de estudio académico.
- Docencia y formación en machine learning para física de partículas: el tamaño reducido y la disponibilidad del dataset de Zenodo hacen viable usarlo como ejemplo reproducible de clasificación con estructura geométrica.
- Benchmarking de optimizadores de segunda generación: al usar SplitBlockMuon junto a AdamW auxiliar con registros de rendimiento y tiempos publicados, sirve como caso de estudio para medir convergencia y coste de entrenamiento de optimizadores de tipo Muon en tareas de clasificación pequeñas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test completo de Top Tagging, comparando M2v3 con B2 (modelo previo con canales escalares ensanchados). Las diferencias restan el modelo de la derecha al de la izquierda; los intervalos son bootstrap pareados al 95 % sobre 2.000 remuestreos (rechazo: 100.000 extracciones).

| Métrica | M2v3 (este) | B2 (previo, ensanchado) | Izquierda − derecha | Rango pareado 95 % | ¿Intervalo excluye cero? |
|---|---:|---:|---:|---:|---|
| Accuracy ↑ | 94,295 % | 94,168 % | +0,127 pp | [+0,087 pp, +0,166 pp] | Sí, a favor de M2v3 |
| AUC ↑ | 0,987298 | 0,986720 | +0,000578 | [+0,000506, +0,000648] | Sí, a favor de M2v3 |
| NLL ↓ | 0,142859 | 0,145948 | −0,003089 | [−0,003481, −0,002686] | Sí, a favor de M2v3 |
| NLL(T) ↓ | 0,141886 | 0,144969 | −0,003083 | [−0,003430, −0,002721] | Sí, a favor de M2v3 |
| R50 ↑ | 573,62 | 531,35 | +42,27 | [−0,00, +84,35] / 100.000 extracciones [+3,01, +84,67] | Sin resolver a 2.000; a favor de M2v3 con 100.000 |
| R30 ↑ | 2347,84 | 2294,48 | +53,36 | [−335,91, +506,96] | Sin resolver |
| Brier ↓ | 0,042175 | 0,043110 | −0,000934 | [−0,001071, −0,000803] | Sí, a favor de M2v3 |
| ECE ↓ | 0,007588 | 0,007426 | +0,000162 | [−0,000229, +0,000551] | Descriptivo |
| ECE(T) ↓ | 0,001435 | 0,001386 | +0,000049 | [−0,000522, +0,000719] | Descriptivo |
| Tiempo de entrenamiento ↓ | 6,573 h | 4,589 h | +1,984 h | — | Descriptivo |

AUC en validación completa del checkpoint seleccionado: 0,986785. Sobre el conjunto de test de 404.000 jets, 4.727 coinciden con entradas de entrenamiento; el subconjunto filtrado posterior queda en 396.909 jets. El autor indica que los resultados son exploratorios, con una sola semilla y selección posterior al análisis.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el entrenamiento reporta un pico de 2,314 GiB con microbatch de 32 y acumulación de 4. Con 2,3 M de parámetros, la inferencia cabe holgadamente en cualquier GPU de consumo con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte de PyTorch en FP32; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, A100 o H100, sin necesidad de GPU de centro de datos.
- Despliegue: bucle de inferencia en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El único dato de coste publicado es el tiempo de entrenamiento (6,573 h para M2v3) y la asignación máxima de memoria (2,314 GiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | AUC (test) | Notas |
|---|---|---|---|---|---|
| M2v3 (BurnyCoder) | 2.327.284 | Hasta 128 partículas por jet | MIT | 0,987298 | GLU vector–escalar + sesgo de pares en reposo |
| B2 (modelo previo, ensanchado) | No disponible | Hasta 128 partículas por jet | No documentada en los datos | 0,986720 | Backbone previo con canales escalares ampliados |
| B1 (modelo previo) | No disponible | Hasta 128 partículas por jet | No documentada en los datos | No disponible | Backbone original, usado como control |
| L-GATr-slim (Petitjean et al., arXiv:2512.17011) | No disponible | Hasta 128 partículas por jet | No documentada en los datos | No disponible | Modelo de referencia de la literatura; la implementación local añade acoplamiento escalar–vectorial y sesgo de pares |

## Limitaciones y advertencias

- Los resultados son exploratorios: el propio autor señala que no se demuestra ningún efecto arquitectónico confirmado.
- Un único seed (42) y selección posterior al análisis impiden atribuir las diferencias a la arquitectura.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre particiones de Top Tagging y falló un control de etiquetas aleatorizadas.
- Filtrado del test: de 404.000 jets, 4.727 coinciden con entradas de entrenamiento; el filtrado no puede revertir el entrenamiento ni la selección del checkpoint.
- La equivarianza de Lorentz es solo intencional: la precisión finita, la selección de partículas y el uso de referencias fijas limitan la simetría real.
- Comparaciones de rechazo sin resolver para R30 y para R50 con el control B1; para R50 frente a B2, el intervalo a 2.000 remuestreos incluye el cero.
- Cambios combinados mid-pass (reinicio a mitad de pasada) presentes en los ajustes de M2v2 y M2v3 pero ausentes en las líneas base, lo que rompe la equivalencia de presupuestos de entrenamiento.
- No hay evidencia de sensibilidad a detectores reales ni de generalización a otras semillas.
- Licencia MIT: permite uso comercial sin restricciones de reclamación de patentes explícitas en la documentación facilitada; no se documentan limitaciones de idioma por aplicabilidad nula a texto.

## Enlaces

- [Hugging Face: BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42](https://huggingface.co/BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42)
- [Colección de física de colisionadores en Hugging Face](https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb)
- [Repositorio GitHub del proyecto](https://github.com/BurnyCoder/collider-physics-machine-learning)
- [Paper](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf)
- [Resultados interactivos](https://burnycoder.github.io/collider-physics-machine-learning/)
- [Documentación de datasets y particiones](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md)
- [Documentación de arquitectura](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md)
- [Revisión independiente](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md)
- [Registros de entrenamiento](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md)
- [Todas las comparaciones pareadas](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md)
- [Análisis de solapamiento de fuentes en Top Tagging](https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md)
- [Top Tagging Reference Dataset (Zenodo)](https://zenodo.org/records/2603256)
- [Petitjean et al., arXiv:2512.17011](https://arxiv.org/abs/2512.17011)
