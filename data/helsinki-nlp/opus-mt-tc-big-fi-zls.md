# Helsinki-NLP/opus-mt-tc-big-fi-zls

## Resumen

`opus-mt-tc-big-fi-zls` es un modelo de traduccion automatica neuronal desarrollado por el grupo de Tecnologia del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde finlandes (fi) hacia lenguas eslavas meridionales: bulgaro (bg), croata (hr), esloveno (sl) y serbio en escritura cirilica (sr_Cyrl), siendo el finlandes la unica lengua de origen.

El modelo se entrenó con la arquitectura transformer-big de Marian NMT y se distribuye en formato compatible con la libreria transformers de Hugging Face. Cuenta con 237.786.651 parametros y una arquitectura encoder-decoder de traduccion secuencia a secuencia con tokenizacion SentencePiece compartida (spm32k).

Es relevante para desarrolladores que necesitan traduccion multilingue de bajo coste y alta especializacion entre un idioma de la familia urálica y varios idiomas eslavos meridionales, con una licencia permisiva (Apache 2.0 o CC-BY 4.0) y un modelo compacto que puede ejecutarse en GPUs de gama media o incluso en CPU con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (transformer-big de Marian NMT) |
| Parametros totales | 237.786.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (soporta las cuantizaciones genericas de transformers/PyTorch) |
| Idiomas soportados | origen: fi; destino: bg, hr, sl, sr_Cyrl (etiquetas validas: bos, bos_Cyrl, bos_Latn, bul, chu, hbs, hbs_Cyrl, hrv, kjv, mkd, slv, srp, srp_Cyrl, srp_Latn, svm) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer-big de Marian NMT, una implementacion de traduccion neuronal secuencia a secuencia escrita en C++ con encoder y decoder de atencion completa. Los pesos se han convertido a PyTorch para su uso en la libreria transformers. La tokenizacion se realiza con dos modelos SentencePiece de 32.000 tokens (spm32k, spm32k).

El entrenamiento utilizo el conjunto de datos opusTCv20210807 del proyecto Tatoeba-Challenge, construido a partir de corpus publicos de OPUS, y los procedimientos de OPUS-MT-train. El modelo es multilingue en la salida: requiere un token inicial de idioma destino con la forma `>>id<<` (por ejemplo, `>>slv<<` para esloveno) para seleccionar la lengua de destino. No hay informacion disponible sobre el uso de RLHF o DPO, ni sobre el numero exacto de tokens de entrenamiento.

## Capacidades

- Traduccion automatica de finlandes a bulgaro, croata, esloveno y serbio en escritura cirilica.
- Generacion de texto de tipo text2text mediante la tarea de traduccion.
- Seleccion del idioma destino mediante tokens especiales `>>id<<` al inicio de la frase.
- Soporte de traduccion por lotes (batch) a traves de `pipeline("translation")` o `MarianMTModel.generate`.
- Capacidad multilingue de salida con una sola cabecera de modelo.
- Tambien reconoce etiquetas de otras lenguas eslavas meridionales o cercanas (bosnio, macedonio, serbio latino, etc.), segun la lista de etiquetas validas de la model card.
- No dispone de tool calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Localizacion de contenidos finlandeses a mercados balcanicos: traduccion de paginas web, documentacion y fichas de producto a bulgaro, croata, esloveno y serbio cirilico desde un unico modelo, reduciendo la infraestructura frente a mantener cuatro modelos separados.
- Traduccion de documentacion tecnica: el modelo puede integrarse en un pipeline de traduccion offline para documentacion de software en finlandes destinada a equipos en la peninsula balcanica.
- Atencion al cliente multilingue: gestion de mensajes de usuarios finlandeses hacia agentes o clientes en idiomas eslavos meridionales, con traduccion automatica previa a la respuesta humana.
- Procesamiento de corpus academicos: traduccion de abstracts y articulos finlandeses para su inclusion en bases de datos indexadas en bulgaro, croata, esloveno o serbio.
- Subtitulado y transcripcion: traduccion de subtitulos o transcripciones finlandesas a lenguas eslavas meridionales en plataformas de video.
- Normalizacion de datos para entrenamiento: generacion de pares paralelos sinteticos finlandes-eslavo para aumentar datasets de entrenamiento de modelos mayores.
- Traduccion en entornos embebidos o sin GPU: con 237 millones de parametros, puede desplegarse en servidores con CPU y en cuantizacion reducida, adecuado para servicios de bajo trafico.
- Cumplimiento normativo y comunicaciones oficiales: traduccion de notificaciones o avisos oficiales finlandeses a las lenguas requeridas por legislacion regional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (dataset flores101-devtest, metrica BLEU y chr-F; estado `verified: false`):

| Par de traduccion | BLEU | chr-F |
|---|---|---|
| fin-bul | 26.2 | 0.54912 |
| fin-hrv | 21.3 | 0.51468 |
| fin-slv | 22.3 | 0.51226 |
| fin-srp_Cyrl | 21.8 | 0.50774 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 1 GB de pesos (237,8 M de parametros); en FP16, alrededor de 0,5 GB; en cuantizacion de 8 bits, unos 0,25 GB. El pico real depende de la longitud de la secuencia y del batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede usar RTX 4090, A100 o H100, aunque estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en tarjetas basicas como GTX 1650, RTX 3050 o superiores, e incluso en CPU.
- Opciones de despliegue: transformers (MarianMTModel, pipeline), servidores de inferencia compatibles con transformers (TGI, vLLM), y exportacion a ONNX. No se documentan conversiones especificas a GGUF o llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| opus-mt-tc-big-fi-zls | 237,8 M | no disponible | Apache 2.0 / CC-BY 4.0 | fin → bg, hr, sl, sr_Cyrl |
| opus-mt-tc-big-fi-zle | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | fin → lenguas eslavas orientales (mismo proyecto OPUS-MT) |
| opus-mt-fi-en (family) | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | fin → ingles |
| Modelos MarianMT bilingues individuales (fin-bul, fin-hrv, etc.) | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | fin → una sola lengua destino |

La comparativa concreta con modelos como NLLB-200 o M2M-100 no esta disponible en la informacion proporcionada. La ventaja diferencial de este modelo frente a los MarianMT bilingues del mismo proyecto es que agrupa cuatro destinos en un unico modelo de 237,8 M de parametros, lo que simplifica el despliegue.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con corpus publicos de OPUS que pueden contener contenido ofensivo o estereotipos historicos y actuales, segun advierte la propia model card.
- Riesgo de alucinacion: no aplica en el sentido generativo de los modelos conversacionales, pero si puede producir traducciones incorrectas o inventadas ante entradas fuera de dominio o muy largas.
- Limitaciones de contexto o idioma: el contexto maximo no esta documentado; las lenguas de origen solo incluyen finlandes y las de destino se limitan a la lista de etiquetas validas.
- Necesidad de token de idioma: la salida multilingue exige prefijar la frase con `>>id<<`; sin el token, el comportamiento de salida no esta garantizado.
- Restricciones de licencia: el modelo se ofrece bajo doble licencia Apache 2.0 o CC-BY 4.0; el uso comercial es posible, pero conviene verificar la atribucion requerida por CC-BY 4.0 si se elige esa opcion.
- Uso en produccion: al ser un modelo de traduccion puro, no soporta instrucciones arbitrarias ni funciones de agente; requiere un entorno de inferencia estandar de Marian/transformers.
- Advertencia de contenido: la model card incluye un aviso de contenido potencialmente perturbador u ofensivo en los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fi-zls
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README fin-zls: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/fin-zls/README.md
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/fin-zls/opusTCv20210807_transformer-big_2022-07-23.zip
- Documentacion Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- OPUS: https://opus.nlpl.eu/
- Marian NMT: https://marian-nmt.github.io/
