# Helsinki-NLP/opus-mt-bg-tr

## Resumen

`Helsinki-NLP/opus-mt-bg-tr` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion Helsinki-NLP de la Universidad de Helsinki. Traduce texto de bulgaro (codigo `bg`) a turco (codigo `tr`) y forma parte de la familia de modelos multilingues OPUS-MT entrenados sobre corpus paralelos del repositorio OPUS.

El modelo emplea una arquitectura transformer completa y se distribuye con la libreria `transformers` (compatible con PyTorch y TensorFlow), con un tamano de repositorio de 0,9 GB. Se publico en marzo de 2022 y su entrenamiento original data de julio de 2020, dentro del marco del Tatoeba Challenge.

Su relevancia practica radica en que ofrece una solucion de traduccion bidireccional concreto y ligera para un par de idiomas poco cubierto por los modelos comerciales, con licencia Apache 2.0 que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bulgaro (bg), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de transformers (safetensors / PyTorch), compatible con PyTorch y TensorFlow |
| Tokenizacion | SentencePiece (spm32k, 32.000 tokens) |
| Preprocesamiento | Normalizacion + SentencePiece |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer completa de tipo seq2seq, con codificador y decodificador, en la tradicion de los modelos Marian NMT utilizados por Helsinki-NLP para el proyecto OPUS-MT. El tokenizador es SentencePiece con vocabulario de 32.000 tokens compartido entre origen y destino (`spm32k,spm32k`). Antes de la tokenizacion se aplica normalizacion del texto.

El entrenamiento se realizo sobre corpus paralelos del repositorio OPUS, dentro del Tatoeba Challenge, con fecha de entrenamiento registrada el 3 de julio de 2020. El modelo es especificamente unidireccional: origen bulgaro (incluyendo variantes `bul` y `bul_Latn`) hacia destino turco (`tur`). No se dispone de informacion publicada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de optimizacion especificas como RLHF o decodificacion especulativa.

## Capacidades

- Traduccion automatica de texto de bulgaro a turco, tanto en alfabeto cirilico estandar como en variantes transliteradas al latin (`bul_Latn`).
- Generacion de texto condicionada a tarea de traduccion mediante el pipeline `translation` de `transformers`.
- Compatible con la libreria `transformers` y con el formato de pesos PyTorch y TensorFlow.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni de capacidades de agente.
- No es un modelo multilingue general: solo cubre el par bulgaro-turco.
- No tiene capacidades de vision, audio ni multimodal.

## Casos de uso

- Localizacion de contenido web y aplicaciones moviles: el modelo traduce cadenas de interfaz y textos de paginas del bulgaro al turco, siendo adecuado por su licencia Apache 2.0 que permite integracion comercial sin restricciones.
- Traduccion de documentacion tecnica y manuals: para empresas que operan en Bulgaria y Turquia, el modelo permite traducir documentacion interna de forma local sin depender de APIs externas.
- Atencion al cliente en comercio electronico: traduccion de mensajes de clientes búlgaros al turco para equipos de soporte que trabajan en ambos mercados, con despliegue on-premise para datos sensibles.
- Traduccion de noticias y contenido editorial: publicaciones con secciones regionales balcanicas pueden traducir articulos del bulgaro al turco de forma automatizada con revision humana posterior.
- Procesamiento de corpus para investigacion en linguistica computacional: el modelo sirve como base para experimentos de traduccion automatica con pares de idiomas poco representados en los grandes modelos comerciales.
- Moderacion de contenido multilinguee: traduccion de comentarios y publicaciones en bulgaro al turco para sistemas de moderacion que operan en turco, facilitando la clasificacion automatica de contenido.
- Archivado y digitalizacion de documentos historicos: traduccion de registros y documentos bulgaros al turco para su indexacion y consulta en bases documentales turcofonas.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al conjunto de evaluacion Tatoeba (`Tatoeba-test.bul.tur`):

| Testset | BLEU | chr-F | Brevity penalty | Longitud de referencia |
|---|---|---|---|---|
| Tatoeba-test.bul.tur | 40,9 | 0,687 | 0,946 | 4.948 |

No se han publicado resultados en otros benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el modelo es un traductor especializado y no un modelo generativo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma publicada; el repositorio ocupa 0,9 GB, por lo que el modelo cabe holgadamente en GPUs consumer con 4-8 GB de VRAM.
- GPUs recomendadas: modelos de gama media como RTX 3060 o superiores, asi como cualquier A100, H100, L4 o T4 en entornos de servidor. El modelo es pequeno y no requiere hardware de gama alta.
- Cabe en GPU consumer: si, incluidas GPUs de escritorio con 6-8 GB de VRAM e incluso en CPU para cargas de baja latencia con llama.cpp o CTranslate2.
- Opciones de despliegue: pipeline `translation` de `transformers`, servidor de inferencia con PyTorch o TensorFlow, exportacion a CTranslate2 para despliegue optimizado en CPU/GPU, integracion en servicios tipo FastAPI o TGI adaptado. No se ofrece version GGUF preempaquetada en el repositorio, pero es convertible.
- Latencia y throughput estimados: no disponibles de forma publicada. Dada la naturaleza seq2seq del modelo y su tamano moderado, el throughput depende de la longitud de la secuencia y del hardware; no hay datos medidos en el repositorio.

## Comparativa con modelos similares

| Modelo | Direccion | Arquitectura | Licencia | Contexto | Rendimiento publicado | Notas |
|---|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-tr | Bulgaro → Turco | Transformer (Marian) | Apache 2.0 | no disponible | BLEU 40,9 / chrF 0,687 (Tatoeba) | Foco unidireccional |
| Helsinki-NLP/opus-mt-tur-bg | Turco → Bulgaro | Transformer (Marian) | Apache 2.0 | no disponible | no disponible en la informacion | Contraparte inversa del mismo proyecto |
| Helsinki-NLP/opus-mt-bg-en | Bulgaro → Ingles | Transformer (Marian) | Apache 2.0 | no disponible | no disponible en la informacion | Par mas habitual en investigacion |
| NLLB-200 (Meta) | Multilingue (200 idiomas) | Transformer denso / MoE | CC-BY-NC 4.0 | 512-1024 tokens | Diferentes metricas | Cubre el par bg-tr pero con licencia no comercial en versiones base |

No se dispone de datos comparativos de benchmarks entre estos modelos en la informacion proporcionada. La principal ventaja de este modelo es su licencia Apache 2.0 frente a alternativas con restricciones comerciales como NLLB-200, y su ligereza respecto a modelos multilingues grandes.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre corpus OPUS de dominios diversos, puede reflejar sesgos presentes en las fuentes (noticias, textos legislativos, contenido web) y favorecer ciertos registros formales sobre el lenguaje coloquial.
- Riesgo de alucinacion y mala traduccion: como cualquier sistema NMT, puede generar traducciones fluidas pero incorrectas en frases largas, terminologia tecnica especializada o expresiones idiomaticas; se recomienda revision humana en contenidos criticos.
- Limitaciones de idioma y contexto: el modelo solo cubre el par bulgaro-turco; no traduce a otros idiomas ni acepta contexto largo (no hay longitud de contexto publicada). El modelo es unidireccional: para traducir de turco a bulgaro se debe usar el modelo inverso `opus-mt-tur-bg`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; es una de las licencias mas permisivas para produccion.
- Caveats para produccion: la calidad depende de la normalizacion previa, especialmente en variantes transliteradas (`bul_Latn`); no dispone de mecanismos integrados de control de calidad ni de gestion de terminologia especifica. Conviene evaluar el rendimiento en el dominio concreto antes de desplegar en produccion.
- Dependencia de SentencePiece: el pipeline requiere instalar las dependencias correctas (transformers, protobuf, sentencepiece) para reproducir la tokenizacion; la version de `transformers` con la que se generaron los pesos originales no coincide actualmente con las versiones recientes, por lo que es recomendable validar compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-tr
- README del proyecto Tatoeba Challenge para búlgaro-turco: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bul-tur/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-tur/opus-2020-07-03.zip
- Conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-tur/opus-2020-07-03.test.txt
- Resultados de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-tur/opus-2020-07-03.eval.txt
- Paper de OPUS-MT (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
