# alphaedge-ai/mt5-base-khm-32768

## Resumen

mt5-base-khm-32768 es una version podada (trimmed) del modelo google/mt5-base, publicada por alphaedge-ai, especializada en el idioma jemer (khm, codigo ISO `km`). La poda consiste en reducir el vocabulario original de 250.112 tokens a 32.768 tokens, eliminando los tokens poco frecuentes en jemer y conservando los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. El resultado es un modelo un 57,32 % mas pequeno en parametros (248.560.896 frente a 582.401.280) y un 86,90 % menos de vocabulario.

El modelo mantiene la arquitectura mT5-base (transformer encoder-decoder text-to-text) y esta pensado para tareas de generacion de texto y fill-mask en jemer con una huella de memoria mucho menor que el modelo original. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita jemer, aunque pierde cobertura multilingue al haber eliminado tokens de otros idiomas.

El repositorio ocupa 2,0 GB, usa pesos en safetensors y se distribuye bajo licencia Apache 2.0. El pipeline declarado en el Hub es `fill-mask`, aunque la arquitectura subyacente es text2text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 2,0 GB, libreria `transformers`, modelo base `google/mt5-base` con relacion `quantized`, dataset de minado `lbourdois/fineweb-2-trimming`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5-base de Google: un transformer encoder-decoder con atencion completa, disenado para tareas text-to-text (el paper de referencia es arXiv:2010.11934). No se ha reentrenado desde cero: la modificacion consiste en la poda del vocabulario mediante la tecnica de trimming documentada en el blog de Hugging Face, que reduce la matriz de embeddings y la capa de salida al eliminar tokens no relevantes para el idioma objetivo.

El proceso de minado utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original eran prescindibles en jemer. Se conservaron los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, necesarios para el funcionamiento correcto del tokenizador y de las tareas de denoising de mT5. No se dispone de informacion sobre fases adicionales de ajuste fino, RLHF o DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto en jemer mediante el formato text-to-text de mT5 (prefijo de tarea + texto de entrada).
- Relleno de mascaras (fill-mask) y tareas de denoising con tokens centinela `<extra_id_N>`.
- Traduccion y reescritura dentro del par de idiomas cubierto (jemer), siempre que el modelo base haya aprendido la tarea.
- Procesamiento de texto con tokenizador SentencePiece subyacente de mT5 (no disponible el detalle exacto en la informacion).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada: al eliminar tokens de otros idiomas, el rendimiento fuera de jemer puede degradarse significativamente.

## Casos de uso

- Procesamiento de texto en jemer con recursos limitados: el modelo ocupa un 57,32 % menos de parametros que mT5-base, lo que permite desplegarlo en servidores con poca RAM o GPU modestas para tareas de generacion y relleno de texto en jemer.
- Normalizacion y correccion de texto jemer: usar el pipeline fill-mask para completar palabras o fragmentos en documentos escaneados o con errores tipograficos, aprovechando el vocabulario reducido y especifico del idioma.
- Generacion de resumenes o reescritura de contenido en jemer: con el formato text-to-text de mT5, se puede alimentar un prefijo de tarea y un texto de entrada para obtener una version condensada, siempre que se valide la calidad frente al modelo original.
- Traduccion asistida dentro de flujos jemer: integrado en pipelines de transformers para traducir o parafrasear texto jemer en aplicaciones de atencion al ciudadano o educacion.
- Clasificacion y etiquetado de textos jemer: usar el encoder del modelo como extractor de caracteristicas para tareas downstream (clasificacion de noticias, moderacion de contenido) con fine-tuning ligero.
- Prototipado rapido en investigacion: al ser un modelo pequeno y con licencia Apache 2.0, sirve para experimentos academicos sobre procesamiento de lenguaje natural en jemer sin necesidad de infraestructura de gran escala.
- Despliegue en edge o entornos con GPU consumer: el tamano reducido (248 millones de parametros) permite inferencia en GPU de gama media o incluso CPU con cuantizacion, para aplicaciones de bajo throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de reduccion de tamano (vocabulario y parametros) y no incluye evaluaciones de calidad (perplejidad, BLEU, MMLU u otras) frente a google/mt5-base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para 248 millones de parametros (mas overhead de activaciones y KV cache).
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB de pesos, con overhead adicional segun longitud de secuencia.
- VRAM estimada en int8: aproximadamente 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16 con secuencias moderadas; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. Tambien es viable en CPU para inferencia de bajo throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en algunas integradas con cuantizacion.
- Opciones de despliegue: `transformers` (libreria nativa del modelo), servidores de inferencia compatibles con transformers como TGI o vLLM (verificar soporte de mT5 en la version concreta), y conversion a ONNX o cuantizacion con herramientas estandar. No se documenta soporte nativo en llama.cpp u Ollama al no ser un modelo GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-khm-32768 | 248.560.896 | 32.768 | jemer (km) | Apache 2.0 | Version podada de mT5-base para jemer |
| google/mt5-base | 582.401.280 | 250.112 | multilingue (101 idiomas) | Apache 2.0 | Modelo original completo |
| google/mt5-small | no disponible en esta ficha | no disponible | multilingue | Apache 2.0 | Alternativa mas pequena del mismo autor |
| Otras variantes trimmed de mT5 | no disponible | no disponible | segun idioma | Apache 2.0 | Existen repositorios similares de poda por idioma en el Hub |

La comparativa directa mas relevante es con google/mt5-base: el modelo podado reduce parametros un 57,32 % y vocabulario un 86,90 %, a cambio de perder cobertura multilingue y, previsiblemente, algo de calidad en jemer frente al original (no cuantificado en la documentacion).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de mT5-base, hereda los sesgos del corpus de entrenamiento original de mT5.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto plausible pero incorrecto; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: el modelo esta optimizado solo para jemer; el rendimiento en otros idiomas puede degradarse gravemente porque se eliminaron tokens de sus vocabularios. La longitud de contexto no esta documentada en la ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de los datos de minado (`lbourdois/fineweb-2-trimming`) y del modelo base.
- Caveats para produccion: no hay benchmarks publicados que garanticen paridad de calidad con mT5-base; se recomienda validar en el dominio concreto antes de desplegar. El pipeline declarado (`fill-mask`) no coincide con la arquitectura text2text-generation, lo que puede requerir configuracion manual en algunos frameworks.
- El modelo fue creado en marzo de 2026 y actualizado en diciembre de 2026 segun los metadatos del Hub; verificar que la version descargada corresponde a la deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-khm-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
