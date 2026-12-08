# dnafm/168M_norag_ctx4096_step51000

## Resumen

`168M_norag_ctx4096_step51000` es un modelo de lenguaje enmascarado (masked language model) especializado en secuencias genomicas, desarrollado por el usuario `dnafm` y publicado bajo licencia MIT. Se trata de la linea base sin recuperacion (no-retrieval baseline) del proyecto RAGenome, un sistema de aumento por recuperacion (RAG) aplicado a genomica. El modelo comparte arquitectura y numero de parametros con su contrapartida aumentada por recuperacion (`168M_rag_ctx13312_89species_budget80k_best`), pero se entreno con cero secuencias recuperadas en todas las etapas, lo que lo convierte en un control de ablacion para medir el valor real del componente de retrieval.

La arquitectura subyacente es `LatentHomologyHourglassV4`, un transformer con dimension oculta de 1024 y 168 millones de parametros, que incorpora capas de atencion cruzada de homologia (denominadas "valley") presentes en la red pero sin senal de entrenamiento en este checkpoint. El modelo opera sobre secuencias de ADN tokenizadas por caracter (a, c, g, t) y se entreno en tres etapas curriculares con ventanas de contexto de 1024 pb y finalmente 4096 pb.

Su relevancia es metodologica: permite aislar el efecto del retrieval en tareas de genomica computacional. Los resultados preliminares de checkpoints anteriores de la misma linea muestran que, sin recuperacion, el rendimiento se mantiene plano a lo largo de las etapas (MCC en gene_finding de BEND en torno a 0,27-0,28 y AUROC en ClinVar en torno a 0,56-0,57), frente a los valores notablemente superiores del modelo RAGenome en etapas equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LatentHomologyHourglassV4` (transformer con capas de atencion cruzada de homologia, sin senal de entrenamiento en este checkpoint) |
| Parametros totales | 168M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 pb (pares de bases) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch state dict) |

## Arquitectura y entrenamiento

El modelo es un masked language model de secuencias de ADN con arquitectura `LatentHomologyHourglassV4`, dimension 1024 y 168M de parametros. Incluye capas de atencion cruzada de homologia ("valley") que existen en la red para permitir la carga del checkpoint en la misma clase que RAGenome, pero que en este modelo nunca recibieron senal de entrenamiento (`n_retrieved_species=0`). La tokenizacion es por caracter (a=7, c=8, g=9, t=10, en minusculas) y la cabeza de salida produce logits sobre 11 tokens.

El entrenamiento replica las tres primeras etapas del curriculum de RAGenome. La etapa 1 usa contexto de 1024 pb sobre el 5% superior de regiones conservadas, partiendo desde cero y llegando al paso 125000. La etapa 2 usa contexto de 1024 pb sobre el 40% superior de regiones conservadas, con warm start desde la etapa 1, hasta el paso 100000. La etapa 3 usa contexto de 4096 pb sobre el 40% superior, con warm start desde la etapa 2, y es el checkpoint publicado (paso 51000). Se aplico span masking de 3-6 nucleotidos sobre el 15% de los tokens, batch efectivo de 512 y schedule de learning rate coseno dimensionado para 500000 pasos. La etapa 3 se interrumpio por limite de tiempo de cluster tras unas 960 GCD-h en MI250X, por lo que no existe etapa de 13312 pb y el contexto final es menor que el del modelo RAGenome.

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de ADN: predice tokens enmascarados a partir del contexto de la secuencia.
- Extraccion de representaciones de secuencias genomicas mediante la red `LatentHomologyHourglassV4`.
- Tareas downstream evaluadas en la linea de checkpoints: gene finding (BEND) y prediccion de variantes en ClinVar.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de lenguaje natural.
- No tiene modo thinking, vision ni audio.
- No debe recibir secuencias MSA recuperadas: las capas de atencion cruzada no se entrenaron y la entrada quedaria fuera de distribucion.

## Casos de uso

- Control de ablacion en investigacion: sirve como referencia sin retrieval para cuantificar la contribucion del componente RAG en RAGenome, comparando sus metricas con las del modelo aumentado en etapas equivalentes.
- Reproducibilidad de experimentos: permite verificar que las diferencias de rendimiento observadas se deben al retrieval y no a la arquitectura o al numero de parametros, ya que ambos checkpoints comparten clase y conteo.
- Extraccion de embeddings genomicos: las representaciones internas del modelo pueden usarse como features en modelos downstream de clasificacion de secuencias, dado que se entreno sobre regiones conservadas.
- Gene finding en entornos sin infraestructura de retrieval: al ser un modelo solo de secuencia, se puede desplegar sin base de datos de secuencias homologueas ni pipeline de busqueda, simplificando la inferencia.
- Prediccion de efecto de variantes: la linea de checkpoints se evaluo en ClinVar (AUROC), por lo que el modelo puede integrarse en pipelines de priorizacion de variantes como componente de scoring.
- Investigacion en modelos genomicos de contexto largo: con 4096 pb de contexto, sirve para estudiar el efecto de la longitud de ventana en tareas genomicas sin la variable confusora del retrieval.
- Docencia y prototipado: al ser un checkpoint pequeno (168M) y con licencia MIT, es adecuado para experimentar con arquitecturas de masked LM genomicos en recursos limitados.

## Benchmarks y rendimiento

El checkpoint publicado (paso 51000) no ha sido evaluado. Los checkpoints anteriores de la misma linea, evaluados de la misma forma que RAGenome en la etapa correspondiente, arrojan:

| Checkpoint | gene_finding (BEND) test MCC | ClinVar AUROC | RAGenome misma etapa (MCC / AUROC) |
|---|---|---|---|
| Etapa 1, paso 125000 | 0,283 | 0,563 | 0,469 / 0,866 |
| Etapa 2, paso 100000 | 0,274 | 0,566 | 0,476 / 0,876 |
| Etapa 3, paso 17000 (computo equivalente a RAGenome etapa 3 paso 5000) | 0,272 | 0,567 | 0,516 / 0,882 |

Sin retrieval, el rendimiento se mantiene plano a lo largo de las etapas, incluido el salto a contexto mas largo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,7 GB para los pesos (168M parametros), mas activaciones segun longitud de secuencia y batch.
- En fp16/bf16: aproximadamente 0,35 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precision reducida; el checkpoint se entreno en AMD MI250X pero la inferencia es estandar en PyTorch.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU para batches pequenos.
- Opciones de despliegue: la model card solo documenta carga directa en PyTorch mediante el repositorio RNALM (rama `remove-gaps` o posterior) e Hydra/OmegaConf. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un masked LM genomico con tokenizador propio es poco probable que estos frameworks lo soporten sin adaptacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Retrieval | MCC gene_finding | AUROC ClinVar | Licencia |
|---|---|---|---|---|---|---|
| `168M_norag_ctx4096_step51000` (este) | 168M | 4096 pb | No | no evaluado (linea: ~0,27-0,28) | no evaluado (linea: ~0,56-0,57) | MIT |
| `168M_rag_ctx13312_89species_budget80k_best` | 168M | 13312 pb | Si | ~0,47-0,52 | ~0,87-0,88 | MIT |
| Otros masked LM genomicos (p. ej. DNABERT, Nucleotide Transformer) | no disponible | no disponible | No | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo RAGenome de la misma familia y tamano, que supera de forma consistente a esta linea base en ambas tareas evaluadas.

## Limitaciones y advertencias

- Rendimiento plano y bajo sin retrieval: las metricas se mantienen en torno a MCC 0,27 y AUROC 0,57 a lo largo de las etapas, muy por debajo del modelo con recuperacion.
- Las capas de atencion cruzada de homologia no recibieron entrenamiento; pasar secuencias MSA recuperadas produce entradas fuera de distribucion.
- Contexto limitado a 4096 pb, inferior a los 13312 pb del modelo RAGenome, porque la etapa de contexto largo se interrumpio por limite de tiempo de cluster.
- El checkpoint publicado no ha sido evaluado; los numeros de benchmark corresponden a checkpoints anteriores de la misma linea.
- Modelo especializado en secuencias genomicas: no es utilizable para lenguaje natural, codigo ni tareas generales.
- Riesgo de alucinacion inherente a los masked LM: las predicciones de tokens enmascarados pueden ser incorrectas y no deben usarse como evidencia clinica sin validacion.
- Sesgos de datos: el entrenamiento se restringio a regiones conservadas (5% y 40% superiores), por lo que el modelo puede rendir peor en regiones no conservadas.
- Licencia MIT: permite uso comercial, pero el modelo se publica como control de ablacion y no como herramienta de produccion.
- Requiere el repositorio RNALM (rama `remove-gaps` o posterior) para la carga; no es un checkpoint Plug-and-Play en frameworks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/dnafm/168M_norag_ctx4096_step51000
- Modelo RAGenome de referencia: https://huggingface.co/dnafm/168M_rag_ctx13312_89species_budget80k_best
- Repositorio RNALM (referenciado en la model card, rama `remove-gaps`): no disponible como URL directa en la informacion proporcionada
