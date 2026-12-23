# alphaedge-ai/mbart-large-50-pol-16384

## Resumen

mbart-large-50-pol-16384 es una version podada del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para el idioma polaco mediante reduccion del vocabulario (tecnica de trimming). El modelo original de mBART-50 es un transformer encoder-decoder de tipo seq2seq entrenado para traduccion automatica multilingue; esta variante conserva la arquitectura y los pesos del modelo base pero recorta el vocabulario de 250.054 a 16.384 tokens, lo que reduce el numero de parametros un 39,19% (de 611.129.542 a 371.617.792) y disminuye el tamano del repositorio a 3,2 GB.

La relevancia de este modelo radica en que permite desplegar una arquitectura seq2seq multilingue de gran calidad en entornos con menos memoria, manteniendo los 52 codigos de idioma originales y el token `<mask>` aunque el vocabulario este especializado en polaco. Es un ejemplo practico de como el trimming de vocabulario puede abaratar la inferencia sin cambiar la arquitectura ni requerir reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | pl (polaco); se conservan los 52 codigos de idioma de mBART-50, pero el vocabulario esta optimizado para polaco |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder de 12 capas en encoder y 12 en decoder, con atencion completa y mecanismo de seq2seq estandar. El modelo base fue preentrenado con un objetivo de denoising multilingue sobre textos en 50 idiomas y posteriormente afinado para traduccion automatica multilingue (paper arXiv:2008.00401). La model card no detalla el numero exacto de tokens de entrenamiento ni si hubo tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La innovacion principal de esta variante es el proceso de trimming: se usaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar la frecuencia de tokens en polaco y seleccionar los 16.384 tokens mas relevantes. El vocabulario resultante reduce el tamano del embedding y de la capa de salida del decoder, que en mBART-50 representan una fraccion importante de los parametros. Se mantienen los 52 codigos de idioma originales y el token `<mask>`, y se conserva el formato del tokenizador `[lang_code] X [eos]`. No se ha realizado un reentrenamiento completo: los pesos de las capas restantes provienen del modelo base, por lo que el rendimiento en polaco deberia ser cercano al original, pero puede degradarse en otros idiomas cuyos tokens fueron eliminados.

## Capacidades

- Generacion de texto y traduccion automatica seq2seq (encoder-decoder), orientada al par polaco-otro idioma.
- Soporte de los 52 codigos de idioma de mBART-50 en el tokenizador, aunque el vocabulario esta especializado en polaco.
- Capacidad de denoising y reconstruccion de texto enmascarado mediante el token `<mask>`.
- No dispone de tool calling ni function calling nativo.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision ni audio.
- Capacidades multilingues limitadas: el modelo puede procesar otros idiomas, pero la poda del vocabulario puede degradar la calidad fuera del polaco.

## Casos de uso

- Traduccion polaco-ingles en pipelines de localizacion: el modelo puede traducir documentos y cadenas de interfaz usando el codigo de idioma `pl_PL` en el tokenizador, con un footprint de memoria un 39% menor que el modelo original, lo que facilita su despliegue en servidores con GPU de gama media.
- Traduccion inversa ingles-polaco para contenidos de e-commerce: al conservar la arquitectura seq2seq completa, mantiene la calidad de traduccion del modelo base en el par principal, y el recorte de vocabulario reduce el coste por inferencia en entornos de alto volumen.
- Procesamiento de texto polaco en entornos con memoria limitada: el modelo cabe en GPUs consumer de 8-16 GB con cuantizacion, lo que permite ejecutar tareas de traduccion o resumen en estaciones de trabajo locales sin acceso a la nube.
- Generacion aumentada por recuperacion (RAG) en polaco: el modelo puede usarse como componente de generacion en pipelines que recuperan documentos en polaco y necesitan reformular o traducir la respuesta, aunque su naturaleza seq2seq lo hace mas adecuado para tareas de transformacion que para generacion abierta larga.
- Normalizacion y reescritura de texto en polaco: tareas de correccion, parafraseo o limpieza de corpus que aprovechan el conocimiento del idioma del modelo base y el vocabulario reducido.
- Investigacion sobre trimming de vocabulario: el modelo sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en modelos seq2seq multilingues, dado que la model card documenta el dataset de minado y las estadisticas de reduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp16 (371,6 M de parametros x 2 bytes) mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 0,8-1 GB; en 4 bits, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660 6 GB, RTX 2060 6 GB, RTX 3060 12 GB, etc.), e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), vLLM (soporte seq2seq limitado), TGI, ONNX Runtime; llama.cpp no es aplicable directamente por ser un modelo encoder-decoder con tokenizador SentencePiece, aunque existen conversiones experimentales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-pol-16384 | 371,6 M | no disponible | pl (52 codigos conservados) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-pl-en | ~77 M | no disponible | pl-en | CC-BY-4.0 | Hugging Face |

El modelo podado ofrece un 39% menos de parametros que el mBART-50 original a cambio de especializarse en polaco; frente a opus-mt-pl-en es mucho mas grande pero conserva la flexibilidad multilingue del tokenizador y la arquitectura mBART. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en polaco, por lo que el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos seq2seq en tareas de generacion abierta; no esta cuantificado en la model card.
- No se han publicado benchmarks que validen la calidad de traduccion tras el trimming; la afirmacion de que "deberia rendir de forma similar" es una expectativa del autor, no un resultado medido.
- La licencia MIT permite uso comercial, pero el modelo base facebook/mbart-large-50 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El modelo se publica con muy pocas descargas (24) y sin likes, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- La longitud de contexto no esta documentada; mBART-50 original soporta secuencias de hasta 1024 tokens, pero este dato no se confirma en la informacion proporcionada.
- El pipeline no esta declarado en los metadatos del Hub, aunque los tags indican text2text-generation.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-pol-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
