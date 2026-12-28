# Helsinki-NLP/opus-mt-tc-big-ar-itc

## Resumen

`opus-mt-tc-big-ar-itc` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce de arabe (ar) hacia lenguas italicas, en concreto a catalan, frances, gallego, italiano, portugues, rumano y espanol, mediante etiquetas de idioma destino en la entrada.

Se trata de un modelo transformer de tipo "big" entrenado originalmente con el framework Marian NMT y convertido despues a PyTorch para la libreria `transformers`. Cuenta con unos 239 millones de parametros, una licencia permisiva (Apache 2.0 o CC-BY 4.0) y pesos en safetensors, lo que facilita su despliegue en pipelines de traduccion sin restricciones comerciales severas.

Su relevancia actual radica en que cubre un par de bajos recursos como el arabe hacia varias lenguas minoritarias o regionales de la familia italica (gallego, catalan, rumano) con un unico punto de acceso, algo poco comun en modelos multilingues genericos, y con metricas publicadas en FLORES-101 y Tatoeba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante big) |
| Parametros totales | 239.476.876 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en punto flotante, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Origen: arabe (ar). Destino: catalan (ca), frances (fr), gallego (gl), italiano (it), portugues (pt), rumano (ro), espanol (es) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder estandar de Marian NMT en configuracion "big", con 239,5 millones de parametros. Es un modelo denso, sin mezcla de expertos, orientado exclusivamente a traduccion texto a texto. La seleccion del idioma destino se realiza mediante etiquetas especiales del tipo `>>spa<<`, `>>fra<<`, `>>ita<<`, etc., insertadas al inicio de la secuencia de entrada.

El entrenamiento se realizo con los procedimientos de OPUS-MT-train sobre datos paralelos extraidos del corpus OPUS, con fecha de publicacion original el 28 de julio de 2022 (version `opusTCv20210807_transformer-big_2022-07-28`). El numero exacto de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. La model card menciona la lista completa de etiquetas de idioma destino validas, que incluye muchas variantes italicas mas alla de las siete evaluadas oficialmente.

## Capacidades

- Traduccion automatica de arabe a siete lenguas italicas: catalan, frances, gallego, italiano, portugues, rumano y espanol.
- Seleccion dinamica del idioma destino mediante etiquetas como `>>spa<<` o `>>fra<<` en la entrada.
- Soporte de numerosas etiquetas adicionales de lenguas italicas (variantes regionales, criollos y lenguas historicas) listadas en la model card, aunque sin metricas publicadas para ellas.
- Generacion de texto a texto pura; no incluye tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Compatible con el pipeline `translation` de `transformers` y con endpoints de Hugging Face.
- Multilingue en el lado destino (7 idiomas evaluados), monoidioma en el lado origen (arabe).

## Casos de uso

- Traduccion de documentacion tecnica del arabe al espanol o al frances en entornos empresariales: el modelo permite procesar articulos y manuales con un unico checkpoint y una licencia permisiva que no restringe el uso comercial.
- Localizacion de contenidos hacia lenguas regionales como el gallego o el catalan: al cubrir estas lenguas en el mismo modelo se evita mantener pipelines separados para cada variante italica.
- Atencion al cliente en centros de contacto con clientes arabofonos en Espana, Italia o Portugal: se podria integrar como etapa de traduccion previa a un sistema de gestion de tickets, aunque la longitud de contexto no esta documentada y habria que trocear los textos.
- Traduccion de noticias y contenidos periodisticos: los BLEU de 33,4 (ar-fra) y 31,6 (ar-por) en FLORES-101 son razonables para este tipo de dominio, aunque la calidad hacia espanol e italiano es mas baja (21,8 y 22,3 respectivamente).
- Investigacion en traduccion automatica de bajos recursos: el modelo sirve como linea base reproducible para comparar tecnicas nuevas en pares arabe-italico, dado que publica metricas en FLORES-101 y Tatoeba.
- Traduccion de frases cortas en interfaces de usuario o chatbots: los resultados en Tatoeba (BLEU 47,2 en ar-spa, 46,5 en ar-ita) indican buen comportamiento en segmentos cortos, adecuado para cadenas de interfaz.
- Generacion de subtitulos o transcripciones traducidas: combinado con un sistema ASR en arabe, el modelo puede traducir segmentos cortos a varias lenguas europeas con latencia moderada en GPU consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card:

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| ara-cat | flores101-devtest | 28,7 | 0,55670 |
| ara-fra | flores101-devtest | 33,4 | 0,59715 |
| ara-glg | flores101-devtest | 23,5 | 0,51898 |
| ara-ita | flores101-devtest | 22,3 | 0,52523 |
| ara-por | flores101-devtest | 31,6 | 0,58260 |
| ara-ron | flores101-devtest | 22,4 | 0,51425 |
| ara-spa | flores101-devtest | 21,8 | 0,50203 |
| ara-fra | tatoeba-test-v2021-08-07 | 41,5 | 0,57876 |
| ara-ita | tatoeba-test-v2021-08-07 | 46,5 | 0,66888 |
| ara-spa | tatoeba-test-v2021-08-07 | 47,2 | 0,64686 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia en punto flotante de 32 bits: en torno a 4 GB solo para pesos (239 M de parametros) mas memoria de activaciones y buffers de decodificacion, tipicamente entre 4 y 6 GB.
- En punto flotante de 16 bits o bfloat16 la huella de pesos baja a unos 2 GB, siendo viable en GPU consumer de gama media como RTX 3060 o superiores.
- Cabe en GPU consumer: RTX 3060 (12 GB), RTX 4070, RTX 4090 e incluso tarjetas con 4-6 GB si se ejecuta en fp16.
- GPU recomendadas para produccion de alto throughput: A100, H100, L4 o A10G, aunque el modelo no requiere hardware de datacenter.
- Opciones de despliegue: `transformers` con PyTorch o TensorFlow, servidores de inferencia basados en transformers, y conversion a ONNX o a otros formatos es posible aunque no hay versiones cuantizadas oficiales publicadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-ar-itc | 239,5 M | No disponible | 7 italicas evaluadas | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos OPUS-MT arabe-X | No disponible | No disponible | Pares individuales | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NLLB-200 (Meta) | No disponible en la informacion | No disponible | Multilingue amplio | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | No disponible en la informacion | No disponible | Multilingue amplio | MIT | Hugging Face |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada; la comparativa se limita a la categoria y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada, pero al entrenarse sobre corpus OPUS pueden heredar sesgos de genero, dominio y estilo de las fuentes originales.
- Riesgo de alucinacion: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas en segmentos ambiguos, nombres propios o terminologia especializada; no es un modelo generativo con control de veracidad.
- Limitacion de idiomas: el lado origen solo admite arabe; el modelo no traduce entre lenguas italicas ni desde otras lenguas origen sin un modelo puente.
- La seleccion del idioma destino depende de etiquetas correctas (`>>spa<<`, `>>fra<<`, etc.); un uso erroneo de la etiqueta produce salidas incorrectas.
- Longitud de contexto no documentada: para documentos largos sera necesario segmentar en frases o parrafos.
- Restricciones de licencia: doble licencia Apache 2.0 o CC-BY 4.0; el uso comercial esta permitido pero conviene verificar cual de las dos se aplica y cumplir la atribucion en el caso de CC-BY.
- El model-index marca los resultados de benchmarks como no verificados (`verified: false`), por lo que deben tomarse como declaraciones del autor.
- El modelo fue publicado en 2022 y no ha recibido actualizaciones de calidad desde entonces; puede quedar por detras de modelos NMT mas recientes en pares arabe-italico.
- Calidad desigual segun el par: los BLEU hacia espanol e italiano en FLORES-101 son aproximadamente 10 puntos inferiores a los de frances y portugues, por lo que conviene evaluar por par antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-ar-itc
- Modelo original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/ara-itc/opusTCv20210807_transformer-big_2022-07-28.zip
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Framework Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
