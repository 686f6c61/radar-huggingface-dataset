# armpln/summarizer-es-legal

## Resumen

`armpln/summarizer-es-legal` es un modelo de generacion de texto especializado en resumen de documentos legales en espanol, publicado por el usuario `armpln` en Hugging Face. Se trata de un fine-tuning de `mrm8488/bart-legal-base-es`, un BART base adaptado al dominio legal en espanol, que a su vez deriva de la arquitectura BART de Facebook AI. El modelo cuenta con 140.804.896 parametros y se distribuye en formato safetensors dentro de un repositorio de 0,6 GB.

El modelo resuelve la tarea de summarization (resumen abstractivo) sobre texto juridico en castellano, un dominio caracterizado por frases largas, terminologia tecnica y estructuras documentales muy regladas. Es relevante porque los modelos genericos de resumen suelen degradarse en textos legales, mientras que un fine-tuning sobre una base ya adaptada al dominio legal puede ofrecer resumenes mas fieles a la terminologia y estructura del documento original.

Se trata de un modelo muy pequeno en terminos de entrenamiento: el log del autor muestra solo 144 pasos totales (18 epocas con 8 pasos por epoca), lo que sugiere un dataset de entrenamiento muy reducido. La model card esta practicamente sin completar (secciones "More information needed"), por lo que la mayor parte de los metadatos de uso, datos y limitaciones no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, text2text-generation) |
| Parametros totales | 140.804.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles (el nombre y el modelo base sugieren espanol, pero no se declara oficialmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mrm8488/bart-legal-base-es |
| Libreria | transformers |
| Tamano del repositorio | 0,6 GB |
| Pipeline | summarization |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BART, un transformer encoder-decoder con preentrenamiento mediante denoising (corrupcion de texto y reconstruccion). El modelo base, `mrm8488/bart-legal-base-es`, es un BART base adaptado al dominio legal en espanol, por lo que el fine-tuning parte de representaciones ya ajustadas a terminologia juridica. El modelo resultante conserva los 140,8 millones de parametros del BART base.

El entrenamiento se realizo con el `Trainer` de Hugging Face sobre un dataset no identificado ("unknown dataset"). Los hiperparametros documentados son: learning rate 3e-05, train batch size 4, eval batch size 4, gradient accumulation steps 4 (batch total efectivo 16), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal, 25 epocas configuradas, precision mixta nativa (AMP) y semilla 42. El log de entrenamiento muestra 18 epocas registradas con 8 pasos por epoca (144 pasos totales) y una perdida de validacion final de 1,9569, que desciende desde 3,2936 en la primera epoca. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO (poco habituales en modelos BART de resumen).

## Capacidades

- Generacion de resumen abstractivo de documentos legales en espanol (pipeline `summarization`).
- Generacion de texto secuencial encoder-decoder (text2text-generation).
- Especializacion de dominio legal heredada del modelo base `mrm8488/bart-legal-base-es`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.
- Capacidades multilingues: no disponibles oficialmente; el modelo esta orientado al espanol por nombre y base.

## Casos de uso

- Resumen de contratos: el modelo puede condensar contratos de arrendamiento, compraventa o prestacion de servicios en un resumen breve que destaque obligaciones, plazos y partes, aprovechando su ajuste al dominio legal.
- Sintesis de sentencias judiciales: util para generar resúmenes de resoluciones judiciales largas, extrayendo hechos probados, fundamentos y fallo, siempre con revision humana posterior.
- Resumen de escritos procesales: permite obtener una vision rapida de demandas, recursos o alegaciones para revision preliminar por parte de un profesional.
- Procesamiento de expedientes administrativos: util para resumir resoluciones y notificaciones en flujos de gestion documental, reduciendo el tiempo de lectura inicial.
- Generacion de resumenes para bases de conocimiento juridico: indexar documentos legales con resumenes generados que faciliten la busqueda y recuperacion.
- Apoyo a la revision documental en despachos: pre-resumen de documentacion aportada por clientes antes de la revision detallada por un abogado.
- Resumen de normativa y boletines oficiales: condensar disposiciones publicadas para alertas o newsletters internas.

## Benchmarks y rendimiento

El model-index de la model card declara una lista de resultados vacia (`"results": []`). El unico dato de rendimiento documentado es la perdida de validacion final del entrenamiento.

| Metrica | Valor |
|---|---|
| Validation loss (epoca 18) | 1,9569 |
| Validation loss (epoca 1) | 3,2936 |
| Training loss (epoca 18) | 6,0520 |

No se han publicado resultados de benchmarks estandar (ROUGE, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,56 GB solo para pesos (140,8 M parametros x 4 bytes), mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 0,28 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para GPUs de datacenter.
- Cabe en GPU consumer y tambien en CPU para inferencia puntual.
- Opciones de despliegue: transformers (libreria nativa del modelo), endpoints compatibles segun los tags del Hub; no se documentan versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armpln/summarizer-es-legal | 140,8 M | no disponible | Resumen legal ES | no disponible | Hugging Face |
| mrm8488/bart-legal-base-es | ~140 M (BART base) | no disponible | Base legal ES (fine-tuning) | no disponible | Hugging Face |
| facebook/bart-base | ~139 M | 1024 tokens (BART base) | Generacion de texto general | MIT (segun el modelo original) | Hugging Face |
| mT5-base | ~580 M | 512 tokens | Generacion multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia o tamano, ya que no se dispone de datos de rendimiento del modelo evaluado. `mrm8488/bart-legal-base-es` es el predecesor directo y la referencia natural; `facebook/bart-base` es el modelo original de la arquitectura; `mT5-base` es una alternativa multilingue de mayor tamano. Los datos de licencia y contexto de los modelos comparados deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no se documentan usos previstos, limitaciones, dataset de entrenamiento ni evaluacion cualitativa.
- El entrenamiento se realizo sobre un dataset no identificado y con solo 144 pasos totales, lo que sugiere un dataset muy pequeno y riesgo alto de sobreajuste y de generalizacion limitada.
- No se declara licencia, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor antes de produccion.
- No se declaran idiomas soportados oficialmente; aunque el nombre indica espanol, no hay confirmacion formal.
- Riesgo de alucinacion en resumenes legales: un modelo BART pequeno puede omitir matices juridicos o inventar clausulas; requiere revision humana obligatoria en cualquier uso profesional.
- El contexto maximo no esta documentado; BART base suele limitarse a 1024 tokens, lo que restringe el resumen de documentos legales largos sin truncado o segmentacion previa.
- Sesgos conocidos: no documentados, pero hereda los sesgos del corpus de preentrenamiento del modelo base.
- No hay benchmarks publicados que permitan comparar su calidad frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/armpln/summarizer-es-legal
- Modelo base: https://huggingface.co/mrm8488/bart-legal-base-es
- Modelo original BART (referencia de arquitectura): https://huggingface.co/facebook/bart-base
