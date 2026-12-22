# alphaedge-ai/mt5-base-lat-32768

## Resumen

`alphaedge-ai/mt5-base-lat-32768` es una version podada (trimmed) de `google/mt5-base`, el transformer encoder-decoder multilingue de Google presentado en el paper mT5 (Xue et al., 2021). El autor, alphaedge-ai, ha aplicado la tecnica de trimming descrita en el blog de Hugging Face: reducir el vocabulario original de 250.112 tokens a 32.768 tokens, seleccionando los tokens mas frecuentes en un corpus de latin, con el objetivo de disminuir el tamano del modelo y su huella de memoria.

El resultado es un modelo un 57,32% mas pequeno en parametros (248.560.896 frente a 582.401.280 del original) y con un vocabulario un 86,90% menor, manteniendo los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. La reduccion de parametros proviene casi exclusivamente de la matriz de embeddings, que en mT5-base representa una fraccion muy grande del total.

Es relevante para quienes necesitan un modelo text-to-text ligero para latin o para tareas de relleno de mascaras (fill-mask) en entornos con recursos limitados, aunque su utilidad fuera del latin es muy reducida porque los tokens de otros idiomas fueron eliminados del vocabulario. El modelo se publica bajo licencia Apache 2.0 y en formato safetensors compatible con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (mT5-base original: 512 tokens de entrada/salida) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion via herramientas externas como bitsandbytes, GGUF o similar no documentada por el autor) |
| Idiomas soportados | Latin (`la`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamano del repo 2,0 GB, pipeline `fill-mask`, libreria `transformers`, etiqueta `text2text-generation`, `endpoints_compatible`, `region:us`. Modelo base: `google/mt5-base` (relacion: quantized).

## Arquitectura y entrenamiento

La arquitectura subyacente es mT5-base, un transformer encoder-decoder con atencion completa y un vocabulario SentencePiece original de 250.112 tokens. El modelo no ha sido reentrenado: es una poda de vocabulario. El proceso de trimming consiste en identificar los tokens mas relevantes para el idioma objetivo (latin) a partir de un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservar esos tokens junto con los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, y descartar el resto. Las filas de la matriz de embeddings y de la capa de salida correspondientes a los tokens eliminados se eliminan, lo que reduce el numero de parametros de 582,4 M a 248,6 M.

No se documenta en la informacion disponible ningun entrenamiento adicional, ajuste fino, RLHF ni DPO tras el trimming. El autor indica que el modelo podado deberia comportarse de forma similar al original con solo 32.768 tokens, pero advierte que puede rendir peor en otros idiomas porque los tokens poco frecuentes en latin fueron eliminados. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto text-to-text (encoder-decoder) en latin.
- Relleno de mascaras (fill-mask) y tareas de denoising con tokens centinela `<extra_id_N>`.
- Capacidades multilingues muy limitadas: el vocabulario se ha restringido al latin, por lo que el rendimiento en otros idiomas se degrada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.
- La etiqueta `endpoints_compatible` indica que el modelo puede servirse en la infraestructura de Inference Endpoints de Hugging Face.

## Casos de uso

- Relleno de mascaras en textos latinos: el modelo puede utilizarse para predecir tokens ocultos en frases en latin, util en edicion de textos clasicos o en ejercicios de filologia.
- Denoising de texto con tokens centinela: aprovechando los 100 tokens `<extra_id_N>` conservados, se pueden plantear tareas de reconstruccion de fragmentos en corpus latinos.
- Investigacion sobre trimming de vocabularios: el modelo sirve como caso de estudio reproducible para medir el impacto de reducir el vocabulario de mT5 en un idioma de bajos recursos.
- Despliegue en entornos con memoria limitada: al tener 248,6 M de parametros y un vocabulario de 32.768 tokens, el modelo ocupa bastante menos memoria que el mT5-base original, lo que facilita su ejecucion en GPUs de gama media o incluso en CPU para inferencia por lotes.
- Generacion de texto auxiliar en aplicaciones de humanidades digitales: resumen o reformulacion de pasajes latinos en pipelines de procesamiento de corpus.
- Base para ajuste fino en tareas especificas de latin: al ser mas ligero que el original, es mas barato de fine-tunear para tareas como etiquetado, traduccion o clasificacion en latin.
- Prototipado rapido de pipelines text-to-text: su compatibilidad con `transformers` y con Inference Endpoints permite integrarlo en pruebas de concepto sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos (248,6 M de parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica suele requerir entre 1,5 y 2 GB.
- En fp16/bf16: aproximadamente 0,5 GB de pesos, con un total estimado de 1 GB o menos.
- En cuantizacion de 8 bits: alrededor de 0,25 GB de pesos; en 4 bits, aproximadamente 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer y en CPU: si, en practicamente cualquier GPU consumer y en CPU para inferencia de baja latencia.
- Opciones de despliegue: `transformers` (libreria nativa), Inference Endpoints de Hugging Face (etiqueta `endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-lat-32768 | 248,6 M | 32.768 | no disponible (original: 512) | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | 250.112 | 512 | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M aprox. | 250.112 | 512 | Apache 2.0 | Hugging Face |
| google/mt5-large | 1,2 B aprox. | 250.112 | 512 | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia mT5 porque no se dispone de datos de rendimiento del modelo podado frente a alternativas especificas para latin. Frente a `google/mt5-base`, el modelo podado reduce parametros un 57,32% y vocabulario un 86,90%, a costa de perder cobertura multilingue. Frente a `google/mt5-small`, el podado tiene menos parametros (248,6 M frente a unos 300 M) pero tambien un vocabulario mucho menor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de mT5-base, hereda los sesgos del corpus original de entrenamiento (C4 multilingue).
- Riesgo de alucinacion: como cualquier modelo generativo text-to-text, puede producir texto plausible pero incorrecto; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el vocabulario esta restringido al latin; el rendimiento en otros idiomas se degrada notablemente porque los tokens poco frecuentes en latin fueron eliminados. La longitud de contexto no se especifica en la ficha, aunque el mT5-base original soporta 512 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo tiene muy pocas descargas (9) y ningun like, por lo que no hay evidencia de uso en produccion ni validacion externa; el autor advierte explicitamente de que el rendimiento puede diferir del original; no se documentan cuantizaciones ni recetas de despliegue optimizadas.
- El pipeline declarado es `fill-mask`, aunque las etiquetas incluyen `text2text-generation`; conviene verificar la tarea adecuada en la integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-lat-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mt5-base-32768.png
