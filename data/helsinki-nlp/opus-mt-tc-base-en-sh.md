# Helsinki-NLP/opus-mt-tc-base-en-sh

## Resumen

`opus-mt-tc-base-en-sh` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce de ingles (`eng`) a serbo-croata (`sh`) y a las variantes estandar asociadas: bosnio en alfabeto latino (`bos_Latn`), croata (`hrv`), serbio en alfabeto cirilico (`srp_Cyrl`) y serbio en alfabeto latino (`srp_Latn`).

El modelo pertenece a la familia `tc-base`, una linea de modelos de traduccion multilingue entrenados con Marian NMT y convertidos posteriormente a PyTorch para su uso con la libreria `transformers`. Cuenta con 74,2 millones de parametros y un tamano de repositorio de 0,9 GB, lo que lo situa en la categoria de modelos ligeros aptos para despliegues en CPU y GPU de consumo.

Su relevancia actual radica en que cubre un par de lenguas poco representado en los modelos de traduccion de gran escala, con licencias permisivas (Apache 2.0 y CC-BY 4.0) y resultados publicados en los conjuntos de evaluacion FLORES y Tatoeba, lo que permite integrarlo en pipelines de localizacion sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con alineamiento de atencion (`transformer-align`), implementacion Marian NMT convertida a PyTorch |
| Parametros totales | 74.220.303 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles como origen; bosnio latino, croata, serbo-croata, serbio cirilico y serbio latino como destino |
| Licencia | Apache 2.0 y CC-BY 4.0 |
| Formato de pesos | Safetensors y PyTorch (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `transformer-align` de Marian NMT, un encoder-decoder estandar de tipo transformer con mecanismos de atencion alineados, escrito originalmente en C++ por el equipo de Marian y convertido despues a PyTorch mediante la libreria `transformers`. Con 74,2 millones de parametros totales, se corresponde con la variante `base` de la familia OPUS-MT-tc.

Los datos de entrenamiento proceden del corpus OPUS, un repositorio abierto de textos paralelos, y el entrenamiento se realizo siguiendo los procedimientos del proyecto OPUS-MT-train. El modelo original identificado en la model card es `opus+bt-2021-04-20.zip`, lo que indica el uso de back-translation (bt) para aumentar los datos de entrenamiento en esta direccion. El numero exacto de tokens de entrenamiento, la composicion detallada del dataset y el uso de tecnicas de optimizacion adicional como RLHF o DPO no se detallan en la informacion disponible.

El modelo admite etiquetas de idioma destino explicitas (`>>bos_Cyrl<<`, `>>bos_Latn<<`, `>>cnr<<`, `>>cnr_Latn<<`, `>>hbs<<`, `>>hbs_Cyrl<<`, `>>hrv<<`, `>>srp_Cyrl<<`, `>>srp_Latn<<`), lo que permite dirigir la traduccion a cada variante dada la cercania entre las lenguas serbo-croatas.

## Capacidades

- Traduccion automatica de texto de ingles a serbo-croata y sus variantes estandar (bosnio, croata y serbio en alfabeto latino o cirilico).
- Seleccion de variante destino mediante etiquetas de idioma prefijadas en la entrada.
- Generacion de texto secuencia a secuencia orientada exclusivamente a la tarea de traduccion (`text2text-generation`).
- Soporte de inferencia en la libreria `transformers` mediante la clase Marian y compatibilidad con los endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad de procesar entradas cortas y medias propias de la traduccion de frases, parrafos y documentos segmentados.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades agenticas.
- No es un modelo multilingue de uso general: su cobertura se limita al par ingles-serbo-croata y sus variantes.

## Casos de uso

- Localizacion de aplicaciones y sitios web para el mercado serbo-croata: el modelo traduce cadenas de interfaz y textos de ayuda del ingles a cada variante regional, permitiendo generar versiones especificas para Bosnia, Croacia y Serbia a partir de una unica fuente en ingles.
- Traduccion de documentacion tecnica: gracias a su licencia permisiva y a su reducido tamano, puede desplegarse en un servidor interno para traducir documentacion, manuales y guias tecnicas sin enviar contenido a servicios externos.
- Atencion al cliente en mercados balcanicos: puede integrarse en un pipeline de soporte para traducir mensajes entrantes o plantillas de respuesta del ingles hacia la variante linguistica del usuario (latino o cirilico) antes de su envio.
- Traduccion de contenido periodistico y editorial: adecuado para plataformas de noticias que necesitan versiones en croata, serbio o bosnio de articulos redactados en ingles, con un coste computacional bajo por articulo.
- Procesamiento de contenido generado por usuarios en comunidades multilingues: el modelo puede traducir comentarios, resenas o publicaciones del ingles a serbo-croata en foros y plataformas con moderacion automatica.
- Generacion de subtitulos y transcripciones traducidas: puede emplearse tras un sistema de reconocimiento de voz o transcripcion en ingles para producir subtitulos en las variantes serbo-croatas, segmentando el texto en frases antes de la traduccion.
- Investigacion en traduccion automatica de bajos recursos: el modelo sirve como linea base para estudios comparativos sobre lenguas eslavas meridionales, con resultados de referencia publicados en FLORES y Tatoeba.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Conjunto de evaluacion | BLEU | chr-F |
|---|---|---|---|
| Translation eng-hrv | flores200-dev | 28,1 | 0,57963 |
| Translation eng-srp_Cyrl | flores200-dev | 32,2 | 0,60096 |
| Translation eng-hrv | flores200-devtest | 28,9 | 0,58652 |
| Translation eng-srp_Cyrl | flores200-devtest | 31,7 | 0,59874 |
| Translation eng-hrv | flores101-devtest | 28,7 | 0,586 |
| Translation eng-srp_Cyrl | flores101-devtest | 31,7 | 0,59874 |
| Translation eng-bos_Latn | tatoeba-test-v2021-08-07 | 46,3 | 0,666 |
| Translation eng-hbs | tatoeba-test-v2021-08-07 | 42,1 | 0,631 |
| Translation eng-hrv | tatoeba-test-v2021-08-07 | 49,7 | 0,691 |
| Translation eng-srp_Cyrl | tatoeba-test-v2021-08-07 | 45,1 | 0,645 |
| Translation eng-srp_Latn | tatoeba-test-v2021-08-07 | 39,8 | 0,613 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de la misma categoria. Las cifras de FLORES permiten comparar contra otros sistemas mediante los mismos conjuntos de evaluacion, pero el autor no proporciona dichas comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 74,2 millones de parametros (aproximadamente 300 MB en FP32), la inferencia en FP16 requiere menos de 1 GB de VRAM; en cuantizacion a 8 bits o 4 bits el consumo se reduce a unos cientos de megabytes. No se dispone de cifras oficiales de cuantizacion publicadas por el autor.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente. Para despliegues en produccion con alto throughput se pueden usar A100, H100 o L40S, aunque el modelo no las aprovechara de forma intensiva. GPU de consumo como RTX 4090, RTX 3080, RTX 3060 o incluso GTX 1660 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con 2 GB o mas de VRAM, y tambien en CPU (la conversion a PyTorch de modelos Marian esta pensada para ejecucion en CPU con buen rendimiento).
- Opciones de despliegue: `transformers` con la clase `MarianMTModel`, servidores de inferencia para Hugging Face, y despliegue mediante contenedores con ONNX Runtime o TorchScript si se convierte el modelo. Para servidores de alto rendimiento, `vLLM` no aplica de forma directa a modelos encoder-decoder Marian, y las opciones tipo `llama.cpp` u `Ollama` estan orientadas a modelos generativos de tipo decoder; el autor no documenta compatibilidad con estas herramientas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Por el tamano del modelo, en CPU se esperan decenas de frases por segundo con procesamiento por lotes, pero no hay cifras medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idio­mas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-base-en-sh (este modelo) | 74,2 M | No disponible | Ingles a bosnio, croata, serbio y serbo-croata | Apache 2.0 / CC-BY 4.0 | Hugging Face, `transformers` |
| Otros modelos OPUS-MT de la familia `en-sh` | No disponible | No disponible | Ingles a serbo-croata | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos de traduccion comerciales (Google Translate, DeepL) | No disponible | No disponible | Cientos de idiomas | Propietaria | API de pago |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a modelos alternativos. Dentro del propio ecosistema OPUS-MT existen variantes de la familia para el mismo par de lenguas, pero no se han detallado sus diferencias de parametros o resultados en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con datos de OPUS, el modelo puede heredar sesgos de genero, nacionalidad o religion presentes en los textos paralelos; no se ha documentado una evaluacion especifica de sesgos.
- Riesgo de alucinacion: como todo modelo neuronal de traduccion, puede producir traducciones fluidas pero no fieles al contenido original, especialmente en frases largas, nombres propios o terminologia especializada.
- Limitaciones de contexto e idioma: no se ha detallado la longitud maxima de entrada, pero los modelos Marian de esta familia suelen limitarse a secuencias de unos cientos de tokens; las traducciones de documentos largos requieren segmentacion previa. El modelo solo traduce desde el ingles; no cubre direcciones inversas ni otros pares.
- Restricciones de licencia: el autor declara doble licencia Apache 2.0 y CC-BY 4.0; en uso comercial conviene verificar cual de las dos se aplica y cumplir los requisitos de atribucion correspondientes.
- Caveats para produccion: al ser un modelo de la familia `tc-base`, no se dispone de cuantizaciones oficiales precalculadas ni de especificaciones de rendimiento en produccion; ademas, la evaluacion en FLORES arroja BLEU inferior a 30 para croata, por lo que la calidad puede no ser suficiente para textos legales, medicos o comerciales sin revision humana.
- Dependencia de etiquetas de idioma: para obtener la variante correcta (latina o cirilica) es necesario prefijar la etiqueta adecuada; no hacerlo puede producir salidas en una variante distinta de la esperada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-base-en-sh
- Repositorio del proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Pipeline de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Corpus OPUS: https://opus.nlpl.eu/
- Framework Marian NMT: https://marian-nmt.github.io/
- Documentacion de modelos Marian en `transformers`: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original: https://object.pouta.csc.fi/Tatoeba-MT-models/eng-hbs/opus+bt-2021-04-20.zip
- README del par eng-hbs en Tatoeba Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/eng-hbs/README.md
