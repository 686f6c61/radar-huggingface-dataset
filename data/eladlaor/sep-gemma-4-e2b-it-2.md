# eladlaor/SEP-gemma-4-E2B-it

## Resumen

SEP-gemma-4-E2B-it es una sonda de entropía semántica (semantic entropy probe, SEP) publicada por eladlaor: un clasificador lineal (regresión logística) que lee un estado oculto de `google/gemma-4-E2B-it` en un único pase hacia delante sobre el prompt y predice si la entropía semántica (SE) de la respuesta sería alta. Sustituye el procedimiento clásico de SE —muestrear N respuestas y comparar su significado por pares— por una sola inferencia, lo que reduce el coste de la detección de alucinaciones de forma drástica.

La sonda está entrenada sobre el backbone `google/gemma-4-E2B-it` (revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`, bfloat16), de 35 capas de decodificador y dimensión oculta 1536, y lee los estados concatenados de las capas 10 a 30 en el último token del prompt con formato de chat (posición TBG, token before generation). Su salida es p(high SE): la probabilidad de que la SE discreta de 10 respuestas muestreadas supere el punto de corte γ* = 0.850 nats. No es una probabilidad de alucinación ni está expresada en nats.

Su relevancia actual radica en que ofrece una alternativa barata y calibrable a los métodos de detección por muestreo múltiple, con una AUROC de 0.810 (IC 95 %: 0.791–0.828) frente a alucinación en 2000 preguntas de validación, por encima de la entropía predictiva (0.792) y de la entropía semántica completa (0.789) medidas sobre el mismo conjunto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos de la sonda podrían no estar publicados en el repositorio o que el contenido es mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresión logística sobre estados ocultos concatenados); backbone transformer `google/gemma-4-E2B-it` |
| Parametros totales | No disponible (no se especifica el tamaño de la sonda; el backbone es `gemma-4-E2B-it`, número exacto de parámetros no disponible) |
| Parametros activos | No disponible (no se indica que el backbone sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la sonda se sirve frente a un backbone en bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | No disponible (el repositorio figura con tamaño 0.0 GB; se referencia como `hf://eladlaor/SEP-gemma-4-E2B-it@v3`) |

Otros datos técnicos de la sonda:

| Parametro | Valor |
|---|---|
| Backbone | `google/gemma-4-E2B-it`, revisión `4adf15748de9e1a0097b6274cee9c15836c41c37` (bfloat16) |
| Capas del decodificador (L) | 35 |
| Dimensión oculta | 1536 |
| Posición del token | TBG (último token del prompt antes de generar) |
| Capas leídas (numeración del repo) | 10 a 30 (21 capas) |
| Capas leídas (numeración del paper, probable, no verificado) | 11 a 31 |
| Selección de capas | fija |
| Instrucción de respuesta | "Answer the following question as briefly as possible." |
| SHA-256 de la plantilla de chat | `0a2c8073c878ab1da004bee933a998606537bbb62016310352c7285c3f01c5b5` |
| Clasificador | Regresión logística, C = 3.1001984126984125e-05, penalización L2, solver lbfgs, max_iter = 1000 (convergió en 20 iteraciones) |
| Escalado de características | folded_into_weights |
| Conjunto de calibración | `eladlaor/SEP-gemma-4-E2B-it-calibration` (500 preguntas) |
| Etiquetas | 187 high SE / 313 low SE; 10 respuestas muestreadas a temperatura 1.0 (top-p 0.95, top-k 64), máx. 64 tokens; agrupación por significado con `microsoft/deberta-large-mnli` (revisión `7296194b9009373def4f7c5dad292651e4b5cf4e`); corte γ* = 0.850 nats |
| Umbral recomendado | 0.2769025186889115 (Youden's J sobre probabilidades out-of-fold frente a error del modelo); TPR 0.788, FPR 0.291, tasa de escalado 0.614 |
| Software de entrenamiento | transformers 5.19.0, torch 2.14.1+cu130 (CUDA 13.0), scikit-learn 1.9.1; ajuste el 2026-12-26T16:50:14 UTC |
| Repositorio de código | hallucinations-math-lab, commit `970b7d684e52e74e35c647f1cfe27825ad36ba87` |

## Arquitectura y entrenamiento

La sonda no es un modelo generativo: es un clasificador lineal entrenado sobre representaciones internas del backbone. Durante la recolección de características, se pasa el prompt con formato de chat por `gemma-4-E2B-it`, se toma el estado oculto del último token del prompt (TBG, antes de generar cualquier respuesta) en las capas 10 a 30, y se concatenan en orden creciente. Ese vector de características se introduce en una regresión logística con penalización L2 y una C muy pequeña (3.1e-05), lo que implica una regularización fuerte. La sonda está ligada rígidamente al backbone: el detector que la consume rechaza puntuar si el modelo evaluado no es el mismo backbone, en la misma revisión, con el mismo número de capas, tamaño oculto, plantilla de chat e instrucción de respuesta.

Las etiquetas provienen de entropía semántica discreta: para cada una de las 500 preguntas de calibración, se muestrearon 10 respuestas a temperatura 1.0 (top-p 0.95, top-k 64) de hasta 64 tokens, se agruparon por significado con `microsoft/deberta-large-mnli` y se calculó la SE discreta. El corte γ* = 0.850 nats se eligió como el mejor punto de separación entre los valores distintos de SE. De las 500 preguntas, 187 quedaron con SE alta y 313 con SE baja. La sonda se entrenó para imitar la SE binarizada, no para detectar errores de forma directa, por lo que su AUROC debe leerse en paralelo al de SE sobre las mismas preguntas. En validación cruzada de 5 pliegues con capas fijas de antemano, la AUROC media contra SE binarizada fue de 0.824 ± 0.018 en TBG y de 0.834 ± 0.041 en SLT; una sonda entrenada solo sobre la capa L obtuvo 0.817 ± 0.034 y 0.766 ± 0.043, respectivamente. La numeración de capas del repo es dudosa frente a la del paper original (Kossen et al., arXiv:2406.15927): la capa k de este repo sería probablemente la k+1 del paper, aunque el autor indica que no está verificado y proviene de leer el código.

## Capacidades

- Detección de entropía semántica alta en un único pase hacia delante, sustituyendo el muestreo de N respuestas y la comparación de significados por pares.
- Predicción de p(high SE), interpretable como indicador de incertidumbre en la respuesta dada una pregunta.
- Capacidad de escalado (escalation) cuando p(high SE) supera el umbral configurado, integrable en un pipeline de análisis de alucinaciones.
- Integración con la librería `hallucinations-math-lab` mediante el detector `semantic_entropy_probe` y la variable de entorno `SEP_PROBE_PATH=hf://eladlaor/SEP-gemma-4-E2B-it@v3`.
- Comprobación de compatibilidad estricta con el backbone (revisión, número de capas, tamaño oculto, plantilla de chat e instrucción de respuesta).
- Calibración de umbral en un conjunto de desarrollo propio con `eval.calibrate_threshold`, además del umbral de referencia 0.2769025186889115.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni multilingüismo en la sonda: estas dependen del backbone `gemma-4-E2B-it`.

## Casos de uso

- Enrutamiento por incertidumbre en sistemas de respuesta automatizada: la sonda se evalúa sobre cada prompt; si p(high SE) supera `SEP_THRESHOLD`, la petición se deriva a un modelo mayor o a revisión humana, reduciendo el porcentaje de respuestas poco fiables a coste de un solo pase por prompt en lugar de 10 muestras más la agrupación por NLI.
- Ahorro de cómputo en la monitorización de alucinaciones: en lugar de ejecutar la entropía semántica completa (10 respuestas y comparaciones de significado por pares), la sonda da una señal de riesgo equivalente en tiempo y memoria de un único forward pass, lo que permite puntuar cada respuesta en producción sin disparar el coste de inferencia.
- Investigación en detección de alucinaciones: permite reproducir y comparar el detector `semantic_entropy_probe` frente a `predictive_entropy` y `semantic_entropy` dentro de `hallucinations-math-lab`, con las cifras de AUROC y validación cruzada publicadas en la model card, para evaluar si la aproximación barata conserva la señal de detección.
- Evaluación de modelos pequeños: el backbone `gemma-4-E2B-it` tiene 35 capas y 1536 de dimensión oculta, por lo que la sonda se puede ejecutar en una GPU de consumo o incluso en CPU con cuantización, lo que permite hacer hincapié en modelos pequeños para despliegues locales con monitorización básica de fiabilidad.
- Control de calidad en búsqueda aumentada (RAG): la sonda se inserta en el punto de generación de respuesta y marca los casos en los que el modelo podría estar contestando con baja certeza, para excluir o señalar esas respuestas antes de mostrarlas al usuario.
- Estudios de calibración por dominio: dado que `SEP_THRESHOLD` debe reajustarse con `eval.calibrate_threshold` sobre un conjunto de desarrollo, la sonda permite medir la curva de calibración por dominio y elegir el umbral que cumpla una tasa de escalado propia.
- Auditoría interna de pipelines de LLM: como la sonda rechaza puntuar salvo que el backbone coincida en revisión, capas, tamaño oculto, plantilla de chat e instrucción de respuesta, también sirve como comprobación de que el modelo servido es exactamente el esperado en producción.

## Benchmarks y rendimiento

En 2000 preguntas de evaluación no solapadas con el entrenamiento (comprobado por ID de pregunta en el momento de publicar), de las cuales 1157 fueron alucinaciones (la respuesta greedy no contiene ningún alias de la verdad), cada detector arroja esta AUROC frente a alucinación, con intervalo de confianza al 95 % bootstrap:

| Detector | AUROC | IC 95 % |
|---|---|---|
| `predictive_entropy` | 0.792 | 0.772–0.811 |
| `semantic_entropy_probe` | 0.810 | 0.791–0.828 |
| `semantic_entropy` | 0.789 | 0.770–0.807 |

Validación cruzada de 5 pliegues sobre el conjunto de entrenamiento, contra SE binarizada (media ± desviación típica entre pliegues):

| Posición del token | Capas (repo) | Capas (paper, probable) | CV AUROC vs SE binarizada | AUROC capa L sola vs SE binarizada |
|---|---|---|---|---|
| TBG (servida) | 10–30 | 11–31 | 0.824 ± 0.018 | 0.817 ± 0.034 |
| SLT | 10–30 | 11–31 | 0.834 ± 0.041 | 0.766 ± 0.043 |

Las AUROC de cada capa individual en ambas posiciones están en `metrics.json` bajo `layer_sweep`; el informe de validación held-out está bajo `heldout_benchmark`. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible: la sonda es un detector de incertidumbre, no un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Requiere cargar `google/gemma-4-E2B-it` en bfloat16 para extraer los estados ocultos de las capas 10–30 durante un único pase; el coste dominante es la inferencia del backbone, no la sonda, que es una regresión logística sobre un vector concatenado de 21 capas × 1536 dimensiones.
- GPU recomendadas: no disponibles en la información proporcionada. El propósito de la sonda es evitar el muestreo múltiple (10 respuestas por pregunta) que exige la SE completa, reduciendo el pico de memoria y de tiempo de inferencia a un solo pase.
- GPU de consumo: no se indica explícitamente; el backbone `gemma-4-E2B-it` (35 capas, 1536 de dimensión oculta) es de tamaño pequeño, pero no se publica una tabla de requisitos de VRAM ni una lista de GPU compatibles.
- Opciones de despliegue: `hallucinations-math-lab` con el detector `semantic_entropy_probe`, configuración `SEP_PROBE_PATH=hf://eladlaor/SEP-gemma-4-E2B-it@v3` y `SEP_THRESHOLD`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo afirma que la sonda sustituye 10 respuestas muestreadas y sus comprobaciones de significado por pares con un único pase sobre el prompt, sin dar cifras de rendimiento.

## Comparativa con modelos similares

| Modelo / detector | Tipo | Base | AUROC vs alucinación (2000 preguntas) | Licencia |
|---|---|---|---|---|
| `semantic_entropy_probe` (esta ficha) | Sonda logística sobre 1 pase | `gemma-4-E2B-it` | 0.810 (0.791–0.828) | Apache 2.0 |
| `predictive_entropy` | Entropía de tokens del mismo backbone | `gemma-4-E2B-it` | 0.792 (0.772–0.811) | — |
| `semantic_entropy` | 10 respuestas + NLI NLI `deberta-large-mnli` | `gemma-4-E2B-it` | 0.789 (0.770–0.807) | — |

No se han proporcionado resultados que comparen esta sonda con detectores de otros backbones o con otros métodos publicados; no disponible.

## Limitaciones y advertencias

- p(high SE) no es una probabilidad de alucinación ni está en nats: es la probabilidad de que la SE discreta de 10 respuestas muestreadas supere γ* = 0.850 nats. Interpretarla como "probabilidad de error" es incorrecto.
- La sonda se entrenó para imitar SE binarizada, no para detectar errores directamente; su AUROC debe leerse junto al de SE sobre las mismas preguntas (0.810 frente a 0.789 en el conjunto de 2000).
- El umbral `SEP_THRESHOLD` por defecto es 0.5, un valor de relleno no calibrado para escalado. El umbral recomendado por el entrenamiento es 0.2769025186889115, calculado con Youden's J sobre 500 preguntas de entrenamiento (TPR 0.788, FPR 0.291, tasa de escalado 0.614), y debe recalibrarse con `eval.calibrate_threshold` en un conjunto de desarrollo propio.
- La sonda está rígidamente acoplada al backbone `gemma-4-E2B-it` en la revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`; el detector rechaza puntuar si cambian el número de capas, el tamaño oculto, la plantilla de chat o la instrucción de respuesta.
- La numeración de capas del paper (Kossen et al.) no está verificada; el autor indica que probablemente sea un desplazamiento de uno respecto a la numeración del repo.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera de dominio. La evaluación se basa en 500 preguntas de entrenamiento y 2000 de validación, sin detalle de su composición.
- El conjunto de calibración es pequeño (500 preguntas) y con desequilibrio de clases (187 high SE, 313 low SE); la estimación del umbral y de las métricas de escalado puede ser inestable en otros dominios.
- El repositorio figura con tamaño 0.0 GB y con 0 descargas y 0 likes en el momento de la consulta; no está confirmado que los pesos de la sonda estén realmente disponibles en el repo más allá de la referencia `hf://eladlaor/SEP-gemma-4-E2B-it@v3`.
- Licencia Apache 2.0, pero con enlace a la licencia de Gemma 4 para el modelo base: conviene revisar los términos de Gemma antes de uso comercial, ya que el backbone impone sus propios condicionantes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/eladlaor/SEP-gemma-4-E2B-it
- Backbone: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de calibración: https://huggingface.co/datasets/eladlaor/SEP-gemma-4-E2B-it-calibration
- Repositorio de código: https://github.com/eladlaor/hallucinations-math-lab (commit `970b7d684e52e74e35c647f1cfe27825ad36ba87`)
- Paper de referencia: https://arxiv.org/abs/2406.15927
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo NLI utilizado para el clustering semántico: https://huggingface.co/microsoft/deberta-large-mnli
