# BurnyCoder/collider-ml-t1-c1a-top-shuffled-s42

## Resumen

C1a es un modelo de control negativo desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un estudio de simulación sobre etiquetado de jets en física de colisionadores. Se trata de una red neuronal de grafos Lorentz-equivariante entrenada sobre el Top Tagging Reference Dataset con las etiquetas de entrenamiento permutadas aleatoriamente (semilla 1337), de modo que la asociación entre entradas y objetivos se rompe mientras validación y test permanecen intactos. Su propósito no es etiquetar jets, sino servir como referencia metodológica para detectar fugas de información y sesgos de selección en experimentos de aprendizaje automático aplicado a física de altas energías.

El modelo emplea una arquitectura de 12 bloques con 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, con 2.327.284 parámetros totales (2.310.900 entrenables). Se entrenó en FP32 con entropía cruzada, optimizador SplitBlockMuon y un presupuesto de 2.000 pasos, alcanzando un AUC de validación de 0,573368. El resultado es relevante porque, pese a entrenar con etiquetas aleatorias, el modelo obtiene un AUC de test de 0,574311, fuera de la banda preregistrada [0,49, 0,51], lo que ilustra cómo variaciones mínimas en probabilidades casi constantes pueden conservar información de ranking y cómo la selección de checkpoint basada en validación puede favorecer una señal positiva espuria.

El modelo se publica bajo licencia MIT y no debe utilizarse para tareas reales de etiquetado de jets. Su valor es exclusivamente metodológico: documenta un control fallido y las advertencias asociadas sobre fugas de datos, duplicados entre particiones y límites de la evaluación exploratoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos Lorentz-equivariante (12 bloques, 8 cabezas, 32 canales vectoriales y 96 escalares) |
| Parametros totales | 2.327.284 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de hasta 128 partículas por jet) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | No aplica (modelo de física, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repo de 0,0 GB; pesos no incluidos en el repositorio de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es una red de grafos Lorentz-equivariante con 12 bloques, 8 cabezas de atención, 32 canales vectoriales y 96 canales escalares, sin dropout. La equivarianza se refiere a la acción conjunta prevista sobre las partículas retenidas y los vectores de referencia; en la práctica, la precisión finita, la selección de partículas y las referencias fijas limitan la simetría. Cada jet se representa con un máximo de 128 partículas derivadas de sus cuadrimomentos constituyentes. El modelo es una variante extendida de la arquitectura L-GATr-slim de Petitjean et al. (arXiv:2512.17011), a la que añade acoplamiento escalar-vectorial y un sesgo de pares en el sistema de reposo.

El entrenamiento se realizó en FP32 con entropía cruzada, semilla 42, optimizador SplitBlockMuon con tasa 0,0005 y decaimiento 0,01, más AdamW auxiliar con tasa 0,0003 y decaimiento 0,01. Se usó microbatch de 32 con 4 acumulaciones, calentamiento lineal durante 200 actualizaciones y schedule coseno planificado para 2.000 pasos. La validación se ejecutó cada 1.000 pasos sobre los primeros 32.000 jets de validación, seleccionando el paso 2.000 por AUC de validación más alto (0,573368). El tiempo de entrenamiento registrado fue de 473,80 s con una asignación máxima de 2,229 GiB. La característica definitoria es que las etiquetas de entrenamiento se permutaron con semilla 1337, mientras que las de validación y test se mantuvieron intactas.

## Capacidades

- Clasificación binaria de jets (QCD = 0, top hadrónico = 1), aunque en este checkpoint la relación entrada-etiqueta está rota por diseño.
- Procesamiento de conjuntos de hasta 128 partículas por jet representadas mediante cuadrimomentos.
- Equivarianza Lorentz aproximada bajo la acción conjunta sobre partículas y vectores de referencia.
- Inferencia en PyTorch en FP32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Control negativo en estudios de metodología de machine learning: el modelo sirve para verificar si un pipeline de evaluación produce AUC fuera de la banda esperada cuando las etiquetas de entrenamiento son aleatorias, detectando posibles fugas o sesgos de selección.
- Auditoría de duplicados entre particiones: al comparar resultados con y sin exclusión de jets duplicados entre entrenamiento y test (4.727 de 404.000 jets), permite cuantificar el impacto de la contaminación de datos.
- Validación de protocolos de preregistro: se usa como referencia para comprobar si el criterio de aceptación (AUC en [0,49, 0,51]) se cumple y para documentar controles fallidos en informes de reproducibilidad.
- Estudio de calibración de probabilidades: sus métricas de NLL, Brier y ECE permiten analizar cómo probabilidades casi constantes pueden conservar información de ranking y afectar a la calibración.
- Docencia e investigación en física de colisionadores: sirve como ejemplo práctico de red Lorentz-equivariante aplicada a jet tagging y de los riesgos de sobreinterpretar resultados exploratorios.
- Análisis de sensibilidad a la selección de checkpoint: permite estudiar cómo la selección basada en validación puede favorecer una señal positiva espuria en modelos con etiquetas permutadas.
- Referencia para controles de entrada: se compara con C1b (control de entrada que permuta las entradas de M2v2 en test) para distinguir entre controles de etiqueta y de entrada.

## Benchmarks y rendimiento

Resultados en el conjunto de test de Top Tagging (404.000 jets; 4.727 coinciden con entradas de entrenamiento):

| Top test | AUC | En [0,49, 0,51]? | Raw log loss | Accuracy |
| --- | ---: | ---: | ---: | ---: |
| C1a (control de etiquetas) | 0,574311 | No | 0,692786 | 54,350% |
| C1b (control de entradas) | 0,498575 | Sí | 3,192615 | 49,889% |
| M2v2 (modelo previo del autor) | 0,986742 | — | 0,146988 | 94,197% |

Métricas detalladas de C1a en test:

| Métrica | Full | IC 95% Full | Exclude train | Filtered | IC 95% Filtered |
| --- | ---: | ---: | ---: | ---: | ---: |
| Accuracy | 0,543500 | [0,542416, 0,544660] | 0,543543 | 0,543470 | — |
| AUC | 0,574311 | [0,572659, 0,576131] | 0,574352 | 0,574308 | — |
| NLL | 0,692786 | [0,692776, 0,692794] | 0,692785 | 0,692786 | — |
| NLL(T) | 0,687486 | [0,687195, 0,687731] | 0,687476 | 0,687488 | — |
| R50 | 2,48 | [2,47, 2,50] | 2,49 | 2,49 | — |
| R30 | 4,54 | [4,48, 4,59] | 4,53 | 4,53 | — |
| Brier | 0,249819 | — | 0,249819 | 0,249819 | — |
| ECE | 0,042179 | — | 0,042222 | 0,042148 | — |
| T | 0,032590 | — | 0,032590 | 0,032450 | — |
| ECE(T) | 0,004837 | — | 0,004872 | 0,004684 | — |

La distancia de correlación estimada entre masa de fondo y probabilidad de señal bruta es de 0,07574 ± 0,00252 (error estándar por block jackknife). Los intervalos percentiles usan 500 remuestreos estratificados por clase con modelo y temperatura fijos, y omiten incertidumbre de entrenamiento, selección y calibración.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento registró un pico de 2,229 GiB en FP32; la inferencia en FP32 de un modelo de 2,3 M de parámetros requiere bastante menos, del orden de cientos de MiB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 2-3 GiB de VRAM es suficiente; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1060 6 GB o superior), dado el reducido tamaño del modelo.
- Opciones de despliegue: PyTorch nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el único dato temporal es el tiempo de entrenamiento de 473,80 s para 2.000 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | AUC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C1a (este modelo) | 2.327.284 (2.310.900 entrenables) | Hasta 128 partículas por jet | 0,574311 | MIT | Hugging Face (repo sin pesos, 0,0 GB) |
| C1b (control de entradas) | No disponible | Hasta 128 partículas por jet | 0,498575 | No disponible | Mismo proyecto |
| M2v2 (modelo previo del autor) | No disponible | Hasta 128 partículas por jet | 0,986742 | No disponible | Mismo proyecto |
| L-GATr-slim (Petitjean et al.) | No disponible | No disponible | No disponible | No disponible | arXiv:2512.17011 |

## Limitaciones y advertencias

- El modelo es un control negativo con etiquetas de entrenamiento permutadas: no debe usarse para etiquetar jets ni para ninguna tarea predictiva real.
- Falló la banda de AUC preregistrada [0,49, 0,51] con un AUC de test de 0,574311, lo que indica que variaciones mínimas en probabilidades casi constantes pueden conservar información de ranking.
- La selección de checkpoint basada en validación puede favorecer una señal positiva espuria; los datos no identifican una causa única ni establecen ausencia de fugas.
- Los resultados son exploratorios y corresponden a un único checkpoint seleccionado; no se pueden extrapolar efectos arquitectónicos confirmados, sensibilidad a detectores reales ni generalización a otras semillas de entrenamiento.
- El estudio original encontró entradas repetidas entre particiones de Top y falló un control de etiquetas permutadas; el filtrado de duplicados no puede revertir el entrenamiento ni la selección de checkpoint originales.
- La equivarianza Lorentz es aproximada: la precisión finita, la selección de partículas y las referencias fijas limitan la simetría.
- El repositorio de Hugging Face tiene un tamaño de 0,0 GB, por lo que los pesos pueden no estar disponibles directamente en esa ubicación.
- Licencia MIT: permite uso comercial, pero el modelo carece de utilidad práctica fuera del contexto metodológico descrito.
- No se proporcionan datos sobre sesgos, alucinación o limitaciones de idioma porque el modelo no es de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-c1a-top-shuffled-s42
- Repositorio del proyecto (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Definiciones de entradas y particiones: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Detalles de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Protocolo de preregistro: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/preregistration.md
- Investigación de controles: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/validation-controls.md
- Revisión de métodos estandarizados: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/standardized-methods-review.md
- Puntuaciones del modelo: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_c1a_top_shuffled_s42.json
- Paper de referencia L-GATr-slim: https://arxiv.org/abs/2512.17011
