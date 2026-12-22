# alphaedge-ai/mt5-base-ukr-32768

## Resumen

`mt5-base-ukr-32768` es una variante podada (trimming) de `google/mt5-base` desarrollada por alphaedge-ai y especializada en ucraniano (código de idioma `uk`). El modelo reduce el vocabulario original de 250.112 tokens a 32.768, lo que recorta el número de parámetros de 582.401.280 a 248.560.896 (un 57,32 % menos) y disminuye de forma proporcional la huella de memoria en inferencia.

La poda se realizó mediante la técnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el ucraniano. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, por lo que el modelo sigue siendo compatible con las tareas text-to-text propias de mT5.

Su relevancia práctica es de eficiencia: mantiene la arquitectura y el pipeline de mT5 (clasificada como `fill-mask` en el Hub) con un checkpoint mucho más ligero, apto para despliegues con recursos limitados en ucraniano. No es un modelo nuevo entrenado desde cero, sino un checkpoint derivado con relación `quantized` respecto a `google/mt5-base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con preentrenamiento text-to-text y objetivo de denoising span-corruption. No se ha entrenado desde cero; el checkpoint es el resultado de aplicar trimming al vocabulario del modelo base y reajustar las matrices de embedding y de proyección de salida al nuevo tamaño de vocabulario.

El proceso de minería de vocabulario utilizó 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 32.768 tokens más relevantes para el ucraniano. Se mantuvieron los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. La model card no documenta datos de entrenamiento adicional, RLHF/DPO ni innovaciones técnicas más allá de la propia reducción de vocabulario.

## Capacidades

- Generación de texto y tareas text-to-text en ucraniano (traducción, resumen, reescritura) mediante el formato encoder-decoder de mT5.
- Relleno de máscaras (`fill-mask`), que es el pipeline declarado en el Hub.
- Denoising de spans con los tokens centinela `<extra_id_N>` conservados.
- Compatibilidad con la API de `transformers` (`AutoModel`, `AutoTokenizer`).
- Capacidades multilingües: limitadas al ucraniano; el autor advierte de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible / no documentado.

## Casos de uso

- Relleno de máscaras y corrección de texto en ucraniano: el pipeline nativo `fill-mask` permite completar tokens faltantes en frases, útil para preprocesado lingüístico o autocompletado en editores.
- Traducción y paráfrasis ucraniano-ucraniano: el formato text-to-text de mT5 permite tareas de reescritura y normalización de texto dentro de pipelines de NLP en ucraniano.
- Clasificación y etiquetado de texto: usando las representaciones del encoder para tareas downstream (sentimiento, categorización) con un dataset pequeño, aprovechando el checkpoint ligero.
- Despliegue en entornos con memoria restringida: los 248,5 M de parámetros (frente a 582,4 M del original) lo hacen viable en GPUs de consumo para inferencia en lote de textos ucranianos.
- Investigación en trimming y eficiencia de vocabulario: sirve como referencia reproducible para estudiar el impacto de reducir el vocabulario de mT5 en un idioma concreto.
- Sistemas de búsqueda y recuperación en ucraniano: generación de embeddings o expansión de consultas con un modelo de bajo coste computacional.
- Prototipado de aplicaciones NLP en ucraniano: al ser Apache 2.0 y de tamaño reducido, es adecuado para pruebas rápidas antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica cualitativamente que el modelo podado "debería comportarse de forma similar al original" con 32.768 tokens, pero no aporta métricas (MMLU, HumanEval, GSM8K ni equivalentes).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los 248,5 M de parámetros; en fp16/bf16, alrededor de 0,5 GB; en int8, en torno a 0,25 GB (estimaciones calculadas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: no disponible en la documentación; por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: sí, dado el tamaño reducido del checkpoint (repo de 2,0 GB, pesos de 248,5 M de parámetros).
- Opciones de despliegue: `transformers` (librería declarada); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-ukr-32768 | 248.560.896 | 32.768 | no disponible | apache-2.0 | mT5 podado para ucraniano |
| google/mt5-base | 582.401.280 | 250.112 | no disponible | apache-2.0 | Modelo base original multilingüe |
| google/mt5-small | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Alternativa más pequeña de la familia mT5 |

La comparativa se limita a la familia mT5; no se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del ucraniano puede degradarse, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinación: no documentado específicamente; al ser un modelo derivado de mT5 sin ajuste instructivo, su comportamiento generativo es el de un modelo base.
- Longitud de contexto: no disponible en la documentación.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- El modelo no ha sido evaluado con benchmarks publicados; la afirmación de rendimiento similar al original es cualitativa.
- Es un checkpoint derivado (relación `quantized` con `google/mt5-base`), por lo que hereda las limitaciones del modelo base.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-ukr-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
