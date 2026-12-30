# Athekunal/ultrabert-jev-150m-softmax-yesno

## Resumen

`Athekunal/ultrabert-jev-150m-softmax-yesno` es un modelo de decisión de tipo encoder derivado de `dmis-lab/UltraBERT-150M`. A diferencia de un LLM generativo, no produce texto: recibe un estado (uno o varios pasajes), una pregunta y una lista de opciones candidatas, y selecciona una en un único pase forward puntuando cada opción mediante un token máscara insertado delante de ella. La decisión se toma a partir del logit del token `" yes"` menos el logit del token `" no"` en la posición de cada máscara.

Está publicado por el usuario Athekunal bajo licencia Apache 2.0 y forma parte de la familia de checkpoints UltraBERT-JEV descritos en el artículo arXiv:2611.17867, orientada a aplicaciones de "System One" (respuestas rápidas y de bajo coste computacional). El ajuste fino completo se realizó durante una época sobre la mezcla Reason+Long de 13 conjuntos de datos del trabajo LLM-as-Jev (arXiv:2610.02076), con el conjunto Nimble añadido, usando un batch de 32 y una tasa de aprendizaje de 2e-5.

Su relevancia práctica reside en la eficiencia: con 189.960.960 parámetros de pesos y un único forward pass por consulta, logra precisiones medias de 65,3% en dev y 63,4% en test sobre los 13 conjuntos de datos, lo que lo convierte en una alternativa barata frente a LLMs generativos para tareas de clasificación y selección de opciones, a costa de una precisión menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder UltraBERT (transformers, AutoModelForMaskedLM) con cabeza de enmascaramiento |
| Parametros totales | 189.960.960 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los pesos se distribuyen en safetensors; el autor recomienda fp32 o fp16 (bf16 altera algunas decisiones límite) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en UltraBERT-150M, un encoder de la familia transformers (clase `AutoModelForMaskedLM`), y se ajusta completamente para una tarea de decisión de opción múltiple. El prompt de entrenamiento coloca un token máscara delante de cada opción dentro de una lista numerada, precedida por un estado (lista de pasajes separados por líneas en blanco) y una pregunta. La puntuación de la opción *k* se calcula a partir de los logits de la máscara correspondiente a esa opción.

La receta concreta ("softmax over yes minus no") implica una función de pérdida softmax sobre las puntuaciones de las opciones, donde cada puntuación es la diferencia entre el logit del token `" yes"` y el del token `" no"`. El entrenamiento consistió en una época, batch 32, tasa de aprendizaje 2e-5, sobre la mezcla Reason+Long de 13 conjuntos de datos más Nimble. La tasa de aprendizaje se eligió en el split de dev entre {0,5, 1, 1,5, 2, 3}×1e-5 (media de dos semillas); posteriormente se repitió el entrenamiento con cinco semillas nuevas y se seleccionó este checkpoint como el de mayor precisión en dev, sin usar el test para la selección. No se indica el número total de tokens de entrenamiento ni si hubo refuerzo (RLHF/DPO).

Además, el repositorio incluye una "evidence head" (`evidence_head/`), una pequeña cabeza entrenada sobre el encoder congelado que asigna a cada token del estado una puntuación de evidencia entre 0 y 1 para la opción elegida. Se entrenó con evidencia anotada por humanos (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas seleccionadas con una recompensa adaptada de SelfCite (arXiv:2502.09604). Esta cabeza predice evidencia anotada, no explica el razonamiento interno del modelo.

## Capacidades

- Decisión de opción múltiple en un único forward pass: dada una pregunta y un conjunto de opciones, devuelve la opción seleccionada y las puntuaciones correspondientes.
- Razonamiento sobre estados compuestos: acepta una lista de pasajes (`state`) que puede contener contratos, contextos, hechos o fragmentos de varios documentos separados por líneas en blanco.
- Evaluación de preguntas tipo Sí/No y de selección entre opciones arbitrarias (por ejemplo, "Yes"/"No" o alternativas específicas).
- Capacidad de "evidence head" para señalar qué tokens del estado son más probables de formar parte de la evidencia anotada (no es una explicación del razonamiento).
- No genera texto libre: la tarea es estrictamente de selección/clasificación.
- Soporte multilingüe limitado al inglés.
- No se mencionan capacidades de tool calling, uso de agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de soporte/refutación en QA documental: el modelo evalúa si un pasaje respalda una afirmación con opciones "Yes"/"No" en un único pase, adecuado para pipelines de verificación de hechos de alto volumen donde no se necesita texto generado.
- Análisis de contratos: dado un contrato como estado y una pregunta jurídica concreta (por ejemplo, "¿Es exigible la cláusula de indemnización?"), el modelo selecciona la opción correcta, y la evidence head puede señalar los fragmentos relevantes para revisión humana.
- Enrutado de intenciones en chatbots: con un conjunto de intenciones candidatas, el modelo elige la más probable en un solo pase, reduciendo coste y latencia frente a un LLM generativo en la capa de clasificación.
- Evaluación de modelos tipo multiple-choice en investigación: integrable en pipelines de benchmark (BoolQ, MMLU, ARC-Challenge, WinoGrande, SciQ) para medir capacidad de decisión sin generación libre.
- Selección de hipótesis en sistemas de razonamiento multi-paso: dada una pregunta y varias cadenas o respuestas candidatas, el modelo puntúa y elige la más plausible, canalizando la carga de razonamiento a un agente externo.
- Clasificación de tickets o correos: con un estado consistente en el texto del ticket y opciones como categorías o prioridades, el modelo asigna la etiqueta en una pasada, escalable a grandes volúmenes con hardware modesto.
- Extracción asistida de evidencia en revisión documental: usando la evidence head junto con la decisión, se pueden resaltar fragmentos que probablemente respaldan la opción elegida para posterior validación humana.

## Benchmarks y rendimiento

| Conjunto | Este checkpoint | Media ± SD sobre 5 semillas |
|---|---|---|
| Dev (media de 13 conjuntos) | 65,3% | 64,5 ± 0,5% |
| Test (media de 13 conjuntos) | 63,4% | 63,2 ± 0,5% |
| Externos (6 benchmarks) | 50,2% | 50,2 ± 2,0% |

El autor indica, además, una media del 49,8% sobre seis benchmarks externos (BoolQ, MMLU, MMLU-Pro, ARC-Challenge, WinoGrande, SciQ) y un 58,4% en JevBench v1.4.2.2 (231 ítems públicos). El autor recomienda reportar la media de cinco semillas y no la puntuación de test de este checkpoint concreto, ya que se seleccionó por precisión en dev.

Como referencia interna del propio autor, este checkpoint es el hermano pequeño de los checkpoints UltraBERT-380M (misma familia, mismos datos y ajustes), con aproximadamente 8 a 10 puntos menos de precisión en test y en los benchmarks externos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 189,96 M de parámetros, en fp32 los pesos ocupan aproximadamente 0,76 GB, en fp16 unos 0,38 GB y en bf16 unos 0,38 GB (el autor recomienda no usar bf16 por cambios en decisiones límite). Hay que añadir la memoria de activaciones y del tokenizador, por lo que en la práctica cabe en GPUs de gama de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). En A100/H100 el rendimiento estará limitado por el batch y no por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: la model card muestra uso con `transformers` 5.20.2 y `torch` 2.9 (que incluyen la clase UltraBERT). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de fill-mask, no encaja en los runners orientados a generación. El tag `endpoints_compatible` del Hub sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (media 13 conjuntos, test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-150m-softmax-yesno | 189,96 M | No disponible | 63,4% (media 5 semillas: 63,2 ± 0,5%) | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-150m-softmax-yes | No disponible | No disponible | Mismos datos y ajustes, puntuación distinta (`" yes"` logit) | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-150m-sigmoid-norm | No disponible | No disponible | Mismos datos y ajustes, pérdida sigmoid normalizada | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-150m-sqrt-softplus | No disponible | No disponible | Mismos datos y ajustes, pérdida sqrt-softplus normalizada | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | No disponible (familia 380M) | No disponible | Aproximadamente 8-10 puntos por encima en test y externos | Apache 2.0 | Hugging Face |

Los cuatro checkpoints de 150M comparten datos, ajustes y prompt, y difieren únicamente en la función de puntuación y la pérdida. El checkpoint de 380M de la misma familia es el comparable directo por rendimiento; el resto de alternativas de la misma categoría (encoders de decisión) no están detalladas en la información disponible.

## Limitaciones y advertencias

- Requiere usar exactamente el prompt de entrenamiento (estado, pregunta, lista de opciones con una máscara delante de cada una) y los tokens `" yes"` y `" no"`; un uso genérico de fill-mask no reproduce los resultados publicados.
- Debe cargarse en fp32 o fp16; bf16 modifica algunas decisiones límite (hasta 2 puntos en MuSiQue según el autor).
- No debe pasarse `trust_remote_code=True`: el código remoto del repositorio base nombra los pesos de forma distinta y dejaría pesos sin cargar.
- El checkpoint se seleccionó por máxima precisión en dev; el autor recomienda reportar la media de cinco semillas (63,2 ± 0,5% en test) en lugar de la puntuación individual de test (63,4%).
- Rendimiento en benchmarks externos modesto: 49,8%-50,2% de media, lo que limita su uso fuera de los dominios de entrenamiento.
- Solo soporta inglés; no hay información sobre sesgos, cobertura de dominios ni riesgos de alucinación (al no generar texto, la alucinación se manifiesta como selección errónea de opción).
- La evidence head no es una explicación del razonamiento del modelo y sus puntuaciones no son probabilidades calibradas (los tokens positivos se sobreponderaron en el entrenamiento); el umbral de marcado está en `evidence_head/threshold.json`.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base UltraBERT-150M más allá de la propia licencia declarada.
- Longitud de contexto no documentada: no hay garantía sobre el comportamiento con estados muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-150m-softmax-yesno
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Artículo UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Artículo LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Artículo SelfCite: https://arxiv.org/abs/2502.09604
- Checkpoint hermano UltraBERT-380M: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-150m-softmax-yes
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-150m-sigmoid-norm
- Checkpoint sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-150m-sqrt-softplus
