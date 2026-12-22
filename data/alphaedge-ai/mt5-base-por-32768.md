# alphaedge-ai/mt5-base-por-32768

## Resumen

`mt5-base-por-32768` es una version recortada (trimmed) de `google/mt5-base` optimizada para portugues mediante reduccion del vocabulario. El modelo conserva la arquitectura encoder-decoder original de mT5, pero reduce el vocabulario de 250.112 a 32.768 tokens, lo que se traduce en una reduccion del 86,90% en el tamano del vocabulario y del 57,32% en el numero total de parametros: pasa de 582.401.280 a 248.560.896 parametros. El autor es alphaedge-ai y la licencia es Apache 2.0.

La relevancia de este modelo radica en que permite desplegar un modelo de la familia mT5 con una huella de memoria mucho menor (el repositorio ocupa 2,0 GB) manteniendo un rendimiento cercano al original para portugues. Es util cuando se necesita un modelo multilingue base ajustado a un solo idioma y con recursos limitados. No obstante, al eliminar los tokens poco frecuentes en portugues, el modelo pierde capacidad para otros idiomas.

El contexto de uso principal es text2text-generation y fill-mask, con soporte para la libreria transformers y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable, pero no se documentan tipos concretos) |
| Idiomas soportados | portugues (pt) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (Xue et al., 2021), un transformer encoder-decoder preentrenado de forma masiva y multilingue. Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

El proceso de minado del vocabulario utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al portugues. El vocabulario final es de 32.768 tokens (frente a los 250.112 originales). No se documenta en la informacion disponible si hubo un reentrenamiento adicional, ajuste fino o RLHF tras el recorte; la model card indica que el modelo recortado deberia comportarse de forma similar al original en portugues, pero no detalla el procedimiento de evaluacion.

## Capacidades

- Generacion de texto en portugues mediante la tarea text2text-generation.
- Relleno de mascaras (fill-mask) segun el pipeline declarado en el Hub.
- Procesamiento de secuencias de entrada y salida propias de un encoder-decoder.
- Capacidad multilingue residual limitada: al haberse eliminado tokens poco frecuentes en portugues, el rendimiento en otros idiomas se degrada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Relleno de mascaras en textos en portugues: el modelo puede utilizarse para tareas de completado de huecos en articulos, formularios o corpus anotados, aprovechando su pipeline fill-mask y su vocabulario especializado en portugues.
- Generacion de resumenes o parafrasis en portugues: al ser un encoder-decoder text2text, puede ajustarse para resumir noticias o documentos en portugues con un coste de memoria reducido frente a mT5-base completo.
- Clasificacion de texto en portugues: usando la salida del encoder como representacion, puede servir de base para tareas de analisis de sentimiento o clasificacion de documentos con fine-tuning ligero.
- Traduccion portugues a otros idiomas: aunque el vocabulario se recorto para portugues, los tokens de byte fallback permiten codificar texto de otros idiomas, si bien con rendimiento degradado; es adecuado solo si el idioma destino comparte suficientes tokens.
- Despliegue en entornos con poca memoria: el modelo ocupa 2,0 GB en el repositorio, lo que permite ejecutarlo en GPU consumer o incluso en CPU para tareas de baja latencia, a diferencia de mT5-base completo.
- Prototipado de pipelines NLP en portugues: sirve como base rapida para experimentos de generacion, relleno o extraccion de informacion antes de invertir en modelos mayores.
- Generacion de datos sinteticos o aumentacion de corpus en portugues: puede emplearse para producir variantes de frases o completar ejemplos en tareas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los 248,5 millones de parametros, mas el overhead de activaciones y del tokenizador.
- En fp16/bf16: aproximadamente 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer y en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de exportar a ONNX o cuantizar; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-por-32768 | 248.560.896 | no disponible | portugues | apache-2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingue (101 idiomas) | apache-2.0 | Hugging Face |
| google/mt5-small | 300.000.000 aprox. | no disponible | multilingue | apache-2.0 | Hugging Face |

La principal diferencia frente a `google/mt5-base` es el tamano (57,32% menor) y el vocabulario especializado en portugues, a costa de perder cobertura multilingue. Frente a `google/mt5-small`, el modelo recortado tiene menos parametros pero conserva la profundidad de la variante base, lo que puede ofrecer mejor calidad en portugues a cambio de una cobertura linguistica mucho menor.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco frecuentes en portugues, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen el rendimiento real frente al modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- Riesgo de alucinacion inherente a los modelos de generacion de texto; no se documenta ninguna mitigacion especifica.
- La longitud de contexto no esta documentada en la informacion disponible; mT5-base original soporta secuencias de hasta 512 tokens, pero no se confirma para esta version.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el cumplimiento de las condiciones de atribucion.
- El modelo tiene muy pocas descargas (15) y ningun like, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- No se documenta si el modelo fue reentrenado tras el recorte, por lo que la calidad de las representaciones en portugues no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-por-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
