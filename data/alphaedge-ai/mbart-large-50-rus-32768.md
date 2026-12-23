# alphaedge-ai/mbart-large-50-rus-32768

## Resumen

`alphaedge-ai/mbart-large-50-rus-32768` es una version podada ("trimmed") de `facebook/mbart-large-50`, un modelo seq2seq basado en BART entrenado para traduccion y generacion de texto multilingue. El autor, alphaedge-ai, aplica la tecnica de reduccion de vocabulario descrita en el blog de Hugging Face "Introduction to Trimming", recortando el vocabulario original de 250.054 tokens hasta 32.768 tokens especializados en ruso.

El resultado es un modelo un 36,44% mas pequeno (388.411.392 parametros frente a 611.129.542 del original) y con un vocabulario un 86,90% menor, lo que reduce de forma significativa la huella de memoria y el tamano del repositorio (1,6 GB). La poda se realizo a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservando los 52 codigos de idioma de mBART-50 y el token `<mask>`.

Es relevante para despliegues en produccion con restricciones de memoria o latencia donde el uso principal sea el ruso, ya que mantiene la arquitectura y el formato del tokenizer original (`[lang_code] X [eos]`) a cambio de un rendimiento degradado en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mBART (transformer encoder-decoder, seq2seq) |
| Parametros totales | 388.411.392 (original: 611.129.542) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-large-50 original: 1024 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion via herramientas externas) |
| Idiomas soportados | ruso (optimizado); conserva los 52 codigos de idioma de mBART-50 pero con rendimiento degradado fuera del ruso |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Vocabulario | 32.768 tokens (original: 250.054) |
| Tamano del repositorio | 1,6 GB |
| Modelo base | facebook/mbart-large-50 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-large-50 de Facebook AI: un transformer encoder-decoder de tipo BART preentrenado con denoising objectives sobre corpus multilingues y afinado para traduccion multilingue (paper arXiv:2008.00401). No se ha realizado un reentrenamiento completo; la modificacion consiste en una poda del vocabulario (trimming) seguida de la reasignacion de las filas correspondientes de la matriz de embeddings y de la capa de salida.

El proceso de minado utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en ruso y conservar los 32.768 mas relevantes. Se mantienen todos los codigos de idioma (`ar_AR` ... `sl_SI`) y el token `<mask>`, preservando el formato original del tokenizer. No se documentan datos sobre RLHF, DPO ni fine-tuning posterior a la poda.

## Capacidades

- Generacion de texto y traduccion seq2seq (encoder-decoder) con el formato `[lang_code] X [eos]`.
- Traduccion entre ruso y otros idiomas, con rendimiento optimizado cuando el ruso es el idioma principal.
- Denoising y reconstruccion de texto (objetivo original de BART).
- Soporte de los 52 codigos de idioma de mBART-50 en el tokenizer, aunque el rendimiento fuera del ruso puede degradarse por la poda del vocabulario.
- Compatibilidad con la API de `transformers` (`AutoModel`, `AutoTokenizer`) y con endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Traduccion automatica ruso-castellano/ruso-ingles en pipelines de procesamiento de documentos: el modelo mantiene la arquitectura mBART con encoder-decoder y un vocabulario reducido que acelera la tokenizacion y reduce la memoria en servidores de traduccion por lotes.
- Generacion de resumenes y reescritura de textos en ruso: el objetivo denoising de BART permite tareas de reconstruccion y parafraseo con un modelo de 388M parametros.
- Clasificacion y etiquetado de texto en ruso mediante fine-tuning ligero: al ser un modelo de 388M parametros, es viable ajustarlo con recursos modestos para tareas de moderacion o analisis de sentimiento.
- Despliegue en entornos con memoria limitada: con un 36,44% menos de parametros que el original y 1,6 GB de repo, cabe en GPUs consumer y en instancias CPU para inferencia por lotes.
- Normalizacion y limpieza de corpus rusos: el modelo puede usarse como paso de denoising en pipelines de preparacion de datos.
- Prototipado rapido de sistemas de traduccion multilingue donde el ruso sea el idioma dominante y se acepte degradacion en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos (388M parametros x 4 bytes) mas overhead de activaciones; en fp16/bf16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16 (GTX 1660, RTX 3060, RTX 4090, A100, H100). En CPU es viable para inferencia por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo seq2seq de transformers puede servirse con TGI o con un pipeline de transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-rus-32768 | 388.411.392 | 32.768 | ruso (optimizado), 52 codigos conservados | MIT | no disponible |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | 50 idiomas | MIT | 1024 tokens (segun documentacion original) |
| facebook/mbart-large-50-many-to-many-mmt | ~611M | 250.054 | 50 idiomas | MIT | 1024 tokens (segun documentacion original) |

La ventaja principal del modelo podado es el menor tamano (36,44% menos parametros) y la tokenizacion mas eficiente en ruso; la contrapartida es la perdida de cobertura lexica en otros idiomas.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en ruso, por lo que el rendimiento en otros idiomas puede degradarse notablemente aunque los codigos de idioma se conserven.
- No se han publicado benchmarks que validen la calidad tras la poda; el autor afirma que "deberia rendir de forma similar" al original, pero no hay evidencia cuantitativa.
- Riesgo de alucinacion inherente a los modelos seq2seq de traduccion/generacion, especialmente en textos fuera de dominio.
- La longitud de contexto no esta documentada en la model card; debe verificarse antes de usarlo con entradas largas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/mbart-large-50` (tambien MIT) y del dataset de minado.
- Modelo con muy poca traccion en el Hub (30 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento.
- No dispone de capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-rus-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
