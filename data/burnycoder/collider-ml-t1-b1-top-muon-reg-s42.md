# BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42

## Resumen

B1 (prior) es un modelo de clasificación de jets (jet tagging) para física de colisiones de alta energía, desarrollado por Libor "Burny" Burian (Hypercurious Lab) como línea base dentro de un estudio de simulación sobre arquitecturas Lorentz-equivariantes. La tarea consiste en distinguir jets de QCD (clase 0) de jets de top hadrónico (clase 1) a partir de los cuadrimomentos de las partículas constituyentes del jet, con un máximo de 128 partículas por jet.

El modelo adopta el backbone L-GATr-slim propuesto por Petitjean et al. (arXiv:2512.17011), una red de atención sobre grafo con equivariancia de Lorentz, y lo entrena con la misma receta de optimizador local (SplitBlockMuon) y regularización que el modelo M2v3 del autor. Cuenta con 2.030.626 parámetros totales (2.014.210 entrenables) distribuidos en 12 bloques, 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares.

Su relevancia es metodológica: sirve como referencia controlada para medir el efecto de las modificaciones arquitectónicas del estudio (acoplamiento escalar-vectorial y sesgo de pares en el sistema de reposo) sobre el mismo conjunto de datos y receta de entrenamiento. Se distribuye con licencia MIT en un repositorio de 0,0 GB, lo que sugiere que los pesos no están publicados en el repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | L-GATr-slim: red de atención sobre grafo Lorentz-equivariante (12 bloques, 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares) |
| Parametros totales | 2.030.626 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; hasta 128 partículas por jet como entrada |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en FP32) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio de Hugging Face ocupa 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura es L-GATr-slim, una red de atención sobre grafo con equivariancia de Lorentz descrita en Petitjean et al. (arXiv:2512.17011). Cada jet se representa como un conjunto de hasta 128 partículas con sus cuadrimomentos, y el modelo combina 32 canales vectoriales con 96 canales escalares a lo largo de 12 bloques con 8 cabezas de atención y dropout de 0,05. La equivariancia se refiere a la acción conjunta prevista sobre las partículas retenidas y los vectores de referencia; la precisión finita, la selección de partículas y el uso de referencias fijas limitan dicha simetría.

El entrenamiento se realizó en FP32 con entropía cruzada binaria, semilla 42, optimizador SplitBlockMuon con tasa 0,0005 y decaimiento 0,15, complementado con AdamW auxiliar a tasa 0,0003 y decaimiento 0,01. Se usó un microbatch de 32 con 4 batches acumulados, calentamiento lineal durante 1.000 actualizaciones y un plan coseno de 100.000 pasos. La validación se ejecutó cada 5.000 pasos sobre los primeros 64.000 jets de validación; el mejor AUC registrado se obtuvo en el paso 95.000 y el último checkpoint guardado corresponde al paso 100.000. El tiempo de entrenamiento registrado fue de 15.932,77 s (4,426 h) con un pico de asignación de memoria en PyTorch de 1,681 GiB. El conjunto de datos es Top Tagging Reference Dataset (QCD = 0, top hadrónico = 1).

## Capacidades

- Clasificación binaria de jets de colisión: distingue jets de QCD de jets de top hadrónico a partir de cuadrimomentos de constituyentes.
- Procesamiento de hasta 128 partículas por jet como entrada.
- Equivariancia de Lorentz aproximada bajo la acción conjunta sobre partículas y vectores de referencia.
- Inferencia numérica en PyTorch en FP32.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, razonamiento multilingüe ni agentes.
- No dispone de visión, audio ni modos de pensamiento.

## Casos de uso

- Línea base en estudios de ablación arquitectónica: B1 permite aislar el efecto de modificaciones como el acoplamiento escalar-vectorial o el sesgo de pares en el sistema de reposo comparando sobre la misma receta de optimizador y regularización.
- Etiquetado de jets en simulación de física de partículas: se emplea como clasificador de referencia para QCD frente a top hadrónico sobre el Top Tagging Reference Dataset.
- Evaluación comparativa de optimizadores: al estar entrenado con SplitBlockMuon y AdamW auxiliar, sirve para reproducir comparativas de recetas de optimización en grafos Lorentz-equivariantes.
- Control de calidad de pipelines de preprocesado: la diferencia de rendimiento frente a reproducciones del paper completo ayuda a cuantificar el impacto del preprocesado y la selección de partículas.
- Análisis de calibración de probabilidades: las métricas NLL, Brier y ECE(T) del estudio permiten usar B1 como referencia de calibración frente a variantes del propio autor.
- Prototipado de clasificadores con presupuesto reducido: con ~2 M de parámetros y 1,681 GiB de pico de memoria en entrenamiento, es viable en GPU de gama media para experimentos de física de altas energías.

## Benchmarks y rendimiento

Resultados comparados frente a M2v3 (modelo del mismo autor) en la muestra completa de test de Top. Las diferencias restan el modelo de la derecha al de la izquierda; los intervalos son rangos apareados al 95 %.

| Metrica | M2v3 (ours) | B1 (prior) | Izquierda − derecha |
|---|---:|---:|---:|
| Accuracy ↑ | 94,295 % | 94,177 % | +0,118 pp |
| AUC ↑ | 0,987298 | 0,986817 | +0,000481 |
| NLL ↓ | 0,142859 | 0,145382 | −0,002523 |
| NLL(T) ↓ | 0,141886 | 0,144473 | −0,002587 |
| R50 ↑ | 573,62 | 537,01 | +36,61 (no resuelto) |
| R30 ↑ | 2347,84 | 2148,02 | +199,82 (no resuelto) |
| Brier ↓ | 0,042175 | 0,042977 | −0,000801 |
| ECE ↓ | 0,007588 | 0,007067 | +0,000521 (descriptivo) |
| ECE(T) ↓ | 0,001435 | 0,001165 | +0,000269 (descriptivo) |
| Tiempo ↓ | 6,573 h | 4,426 h | +2,147 h |

El checkpoint seleccionado de B1 (paso 95.000) obtuvo 0,986315 de AUC sobre la validación completa. En el conjunto de test completo hay 4.727 jets de los 404.000 que coinciden con entradas de entrenamiento; al excluirlos quedan 396.909 jets tras aplicar además el filtro frente a validación y copias posteriores de test.

## Requisitos de hardware

- Memoria de inferencia: el pico de asignación de PyTorch registrado durante el entrenamiento es de 1,681 GiB; el modelo tiene ~2 M de parámetros en FP32 (unas decenas de MB en pesos), por lo que la inferencia cabe con holgura en cualquier GPU con varios GB de VRAM.
- GPU recomendadas: cualquiera con soporte CUDA para PyTorch; no se reportan requisitos específicos de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo y el pico de memoria registrado.
- Opciones de despliegue: PyTorch; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponible; solo se publica el tiempo de entrenamiento (15.932,77 s con microbatch 32 y 4 batches acumulados).

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | AUC (test completo) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| M2v3 (ours) | no disponible | L-GATr-slim extendido | 0,987298 | no disponible | pesos no publicados en HF |
| B1 (prior) | 2.030.626 | L-GATr-slim | 0,986817 | MIT | repo HF de 0,0 GB |
| B2 (prior, widened) | no disponible (más canales escalares) | L-GATr-slim ensanchado | no disponible | no disponible | local |

La comparación detallada del estudio incluye también a M2v2 (versión anterior del autor), que reinició a mitad de pasada al igual que M2v3, frente a B1 y B2, que entrenaron de forma continua. No se proporcionan modelos externos comparables más allá de la familia del propio estudio.

## Limitaciones y advertencias

- Los resultados provienen de un único checkpoint seleccionado y de un único estudio exploratorio; no se confirma efecto arquitectónico, sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.
- El estudio original examinó resultados de test durante el desarrollo, encontró entradas repetidas entre los splits de Top y no superó un control de etiquetas aleatorizadas.
- Existen 4.727 jets de test que coinciden con entradas de entrenamiento (de 404.000); el filtrado no puede revertir el entrenamiento original ni la selección de checkpoint.
- La equivariancia de Lorentz es solo aproximada: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría.
- La comparación de R50 y R30 entre M2v3 y B1 no está resuelta estadísticamente (los intervalos apareados incluyen cero).
- El modelo es una línea base con menos parámetros y menos tiempo de entrenamiento que M2v3, por lo que no debe interpretarse como el mejor modelo del estudio.
- No es un modelo de propósito general: no tiene capacidades lingüísticas, de visión ni de agentes, y su uso está restringido a clasificación de jets en el dominio de física de colisiones.
- Licencia MIT: permite uso comercial, pero el estudio no ofrece garantías sobre el rendimiento fuera del conjunto Top Tagging Reference Dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42
- Repositorio del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Paper de referencia (Petitjean et al.): https://arxiv.org/abs/2512.17011
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Definiciones de entradas y splits: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Detalles de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro de la ejecución: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_b1_top_muon_reg_s42.json
- Logs e identificadores de checkpoints: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones apareadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Solapamiento de fuentes de Top: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
