# Helsinki-NLP/opus-mt-tc-big-fi-zls

## Resumen

opus-mt-tc-big-fi-zls es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde fines (fin) hacia lenguas eslavas meridionales: bulgaro (bul), croata (hrv), esloveno (slv) y serbio en escritura cirilica (srp_Cyrl).

Se trata de un modelo transformer-big de arquitectura Marian NMT con 237.786.651 parametros, entrenado sobre el corpus opusTCv20210807. Aunque pertenece a la familia de modelos publicados en 2022, sigue siendo relevante como referencia ligera y de licencia permisiva para pares de idiomas de bajos recursos, y su actualizacion de metadatos en el Hub en diciembre de 2026 indica que el repositorio sigue mantenido.

Es un modelo multilingue de destino: requiere un token inicial de idioma en la forma `>>id<<` (por ejemplo, `>>slv<<`) para seleccionar la lengua de salida deseada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big de Marian NMT (seq2seq, encoder-decoder) |
| Parametros totales | 237.786.651 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de traduccion por frases) |
| Tipos de cuantizacion | no disponible en la model card |
| Idiomas soportados | Fines como origen; bulgaro, croata, esloveno y serbio cirilico como destino |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer-big de Marian NMT, una implementacion de traduccion automatica neuronal en C++. Fue entrenado con el corpus opusTCv20210807 y preprocesado con SentencePiece (spm32k, spm32k). El modelo original en formato MarianNMT esta disponible como archivo zip, y posteriormente se convirtio a PyTorch para su uso con la libreria transformers de Hugging Face.

No se menciona en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo es multilingue de destino y utiliza etiquetas de idioma `>>id<<` al inicio de la frase para indicar la lengua de salida.

## Capacidades

- Traduccion automatica de fines a bulgaro, croata, esloveno y serbio cirilico.
- Generacion de texto text2text (traduccion y generacion a partir de texto).
- Seleccion del idioma de destino mediante etiquetas `>>id<<` (por ejemplo, `>>bul<<`, `>>slv<<`).
- Capacidad multilingue de destino con varios idiomas de salida soportados.
- No se dispone de informacion sobre tool calling, agentes, razonamiento multiturno o capacidades de vision o audio.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y documentacion de productos desde fines hacia los idiomas eslavos meridionales, aprovechando su entrenamiento sobre datos OPUS multilingue.
- Localizacion de contenidos web: integrado en pipelines de CMS, puede traducir articulos y paginas desde fines a bulgaro, croata, esloveno o serbio para mercados de Europa del Este y los Balcanes.
- Atencion al cliente en fines: permite traducir conversaciones o tickets de soporte escritos en fines hacia las lenguas de destino con etiquetas de idioma, aunque no gestiona contexto multiturno largo.
- Traduccion de textos administrativos y legales: util para pre-traduccion de documentos oficiales entre Finlandia y paises de los Balcanes, como paso previo a revision humana.
- Generacion de subtitulos y transcripciones: puede traducir frases cortas de subtitulos o transcripciones de fines a los idiomas de destino en sistemas de procesamiento por lotes.
- Investigacion en traduccion automatica de bajos recursos: sirve como modelo base o de comparacion en experimentos academicos sobre pares de idiomas con pocos datos, dado su tamano moderado y licencia permisiva.
- Integracion en herramientas de traduccion asistida: puede utilizarse como motor de traduccion en plataformas de post-edicion, mediante la libreria transformers o despliegues ligeros.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en el conjunto flores101-devtest:

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Traduccion fin-bul | flores101-devtest | 26.2 | 0.54912 |
| Traduccion fin-hrv | flores101-devtest | 21.3 | 0.51468 |
| Traduccion fin-slv | flores101-devtest | 22.3 | 0.51226 |
| Traduccion fin-srp_Cyrl | flores101-devtest | 21.8 | 0.50774 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tener 237.786.651 parametros, en precision completa (fp32) ocupa aproximadamente 1 GB de pesos; en fp16 o bf16, unos 0,5 GB. El tamano del repositorio es de 2.5 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; funciona en GPUs de consumo como GTX 1650, RTX 3060 o superiores, y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: libreria transformers (MarianMTModel y MarianTokenizer), servidores de inferencia compatibles con transformers como TGI, y conversion a otros formatos no documentada en la informacion disponible. La pipeline `translation` fue eliminada en transformers 5, por lo que se recomienda usar el codigo directo de MarianMTModel o instalar transformers<5.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-fi-zls | 237.786.651 | fi a bul, hrv, slv, srp_Cyrl | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos OPUS-MT fi-* | no disponible | pares especificos | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NMT comerciales (p. ej. Google, DeepL) | no disponible | amplios | no disponible | propietaria | API |

No se dispone en la informacion proporcionada de datos concretos de modelos comparables de la misma categoria para una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo fue entrenado con conjuntos de datos publicos que pueden contener contenido perturbador, ofensivo y estereotipos historicos y actuales; la model card incluye una advertencia explicita al respecto.
- Riesgo de alucinacion y errores de traduccion, especialmente en frases largas o dominios especializados.
- La calidad varia segun el par de idiomas: los BLEU declarados oscilan entre 21.3 y 26.2 en flores101-devtest.
- Requiere el token inicial `>>id<<` para seleccionar el idioma de destino; sin el, el comportamiento de salida no esta garantizado.
- No es un modelo multiturno ni de contexto largo; esta disenado para traduccion por frases.
- Restricciones de licencia: doble licencia Apache 2.0 o CC-BY 4.0; conviene revisar las condiciones de atribucion de CC-BY 4.0 si se usa en produccion.
- La pipeline `translation` se elimino en transformers 5, lo que requiere adaptar el codigo de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fi-zls
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README de modelos fin-zls: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/fin-zls/README.md
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/fin-zls/opusTCv20210807_transformer-big_2022-07-23.zip
- Corpus OPUS: https://opus.nlpl.eu/
