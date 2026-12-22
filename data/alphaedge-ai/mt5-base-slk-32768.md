# alphaedge-ai/mt5-base-slk-32768

## Resumen

mt5-base-slk-32768 es una variante recortada (trimmed) de google/mt5-base, publicada por alphaedge-ai, optimizada para el idioma eslovaco (sk) mediante reduccion del vocabulario. El modelo conserva la arquitectura encoder-decoder de mT5 pero reduce el vocabulario original de 250.112 tokens a 32.768, lo que se traduce en una disminucion del 86,90% en el tamano del vocabulario y del 57,32% en el numero total de parametros (de 582.401.280 a 248.560.896). El resultado es un modelo de 2,0 GB en el repositorio, con una huella de memoria mucho menor que el original.

La relevancia de esta ficha radica en que demuestra una tecnica de compresion de modelos multilingues: eliminar los tokens del vocabulario que no se usan en el idioma objetivo y conservar los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` originales. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para tareas de fill-mask y text2text-generation en eslovaco, aunque su rendimiento en otros idiomas se degrada al haberse eliminado tokens de sus vocabularios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base esta marcado como quantized en los tags del Hub) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (transformer encoder-decoder con atencion completa, sin mecanismos sparse como MoE o SSM) de google/mt5-base, descrita en el paper arXiv:2010.11934. La innovacion principal no reside en el entrenamiento sino en el post-procesado: se aplica la tecnica de trimming documentada en el blog de Hugging Face, que consiste en reducir el vocabulario del tokenizador a los tokens mas frecuentes en el idioma objetivo y recortar en consecuencia las matrices de embeddings y de proyeccion de salida.

Para determinar que tokens conservar se usaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. El vocabulario final tiene 32.768 tokens, de los cuales se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; la model card no los detalla.

## Capacidades

- Generacion de texto y tareas text2text en eslovaco, heredadas del preentrenamiento de mT5.
- Relleno de mascaras (fill-mask), que es el pipeline declarado en el Hub.
- Procesamiento de texto en eslovaco con un vocabulario reducido y mas eficiente en memoria.
- Soporte de los tokens centinela `<extra_id_N>` para tareas de denoising y span corruption.
- Capacidad multilingue muy limitada: al haberse eliminado tokens de otros idiomas, el rendimiento fuera del eslovaco se degrada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Relleno de mascaras en eslovaco: el modelo puede utilizarse para predecir tokens enmascarados en textos eslovacos, por ejemplo en tareas de correccion o autocompletado, gracias a su pipeline fill-mask y a un vocabulario ajustado al idioma.
- Clasificacion y etiquetado de texto eslovaco: al ser un encoder-decoder pequeno (248 millones de parametros), puede fine-tunearse para tareas de clasificacion o extraccion de informacion en entornos con recursos limitados.
- Generacion de resumenes o parafrasis en eslovaco: con un fine-tuning ligero sobre datos del dominio, el modelo puede producir resumenes o reformulaciones de documentos en eslovaco con un coste de inferencia reducido.
- Despliegue en entornos con poca memoria: al ocupar 2,0 GB en el repositorio y tener un 57,32% menos de parametros que mT5-base, es adecuado para servir en CPU o en GPUs consumer con VRAM limitada.
- Prototipado rapido de pipelines NLP en eslovaco: investigadores que necesiten un modelo base ligero para experimentar con tecnicas de trimming o comparar el impacto de la reduccion de vocabulario pueden usar este modelo como referencia.
- Traduccion o transformacion de texto dentro de un pipeline text2text: el modelo puede integrarse en flujos de transformers para tareas de transformacion de texto en eslovaco, aunque no se documenta calidad de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion de vocabulario y parametros (vocabulario de 250.112 a 32.768 tokens, reduccion del 86,90%; parametros de 582.401.280 a 248.560.896, reduccion del 57,32%) y afirma que el modelo recortado deberia comportarse de forma similar al original en eslovaco, sin aportar metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248.560.896 parametros en precision completa (fp32) serian aproximadamente 1 GB de pesos, y en fp16 alrededor de 0,5 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: no se especifican; por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien en A100 o H100 si se necesita mayor throughput.
- Cabe en GPU consumer: si, dado su tamano reducido (2,0 GB en el repositorio y menos de 250 millones de parametros).
- Opciones de despliegue: transformers (libreria declarada en el Hub); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-slk-32768 | 248.560.896 | 32.768 tokens | no disponible | apache-2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 250.112 tokens | no disponible | apache-2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa directa es con google/mt5-base, del que deriva: el modelo recortado reduce parametros un 57,32% y vocabulario un 86,90%, a cambio de perder cobertura multilingue. Frente a google/mt5-small no se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El rendimiento fuera del eslovaco se degrada porque se eliminaron tokens de otros idiomas del vocabulario.
- La model card no aporta benchmarks que confirmen que el rendimiento en eslovaco sea equivalente al de mT5-base; la afirmacion es cualitativa.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos, pero al ser un modelo base sin ajuste instructivo, no esta alineado para tareas conversacionales ni para evitar contenido sesgado.
- La longitud de contexto no esta especificada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- El modelo esta marcado como quantized en los tags del Hub respecto a su base_model, pero no se detalla el esquema de cuantizacion aplicado.
- Es un modelo base (no instruct), por lo que para tareas concretas requerira fine-tuning.
- El numero de descargas (17) y de likes (0) es muy bajo, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-slk-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
