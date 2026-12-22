# alphaedge-ai/mt5-base-tam-32768

## Resumen

`alphaedge-ai/mt5-base-tam-32768` es una version reducida de `google/mt5-base` especializada en tamil, obtenida mediante reduccion del vocabulario (metodo trimming) desde los 250.112 tokens originales hasta 32.768. El resultado es un modelo un 57,32% mas pequeno en parametros (248.560.896 frente a 582.401.280) y con un footprint de memoria notablemente inferior, manteniendo la arquitectura mT5 original.

El modelo conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, por lo que sigue siendo compatible con las tareas text-to-text de mT5 (incluida la mascara de relleno). Su utilidad principal es el despliegue en entornos con recursos limitados para tareas en tamil, donde el vocabulario masivo de mT5 resulta innecesario y costoso.

La reduccion del vocabulario implica que el modelo no deberia usarse para otros idiomas, ya que los tokens poco frecuentes fuera del tamil fueron eliminados. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (transformer encoder-decoder con preentrenamiento span-corruption) de `google/mt5-base`. No se ha reentrenado desde cero: el proceso de trimming consiste en reducir el vocabulario del tokenizer y recortar las filas correspondientes de la matriz de embeddings, conservando los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`.

La seleccion del vocabulario se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el tamil. No se dispone de informacion sobre tokens de entrenamiento adicionales, datos de RLHF/DPO ni innovaciones tecnicas mas alla del propio metodo de trimming.

## Capacidades

- Generacion de texto text-to-text en tamil (pipeline `text2text-generation`).
- Relleno de mascaras (`fill-mask`) mediante los tokens centinela `<extra_id_N>`.
- Tareas derivadas de mT5: traduccion, resumen, respuesta a preguntas y clasificacion, siempre que se formulen como text-to-text.
- Soporte de byte fallback para caracteres fuera del vocabulario reducido.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue muy limitada: el vocabulario fue recortado para tamil, por lo que el rendimiento en otros idiomas no esta garantizado.

## Casos de uso

- Procesamiento de texto en tamil en entornos con poca memoria: el modelo ocupa un 57,32% menos de parametros que mT5-base, lo que permite desplegarlo en GPUs consumer o incluso en CPU para tareas de inferencia por lotes.
- Relleno de mascaras y correccion de texto en tamil: usando los tokens `<extra_id_N>` se pueden completar huecos en frases para tareas de autocompletado o normalizacion linguistica.
- Clasificacion y etiquetado de documentos en tamil: formulando la tarea como text-to-text (por ejemplo, generar una etiqueta a partir del texto) se puede integrar en pipelines de analisis de contenido.
- Traduccion tamil a otros idiomas o viceversa: aunque el vocabulario esta optimizado para tamil, la arquitectura mT5 permite tareas de traduccion si el idioma destino esta cubierto por los tokens restantes; conviene validar el rendimiento antes de usarlo en produccion.
- Generacion de resumenes de noticias o articulos en tamil: el modelo puede recibir un texto y generar un resumen mediante el formato text-to-text de mT5.
- Prototipado e investigacion sobre trimming: sirve como referencia para evaluar el impacto de reducir el vocabulario de mT5 en un idioma concreto, comparando con el modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los 248,5 millones de parametros (sin contar activaciones ni KV cache).
- VRAM estimada en FP16/BF16: aproximadamente 500 MB de pesos.
- Cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100 o H100 sin problema.
- Tambien es viable en CPU para inferencia por lotes, dado el reducido tamano del modelo.
- Opciones de despliegue: `transformers` (libreria declarada en la model card), y potencialmente `vLLM`, `TGI` o `llama.cpp` si se generan pesos compatibles, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-tam-32768 | 248,6 M | no disponible | tamil | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | no disponible | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo trimmed es un 57,32% mas pequeno que `google/mt5-base` pero pierde cobertura multilingue. Frente a `google/mt5-small`, tiene menos parametros (248,6 M frente a 300 M) pero esta especializado en tamil.

## Limitaciones y advertencias

- El vocabulario fue recortado para tamil; el rendimiento en otros idiomas puede degradarse significativamente.
- No se han publicado benchmarks que validen la calidad frente al modelo original; el autor indica que "deberia" comportarse de forma similar, pero no hay datos empiricos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el rendimiento en el caso de uso concreto antes de desplegar en produccion.
- La longitud de contexto no esta documentada en la informacion disponible; mT5-base original soporta 512 tokens, pero no se confirma para esta version.
- El modelo tiene muy pocas descargas (13) y 0 likes, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- [Hugging Face: alphaedge-ai/mt5-base-tam-32768](https://huggingface.co/alphaedge-ai/mt5-base-tam-32768)
- [Modelo base: google/mt5-base](https://huggingface.co/google/mt5-base)
- [Dataset: lbourdois/fineweb-2-trimming](https://huggingface.co/datasets/lbourdois/fineweb-2-trimming)
- [Blog: Introduction to Trimming](https://huggingface.co/blog/lbourdois/introduction-to-trimming)
- [Paper mT5: arXiv 2010.11934](https://arxiv.org/abs/2010.11934)
