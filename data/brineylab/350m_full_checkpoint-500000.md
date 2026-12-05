# brineylab/350M_full_checkpoint-500000

## Resumen

El modelo `brineylab/350M_full_checkpoint-500000` es un modelo de lenguaje de proteinas de tipo antibody language model (AbLM) basado en la arquitectura ESM-2, desarrollado por el laboratorio brineylab. Forma parte de un estudio sobre leyes de escalado de modelos de lenguaje de anticuerpos, en el que se entrenaron 15 variantes de entre 8M y 650M parametros sobre conjuntos de datos de secuencias de anticuerpos emparejadas nativas. Esta variante concreta tiene 355.562.402 parametros y corresponde al checkpoint del paso de entrenamiento 500.000 sobre el conjunto de datos completo.

El modelo resuelve la tarea de modelado de lenguaje enmascarado (fill-mask) sobre secuencias de aminoacidos de cadenas pesada y ligera de anticuerpos, y puede ajustarse finamente para tareas de clasificacion como especificidad o clasificacion de pares. Su relevancia actual radica en que proporciona un punto de referencia reproducible para investigar el equilibrio entre tamano de modelo y disponibilidad de datos en el dominio de la inmunologia computacional, un area con escasez de secuencias etiquetadas en comparacion con el texto generico.

La arquitectura es un transformer ESM-2 con 32 capas, dimension oculta de 960 y 20 cabezas de atencion. El contexto de entrenamiento se fijo en 320 tokens, suficiente para albergar las cadenas pesada y ligera emparejadas con dos tokens de separacion. La licencia es MIT y los pesos estan en formato safetensors, lo que facilita su integracion en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder, masked language modeling) |
| Parametros totales | 355.562.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun el repo) |
| Idiomas soportados | no disponible (dominio de secuencias de aminoacidos, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2 de Meta AI, un transformer encoder con atencion bidireccional disenado para proteinas. En esta variante concreta se configuran 32 capas transformer, una dimension oculta de 960 y 20 cabezas de atencion, lo que da lugar a 355.562.402 parametros. El tokenizador es el estandar de ESM-2, que opera sobre el alfabeto de aminoacidos.

El entrenamiento se realizo sobre el conjunto de datos completo del estudio, compuesto por 1.648.726 secuencias de anticuerpos emparejadas de forma nativa (cadena pesada y cadena ligera). La entrada se construye concatenando la cadena pesada, dos tokens `<cls>` como separador y la cadena ligera, con padding o truncado a 320 tokens. El checkpoint publicado corresponde al paso de entrenamiento 500.000. El estudio completo entrena 15 modelos en cinco tamanos (8M a 650M) y tres escalas de datos, y su objetivo es caracterizar las leyes de escalado en este dominio, concluyendo que es necesario equilibrar el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes. No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion, algo poco habitual en modelos de proteinas.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre secuencias de aminoacidos de anticuerpos.
- Prediccion de residuos enmascarados en cadenas pesada y ligera emparejadas.
- Generacion de representaciones contextuales de secuencias de anticuerpos para tareas downstream.
- Ajuste fino para clasificacion de secuencias (por ejemplo, especificidad o clasificacion de pares) mediante `EsmForSequenceClassification`.
- Procesamiento de pares de cadenas nativamente emparejadas gracias al separador de dos tokens `<cls>`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No es un modelo multilingue en el sentido de lenguaje natural; su "vocabulario" son aminoacidos.

## Casos de uso

- Prediccion de residuos enmascarados para completar o validar secuencias de anticuerpos: util para identificar aminoacidos plausibles en regiones variables donde se sospecha un error de secuenciacion, usando la tarea fill-mask nativa.
- Ajuste fino para clasificacion de especificidad: cargando el modelo con `EsmForSequenceClassification` y congelando el cuerpo base, se puede entrenar un clasificador para discriminar anticuerpos especificos frente a no especificos con conjuntos etiquetados propios.
- Clasificacion de pares pesada-ligera: el formato de entrada con separador permite entrenar modelos que predigan si un par de cadenas es compatible o funcional, util en el diseno de anticuerpos.
- Extraccion de embeddings para agrupamiento y busqueda de similitud: las representaciones del encoder sirven para agrupar repertorios de anticuerpos por similitud funcional o para construir indices de busqueda en bases de datos de secuencias.
- Punto de partida para investigacion en leyes de escalado: el checkpoint permite reproducir y extender los experimentos del estudio comparando con las otras 14 variantes de la coleccion.
- Filtrado previo en pipelines de descubrimiento de anticuerpos: el modelo puede puntuar secuencias candidatas antes de pasos experimentales costosos, reduciendo el numero de candidatos a sintetizar.
- Anotacion asistida de repertorios inmunitarios: uso de las predicciones fill-mask para resaltar posiciones anomalas en secuencias de repertorio y priorizar su revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv y a la tabla S1 del articulo para los resultados del estudio, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en fp32 para los pesos (355M parametros), y en torno a 0,7 GB en fp16. El repo ocupa 1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp32; una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers con `EsmForMaskedLM` (soporte nativo), exportacion a ONNX, y en general cualquier runtime que cargue safetensors. No se documenta soporte especifico para vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos de texto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Para secuencias de 320 tokens, la inferencia en GPU consumer es del orden de milisegundos por lote pequeno, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/350M_full_checkpoint-500000 | 355M | 320 tokens | Anticuerpos emparejados | MIT | Hugging Face |
| ESM-2 650M (Meta AI) | 650M | ~1024 tokens (segun variante) | Proteinas genericas | MIT | Hugging Face |
| ESM-2 150M (Meta AI) | 150M | ~1024 tokens (segun variante) | Proteinas genericas | MIT | Hugging Face |
| Otras variantes AbLMs de brineylab (8M-650M) | 8M-650M | 320 tokens | Anticuerpos emparejados | MIT | Hugging Face (coleccion) |

La comparacion con ESM-2 generico es la mas directa, ya que este modelo deriva de esa arquitectura y tokenizador. La diferencia principal es la especializacion en anticuerpos emparejados y el contexto reducido a 320 tokens. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en secuencias de anticuerpos; su uso sobre proteinas genericas o texto en lenguaje natural no esta validado y probablemente dara resultados pobres.
- La longitud de contexto esta limitada a 320 tokens, lo que restringe el uso a cadenas pesada y ligera de tamano tipico; secuencias mas largas requieren truncado.
- No se documentan sesgos especificos, pero al entrenarse sobre un conjunto de 1,6M de secuencias de anticuerpos, puede reflejar sesgos de composicion del dataset (por ejemplo, sobrerrepresentacion de ciertos organismos o familias).
- Riesgo de alucinacion en el sentido de predicciones de residuos plausibles pero biologicamente invalidas; las salidas fill-mask deben validarse experimentalmente.
- No es un modelo generativo de texto ni soporta instrucciones, tool calling o agentes; no debe emplearse en pipelines conversacionales.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion; se recomienda validacion en el dominio concreto de aplicacion.
- No se especifican los idiomas soportados porque el modelo no opera sobre lenguaje natural; la fila de idiomas queda como no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/350M_full_checkpoint-500000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datos y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper de ESM-2: https://www.science.org/doi/10.1126/science.ade2574
