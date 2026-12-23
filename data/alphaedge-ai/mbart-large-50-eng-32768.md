# alphaedge-ai/mbart-large-50-eng-32768

## Resumen

`mbart-large-50-eng-32768` es una version reducida mediante la tecnica de *trimming* de vocabulario del modelo `facebook/mbart-large-50`, publicada por el usuario `alphaedge-ai`. El modelo original es un transformer encoder-decoder multilingue de tipo seq2seq (mBART-50) desarrollado por Meta AI para tareas de generacion texto-a-texto, especialmente traduccion automatica. Esta variante recorta el vocabulario de 250.054 a 32.768 tokens, lo que reduce el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos) y disminuye la huella de memoria.

El modelo esta optimizado para ingles: se eliminaron los tokens poco frecuentes en ese idioma, por lo que su rendimiento en otras lenguas puede degradarse aunque se conserven los 52 codigos de idioma de mBART-50 y el token `<mask>`. La reduccion de vocabulario tambien disminuye el tamano de las matrices de embeddings, que en modelos seq2seq multilingues suponen una fraccion muy elevada del total de parametros. Es relevante para despliegues con restricciones de memoria o para quienes necesitan un seq2seq ligero en ingles sin renunciar a la arquitectura mBART.

La licencia es MIT y los pesos se distribuyen en formato safetensors para la libreria `transformers`. El repositorio ocupa 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original: 1024 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | en (optimizado para ingles; se conservan los 52 codigos de idioma de mBART-50) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (frente a 250.054 del original) |
| Tamano del repositorio | 3,5 GB |
| Modelo base | facebook/mbart-large-50 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mBART-50: un transformer encoder-decoder con atencion completa, preentrenado de forma multilingue con objetivos de denoising (mBART) y extendido a 50 idiomas adicionales mediante fine-tuning (mBART-50), segun el paper arXiv:2008.00401. No se ha realizado ningun entrenamiento nuevo sobre esta variante: se trata de un proceso de *trimming* de vocabulario aplicado al modelo base `facebook/mbart-large-50`, con relacion `quantized` respecto al modelo original.

El procedimiento de trimming consistio en analizar 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en ingles y conservar los 32.768 mas relevantes, junto con los 52 codigos de idioma (`ar_AR` ... `sl_SI`) y el token `<mask>`, manteniendo el formato original del tokenizer (`[lang_code] X [eos]`). Como consecuencia, las matrices de embeddings de entrada y salida se reducen drasticamente, lo que explica la reduccion del 36,44% en parametros. No se documenta en la model card si se realizo un fine-tuning posterior al recorte para recuperar rendimiento.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en arquitectura encoder-decoder.
- Traduccion automatica y tareas seq2seq (resumen, parafraseo, reescritura) siempre que se use el codigo de idioma correcto en el tokenizer.
- Optimizado para ingles; el rendimiento en otras lenguas no esta garantizado tras el recorte de vocabulario.
- Soporte de los 52 codigos de idioma de mBART-50 en el tokenizer, aunque con vocabulario reducido para lenguas distintas del ingles.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- No se documenta razonamiento multi-paso ni capacidades de codigo o matematicas especificas.

## Casos de uso

- Traduccion ingles a otros idiomas en entornos con memoria limitada: el modelo conserva los codigos de idioma de mBART-50 y puede usarse como traductor seq2seq ligero, aunque la calidad en idiomas distintos del ingles puede verse afectada por el recorte de vocabulario.
- Resumen de documentos en ingles: al ser un encoder-decoder, puede fine-tunearse o usarse zero-shot para resumir articulos y noticias en ingles con un coste de memoria inferior al del mBART-50 completo.
- Parafraseo y reescritura de texto en ingles: util en pipelines de aumento de datos o normalizacion de contenido.
- Generacion de titulares y descripciones cortas: el modelo puede producir texto condicionado a una entrada en ingles para tareas de copywriting asistido.
- Fine-tuning especifico de dominio en ingles: al tener un 36,44% menos de parametros, el ajuste fino en una unica GPU es mas asequible que con el modelo original.
- Servicio de inferencia en produccion con requisitos de memoria estrictos: el menor tamano de embeddings reduce la VRAM necesaria para cargar el modelo, lo que facilita su despliegue en GPUs de gama media.
- Prototipado de pipelines seq2seq en investigacion: sirve como sustituto ligero de mBART-50 para experimentos en ingles antes de escalar al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y no incluye metricas de calidad como BLEU, ROUGE, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,55 GB solo para pesos (388,4 M de parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,78 GB para pesos, mas overhead; cabe con holgura en GPUs consumer de 8 GB o incluso 6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o fine-tuning se recomienda A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6-8 GB de VRAM.
- Opciones de despliegue: `transformers` (libreria nativa del modelo), vLLM (soporte seq2seq limitado, verificar), TGI (soporte encoder-decoder variable), ONNX Runtime y conversion a GGUF mediante herramientas externas (no publicada por el autor).
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-eng-32768 | 388,4 M | 32.768 | en (52 codigos conservados) | MIT | no disponible |
| facebook/mbart-large-50 | 611,1 M | 250.054 | 50 idiomas | MIT | 1024 tokens (segun paper) |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | 250.054 | 50 idiomas | MIT | 1024 tokens (segun paper) |
| Helsinki-NLP/opus-mt-en-es (referencia seq2seq) | ~77 M | ~65.000 | par en-es | CC-BY-4.0 | 512 tokens aprox. |

La ventaja principal frente a `facebook/mbart-large-50` es el menor tamano (36,44% menos de parametros) y la licencia MIT, a costa de perder cobertura de vocabulario en idiomas distintos del ingles. Frente a modelos de traduccion dedicados como los de Helsinki-NLP, este modelo conserva la flexibilidad multilingue de mBART-50 aunque con vocabulario reducido.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en ingles, por lo que el rendimiento en otros idiomas puede degradarse significativamente aunque los codigos de idioma sigan presentes.
- No se han publicado evaluaciones de calidad tras el trimming; se desconoce la perdida real de rendimiento frente al modelo original.
- Riesgo de alucinacion inherente a los modelos seq2seq generativos, especialmente en tareas de resumen o generacion libre.
- La longitud de contexto no esta documentada en la model card; el modelo base mBART-50 usa 1024 tokens, pero no se confirma que se mantenga.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero el usuario debe verificar el cumplimiento de la licencia del modelo base y del dataset de mineria.
- El modelo no incluye fine-tuning especifico para tareas concretas; su uso en produccion requerira ajuste o validacion previa.
- Repositorio con muy pocas descargas (36) y sin likes: no hay evidencia comunitaria de calidad ni soporte.
- No se publican variantes cuantizadas (GGUF, GPTQ, AWQ) por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-eng-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
