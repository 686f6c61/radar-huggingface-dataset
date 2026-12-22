# alphaedge-ai/mt5-base-spa-16384

## Resumen

`mt5-base-spa-16384` es una version podada (trimming) del modelo `google/mt5-base` de Google, publicada por el usuario `alphaedge-ai`. El proceso de trimming reduce el vocabulario original de 250.112 tokens a 16.384, conservando unicamente los tokens mas relevantes para el espanol segun un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 61,64 % mas pequeno en parametros (223,4 M frente a 582,4 M) y con una huella de memoria mucho menor.

La arquitectura subyacente es la de mT5, un transformer encoder-decoder preentrenado de forma masivamente multilingue con objetivo de denoising span-corruption. Al ser un modelo podado, conserva la estructura y los pesos del original pero con una matriz de embeddings y una capa de salida reducidas, lo que acelera la inferencia y reduce los requisitos de VRAM.

Su relevancia radica en que permite desplegar un modelo de la familia T5 en entornos con recursos limitados para tareas en espanol (fill-mask, generacion condicionada, clasificacion zero-shot mediante prompts), manteniendo la licencia Apache 2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con normalizacion pre-LN, embeddings relativos de posicion por bandas y atencion completa bidireccional en el encoder y causal en el decoder. mT5 fue preentrenado con el objetivo de span-corruption (denoising) sobre el corpus mC4, con 582,4 M de parametros en su version base.

Sobre ese modelo base, `alphaedge-ai` aplica trimming de vocabulario: se seleccionan los 16.384 tokens mas frecuentes o relevantes para el espanol a partir de 200.000 textos de `lbourdois/fineweb-2-trimming`, se conservan los 256 byte tokens de fallback y los 100 sentinel tokens `<extra_id_N>`, y se recorta la matriz de embeddings y la proyeccion de salida. No se indica que haya habido reentrenamiento adicional, fine-tuning supervisado ni RLHF; el proceso es puramente de reduccion de vocabulario con posible ajuste de pesos remapeados.

## Capacidades

- Generacion de texto condicionada (text2text) en espanol.
- Relleno de mascaras (fill-mask) mediante los sentinel tokens `<extra_id_N>`.
- Clasificacion zero-shot y few-shot mediante formulacion como tarea text2text.
- Razonamiento basico y respuesta a preguntas extractivas y generativas.
- Resumen y parafraseo en espanol.
- Traduccion limitada al espanol como idioma destino o fuente (no se garantiza rendimiento multilingue tras el trimming).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Relleno de texto asistido en editores: el modelo puede completar huecos en frases en espanol mediante la tarea fill-mask, util para autocompletado o correccion de texto con un coste de inferencia bajo.
- Clasificacion de documentos zero-shot: reformulando la tarea como generacion de una etiqueta (por ejemplo, "positivo" o "negativo"), puede clasificar resenas o tickets sin fine-tuning, aprovechando su naturaleza text2text.
- Resumen de noticias o informes breves: al ser encoder-decoder, es adecuado para generar resumenes abstractivos de parrafos en espanol con un prompt del tipo "resumir: ...".
- Generacion de preguntas y respuestas sobre documentos: se puede usar en pipelines de QA extractiva o generativa combinado con un recuperador (RAG ligero) para dominios en espanol.
- Preprocesamiento y normalizacion de texto: tareas de reescritura, correccion ortografica o expansion de abreviaturas en espanol dentro de pipelines de datos.
- Prototipado academico y experimentacion: por su tamano reducido (223 M de parametros, repo de 0,9 GB), es adecuado para investigacion en PLN en espanol con recursos computacionales limitados.
- Base para fine-tuning especifico: al partir de un vocabulario ya adaptado al espanol, el ajuste fino en tareas concretas (clasificacion, NER como text2text) requiere menos pasos y memoria que con el mT5 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 0,45 GB.
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y similares con amplio margen.
- Tambien es viable en CPU para inferencia por lotes pequenos, dado su tamano.
- GPU recomendadas para produccion: T4, L4, A10, A100 o H100 si se requiere alto throughput; para uso individual, cualquier GPU con 4 GB o mas de VRAM es suficiente.
- Opciones de despliegue: `transformers` (libreria nativa), `text-generation-inference` (TGI) para text2text, `vLLM` no soporta encoder-decoder de forma completa en todas las versiones, y `llama.cpp`/`Ollama` no estan orientados a este tipo de arquitectura; la via mas directa es `transformers` con `AutoModel` y `AutoTokenizer`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-spa-16384` | 223,4 M | no disponible | es | Apache 2.0 | mT5-base podado a 16.384 tokens para espanol |
| `google/mt5-base` | 582,4 M | no disponible | multilingue | Apache 2.0 | Modelo original, vocabulario de 250.112 tokens |
| `google/mt5-small` | 300 M aprox. | no disponible | multilingue | Apache 2.0 | Version mas pequena de mT5, sin poda de vocabulario |
| `BSC-TeMU/roberta-base-bne` | 125 M aprox. | 512 tokens | es | Apache 2.0 | Solo encoder, orientado a comprension, no text2text |

La ventaja principal del modelo podado frente a `google/mt5-base` es el menor tamano y la mayor eficiencia en espanol; frente a modelos solo encoder como RoBERTa-BNE, mantiene la capacidad generativa del decoder.

## Limitaciones y advertencias

- El trimming elimina tokens poco frecuentes en espanol; el rendimiento en otros idiomas puede degradarse significativamente respecto al mT5 original.
- No se han publicado evaluaciones cuantitativas que confirmen que el rendimiento en espanol se mantiene al nivel del original, pese a la afirmacion de la model card.
- Riesgo de alucinacion presente, como en cualquier modelo generativo de este tamano; conviene validar salidas en produccion.
- La longitud de contexto no esta documentada en la informacion disponible; mT5-base original soporta hasta 512 tokens de entrada, pero no se confirma para esta version.
- La licencia Apache 2.0 permite uso comercial con atribucion; no obstante, el modelo base mT5 tiene su propia licencia Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El pipeline declarado es `fill-mask`, aunque la arquitectura es text2text; conviene verificar el uso correcto con `AutoModelForSeq2SeqLM` en lugar de `AutoModel`.
- El modelo tiene muy pocas descargas (20) y 0 likes en el momento de la ficha, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-spa-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
