# Helsinki-NLP/opus-mt-bg-ru

## Resumen

Helsinki-NLP/opus-mt-bg-ru es un modelo de traduccion automatica neuronal especializado en el par de idiomas bulgaro (bg) a ruso (ru), desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS-MT. El modelo emplea una arquitectura transformer seq2seq implementada con la libreria Marian, originalmente entrenada el 3 de julio de 2020 y publicada en Hugging Face el 2 de marzo de 2022.

El modelo resuelve un problema concreto: la traduccion directa de alta calidad entre dos idiomas eslavos con alfabetos diferentes (cirilico en ambos, pero con diferencias ortograficas y de normalizacion considerables), sin necesidad de recurrir a un idioma pivote como el ingles. Su relevancia radica en que forma parte de la familia OPUS-MT, un conjunto de mas de 1.000 modelos de traduccion publicados bajo licencia permisiva y disponibles de forma gratuita, lo que facilita el despliegue local en entornos con requisitos de privacidad o sin acceso a APIs comerciales.

Se trata de un modelo unidireccional (bulgaro a ruso), con un tamano de repositorio de 1,2 GB en disco, disponible en los formatos propios de Transformers (PyTorch y TensorFlow) y con soporte nativo en el pipeline `translation` de la libreria `transformers`. El numero exacto de parametros no se detalla en la informacion proporcionada, aunque, por las dimensiones del repositorio y el uso de vocabularios SentencePiece de 32.000 tokens por cada lado, corresponde a la gama media de modelos seq2seq de OPUS-MT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos estandar en fp32; compatible con conversiones a 8 y 16 bits mediante herramientas externas) |
| Idiomas soportados | Bulgaro (bg, con variante bul_Latn) como origen; ruso (ru) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (safetensors no confirmado; el repositorio ocupa 1,2 GB) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura transformer encoder-decoder estandar, implementada mediante la libreria Marian y exportada a los formatos de Hugging Face Transformers (`pytorch`, `tf`). El preprocesado combina normalizacion de texto y tokenizacion mediante SentencePiece con un vocabulario de 32.000 tokens tanto en el idioma origen como en el destino (`spm32k,spm32k`). Se desconocen la profundidad del modelo (numero de capas), el numero de cabezas de atencion, la dimension del embedding y el numero exacto de parametros, ya que no se detallan en la model card.

El entrenamiento se realizo el 3 de julio de 2020 en el marco del proyecto OPUS-MT, utilizando corpus paralelos del proyecto OPUS. La model card no detalla el numero de tokens de entrenamiento ni la composicion concreta del dataset, ni indica si se aplicaron tecnicas de RLHF o DPO (lo cual es improbable en un modelo de traduccion producido en 2020). El modelo proviene de la Tatoeba-Challenge, y el commit de Helsinki-NLP asociado al entrenamiento es `480fcbe0ee1bf4774bcbe6226ad9f58e63f6c535`. El puerto a Transformers se realizo el 21 de agosto de 2020 en la maquina `brutasse`.

## Capacidades

- Traduccion automatica unidireccional de bulgaro a ruso, tanto desde cirilico estandar como desde la variante latina normalizada (`bul_Latn`).
- Generacion de texto en el idioma destino (`text2text-generation`) mediante el pipeline `translation` de Transformers.
- Compatibilidad con la infraestructura `endpoints_compatible` de Hugging Face para despliegues gestionados.
- Normalizacion y tokenizacion internas mediadas por SentencePiece de 32.000 tokens.
- **No** dispone de soporte para tool calling, function calling, agentes multi-paso, razonamiento explicito, vision, audio ni modo de pensamiento (etiquetas think).
- Modelo unidireccional: no traduce de ruso a bulgaro ni admite otros pares de idiomas.
- No es multilingue en sentido estricto: solo trabaja con los dos idiomas indicados.

## Casos de uso

- **Localizacion de documentacion tecnica**: traduccion automatizada de manuales, especificaciones y guias de usuario de bulgaro a ruso en entornos donde no se permite enviar contenido a APIs de terceros (documentos internos, sectores regulados). El modelo puede procesarse en local con Transformers sin coste por token.
- **Traduccion de contenido editorial multilingue**: generacion de borradores en un flujo de post-edicion humana, aprovechando que la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion en el producto final.
- **Normalizacion dentro de pipelines de datos**: integracion como paso intermedio en una tuberia de procesamiento de corpus para investigacion en linguistica computacional de lenguas eslavas, donde se necesita traducir conjuntos de bulgaro a ruso para alineacion o analisis comparativo.
- **Sistemas de atencion al cliente con idiomas eslavos**: en un flujo que atienda a usuarios bulgaros y rusos, el modelo puede traducir automaticamente las consultas recibidas en bulgaro antes de pasarselas a un modelo mayor o a un agente humano que opere en ruso.
- **Traduccion de noticias y contenidos periodicos**: modelado de un sistema que monitorice fuentes de informacion bulgaras y genere resumenes o versiones en ruso para difusion, con supervisacion editorial posterior.
- **Anotacion de corpus y creacion de datos sinteticos**: generacion de pares paralelos bulgaro-ruso para entrenar o evaluar modelos de traduccion de mayor tamano o para modelos multilingues, gracias a la velocidad y bajo coste de inferencia de este modelo.
- **Procesamiento offline en dispositivos con recursos limitados**: despliegue en servidores modestos o incluso en equipos de desarrollo (una GPU consumer puede alojar el modelo en 8 bits) para tareas de traduccion por lotes sin conectividad.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la model card corresponden al conjunto de prueba de Tatoeba:

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.bul.rus | 48,5 | 0,691 |

Otros datos de la evaluacion: brevity penalty de 1,0 y longitud de referencia de 7.870,0 tokens. La model card no proporciona comparaciones con otros modelos en el mismo par de idiomas ni resultados en otros conjuntos (WMT, Flores, etc.).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita en la informacion. Dado el tamano del repositorio (1,2 GB en disco, probablemente en dos frameworks simultaneos), el modelo en fp32 suele ocupar en torno a 1-2 GB de memoria, y en int8 suele reducirse a menos de 1 GB, aunque estos valores no estan confirmados por el autor.
- **GPU recomendadas**: no se detallan. Cualquier GPU con al menos 2-4 GB de VRAM es probablemente suficiente, incluidas GPUs consumer como GTX 1650, RTX 3060, RTX 4090; el modelo tambien puede ejecutarse en CPU para lotes pequenos.
- **Cabe en GPU consumer**: si, aunque no se proporcionan cifras oficiales. De forma orientativa, es probable que quepa en cualquier GPU consumer moderna con cuantizacion int8 o fp16.
- **Opciones de despliegue**: Transformers (PyTorch y TensorFlow), pipeline `translation` de Hugging Face, endpoints gestionados de Hugging Face (`endpoints_compatible`), y, con conversion previa, llama.cpp u Ollama, aunque no esta documentada una ruta oficial en la model card.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparacion en la informacion proporcionada para otros modelos del mismo par de idiomas o de la familia OPUS-MT. Como referencia estructural general, existen otros modelos de OPUS-MT para pares eslavos (por ejemplo, ru-bg, ru-uk o pl-ru) y modelos multilingues tipo NLLB de Meta, pero no se ofrecen cifras comparativas en la documentacion del modelo que permitan una tabla rigurosa.

| Modelo | Parametros | Contexto | Bidireccional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-ru | no disponible | no disponible | no (solo bg→ru) | Apache 2.0 | Hugging Face, descarga libre |
| Helsinki-NLP/opus-mt-ru-bg | no disponible | no disponible | no (solo ru→bg) | Apache 2.0 | Hugging Face, descarga libre |
| NLLB-200 (variantes) | no disponible en esta ficha | no disponible | si (multilingue) | CC-BY-NC 4.0 | Hugging Face |

Datos de rendimiento comparativo: no disponibles.

## Limitaciones y advertencias

- **Unidireccionalidad**: solo traduce de bulgaro a ruso. No admite el sentido inverso ni otros idiomas.
- **Riesgo de alucinacion y errores en textos largos**: al ser un modelo seq2seq de 2020 entrenado sobre corpus paralelos de OPUS, es probable que presente degradacion fuera de dominio, con frases largas o con terminologia muy especializada; no se documenta ninguna tecnica de segmentacion o ventana en la model card.
- **Sesgos**: los corpus OPUS (Tatoeba, OpenSubtitles, etc.) pueden introducir sesgos de genero, contexto cultural y registro; la model card no incluye analisis de sesgos.
- **Contexto maximo no documentado**: no se especifica la longitud de contexto del modelo, lo que dificulta estimar el rendimiento en documentos extensos.
- **Idioma latino `bul_Latn`**: el modelo acepta esta variante de origen, pero no se documenta la calidad de traduccion desde ella frente a la escritura cirilica estandar.
- **Licencia**: Apache 2.0 permite uso comercial, redistribucion y modificacion con obligacion de mantener el aviso de licencia; no hay restricciones adicionales documentadas.
- **Fecha de entrenamiento**: el modelo se entreno en 2020; no incorpora tecnicas mas recientes de traduccion neuronal (destilacion, decodificacion especulativa, etc.) ni datos posteriores.
- **Cuantizacion**: no se documentan pesos cuantizados oficiales; cualquier cuantizacion requiere conversion externa y puede afectar a la calidad (no medida).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-ru
- README OPUS del par bul-rus: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bul-rus/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-rus/opus-2020-07-03.zip
- Traducciones del conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-rus/opus-2020-07-03.test.txt
- Puntuaciones del conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-rus/opus-2020-07-03.eval.txt
- Repositorio Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Articulo de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
