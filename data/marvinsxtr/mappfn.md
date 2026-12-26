# marvinsxtr/MapPFN

## Resumen

MapPFN es un conjunto de pesos preentrenados y ajustados finamente para el modelo del artículo *MapPFN: Learning Causal Perturbation Maps in Context* (Sextro, Kłos y Dernbach, 2026), publicado por el usuario `marvinsxtr` en Hugging Face. No es un modelo de lenguaje generalista: es una red de predicción de perturbaciones entrenada dentro del paradigma de prior-data fitted networks (PFN), es decir, un modelo que aprende a resolver tareas de inferencia causal en contexto (in-context learning) a partir de un conjunto de ejemplos proporcionados en la propia entrada.

La arquitectura es un MMDiT (diffusion transformer multimodal) de aproximadamente 25 millones de parámetros, implementado en JAX. El modelo trabaja sobre datos de single-cell y tiene como objetivo predecir los efectos de perturbaciones biológicas (por ejemplo, knockdowns o knockout genéticos) mediante la construcción implícita de mapas causales. El repositorio ocupa 1,6 GB e incluye tres checkpoints: uno preentrenado sobre un prior biológico sintético de 50 dimensiones (400.000 pasos) y dos ajustados finamente sobre los conjuntos de Frangieh et al. (2021) y Papalexi et al. (2021).

Su relevancia radica en que propone un enfoque alternativo a los modelos de perturbación entrenados a medida: en lugar de reentrenar por cada tarea, el modelo aprovecha el prior de datos sintético para realizar inferencia causal en contexto, lo que reduce el coste de adaptación a nuevos experimentos de single-cell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (diffusion transformer multimodal) |
| Parametros totales | ~25 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en JAX, sin GGUF ni formatos cuantizados publicados) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | checkpoint nativo de JAX (`model.ckpt`, `model_finetuned_frangieh.ckpt`, `model_finetuned_papalexi.ckpt`) |

## Arquitectura y entrenamiento

El modelo emplea un MMDiT, una variante de diffusion transformer que procesa de forma conjunta modalidades o flujos distintos mediante bloques de atención compartidos. En este caso se aplica a la predicción de perturbaciones en datos de single-cell, donde el modelo debe aprender a mapear entradas de condición y respuesta como una tarea de difusión condicionada. La implementación está en JAX, lo que implica dependencias y herramientas de inferencia distintas a las habituales de PyTorch.

El entrenamiento sigue el esquema de prior-data fitted networks: el checkpoint base (`model.ckpt`) se preentrenó durante 400.000 pasos sobre un prior biológico sintético de 50 dimensiones. A partir de ese modelo, se generaron dos checkpoints ajustados finamente, uno sobre el conjunto de Frangieh et al. (2021) y otro sobre el de Papalexi et al. (2021), ambos con la misma arquitectura y únicamente distintos en los datos de entrenamiento. No consta en la información disponible si se emplearon técnicas de RLHF o DPO, ni detalles sobre el número total de tokens o la composición exacta del dataset sintético.

## Capacidades

- Predicción de perturbaciones biológicas en datos de single-cell.
- Inferencia causal en contexto mediante prior-data fitted networks.
- Aprendizaje en contexto (in-context learning): resolución de tareas a partir de ejemplos incluidos en la entrada, sin reentrenamiento.
- Modelado generativo basado en difusión (diffusion transformer).
- Ajuste fino posterior sobre conjuntos experimentales concretos (Frangieh et al. 2021 y Papalexi et al. 2021).
- No es un modelo de lenguaje general: no están documentadas capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Predicción de efectos de perturbaciones genéticas en experimentos de single-cell: dado un conjunto de observaciones de control y tratamiento, el modelo estima la respuesta fenotípica esperada de una nueva perturbación en contexto, sin necesidad de entrenar un modelo específico para cada cribado.
- Priorización de experimentos de cribado: el MAP causal inferido permite ordenar perturbaciones candidatas por magnitud o dirección de efecto antes de realizar el experimento real, reduciendo coste de laboratorio.
- Adaptación rápida a nuevos conjuntos de datos: los checkpoints ajustados finamente sobre Frangieh y Papalexi sirven como punto de partida para transferir a dominios biológicos cercanos con pocos ejemplos.
- Evaluación de inferencia causal en pipelines de investigación: el modelo puede utilizarse como benchmark de métodos de inferencia causal en datos de single-cell, comparando los mapas predichos con los observados.
- Generación sintética de respuestas a perturbaciones: al ser un modelo de difusión, puede generar muestras condicionadas que simulen escenarios de perturbación para aumentar datos en estudios con pocas réplicas.
- Investigación metodológica sobre PFN y MMDiT: el modelo y sus checkpoints permiten estudiar cómo escala el aprendizaje en contexto con priors sintéticos de 50 dimensiones en tareas biológicas.
- Integración en herramientas de análisis de single-cell en JAX: el repositorio de código asociado (GitHub) facilita incorporar el modelo a pipelines existentes de análisis en ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~25 millones de parámetros, el checkpoint en precisión de 32 bits ocupa del orden de 100 MB (0,1 GB); el repositorio de 1,6 GB incluye los tres checkpoints y artefactos adicionales. La VRAM efectiva de inferencia depende del tamaño de lote y de las muestras de difusión, no disponible en la documentación.
- GPU recomendadas: no disponible de forma explícita. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM podría cargar el modelo en memoria, pero no se han publicado requisitos oficiales.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (modelo de ~25 M), siempre que el entorno JAX esté configurado correctamente; no se especifican modelos concretos.
- Opciones de despliegue: inferencia mediante código JAX del repositorio de GitHub; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje con pesos en safetensors o GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. MapPFN pertenece a una categoría específica (PFN con MMDiT para predicción de perturbaciones en single-cell) y no se han incluido alternativas en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en un dominio muy concreto (predicción de perturbaciones en single-cell): no es un modelo de lenguaje general y no debe usarse para tareas de texto, código o visión.
- El idioma declarado es únicamente inglés (`en`), aunque al no ser un modelo de lenguaje, la etiqueta refleja la documentación y el dominio del proyecto más que capacidades lingüísticas.
- Riesgo de alucinación y de predicciones causalmente incorrectas en perturbaciones fuera de la distribución del prior sintético o de los conjuntos de ajuste fino.
- La longitud de contexto no está documentada, lo que dificulta prever el comportamiento con conjuntos de ejemplos grandes en inferencia en contexto.
- No se han publicado benchmarks ni métricas de rendimiento, por lo que no es posible verificar la calidad de las predicciones a partir de la información disponible.
- Licencia MIT: permisiva para uso comercial, con las obligaciones habituales de atribución; el aviso de copyright y la licencia deben incluirse en copias o trabajos derivados.
- Dependencia del ecosistema JAX: la integración en entornos basados en PyTorch requiere conversión o ejecución separada, y no hay pesos en formatos estándar como safetensors o GGUF.
- El repositorio de Hugging Face registra 0 descargas en el momento de la consulta y solo 4 likes, lo que indica un modelo muy reciente y con poca validación comunitaria.
- Los checkpoints ajustados finamente están atados a los conjuntos de Frangieh et al. (2021) y Papalexi et al. (2021): su uso fuera de esos dominios experimentales debe validarse antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/marvinsxtr/MapPFN
- Artículo (arXiv): https://arxiv.org/abs/2601.21092
- Repositorio de código (GitHub): https://github.com/marvinsxtr/MapPFN
- Conjuntos de datos: https://huggingface.co/datasets/marvinsxtr/MapPFN
- Página del proyecto: https://marvinsxtr.github.io/MapPFN
- Frangieh et al. (2021): https://doi.org/10.1038/s41588-021-00779-1
- Papalexi et al. (2021): https://doi.org/10.1038/s41588-021-00778-2
