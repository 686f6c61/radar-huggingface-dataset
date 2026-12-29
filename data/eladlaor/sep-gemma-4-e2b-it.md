# eladlaor/sep-gemma-4-E2B-it

## Resumen

`eladlaor/sep-gemma-4-E2B-it` es una sonda de entropía semántica (Semantic Entropy Probe, SEP) construida sobre el modelo base `google/gemma-4-E2B-it`. No es un modelo generativo: es un clasificador lineal (regresión logística) que lee un único estado oculto del backbone y predice si la entropía semántica de la respuesta del modelo a una pregunta dada será alta. Su salida es `p(high SE)`, la probabilidad de que la entropía semántica discreta de 10 respuestas muestreadas supere el punto de corte γ* = 0,850 nats.

El problema que resuelve es el coste de la entropía semántica clásica: en lugar de muestrear N respuestas y comprobar equivalencias semánticas por pares, la sonda obtiene la señal en un único forward pass sobre el prompt. Está pensada para integrarse en pipelines de detección de alucinaciones y escalado selectivo (escalation) hacia modelos o revisiones más costosas.

Es relevante ahora porque reduce la latencia y el coste de una técnica de detección de alucinaciones basada en incertidumbre, con un AUROC de 0,810 (IC 95 %: 0,791–0,828) sobre 2000 preguntas de benchmark no vistas durante el entrenamiento, frente a 0,789 de la entropía semántica completa y 0,792 de la entropía predictiva.

## Especificaciones técnicas

La ficha describe una sonda, no un modelo de lenguaje. Las especificaciones del backbone se indican como referencia.

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística sobre estados ocultos concatenados de 21 capas del backbone `google/gemma-4-E2B-it` |
| Parametros totales | No disponible (el repo ocupa 0,0 GB; el clasificador es lineal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para la sonda; depende del backbone `google/gemma-4-E2B-it` |
| Tipos de cuantizacion | No disponible; el backbone se referencia en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | No disponible en la información proporcionada |

Parámetros internos de la sonda:

| Parametro | Valor |
|---|---|
| Backbone | `google/gemma-4-E2B-it`, revisión `4adf15748de9e1a0097b6274cee9c15836c41c37` (bfloat16) |
| Capas decodificadoras del backbone (L) | 35 |
| Tamaño oculto | 1536 |
| Posición de token | TBG (token before generation, último token del prompt formateado) |
| Capas leídas (numeración del repo) | 10 a 30 (21 capas) |
| Capas leídas (numeración del paper, probable) | 11 a 31 |
| Selección de capas | Fija |
| Instrucción de respuesta | "Answer the following question as briefly as possible." |
| SHA-256 de la plantilla de chat | `0a2c8073c878ab1da004bee933a998606537bbb62016310352c7285c3f01c5b5` |
| Clasificador | Regresión logística, C = 3,1001984126984125e-05, penalización l2, solver lbfgs, max_iter = 1000 (convergió en 20 iteraciones) |
| Escalado de características | `folded_into_weights` |
| Umbral recomendado | 0,2769025186889115 (Youden's J sobre probabilidades out-of-fold) |

## Arquitectura y entrenamiento

La sonda es un clasificador lineal que concatena los estados ocultos de las capas 10 a 30 (numeración del repo) en orden creciente, leídos en el último token del prompt antes de generar. Se entrenó con el repositorio `hallucinations-math-lab` en el commit `970b7d684e52e74e35c647f1cfe27825ad36ba87`, a partir del dataset de calibración `eladlaor/SEP-gemma-4-E2B-it-calibration`.

Los datos de entrenamiento son 500 preguntas de calibración: 187 etiquetadas como entropía semántica alta y 313 como baja. Las etiquetas se obtuvieron muestreando 10 respuestas con temperatura 1,0, top-p 0,95 y top-k 64 (los valores propios del checkpoint), con un máximo de 64 tokens por respuesta, agrupando por significado con `microsoft/deberta-large-mnli` en la revisión `7296194b9009373def4f7c5dad292651e4b5cf4e`. La entropía semántica discreta se binariza en γ* = 0,850 nats, el mejor punto de corte entre valores distintos de SE. Los estados ocultos se recogieron con el proveedor `hf_transformers` bajo transformers 5.19.0 y torch 2.14.1+cu130 (CUDA 13.0); el ajuste se hizo con scikit-learn 1.9.1 el 2026-12-26.

La innovación técnica es sustituir el muestreo de N respuestas y las comprobaciones de equivalencia semántica por pares por una sola pasada de forward sobre el prompt, con las capas fijadas de antemano por un barrido previo. El detector que la usa se niega a puntuar si el backbone no coincide exactamente en revisión, número de capas, tamaño oculto, plantilla de chat e instrucción de respuesta.

## Capacidades

- Predicción de `p(high SE)` para una pregunta dada, en un único forward pass sobre el prompt.
- Detección de alucinaciones por proxy de incertidumbre: AUROC 0,810 (IC 95 %: 0,791–0,828) frente a alucinación en 2000 preguntas de benchmark no vistas para entrenamiento (1157 alucinadas).
- Señal de escalado selectivo: permite decidir qué consultas derivar a un modelo mayor o a una revisión humana.
- Integración con el detector `semantic_entropy_probe` de `hallucinations-math-lab` mediante `SEP_PROBE_PATH=hf://eladlaor/SEP-gemma-4-E2B-it@v3` y `SEP_THRESHOLD`.
- Calibración de umbral por el usuario con `eval.calibrate_threshold` sobre un conjunto de desarrollo propio.
- No es un modelo generativo: no incluye capacidades de texto, visión, audio, tool calling, agentes ni multilingüismo propias. Esas capacidades, si existen, residen en el backbone `google/gemma-4-E2B-it`.

## Casos de uso

- Enrutado selectivo hacia revisión humana: en un asistente de atención al cliente, la consulta que supere `SEP_THRESHOLD` en `p(high SE)` se envía a un modelo mayor o a un agente humano, y el resto se responde con el modelo pequeño. La sonda añade un solo forward pass en lugar de 10 muestreos con comprobaciones semánticas.
- Detección de alucinaciones en generación sobre FAQ: para un corpus de preguntas frecuentes, se puntúa cada pregunta antes de generar y se marca como de riesgo si `p(high SE)` es alta; el umbral se calibra con `eval.calibrate_threshold` sobre un conjunto propio de desarrollo.
- Filtrado de salidas en pipelines de recuperación aumentada (RAG): ante preguntas con contexto recuperado, la sonda señala las consultas con mayor probabilidad de respuesta inconsistente para reprocesarlas con más recuperación o con otro modelo.
- Monitorización de un endpoint en producción: servir la sonda en paralelo al modelo y registrar la proporción de peticiones con `p(high SE)` alta como métrica de calidad, sin generar múltiples respuestas por petición.
- Evaluación de conjuntos de datos: puntuar un lote de preguntas antes de etiquetarlas para priorizar las que requieren anotación humana o verificación de la fuente.
- Control de calidad en resúmenes de informes con campos cerrados (por ejemplo, fechas o importes): se aplica a preguntas cuya respuesta cabe en una instrucción breve, respetando la instrucción de respuesta exacta con la que se entrenó la sonda.

## Benchmarks y rendimiento

Sobre 2000 preguntas de benchmark (ninguna de entrenamiento, comprobado por identificador de pregunta), 1157 alucinadas, con AUROC frente a alucinación e IC 95 %:

| Detector | AUROC | IC 95 % |
|---|---|---|
| `predictive_entropy` | 0,792 | 0,772–0,811 |
| `semantic_entropy_probe` | 0,810 | 0,791–0,828 |
| `semantic_entropy` | 0,789 | 0,770–0,807 |

Validación cruzada de 5 pliegues sobre el conjunto de entrenamiento, frente a SE binarizada, con capas fijadas de antemano (media ± desviación típica entre pliegues):

| Posición de token | Capas (numeración del repo) | Capas (numeración del paper, probable) | AUROC CV frente a SE binarizada | AUROC de sonda en capa L sola |
|---|---|---|---|---|
| TBG (servida) | 10–30 | 11–31 | 0,824 ± 0,018 | 0,817 ± 0,034 |
| SLT | 10–30 | 11–31 | 0,834 ± 0,041 | 0,766 ± 0,043 |

Umbral recomendado en entrenamiento: 0,2769025186889115, obtenido con Youden's J sobre las probabilidades out-of-fold frente a error del modelo. Sobre las filas de entrenamiento marca errores con una tasa de verdaderos positivos de 0,788, una tasa de falsos positivos de 0,291 y una tasa de escalado de 0,614. El AUROC de cada sonda individual por capa está en `metrics.json`, bajo `layer_sweep`; el informe de held-out está bajo `heldout_benchmark`.

## Requisitos de hardware

- Requiere ejecutar el backbone `google/gemma-4-E2B-it` en bfloat16, revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`, para extraer los estados ocultos de 21 capas de tamaño 1536 en la posición TBG.
- VRAM estimada para la sonda: no disponible; el clasificador es lineal (21 × 1536 características por capa) y su coste en memoria es despreciable frente al backbone. No se han publicado cifras de VRAM del backbone en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada. La recolección de estados se hizo con CUDA 13.0 (torch 2.14.1+cu130), sin detallar el modelo de GPU.
- Cabe en GPU de consumo: no disponible; depende del backbone y de su cuantización, no indicados para esta ficha.
- Opciones de despliegue: integración oficial con `hallucinations-math-lab` (detector `semantic_entropy_probe`, variables `SEP_PROBE_PATH` y `SEP_THRESHOLD`). No se documentan despliegues vía vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma cuantitativa. Cualitativamente, la sonda añade un único forward pass sobre el prompt en lugar de 10 muestreos con comprobaciones de equivalencia semántica.

## Comparativa con modelos similares

La comparativa natural es entre detectores de incertidumbre sobre el mismo backbone, con los AUROC medidos en las mismas 2000 preguntas del benchmark:

| Detector | Naturaleza | Coste por consulta | AUROC (IC 95 %) | Licencia |
|---|---|---|---|---|
| `semantic_entropy_probe` (esta sonda) | Clasificador lineal sobre estados ocultos | 1 forward pass | 0,810 (0,791–0,828) | Apache 2.0 |
| `semantic_entropy` | Entropía semántica discreta sobre respuestas muestreadas | 10 muestreos + comprobaciones MNLI | 0,789 (0,770–0,807) | Apache 2.0 |
| `predictive_entropy` | Entropía predictiva sobre la distribución de tokens | 1 forward pass con logits | 0,792 (0,772–0,811) | No aplica (métrica) |

Modelos comparables de otros backbones o de otros tamaños: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- La salida es `p(high SE)`, la probabilidad de que la entropía semántica discreta de 10 respuestas muestreadas supere γ* = 0,850 nats. No es una probabilidad de alucinación ni está expresada en nats.
- La sonda se entrenó para imitar SE binarizada, no para detectar errores directamente; su AUROC debe leerse junto al de SE sobre las mismas preguntas.
- El umbral por defecto de `SEP_THRESHOLD` es 0,5, un marcador de posición no calibrado para escalado. El valor recomendado es 0,2769025186889115, y se debe calibrar sobre un conjunto de desarrollo propio con `eval.calibrate_threshold`.
- El detector rechaza puntuar si el modelo evaluado no es el mismo backbone en la misma revisión, con el mismo número de capas, tamaño oculto, plantilla de chat e instrucción de respuesta. Cualquier cambio en el prompt o en la revisión invalida la sonda.
- El clasificador se ajustó con 500 preguntas de calibración (187 de SE alta, 313 de SE baja), un conjunto pequeño; la validación cruzada muestra desviaciones típicas de 0,018 a 0,041 en AUROC.
- La numeración de capas del paper citado (Kossen et al.) parece desplazada en uno respecto a la del repo; la correspondencia es probable pero no verificada.
- Licencia: el repo declara Apache 2.0, pero enlaza a la licencia de Gemma 4, por lo que las restricciones de uso comercial del backbone deben comprobarse en ese documento antes de producción.
- Idiomas soportados: no disponibles en la información proporcionada.
- Riesgo de alucinación del propio clasificador: no cuantificado fuera de los datos de entrenamiento y del benchmark de 2000 preguntas citado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eladlaor/SEP-gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de calibración: https://huggingface.co/datasets/eladlaor/SEP-gemma-4-E2B-it-calibration
- Repositorio de software: https://github.com/eladlaor/hallucinations-math-lab
- Commit de referencia: https://github.com/eladlaor/hallucinations-math-lab/tree/970b7d684e52e74e35c647f1cfe27825ad36ba87
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper de referencia (arXiv:2406.15927): https://arxiv.org/abs/2406.15927
- Clasificador MNLI usado para agrupar respuestas: https://huggingface.co/microsoft/deberta-large-mnli/tree/7296194b9009373def4f7c5dad292651e4b5cf4e
