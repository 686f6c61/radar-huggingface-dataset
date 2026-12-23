# alphaedge-ai/mbart-large-50-pol-32768

## Resumen

`alphaedge-ai/mbart-large-50-pol-32768` es una variante podada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de Meta AI publicado en 2020 con arquitectura mBART-50. La poda se ha realizado reduciendo el vocabulario del tokenizador de 250.054 a 32.768 tokens, lo que elimina un 86,90 % de las entradas del vocabulario y reduce el numero de parametros de 611.129.542 a 388.411.392 (un 36,44 % menos). El objetivo es optimizar el modelo para polaco, manteniendo el comportamiento del original con una huella de memoria notablemente menor.

El modelo conserva los 52 codigos de idioma de mBART-50 (`ar_AR` a `sl_SI`) y el token `<mask>`, asi como el formato original del tokenizador `[lang_code] X [eos]`. La seleccion de tokens que permanecen se ha hecho mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Es relevante porque demuestra una tecnica practica de compresion de vocabulario aplicada a un modelo seq2seq de traduccion y generacion de texto, con licencia MIT y compatible con endpoints de Hugging Face.

La ficha se basa en la informacion publicada en el Hub y en la model card; no se dispone de resultados de benchmarks ni de detalles de reentrenamiento posteriores a la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | polaco (`pl`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 250.054) |
| Tamano del repositorio | 1,6 GB |
| Modelo base | facebook/mbart-large-50 |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50: un transformer encoder-decoder con mecanismo de atencion completo, disenado originalmente para traduccion multilingue y generacion condicionada. El modelo base se preentreno con objetivos de denoising multilingue sobre texto en 50 idiomas (paper arXiv:2008.00401) y posteriormente se afino para traduccion. En esta variante no se ha reentrenado el modelo desde cero: la intervencion consiste en una poda de vocabulario (trimming) que elimina los tokens poco relevantes para el polaco.

La seleccion de tokens se realizo extrayendo estadisticas de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, del que se conservaron los 32.768 tokens mas frecuentes o relevantes para el idioma objetivo. Se mantienen intactos los 52 codigos de idioma y el token de mascara, de modo que el formato de entrada `[lang_code] X [eos]` sigue siendo valido. No se documenta en la informacion disponible si hubo ajuste fino posterior a la poda, ni datos sobre RLHF, DPO o composicion exacta del corpus de entrenamiento original.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en polaco.
- Traduccion entre el polaco y los idiomas cubiertos por los codigos de mBART-50, siempre que los tokens necesarios no hayan sido eliminados del vocabulario.
- Denoising y reconstruccion de texto con el token `<mask>`.
- Soporte de los 52 codigos de idioma originales en el tokenizador.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada: el autor advierte que el rendimiento en idiomas distintos del polaco puede degradarse porque se han eliminado tokens poco usados en el idioma seleccionado.

## Casos de uso

- Traduccion polaco-espanol o polaco-ingles en pipelines de localizacion: el modelo conserva los codigos de idioma de mBART-50 y el formato `[lang_code] X [eos]`, por lo que puede integrarse en flujos de traduccion automatica con un footprint de 1,6 GB frente a los 2,4 GB aproximados del original.
- Generacion de resumenes y parafrasis en polaco: al ser un seq2seq text2text, admite tareas de resumen condicionadas por prefijo de idioma, util en sistemas de gestion documental en polaco.
- Procesamiento de texto en entornos con memoria limitada: la reduccion del 36,44 % de parametros permite desplegar el modelo en GPUs consumer o incluso en CPU con cuantizacion externa, algo menos viable con el mBART-50 completo.
- Normalizacion y limpieza de corpus polacos: uso del objetivo de denoising con `<mask>` para reconstruir texto ruidoso en tareas de preprocesado de datasets.
- Clasificacion o etiquetado indirecto mediante generacion: al ser encoder-decoder, puede afinarse para tareas de generacion de etiquetas o respuestas cortas en polaco en entornos de bajo presupuesto.
- Prototipado e investigacion sobre compresion de vocabulario: el modelo sirve como referencia reproducible para estudiar el impacto del trimming en calidad de traduccion, dado que se publican las estadisticas de mineria y el dataset utilizado.
- Generacion de texto en aplicaciones de bajo trafico: con 30 descargas y licencia MIT, es adecuado para experimentos academicos y demos internas sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de compresion (vocabulario y parametros) y no incluye metricas como BLEU, MMLU, HumanEval o GSM8K, ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos mas overhead de activaciones; en fp16/bf16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; A100, H100 o RTX 4090 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3060, RTX 4060 o superiores; tambien es viable en CPU con cuantizacion externa.
- Opciones de despliegue: transformers (libreria declarada), endpoints de Hugging Face (tag `endpoints_compatible`), y conversion a ONNX o cuantizacion con herramientas externas; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-pol-32768 | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face (30 descargas) |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face (modelo base) |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y a la variante many-to-many-mmt del mismo autor original, ya que no se dispone de datos de benchmarks ni de otros modelos podados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del polaco: el autor advierte explicitamente que los tokens eliminados del vocabulario pueden afectar a otras lenguas, aunque se conserven los codigos de idioma.
- Riesgo de alucinacion: como todo modelo generativo seq2seq, puede producir traducciones o textos plausibles pero incorrectos; no se documenta ninguna evaluacion de fidelidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el rendimiento sea equivalente al modelo base, solo la afirmacion del autor de que "deberia comportarse de forma similar".
- Longitud de contexto no documentada: no se indica el limite maximo de tokens de entrada/salida en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se documentan clausulas sobre datos de entrenamiento ni sobre el dataset de mineria.
- Modelo con muy poca adopcion (30 descargas, 0 likes): no hay validacion comunitaria ni issues conocidos que permitan evaluar su robustez en produccion.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para flujos agenticos.
- La fecha de creacion (2026-03-12) y actualizacion (2026-12-22) indican un modelo reciente; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-pol-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART-50: https://arxiv.org/abs/2008.00401
