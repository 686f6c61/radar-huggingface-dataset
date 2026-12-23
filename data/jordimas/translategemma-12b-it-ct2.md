# jordimas/translategemma-12b-it-ct2

## Resumen

TranslateGemma 12B IT en formato CTranslate2 es una conversión cuantizada a bfloat16 del modelo google/translategemma-12b-it, un modelo especializado en traducción automática multilingüe construido sobre la arquitectura Gemma 3. La conversión la mantiene el usuario jordimas y está pensada para su uso con la librería CTranslate2, lo que permite inferencia optimizada en CPU y GPU sin depender de PyTorch en tiempo de ejecución. Solo se ha convertido el modelo de texto: los pesos de visión del modelo original no están incluidos.

El modelo resuelve el problema de la traducción automática de alta calidad entre múltiples idiomas mediante una interfaz de chat con códigos de idioma de origen y destino explícitos. Su relevancia radica en que ofrece una alternativa de despliegue ligera y eficiente (formato CTranslate2, cuantización bfloat16) para un modelo de 12B parámetros, adecuada para entornos de producción que requieren baja latencia y no necesitan las capacidades de visión del modelo base.

La ficha se basa en la información disponible del repositorio de Hugging Face y la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, segun el modelo base google/translategemma-12b-it) |
| Parametros totales | 12B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (unica cuantizacion incluida en esta conversion) |
| Idiomas soportados | multilingue (sin listado exhaustivo en la informacion disponible) |
| Licencia | gemma (terminos de la licencia Gemma del modelo base) |
| Formato de pesos | CTranslate2 (repo de 47.1 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es google/translategemma-12b-it, construido sobre la arquitectura Gemma 3, y que esta conversion mantiene unicamente el modelo de texto, excluyendo los pesos de vision. La conversion se realizo con ct2-transformers-converter usando cuantizacion bfloat16, con CTranslate2 4.9.4 y transformers 5.27.1. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica destacable de esta version es el propio formato de despliegue: CTranslate2 permite inferencia optimizada con menor huella de memoria y sin dependencia de PyTorch, lo que facilita el despliegue en produccion. La interfaz de uso emplea plantillas de chat con campos source_lang_code y target_lang_code para indicar el par de idiomas de traduccion.

## Capacidades

- Traduccion automatica multilingue de texto con indicacion explicita de idioma de origen y destino mediante codigos de idioma.
- Generacion de texto en formato conversacional (chat template) con roles de usuario.
- Decodificacion greedy (sampling_topk=1 en el ejemplo de uso) para traducciones deterministas.
- Ejecucion optimizada con CTranslate2 en CPU y GPU (device="auto", compute_type="auto").
- No incluye capacidades de vision: los pesos de vision del modelo base no se han convertido.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias entre pares de idiomas indicando source_lang_code y target_lang_code, con inferencia eficiente en CTranslate2 para procesar lotes de documentos.
- Localizacion de interfaces y contenidos web: integrado en pipelines de traduccion por lotes (generate_batch) para traducir cadenas de texto de aplicaciones con baja latencia en CPU o GPU.
- Traduccion en atencion al cliente: el modelo puede traducir mensajes entrantes y salientes en conversaciones multilingues mediante la plantilla de chat, manteniendo el formato de mensajes con roles.
- Procesamiento de contenidos editoriales: traduccion de articulos y noticias con decodificacion greedy para resultados reproducibles y consistentes en produccion.
- Traduccion de subtitulos y transcripciones: al ser un modelo solo de texto y ligero en despliegue (bfloat16), es adecuado para traducir segmentos de texto de forma masiva en servidores sin GPU de gran memoria.
- Servicio de traduccion autoalojado: despliegue con CTranslate2 en infraestructura propia para equipos que necesitan traduccion multilingue sin depender de APIs externas, sujeto a los terminos de la licencia Gemma.
- Evaluacion de calidad de traduccion: uso del modelo como sistema de referencia en experimentos de investigacion, con la metrica publicada en FLORES-200 devtest como punto de partida.

## Benchmarks y rendimiento

Evaluacion publicada en la model card del autor (FLORES-200 devtest, par en-uk, primeras 400 frases, decodificacion greedy):

| Benchmark | Metrica | Valor |
|---|---|---|
| FLORES-200 devtest (en-uk, 400 frases) | BLEU | 23.69 |
| FLORES-200 devtest (en-uk, 400 frases) | chrF | 55.31 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 12B parametros en bfloat16 (2 bytes por parametro) se puede estimar un minimo teorico de unos 24 GB solo para pesos, mas memoria para activaciones y KV cache.
- GPU recomendadas: no documentadas; por tamano, GPUs con 24 GB o mas (A100, H100, RTX 4090) serian las candidatas habituales, aunque no se confirma en la informacion disponible.
- Cabe en consumer GPU: no confirmado; una RTX 4090 (24 GB) estaria en el limite para bfloat16 y requeriria cuantizacion adicional para mayor margen.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo, con device="auto" y compute_type="auto"); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jordimas/translategemma-12b-it-ct2 | 12B | no disponible | CTranslate2 (bfloat16) | gemma | Hugging Face (62 descargas) |
| google/translategemma-12b-it | 12B | no disponible | no disponible | gemma | Hugging Face (modelo base) |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se documenta; en traduccion automatica existe riesgo de omisiones o invenciones en textos ambiguos o poco representados.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; la lista completa de idiomas soportados no se detalla, solo se indica "multilingue".
- Restricciones de licencia: la licencia gemma del modelo base se aplica a esta conversion; es necesario revisar los terminos de la licencia Gemma para uso comercial.
- Solo texto: los pesos de vision no estan incluidos, por lo que no se pueden traducir imagenes ni contenido multimodal.
- Conversion de terceros: el repositorio lo mantiene jordimas, no Google; la calidad de la conversion depende del proceso documentado (CTranslate2 4.9.4, transformers 5.27.1).
- Evaluacion limitada: solo se publica un resultado en FLORES-200 (en-uk, 400 frases), insuficiente para extrapolar el rendimiento a otros pares de idiomas.
- Uso en produccion: el repositorio tiene 62 descargas y 0 likes, lo que sugiere poca validacion comunitaria; conviene evaluar antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jordimas/translategemma-12b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
