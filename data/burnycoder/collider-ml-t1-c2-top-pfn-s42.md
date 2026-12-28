# BurnyCoder/collider-ml-t1-c2-top-pfn-s42

## Resumen

C2 (prior, adapted here) · Local PFN es una implementación local de una Particle Flow Network (PFN) para etiquetado de jets (*jet tagging*) en física de colisiones de alta energía, publicada por Libor "Burny" Burian (Hypercurious Lab) bajo el identificador `BurnyCoder/collider-ml-t1-c2-top-pfn-s42`. El modelo clasifica jets como QCD (clase 0) o top hadrónico (clase 1) a partir de las cuatro-momentos de hasta 128 partículas constituyentes por jet, usando el conjunto de referencia Top Tagging Reference Dataset.

El modelo es un *baseline* de un estudio de simulación: una PFN adaptada de Komiske, Metodiev y Thaler (arXiv:1810.05165) con 57.130 parámetros entrenables, entrenada en FP32 con entropía cruzada y semilla 42 durante 30.000 pasos (695,44 s de tiempo de entrenamiento). Alcanzó un AUC de 0,970768 en el conjunto completo de validación y un AUC de 0,971725 en el test completo.

Es relevante como referencia reproducible y de bajo coste computacional para comparar arquitecturas más complejas (como L-GATr-slim de Petitjean et al., arXiv:2512.17011) en tareas de *jet tagging*. El propio autor advierte que los resultados son exploratorios, que la implementación no reproduce exactamente la PFN publicada y que no se ha confirmado sensibilidad a detectores reales ni generalización a otras semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Particle Flow Network (PFN): red por partícula, suma enmascarada (*masked sum*) y red a nivel de jet sobre features del detector |
| Parametros totales | 57.130 (57.130 entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de hasta 128 partículas por jet |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | No aplica (modelo de clasificación numérica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 0,0 GB; pesos en PyTorch/FP32 según la model card) |

## Arquitectura y entrenamiento

La arquitectura es una Particle Flow Network (PFN) adaptada del trabajo de Komiske, Metodiev y Thaler (arXiv:1810.05165). Consta de una red por partícula con anchuras [100, 100, 128], una suma enmascarada que agrega las representaciones de las partículas constituyentes y una red de lectura (*readout*) a nivel de jet con anchuras [100, 100, 100]. La entrada deriva de los cuatro-momentos de los constituyentes, con un máximo de 128 partículas por jet. La tarea es clasificación binaria: QCD = 0, top hadrónico = 1.

El entrenamiento usó entropía cruzada en FP32, semilla 42, optimizador AdamW con tasa 0,001 y decaimiento 0,0001, microbatch de 256 × 1 lotes acumulados, *warmup* lineal durante 1.000 actualizaciones y planificación coseno prevista para 30.000 pasos. La validación se realizó cada 3.000 pasos sobre los primeros 102.400 jets de validación, seleccionando el checkpoint de mayor AUC registrado (paso 30.000). El tiempo de entrenamiento registrado fue de 695,44 s y el pico de asignación de memoria PyTorch fue de 0,099 GiB.

## Capacidades

- Clasificación binaria de jets de colisiones: QCD frente a top hadrónico.
- Procesamiento de conjuntos de partículas de tamaño variable (hasta 128 constituyentes por jet) mediante suma enmascarada.
- Inferencia rápida y de bajo coste computacional (entrenamiento completo en 695,44 s, pico de 0,099 GiB).
- Uso de features derivadas de los cuatro-momentos de los constituyentes.
- Capacidad de servir como *baseline* reproducible para comparaciones de arquitecturas en *jet tagging*.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo *thinking*.

## Casos de uso

- **Etiquetado de jets en pipelines de análisis de física de partículas**: el modelo clasifica cada jet como QCD o top hadrónico a partir de hasta 128 constituyentes, integrándose en flujos de selección de eventos con un coste computacional mínimo (57.130 parámetros).
- **Referencia de comparación para nuevas arquitecturas**: sirve como *baseline* estable (AUC 0,971725 en test completo) frente al que medir mejoras de modelos como L-GATr-slim o variantes con acoplamiento escalar-vectorial.
- **Prototipado rápido en investigación**: con entrenamiento en menos de 12 minutos (695,44 s) y 0,099 GiB de pico de memoria, permite iterar sobre representaciones de entrada y *splits* de datos en entornos de recursos limitados.
- **Validación de protocolos de evaluación**: el estudio documenta solapamientos entre *splits* (4.727 de 404.000 jets de test coinciden con entradas de entrenamiento) y controles con etiquetas barajadas, por lo que el modelo y sus scripts son útiles para auditar metodologías de evaluación en *jet tagging*.
- **Análisis de calibración de probabilidades**: el modelo reporta métricas de calibración (ECE 0,001463 en test completo, ECE(T) 0,001336), relevantes para estudios que requieran probabilidades bien calibradas en clasificación de jets.
- **Educación y reproducción de resultados**: la documentación enlaza recetas de entrenamiento, registros de procedencia y comparaciones emparejadas, lo que facilita reproducir el experimento en un entorno académico o de aprendizaje.

## Benchmarks y rendimiento

Resultados en el test completo de Top Tagging Reference Dataset (404.000 jets), según la model card:

| Metrica | C2 (este modelo) | M2v3 (referencia del autor) | Diferencia (M2v3 − C2) | Rango emparejado 95% |
|---|---:|---:|---:|---:|
| Accuracy ↑ | 91,698% | 94,295% | +2,597 pp | [+2,526; +2,672] pp |
| AUC ↑ | 0,971725 | 0,987298 | +0,015573 | [+0,015255; +0,015904] |
| NLL ↓ | 0,204104 | 0,142859 | −0,061244 | [−0,062341; −0,060123] |
| NLL(T) ↓ | 0,204073 | 0,141886 | −0,062187 | [−0,063213; −0,061135] |
| R50 ↑ | 94,80 | 573,62 | +478,82 | [+421,60; +543,73] |
| R30 ↑ | 302,72 | 2347,84 | +2045,12 | [+1640,82; +2671,96] |
| Brier ↓ | 0,061356 | 0,042175 | −0,019180 | [−0,019527; −0,018816] |
| ECE ↓ | 0,001463 | 0,007588 | +0,006125 | [+0,005205; +0,006512] |
| ECE(T) ↓ | 0,001336 | 0,001435 | +0,000099 | [−0,000828; +0,000887] |
| Tiempo de entrenamiento ↓ | 0,193 h | 6,573 h | +6,380 h | — |

AUC en validación completa: 0,970768 (checkpoint seleccionado en el paso 30.000).

Evaluación con filtrado de duplicados en test:

| Metrica | Full | Exclude train | Filtered |
|---|---:|---:|---:|
| Jets evaluados | 404.000 | no disponible en el extracto | 396.909 |
| Accura... (truncado en la model card) | no disponible | no disponible | no disponible |

Los intervalos de confianza al 95% de la tabla de filtrado no están disponibles en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el pico de asignación registrado durante el entrenamiento fue de 0,099 GiB en PyTorch, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch (RTX 4090, A100, H100); el modelo no requiere GPU de gama alta. También es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en hardware de gama baja.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El único dato temporal es el tiempo de entrenamiento (695,44 s, 0,193 h) y el tiempo de entrenamiento del modelo de referencia M2v3 (6,573 h).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | AUC (test completo) | Accuracy (test completo) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| C2 (prior, adapted here) · Local PFN | 57.130 | Jet tagging QCD vs top | 0,971725 | 91,698% | MIT | Hugging Face (BurnyCoder/collider-ml-t1-c2-top-pfn-s42) |
| M2v3 (ours) | no disponible | Jet tagging QCD vs top | 0,987298 | 94,295% | no disponible | Referencia del mismo estudio (Hypercurious Lab) |
| B1 (prior) | no disponible | Jet tagging QCD vs top | inferior a C2 según la model card | inferior a C2 según la model card | no disponible | Referencia del mismo estudio |
| B2 (prior, widened here) | no disponible | Jet tagging QCD vs top | inferior a C2 según la model card | inferior a C2 según la model card | no disponible | Referencia del mismo estudio |
| L-GATr-slim (Petitjean et al., arXiv:2512.17011) | no disponible | Jet tagging QCD vs top | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible | Paper citado |

Según la model card, C2 obtiene menor accuracy y AUC y mayor *log loss* que B1 (prior) y B2 (prior, widened here); los valores numéricos concretos de B1 y B2 no están disponibles en el extracto.

## Limitaciones y advertencias

- El autor indica explícitamente que la implementación local no es una reproducción exacta de la PFN publicada ni una cota inferior de rendimiento; difieren el tamaño de arquitectura, la representación de datos, el optimizador y el presupuesto de actualizaciones.
- Los resultados son exploratorios y corresponden a un único checkpoint seleccionado; no se ha confirmado ningún efecto arquitectónico, sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.
- El estudio original encontró entradas repetidas entre *splits* de Top y falló un control con etiquetas barajadas; 4.727 de 404.000 jets de test coinciden con entradas de entrenamiento (coincidencia con momentos no ordenados redondeados a 0,0001 GeV).
- El filtrado de duplicados no puede revertir el entrenamiento original ni la selección del checkpoint.
- El modelo tiene menor accuracy y AUC y mayor *log loss* que B1 y B2; no es el mejor resultado del estudio.
- La model card está truncada en la sección de resultados de test filtrado, por lo que faltan métricas clave con conjuntos filtrados.
- No hay datos sobre sesgos, alucinación (no aplica, es un clasificador numérico), idiomas soportados ni cuantizaciones.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero la validez científica para producción en análisis de física real no está demostrada.
- El repositorio tiene 0,0 GB, por lo que no se garantiza la disponibilidad inmediata de los pesos; solo hay constancia de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-c2-top-pfn-s42
- Colección del proyecto: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Repositorio GitHub (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Dataset de referencia (Zenodo): https://zenodo.org/records/2603256
- Definiciones de entradas y splits: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Detalles de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro de la ejecución: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_c2_top_pfn_s42.json
- Logs de entrenamiento y checkpoints: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones emparejadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusiones estrictas por solapamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Paper de L-GATr-slim: https://arxiv.org/abs/2512.17011
- Paper de Particle Flow Networks: https://arxiv.org/abs/1810.05165
