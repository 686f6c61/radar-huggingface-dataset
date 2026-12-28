# Helsinki-NLP/opus-mt-tc-big-zls-de

## Resumen

opus-mt-tc-big-zls-de es un modelo de traduccion automatica neuronal (NMT) desarrollado por el grupo de investigacion en Tecnologias del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Su tarea es traducir de lenguas eslavas meridionales (bulgaro, croata, macedonio, esloveno, serbio en alfabeto cirilico y latino, y serbocroata) al aleman.

Forma parte de la familia "tc-big" del Tatoeba Translation Challenge, entrenada con Marian NMT y distribuida mediante la libreria transformers de Hugging Face. El modelo tiene 237.364.351 parametros en una arquitectura transformer-big encoder-decoder y esta pensado para traduccion multilingue de muchos a uno con un unico checkpoint.

Es relevante para pipelines de traduccion que necesitan cubrir varios idiomas minoritarios o de menos recursos hacia aleman sin desplegar un modelo separado por par de lenguas. Su licencia dual Apache 2.0 o CC-BY 4.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, variante big) |
| Parametros totales | 237.364.351 |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | bg, de, hr, mk, sh, sl, sr (sr_Cyrl, sr_Latn) |
| Licencia | Apache 2.0 o CC-BY 4.0 (dual) |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer seq2seq de Marian NMT en configuracion "big": codificador y decodificador con atencion completa, entrenado con los procedimientos de OPUS-MT-train. Tras el entrenamiento original en Marian NMT (C++), los pesos se convirtieron a PyTorch para su uso con la libreria transformers de Hugging Face mediante la clase MarianMT.

Los datos de entrenamiento proceden del corpus OPUS y de la compilacion del Tatoeba Translation Challenge (version opusTCv20210807, checkpoint del 26 de julio de 2022). Cubre pares de bulgaro, serbocroata, croata, macedonio, esloveno y serbio (cirilico y latino) hacia aleman. La model card no proporciona el numero exacto de tokens de entrenamiento ni detalla tecnicas de RLHF o DPO, ya que es un modelo NMT supervisado puro. El checkpoint original esta disponible como opusTCv20210807_transformer-big_2022-07-26.zip.

## Capacidades

- Traduccion automatica de lenguas eslavas meridionales al aleman: bulgaro, croata, macedonio, esloveno, serbio (cirilico y latino) y serbocroata hacia aleman.
- Generacion de texto a texto en el marco de la tarea de traduccion (text2text-generation).
- Soporte multilingue en un unico checkpoint para varios pares de idiomas de origen y un mismo idioma destino.
- Normalizacion de alfabetos: acepta serbio en cirilico (sr_Cyrl) y en latino (sr_Latn).
- No soporta tool calling, funcion calling, agentes, vision, audio ni modo "thinking"; es exclusivamente un modelo de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica y manuales de producto: el modelo traduce textos de lenguas eslavas meridionales al aleman en un pipeline estandar de transformers, lo que permite a empresas europeas mantener versiones en aleman de su documentacion sin depender de APIs de pago.
- Localizacion de contenidos web y comercio electronico: puede integrarse en un backend que recibe fichas de producto o articulos en croata, esloveno o bulgaro y produce versiones en aleman para el mercado DACH.
- Traduccion de comentarios y reseñas de usuarios: utiles en plataformas que agregan opiniones en multiples idiomas balcanicos y necesitan consolidarlas en aleman para analisis de sentimiento o moderacion.
- Preprocesamiento para analitica de datos: traducir al aleman corpus de noticias o foros procedentes de paises balcanicos para alimentar sistemas de NLP entrenados en aleman.
- Subtitulado y doblaje asistido: generar primeras versiones de subtitulos en aleman a partir de transcripciones en serbio, croata o macedonio, que despues revisa un traductor humano.
- Traduccion en contextos legales o administrativos de baja criticidad: borradores de correspondencia y documentos internos entre filiales balcanicas y la sede alemana, con revision humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (datos no verificados):

| Dataset | Par | BLEU | chr-F |
|---|---|---|---|
| flores101-devtest | bul-deu | 28.4 | 0.57688 |
| flores101-devtest | hrv-deu | 27.4 | 0.56674 |
| flores101-devtest | mkd-deu | 29.3 | 0.57688 |
| flores101-devtest | slv-deu | 26.7 | 0.56258 |
| flores101-devtest | srp_Cyrl-deu | 30.7 | 0.59271 |
| tatoeba-test-v2021-08-07 | bul-deu | 54.5 | 0.71220 |
| tatoeba-test-v2021-08-07 | hbs-deu | 54.8 | 0.71283 |
| tatoeba-test-v2021-08-07 | hrv-deu | 53.1 | 0.69448 |
| tatoeba-test-v2021-08-07 | slv-deu | 21.1 | 0.36339 |
| tatoeba-test-v2021-08-07 | srp_Latn-deu | 56.0 | 0.72489 |

No se han publicado tablas comparativas contra otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB (237 M de parametros); en fp16 o bf16 aproximadamente 0,5-0,6 GB.
- GPU recomendadas: cualquier GPU de NVIDIA con al menos 2-4 GB de VRAM; tambien funciona en CPU, ya que el tamano es contenido.
- Cabe holgadamente en GPU consumer (RTX 3050, RTX 3060, RTX 4090, GTX 1650, e incluso gama integrada con precaucion).
- Opciones de despliegue: transformers (MarianMTModel), servidor de inferencia de Hugging Face, TGI si se convierte al formato adecuado, y exportaciones ONNX mediante el ecosistema transformers/onnx.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un modelo Marian de 237 M de parametros, el despliegue en GPU suele ofrecer baja latencia por frase, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-zls-de | 237 M | no disponible | Traduccion zls→de | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros checkpoint OPUS-MT tc-big (misma familia, otros pares) | ~237 M | no disponible | Traduccion multilingue | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| OPUS-MT tc-base (misma familia, variante base) | Menor que big (no disponible) | no disponible | Traduccion multilingue | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| M2M-100 418M | 418 M | no disponible | Traduccion multilingue 100 idiomas | MIT (segun publicacion) | Hugging Face |

No hay datos de rendimiento comparativo en la informacion disponible para enlazar estos modelos con resultados de benchmark directos.

## Limitaciones y advertencias

- El modelo se entreno con corpus publicos de OPUS que pueden contener contenido ofensivo, sesgado o perturbador; la propia model card advierte sobre ello.
- Al ser un modelo NMT sin control de calidad editorial, puede generar traducciones incorrectas o alucinaciones en frases ambiguas o dominios muy especializados.
- La cobertura linguistica se limita a los idiomas y pares indicados (eslavas meridionales a aleman); otros idiomas no estan soportados.
- La direccion de traduccion es solo hacia aleman; no sirve para traducir de aleman a eslavo meridional.
- Las cifras de BLEU en slv-deu en Tatoeba son sensiblemente inferiores a las de otros pares (21.1 BLEU frente a 53-56 de otros idiomas), lo que sugiere menor calidad en esloveno sobre ese dataset.
- Restricciones de licencia: licencia dual Apache 2.0 o CC-BY 4.0; el uso comercial es posible, pero conviene revisar las condiciones de atribucion de cada una.
- En produccion se recomienda validacion humana y medicion de calidad en el dominio concreto antes de sustituir traductores humanos en contenidos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zls-de
- Checkpoint original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/zls-deu/opusTCv20210807_transformer-big_2022-07-26.zip
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Modelos zls-deu en Tatoeba Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/zls-deu/README.md
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Marian NMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
