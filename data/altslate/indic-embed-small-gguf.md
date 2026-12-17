# altslate/indic-embed-small-GGUF

## Resumen

`altslate/indic-embed-small-GGUF` es la version cuantizada en formato GGUF del modelo de embeddings de frases `altslate/indic-embed-small`, desarrollado por el usuario altslate. Se trata de un encoder de 140 millones de parametros disenado para lenguas indias tal y como se escriben en la practica: en escritura nativa, romanizadas ("kal meeting cancel ho gayi"), con mezcla de codigo (hinglish) y en ingles. El modelo proyecta una frase romanizada, su original en escritura nativa y su traduccion al ingles a vectores proximos entre si, lo que permite buscar texto en escritura nativa con consultas romanizadas sin transliterar previamente.

El modelo cubre once idiomas (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, punyabi, urdu e ingles) y esta pensado para tareas de similitud semantica, recuperacion y deduplicacion en contextos multilingues de la India. Esta publicacion GGUF permite ejecutarlo con llama.cpp y llama-server, y se distribuye en dos cuantizaciones (Q8_0 y F16) junto con un archivo `dense.npz` que contiene la capa lineal final (384 a 1024 con sesgo) que el servidor de llama.cpp no puede ejecutar internamente.

Es relevante porque cubre un nicho poco atendido por los embedders multilingues genericos: la romanizacion y el code-mixing, con un tamano reducido (140M) que cabe en cualquier maquina y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder mmBERT-small (transformer) con pooling por media y capa lineal final 384 a 1024 |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (entrenado y evaluado hasta 128 tokens) |
| Tipos de cuantizacion | Q8_0 (164 MB), F16 (296 MB) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + `dense.npz` (float32, capa final 1024 x 384 con sesgo) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en mmBERT-small que produce embeddings de frase mediante mean pooling seguido de una capa lineal (384 a 1024 con sesgo) que proyecta a un espacio de 1024 dimensiones. Los archivos GGUF contienen el encoder mmBERT-small, mientras que la capa `2_Dense` se distribuye aparte en `dense.npz` porque llama-server no puede ejecutarla dentro del servidor. Sin aplicar esa capa, los vectores resultantes son distintos y de peor calidad.

Los archivos se convirtieron desde `altslate/indic-embed-small` (revision `5fe12fb`) con `convert_hf_to_gguf.py` de llama.cpp (commit `ef7927c`) y se probaron con la imagen `ghcr.io/ggml-org/llama.cpp:server-cuda13` (build 13326). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion principal es el entrenamiento especifico para alinear representaciones entre escritura romanizada, escritura nativa y traduccion al ingles, lo que permite recuperacion cross-lingual sin transliteracion previa.

## Capacidades

- Generacion de embeddings de frases de 1024 dimensiones (tras aplicar la capa `dense.npz`) para similitud semantica y recuperacion.
- Alineacion cross-lingual entre texto romanizado, escritura nativa india y traduccion al ingles.
- Manejo de code-mixing e hinglish ("kal meeting cancel ho gayi").
- Similitud semantica en ingles (English STS).
- Recuperacion y busqueda semantica multilingue en once idiomas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en escritura nativa con consultas romanizadas: un usuario escribe "kal meeting cancel ho gayi" y el sistema recupera documentos en devanagari, bengali o tamil sin necesidad de transliterar la consulta, gracias a la alineacion romanizado-nativo (recall@1 de 0,993 en los conjuntos de evaluacion).
- Deduplicacion de contenido generado por usuarios en plataformas indias: mensajes en hinglish y en escritura nativa que expresan lo mismo se agrupan por similitud coseno, reduciendo duplicados en foros, chats o resenas.
- Enrutamiento de tickets de soporte: clasificar consultas de clientes en hindi romanizado o code-mixed hacia el departamento correcto comparando el embedding de la consulta con prototipos de cada categoria.
- Recuperacion aumentada (RAG) para corpus multilingues indios: indexar documentos en escritura nativa y permitir consultas en ingles o romanizado, con la ventaja de que el modelo cabe en CPU y no requiere GPU.
- Moderacion de contenido y deteccion de similitud entre mensajes abusivos escritos en distintas variantes linguisticas (nativo, romanizado, ingles).
- Sistemas de recomendacion de noticias o productos: calcular similitud entre titulos y descripciones en varios idiomas indios para sugerir contenido relacionado.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con descripciones de etiquetas para tareas de clasificacion sin entrenamiento adicional.

## Benchmarks y rendimiento

Resultados de la model card (recall@1 x 100 para recuperacion; STS = Spearman x 100). La tabla compara el modelo original en PyTorch con las versiones GGUF ejecutadas en llama.cpp mas el paso numpy de la capa final:

| Version | romanized a native | English a Indic | English a romanized Indic | English a Indic STS | English STS |
|---|---|---|---|---|---|
| original (PyTorch) | 99.3 | 99.8 | 99.4 | 53.0 | 86.2 |
| Q8_0 | 99.2 | 99.8 | 99.5 | 53.4 | 86.1 |
| F16 | 99.3 | 99.8 | 99.5 | 53.4 | 86.2 |

La similitud coseno media con los vectores del modelo original en 128 frases de prueba fue de 0,99999 (F16) y 0,9995 (Q8_0, minimo 0,998).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB. El archivo Q8_0 ocupa 164 MB y el F16 296 MB; la capa `dense.npz` anade 1,6 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente, y tambien se puede ejecutar en Apple Silicon.
- Cabe en cualquier GPU consumer y en maquinas sin GPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embedding --pooling mean`) o cualquier runtime compatible con GGUF que soporte embeddings. El ejemplo de la model card usa la imagen `ghcr.io/ggml-org/llama.cpp:server-cuda13`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano (140M) y el contexto de 128 tokens, se espera una latencia muy baja incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

Datos de la model card (mismas metricas y mismo script para todos los modelos):

| Modelo | Parametros | romanized a native | English a Indic | English a romanized Indic | English a Indic STS | English STS | Licencia |
|---|---|---|---|---|---|---|---|
| indic-embed-small | 140M | 0.993 | 0.999 | 0.996 | 53.0 | 84.1 | Apache 2.0 |
| granite-embedding-97m-multilingual-r2 | 97M | 0.110 | 0.418 | 0.165 | 15.2 | 77.8 | Apache 2.0 |
| granite-embedding-107m-multilingual | 107M | 0.332 | 0.925 | 0.234 | 27.9 | 77.0 | Apache 2.0 |
| Qwen3-Embedding-0.6B | 600M | 0.800 | 0.884 | 0.404 | 30.2 | 84.6 | Apache 2.0 |

Notas de la model card: Qwen3-Embedding-0.6B se ejecuto sin prefijo de instruccion (pooling del ultimo token); con su instruccion de recuperacion podria obtener puntuaciones algo mayores. La columna "English a romanized Indic" usa el romanizador propio del autor, lo que favorece a su modelo; la columna "romanized a native" (romanizacion humana) es la referencia mas fiable. `google/embeddinggemma-300m` no se probo porque su descarga exige aceptar la licencia de Gemma. Para similitud graduada (umbrales de deduplicacion, puntuaciones de similitud), el autor indica que Indic SBERT de l3cube y LaBSE son mejores en English a Indic STS.

## Limitaciones y advertencias

- Requiere un paso adicional obligatorio: aplicar la capa `dense.npz` (384 a 1024 con sesgo) en numpy tras obtener el vector mean-pooled de llama-server. Omitirlo produce vectores diferentes y peores.
- Es necesario usar el endpoint nativo `/embedding` con `"embd_normalize": -1`; el endpoint OpenAI `/v1/embeddings` normaliza antes de aplicar la capa final y da resultados distintos.
- Contexto limitado a 128 tokens: los documentos largos deben dividirse en frases o pasajes cortos.
- El modelo no genera texto ni soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un encoder de embeddings.
- Rendimiento inferior en similitud graduada (English a Indic STS de 53,0) frente a Indic SBERT de l3cube y LaBSE, segun el propio autor.
- La metrica "English a romanized Indic" puede estar sesgada a favor del modelo por usar el romanizador propio del autor.
- Riesgo de sesgos linguisticos: el entrenamiento se centra en once idiomas de la India; otros idiomas o variantes dialectales no estan cubiertos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base mmBERT-small si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/altslate/indic-embed-small-GGUF
- Modelo base: https://huggingface.co/altslate/indic-embed-small
- Comparativa granite-embedding-97m-multilingual-r2: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Comparativa granite-embedding-107m-multilingual: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Comparativa Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Comparativa embeddinggemma-300m (no probado): https://huggingface.co/google/embeddinggemma-300m
