# alphaedge-ai/mt5-base-jpn-32768

## Resumen

`alphaedge-ai/mt5-base-jpn-32768` es una version recortada ("trimmed") de `google/mt5-base`, un transformer encoder-decoder multilingue preentrenado con el objetivo de generacion texto-a-texto. El recorte se ha realizado reduciendo el vocabulario original de 250.112 tokens a 32.768 tokens, seleccionados especificamente para el idioma japones mediante la tecnica de trimming descrita en el blog de Hugging Face. El resultado es un modelo con 248.560.896 parametros frente a los 582.401.280 del original, lo que supone una reduccion del 57,32% en tamano y del 86,90% en vocabulario.

El modelo lo publica el usuario `alphaedge-ai` bajo licencia Apache 2.0 y esta pensado para tareas en japones (etiquetado `ja` en el Hub), con pipeline declarado `fill-mask` y soporte de `text2text-generation` heredado de la arquitectura mT5. Su relevancia practica es la reduccion de huella de memoria (repo de 2,0 GB en safetensors) manteniendo el comportamiento del modelo base en japones, lo que facilita su despliegue en entornos con recursos limitados. La contrapartida es que el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del japones se degrada de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es mT5, un transformer encoder-decoder preentrenado de forma masiva y multilingue (paper arXiv:2010.11934). El modelo no se ha reentrenado desde cero: parte de `google/mt5-base` y aplica trimming de vocabulario, una tecnica que elimina los tokens menos frecuentes para el idioma objetivo y reconstruye las matrices de embeddings y de proyeccion de salida con el vocabulario reducido. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, necesarios para el funcionamiento del tokenizador y de las tareas de span corruption.

La seleccion de tokens se realizo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al japones. No se documenta en la informacion disponible si hubo un paso adicional de fine-tuning tras el recorte, ni datos sobre numero de tokens de entrenamiento, composicion del dataset o tecnicas de alineacion como RLHF o DPO. El modelo base mT5 se entreno originalmente con el objetivo de span corruption, lo que explica la presencia de los tokens centinela y su utilidad en tareas de generacion condicionada.

## Capacidades

- Generacion de texto en japones en formato texto-a-texto (encoder-decoder).
- Rellenado de mascaras (`fill-mask`) y reconstruccion de texto con tokens centinela `<extra_id_N>`.
- Tareas derivadas de mT5: resumen, traduccion dentro del japones, parafraseo, correccion y generacion condicionada.
- Procesamiento de texto con un vocabulario especializado en japones (32.768 tokens).
- Soporte de byte fallback para caracteres fuera del vocabulario seleccionado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Rellenado y autocompletado de texto en japones: el modelo puede usarse como `fill-mask` para sugerir tokens en huecos de frases, util en editores y herramientas de escritura en japones.
- Generacion de resumenes de documentos en japones: al ser un encoder-decoder texto-a-texto, puede recibir un articulo y devolver un resumen condensado, con menor huella de memoria que el mT5-base completo.
- Correccion y normalizacion de texto: reescritura de frases con errores o estilo inconsistente en japones, aprovechando la capacidad generativa del decoder.
- Preprocesamiento en pipelines de NLP en japones: extraccion de representaciones del encoder para clasificacion, clustering o recuperacion de informacion, con un modelo de 248 millones de parametros.
- Prototipado y experimentacion academica: su tamano reducido (2,0 GB en safetensors) permite iterar en entornos de investigacion con GPU de gama media.
- Despliegue en entornos con memoria limitada: al ser un 57,32% mas pequeno que mT5-base, es adecuado para servicios donde el modelo original no cabe o resulta costoso.
- Traduccion o transformacion de texto dentro del japones (por ejemplo, cambio de registro o simplificacion), siempre que no se requiera salida en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano y vocabulario (vocabulario de 250.112 a 32.768 tokens, reduccion del 86,90%; parametros de 582.401.280 a 248.560.896, reduccion del 57,32%) y afirma que el modelo recortado "deberia comportarse de forma similar al original" en japones, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,5 millones de parametros en FP32 serian aproximadamente 1 GB de pesos, y en FP16/BF16 alrededor de 0,5 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: no se especifican; por tamano, cabe en GPU consumer como RTX 3060, RTX 4060 o RTX 4090, y tambien en A100 o H100 si se busca throughput.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (2,0 GB de repo).
- Opciones de despliegue: la model card solo muestra uso con `transformers` (`AutoModel` y `AutoTokenizer`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-jpn-32768` | 248.560.896 | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| `google/mt5-base` | 582.401.280 | 250.112 | no disponible | Apache 2.0 | Hugging Face |
| `google/mt5-small` | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa principal es con el modelo base del que deriva: `google/mt5-base` es un 57,32% mas grande en parametros y tiene un vocabulario 7,6 veces mayor, lo que le permite cubrir muchos idiomas; el modelo recortado sacrifica esa cobertura multilingue a cambio de un menor consumo de memoria y un vocabulario centrado en japones. No se dispone de datos de rendimiento comparado ni de otros modelos recortados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento fuera del japones puede degradarse notablemente, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion: no se documenta; al ser un modelo generativo, existe riesgo inherente en tareas abiertas.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/mt5-base` y del dataset de minado.
- La model card no reporta evaluaciones cuantitativas; la afirmacion de rendimiento similar al original en japones no esta respaldada con benchmarks.
- El pipeline declarado en el Hub es `fill-mask`, aunque la arquitectura mT5 es encoder-decoder; conviene verificar la tarea real en la integracion.
- El modelo tiene muy poca traccion en el Hub (23 descargas, 0 likes) y no se documenta mantenimiento ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-jpn-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
