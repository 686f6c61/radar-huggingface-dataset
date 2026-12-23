# alphaedge-ai/mbart-large-50-lit-16384

## Resumen

mbart-large-50-lit-16384 es una version recortada (trimmed) de facebook/mbart-large-50, optimizada para lituano mediante reduccion del vocabulario. La desarrolla el usuario alphaedge-ai a partir del modelo base de Meta AI y del metodo de trimming documentado por Loick Bourdois en el blog de Hugging Face. El modelo conserva la arquitectura seq2seq original de mBART-50 (transformer encoder-decoder) pero reduce el vocabulario de 250.054 a 16.384 tokens, lo que se traduce en un 93,45% menos de entradas en la matriz de embeddings y un 39,19% menos de parametros totales: de 611.129.542 a 371.617.792.

El objetivo es ofrecer una alternativa ligera para tareas de generacion texto-a-texto en lituano (traduccion, resumen, parafraseo) con una huella de memoria notablemente menor que el modelo original, manteniendo un rendimiento cercano al de este. Es relevante para despliegues en entornos con recursos limitados donde el multilingue completo de mBART-50 resulta sobredimensionado. El modelo se publica bajo licencia MIT y en formato safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original admite hasta 1024 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | lituano (lt) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, aunque el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,2 GB |
| Vocabulario | 16.384 tokens (frente a 250.054 del original; reduccion del 93,45%) |
| Modelo base | facebook/mbart-large-50 |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mBART-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising objectives y posteriormente afinado para traduccion multilingue (paper arXiv:2008.00401). La innovacion de esta variante no esta en el entrenamiento sino en el recorte del vocabulario: se seleccionan los 16.384 tokens mas relevantes para el lituano a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, se eliminan los tokens poco frecuentes en ese idioma y se reajustan las matrices de embeddings y la capa de salida. Se mantienen los 52 codigos de idioma de mBART-50 y el token de mascara, con el formato de tokenizer original `[lang_code] X [eos]`.

No se documenta en la informacion disponible si hubo un proceso adicional de fine-tuning tras el recorte, ni el numero de tokens de entrenamiento, ni el uso de RLHF o DPO. El modelo se presenta como una version cuantizada/recortada del base (relacion `quantized` en los metadatos) y la model card afirma que deberia comportarse de forma similar al original en lituano, con una huella de memoria mucho menor.

## Capacidades

- Generacion de texto condicionada a texto (text2text-generation) en lituano.
- Traduccion automatica entre lituano y otros idiomas, siempre que los codigos de idioma correspondientes esten presentes en el vocabulario conservado.
- Resumen, parafraseo y otras tareas seq2seq para las que mBART-50 esta capacitado.
- Soporte de los 52 codigos de idioma de mBART-50 en el tokenizer, aunque el rendimiento fuera del lituano puede degradarse por la eliminacion de tokens.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion lituano-espanol o lituano-ingles en pipelines de localizacion: el modelo puede recibir texto con el codigo de idioma correspondiente y generar la traduccion, con una huella de memoria un 39% menor que mBART-50 completo.
- Resumen automatico de articulos o documentos en lituano: al ser un seq2seq entrenado para generacion condicionada, puede producir resumenes extractivos/abstractivos en ese idioma.
- Normalizacion y parafraseo de textos lituanos en tareas de aumento de datos para entrenar otros modelos.
- Procesamiento de formularios o titulares en lituano en entornos con GPU de gama media, donde el modelo completo no cabria con comodidad.
- Servicio de traduccion de bajo coste en produccion: al tener 371M de parametros y licencia MIT, puede desplegarse en contenedores con GPU consumer o incluso en CPU con latencia aceptable para volumen bajo.
- Filtrado o clasificacion de contenido lituano mediante generacion de etiquetas o reformulaciones, aprovechando el tokenizer reducido para acelerar la tokenizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado deberia rendir de forma similar al original en lituano, sin cifras concretas de BLEU, MMLU, HumanEval u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos (371,6M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB de pesos, con un total realista de 1,5 a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, T4, L4). En A100 o H100 el modelo queda muy infrautilizado; su uso tiene sentido en despliegues de bajo coste.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU para cargas de baja concurrencia.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente vLLM o TGI si el soporte seq2seq esta disponible en la version desplegada; llama.cpp/Ollama no estan confirmados para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-lit-16384 | 371,6M | 16.384 | no disponible | MIT | Recorte para lituano |
| facebook/mbart-large-50 | 611,1M | 250.054 | 1024 (original) | MIT | Modelo base multilingue |
| facebook/mbart-large-50-many-to-many-mmt | 611,1M | 250.054 | 1024 (original) | MIT | Version afinada para traduccion |
| Helsinki-NLP/opus-mt-lt-* | ~70-80M | variable | variable | MIT/CC-BY | Modelos de traduccion especificos lituano, mas pequenos pero no multilingues |

La ventaja principal frente al mBART-50 original es el menor tamano (39,19% menos parametros) con una licencia permisiva equivalente. Frente a modelos de traduccion dedicados como los de Helsinki-NLP, este modelo conserva la flexibilidad multilingue de mBART-50 a costa de un tamano mayor.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco frecuentes en lituano, por lo que el rendimiento en otros idiomas puede degradarse notablemente; no debe usarse como modelo multilingue general.
- La model card no documenta evaluaciones cuantitativas; el rendimiento real en lituano frente al original no esta verificado con metricas publicadas.
- Riesgo de alucinacion propio de los modelos seq2seq generativos, especialmente en textos largos o dominios especializados.
- No se documenta la longitud maxima de contexto efectiva tras el recorte; conviene asumir la del mBART-50 original (1024 tokens) como limite superior.
- Licencia MIT: permite uso comercial, pero el modelo base facebook/mbart-large-50 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (32) y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento activo.
- No se documenta si el modelo ha sido validado en tareas distintas de la traduccion; su uso para resumen o parafraseo es una extrapolacion razonable pero no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-lit-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
