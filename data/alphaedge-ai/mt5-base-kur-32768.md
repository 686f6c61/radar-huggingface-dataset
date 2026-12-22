# alphaedge-ai/mt5-base-kur-32768

## Resumen

`alphaedge-ai/mt5-base-kur-32768` es una version recortada (trimmed) del modelo multilingue `google/mt5-base`, optimizada especificamente para kurdo (`ku`) mediante reduccion del vocabulario. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para eliminar los tokens del vocabulario original que no se usan en kurdo, pasando de 250.112 tokens a 32.768.

El resultado es un modelo un 57,32% mas pequeno en parametros (248.560.896 frente a 582.401.280 del original) y con un vocabulario un 86,90% menor, lo que reduce la huella de memoria y acelera la inferencia en tareas de kurdo. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, por lo que conserva la interfaz text-to-text de mT5.

Es relevante porque permite desplegar un modelo mT5-base funcional para kurdo en entornos con recursos limitados, aunque sacrifica el soporte multilingue amplio del modelo original. La arquitectura subyacente es la de mT5, un transformer encoder-decoder preentrenado con el objetivo span corruption.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo (`ku`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder preentrenado con el objetivo de span corruption sobre un corpus multilingue masivo (mT5, Xue et al., 2021). No se ha realizado un reentrenamiento completo; la adaptacion consiste en una reduccion del vocabulario (trimming) guiada por un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

La innovacion tecnica principal es el recorte del vocabulario: se conservan los 32.768 tokens mas relevantes para kurdo, junto con los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. Esto reduce el tamano del embedding y de la capa de salida, que en mT5 representan una fraccion significativa de los parametros totales, explicando la reduccion del 57,32% en parametros. No se dispone de informacion sobre datos de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Generacion de texto y tareas text-to-text en kurdo (traduccion, resumen, parafraseo).
- Relleno de mascaras (`fill-mask`) segun el pipeline declarado en el Hub.
- Reconstruccion de texto con span corruption mediante los tokens centinela `<extra_id_N>`.
- Procesamiento de texto en kurdo con un vocabulario especializado que reduce la fragmentacion de tokens.
- Soporte de byte fallback para caracteres fuera del vocabulario.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion kurdo-espanol o kurdo-ingles: el modelo puede usarse como base para fine-tuning en pares de traduccion, aprovechando su vocabulario especializado en kurdo que reduce la longitud de las secuencias.
- Relleno de texto y correccion ortografica en kurdo: el pipeline `fill-mask` permite predecir tokens enmascarados en documentos kurdo, util para autocompletado o deteccion de errores.
- Resumen de documentos en kurdo: al ser un encoder-decoder text-to-text, puede ajustarse para generar resumenes de articulos o noticias en kurdo con menor coste de memoria que el mT5-base original.
- Clasificacion y etiquetado de texto kurdo: el encoder puede usarse para extraer representaciones y entrenar clasificadores de sentimiento o temas con un footprint reducido.
- Despliegue en entornos con recursos limitados: al ocupar 2,0 GB en el repo y 248M de parametros, es viable en GPUs consumer para inferencia en kurdo.
- Generacion aumentada por recuperacion (RAG) en kurdo: el modelo puede integrarse como generador en pipelines RAG para responder preguntas sobre documentos kurdo, aunque su contexto no esta documentado.
- Investigacion linguistica en kurdo: sirve como modelo base para experimentos de procesamiento del lenguaje natural en kurdo con menor coste computacional que mT5-base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 248M de parametros en fp32 serian aproximadamente 1 GB de pesos, y en fp16 unos 0,5 GB, mas overhead de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en consumer GPU: si, dado el tamano reducido (248M de parametros y repo de 2,0 GB).
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun tags del Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-kur-32768 | 248.560.896 | no disponible | kurdo | apache-2.0 | Version trimmed de mT5-base para kurdo |
| google/mt5-base | 582.401.280 | no disponible | multilingue | apache-2.0 | Modelo original, vocabulario de 250.112 tokens |
| google/mt5-small | no disponible en esta ficha | no disponible | multilingue | apache-2.0 | Alternativa mas pequena de la familia mT5 |

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede no funcionar bien en otros idiomas distintos del kurdo, ya que se eliminaron tokens del vocabulario no usados en la seleccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no esta documentada en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero debe respetarse la atribucion correspondiente.
- Al ser un modelo trimmed sin reentrenamiento, su rendimiento en kurdo depende de la calidad de la seleccion de tokens del corpus de mineria (200.000 textos).
- No se documentan cuantizaciones oficiales ni soporte para despliegue en motores de inferencia optimizados.
- El modelo tiene muy pocas descargas (9) y 0 likes, por lo que no cuenta con validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-kur-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
