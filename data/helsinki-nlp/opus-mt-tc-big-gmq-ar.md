# Helsinki-NLP/opus-mt-tc-big-gmq-ar

## Resumen

opus-mt-tc-big-gmq-ar es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde lenguas nordicas del norte (danés y sueco) hacia arabe, con etiquetas de idioma destino adicionales para variedades arabes. El modelo se distribuye en la biblioteca transformers de Hugging Face y fue convertido desde el framework Marian NMT, una implementacion eficiente en C++.

Con 238.407.801 parametros, el modelo corresponde a la variante transformer-big del corpus opusTCv20210807 y emplea tokenizacion SentencePiece de 32.000 tokens tanto en origen como en destino. Es relevante para desarrolladores que necesitan un componente de traduccion ligero, empaquetado y facilmente desplegable en pipelines de texto, con licencia permisiva (Apache 2.0 o CC-BY 4.0) y soporte para inferencia en PyTorch y TensorFlow.

El modelo esta pensado para traduccion de oraciones individuales o lotes cortos, no para documentos extensos: es un modelo texto a texto con token inicial obligatorio de idioma destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq de tipo Marian (variante transformer-big) |
| Parametros totales | 238.407.801 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en pytorch, tf y safetensors) |
| Idiomas soportados | Danes (dan) y sueco (swe) como origen; arabe (ara) como destino, con etiquetas validas para apc, ara, arq y arz |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | Safetensors, PyTorch y TensorFlow |

## Arquitectura y entrenamiento

Se trata de un modelo transformer encoder-decoder de tipo Marian, la arquitectura de referencia de Marian NMT, implementada como transformer-big dentro de las variantes del proyecto OPUS-MT. Corresponde a un modelo multi-destino: acepta como entrada danés o sueco y produce arabe, seleccionando el idioma destino mediante un token inicial del tipo `>>ara<<` (las etiquetas validas son `>>apc<<`, `>>ara<<`, `>>arq<<` y `>>arz<<`).

El entrenamiento emplea el corpus opusTCv20210807, generado a partir de los datos paralelos del proyecto OPUS y siguiendo los flujos de OPUS-MT-train. La tokenizacion se realiza con SentencePiece con vocabularios de 32.000 tokens tanto para origen como para destino (spm32k,spm32k). El modelo original de Marian NMT se publico el 27 de julio de 2022 y se convirtio posteriormente a PyTorch para su uso con transformers. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni la existencia de etapas de RLHF o DPO (no aplicables tipicamente a un modelo de traduccion).

## Capacidades

- Traduccion de texto danes a arabe y sueco a arabe, con seleccion explicita de idioma destino mediante token inicial.
- Soporte de etiquetas de idioma destino para varias variedades arabes (apc, ara, arq, arz).
- Generacion de texto a texto, mas alla de la traduccion stricta, segun indica el autor.
- Uso mediante la clase MarianMTModel y MarianTokenizer de transformers, o mediante TensorFlow.
- Compatibilidad con los endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Procesamiento por lotes con padding homogeneo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de avisos y notificaciones: un sistema de mensajeria puede traducir avisos cortos en danés o sueco al arabe antes de enviarlos a usuarios finales, gracias al modelo ligero de 238 millones de parametros.
- Localizacion de fichas de producto: comercio electronico con catalogo nordico puede emitir versiones arabes de descripciones breves procesando cada ficha en lotes con token `>>ara<<`.
- Atencion al cliente automatizada: el modelo puede integrarse como paso intermedio en un chatbot que recibe la consulta en danés o sueco, la traduce al arabe para un operador humano y devuelve la respuesta; no es una solucion de conversacion multi-turno por si solo.
- Traduccion de titulares y boletines: medios de comunicacion con fuentes nordicas pueden generar resumenes en arabe para sus ediciones de Oriente Medio.
- Procesamiento de comentarios y reseñas: equipos de moderacion pueden traduccionar lotes de opiniones de usuarios nordicos al arabe para revisiones humanas o clasificadores posteriores.
- Subsistemas de subtitulado: generar traducciones de lineas de dialogo en series o videos de origen danes o sueco para audiencia arabohablante, con revision posterior.
- Generacion de corpus paralelos: el modelo puede emplearse para crear datos sinteticos que alimenten clasificadores o sistemas de analisis de sentimiento en arabe a partir de fuentes escandinavas.
- Evaluacion comparativa: como candidato componentes de referencia en comparaciones academicas entre sistemas OPUS-MT y modelos multilingues generales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index, evaluados sobre flores101-devtest:

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Traduccion dan-ara | flores101-devtest | 19.9 | 0.52841 |
| Traduccion nob-ara | flores101-devtest | 16.8 | 0.49670 |
| Traduccion swe-ara | flores101-devtest | 19.3 | 0.51882 |

Las metricas no estan verificadas (`verified: false`) y no hay resultados del resto de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,95 GB de memoria para los pesos, mas overhead de activaciones y tokenizacion; con cuantizacion a fp16 o bf16 se reduce a unos 0,48 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, T4, RTX 3060, A10). En A100 o H100 el modelo queda infrautilizado; puede ejecutarse en CPU con latencia moderada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2 GB o mas de memoria.
- Opciones de despliegue: transformers con MarianMTModel (PyTorch o TensorFlow), convertido a ONNX mediante herramientas de optimizacion, o despliegue en servidores de la biblioteca transformers. No hay soporte nativo documentado de llama.cpp u Ollama al no ser un modelo de llamadas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-gmq-ar | 238.4 M | No disponible | Traduccion dan/sueco-ara | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| opus-mt-da-ar | No disponible | No disponible | Traduccion dan-ara (variante OPUS-MT) | Apache 2.0 | Hugging Face |
| opus-mt-sv-ar | No disponible | No disponible | Traduccion sueco-ara (variante OPUS-MT) | Apache 2.0 | Hugging Face |
| NLLB-200 (variante pequena) | No disponible | No disponible | Traduccion multilingue, 200 idiomas | CC-BY-NC 4.0 | Hugging Face |

Comparativa limitada a la informacion disponible: no se dispone de parametros ni de resultados de BLEU de los modelos de la tabla salvo los del modelo objeto de la ficha.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno con datos publicos de OPUS que pueden contener contenido ofensivo o estereotipos historicos y actuales, segun advierte la propia model card.
- Riesgo de alucinacion: como todo modelo generativo seq2seq, puede producir traducciones plausibles pero inexactas, especialmente con frases ambiguas o fuera de dominio.
- Limitaciones de contexto: al ser un modelo de traduccion oracional, no esta disenado para documentos largos ni para mantener coherencia de discurso.
- Restricciones de idioma: solo admite danes y sueco como origen; no traduce entre si lenguas nordicas ni desde otras lenguas.
- Licencia: doble licencia Apache 2.0 o CC-BY 4.0. CC-BY 4.0 no impone restricciones comerciales, pero requiere atribucion; conviene revisar cual aplicar en produccion.
- Advertencia de version: la pipeline `translation` recomendada anteriormente se elimino en transformers 5; hay que usar MarianMTModel y MarianTokenizer directamente o instalar `transformers<5`.
- No se documentan capacidades de razonamiento, codigo ni vision; no debe usarse para esas tareas.
- El numero de descargas es bajo (78) y la model card no ofrece informacion completa de la evaluacion (la tabla de resultados en la model card aparece truncada).

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-ar
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Marco Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- README del par gmq-ara: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/gmq-ara/README.md
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-ara/opusTCv20210807_transformer-big_2022-07-27.zip
