# alphaedge-ai/mbart-large-50-tel-16384

## Resumen

`alphaedge-ai/mbart-large-50-tel-16384` es una version recortada (trimmed) de `facebook/mbart-large-50`, el modelo multilingue seq2seq de traduccion de Meta AI presentado en 2020. El recorte se ha realizado mediante reduccion de vocabulario, pasando de 250.054 tokens a 16.384 tokens, lo que reduce el numero de parametros un 39,19% (de 611.129.542 a 371.617.792) y el tamano del repositorio a 1,5 GB. El modelo esta optimizado para telugu (`te`) y conserva los 52 codigos de idioma originales de mBART-50 y el token `<mask>`.

El objetivo es ofrecer una alternativa mas ligera en memoria para despliegue en produccion de tareas de generacion texto-a-texto en telugu (traduccion, resumen, parafraseo), manteniendo un rendimiento cercano al modelo original. La mineria de vocabulario se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Es relevante para equipos que necesitan servir mBART-50 en entornos con VRAM limitada o para reducir costes de inferencia en un idioma concreto.

La licencia es MIT, lo que facilita su uso comercial, y los pesos estan en formato safetensors, compatibles con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), mBART-50 |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original: 1024 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | telugu (`te`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder de tipo seq2seq entrenado con pretraining multilingue y fine-tuning sobre pares de traduccion en 50 idiomas. La innovacion de esta version no reside en el entrenamiento, sino en el proceso de trimming: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes para telugu y se recorto el vocabulario de 250.054 a 16.384 tokens. Esto reduce las matrices de embedding y de proyeccion de salida, que son las que concentran la mayor parte de los parametros eliminados (39,19% menos).

No se ha realizado un nuevo entrenamiento ni fine-tuning sobre telugu; el modelo es una version cuantizada/recortada del original (`base_model_relation: quantized`). Se mantienen los 52 codigos de idioma originales y el formato de tokenizer `[lang_code] X [eos]`. No hay datos disponibles sobre el numero de tokens de entrenamiento, composicion del dataset original ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto seq2seq (text2text-generation) en telugu.
- Traduccion entre telugu y los idiomas cubiertos por mBART-50 (con rendimiento degradado fuera del telugu).
- Resumen, parafraseo y otras tareas de transformacion de texto.
- Soporte de los 52 codigos de idioma de mBART-50 en el tokenizer.
- Token `<mask>` conservado para tareas de denoising.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Traduccion telugu-ingles en produccion: el modelo puede integrarse en pipelines de traduccion automatica para contenido web o documental en telugu, con una huella de memoria un 39% menor que mBART-50 completo, lo que facilita su despliegue en GPUs de gama media.
- Resumen de noticias en telugu: al ser un modelo seq2seq, puede generar resumenes de articulos periodisticos en telugu; su tamano reducido permite procesar lotes grandes en una sola GPU.
- Normalizacion y parafraseo de textos en telugu para preprocesamiento de datasets de entrenamiento.
- Servicio de traduccion en edge o entornos con VRAM limitada: los 371M de parametros permiten ejecutar inferencia en GPUs consumer (por ejemplo, RTX 3060/4090) con cuantizacion adicional.
- Generacion de subtitulos o transcripciones traducidas en telugu a partir de texto en otros idiomas.
- Prototipado rapido de aplicaciones NLP para telugu en entornos de investigacion, gracias a la licencia MIT y a la compatibilidad con `transformers`.
- Fine-tuning posterior sobre dominios especificos en telugu (legal, medico, e-commerce) con menor coste de computo que el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (reduccion de vocabulario del 93,45% y de parametros del 39,19%) y afirma que el modelo "deberia rendir de forma similar al original" en telugu, sin cifras concretas de BLEU, MMLU u otras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB de pesos mas overhead de activaciones; en fp16/bf16, alrededor de 750 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100, H100 son adecuadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (libreria nativa), vLLM (soporte seq2seq limitado), TGI (soporte seq2seq), ONNX Runtime; llama.cpp/Ollama no son adecuados por ser un modelo encoder-decoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-tel-16384 | 371,6M | 16.384 | no disponible | MIT | te (52 codigos conservados) |
| facebook/mbart-large-50 | 611,1M | 250.054 | 1024 (segun paper) | MIT | 50 idiomas |
| facebook/mbart-large-50-many-to-many-mmt | 611,1M | 250.054 | 1024 (segun paper) | MIT | 50 idiomas |
| Helsinki-NLP/opus-mt-te-en | no disponible | no disponible | no disponible | CC-BY-4.0 (segun modelo original) | te-en |

La ventaja principal frente a `facebook/mbart-large-50` es el menor tamano (39,19% menos parametros) y la licencia MIT, a costa de una posible perdida de rendimiento en idiomas distintos del telugu. Frente a modelos especializados como OPUS-MT, mBART-50 trimmed ofrece soporte multilingue amplio en el tokenizer aunque el rendimiento fuera de telugu no este garantizado.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en idiomas distintos del telugu, ya que se eliminaron tokens poco frecuentes en la seleccion.
- No se han publicado benchmarks que confirmen que el rendimiento en telugu sea equivalente al del modelo original.
- Riesgo de alucinacion inherente a modelos seq2seq de traduccion/generacion; no se documenta mitigacion especifica.
- La longitud de contexto no esta documentada en la model card; se asume la del modelo base (1024 tokens) pero no esta confirmado.
- Aunque la licencia es MIT, el modelo base `facebook/mbart-large-50` tambien es MIT, por lo que no hay restricciones adicionales conocidas para uso comercial.
- No se documenta soporte para tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en aplicaciones agenticas.
- El modelo tiene 29 descargas y 0 likes en el Hub, lo que sugiere poca validacion comunitaria; se recomienda evaluar en el caso de uso concreto antes de produccion.
- No se documenta el proceso de cuantizacion ni si los pesos estan en fp32 o fp16; el tamano del repo (1,5 GB) sugiere fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tel-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mbart-large-50-16384.png
