# Helsinki-NLP/opus-mt-tc-big-itc-bat

## Resumen

opus-mt-tc-big-itc-bat es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde lenguas italicas (catalan, espanol, frances, gallego, italiano y portugues) hacia lenguas balticas (lituano y leton), cubriendo 12 pares de idiomas con un unico modelo multilingue de tipo many-to-many direccional.

La arquitectura es un transformer encoder-decoder de la familia "big" de OPUS-MT, entrenado originalmente con el framework Marian NMT en C++ y convertido posteriormente a PyTorch para su uso con la libreria transformers de Hugging Face. El repositorio ocupa 2,2 GB en formato de pesos PyTorch/TensorFlow, lo que sugiere del orden de cientos de millones de parametros, aunque el numero exacto no esta publicado en la informacion disponible.

Su relevancia practica reside en que ofrece traduccion de calidad razonable entre idiomas europeos de recursos medios y bajos (en particular lituano y leton) con una licencia permisiva (Apache 2.0 o CC-BY 4.0), lo que facilita su despliegue en productos comerciales sin restricciones de copyleft y su integracion en pipelines de localizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante big) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de traduccion a nivel de oracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ca, es, fr, gl, it, lt, lv, pt |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | PyTorch y TensorFlow (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder entrenado con Marian NMT, la implementacion en C++ desarrollada por el propio equipo de Helsinki. Se trata de la variante "big" de la familia opus-mt-tc, pensada para obtener mayor calidad a costa de un tamano de repositorio de 2,2 GB. El modelo es multilingue: un unico conjunto de pesos gestiona seis idiomas de origen (italico) y dos de destino (baltico), lo que permite reutilizar representaciones entre lenguas proximas como el catalan, el espanol, el gallego y el portugues.

Los datos de entrenamiento proceden del corpus OPUS, la mayor coleccion publica de corpus paralelos, y el entrenamiento sigue los procedimientos de OPUS-MT-train. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, la composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO (en modelos de traduccion de esta generacion es habitual no usarlas, pero no hay dato confirmado). Las metricas declaradas se evaluan sobre los conjuntos de desarrollo y test publicos de FLORES-101 y Tatoeba.

## Capacidades

- Traduccion automatica de texto entre seis lenguas italicas (catalan, espanol, frances, gallego, italiano, portugues) y dos lenguas balticas (lituano, leton).
- Cobertura de 12 pares direccionales: cada idioma italico hacia lituano y hacia leton.
- Traduccion a nivel de oracion, con entrada en texto plano y salida en texto plano (pipeline translation de transformers).
- Compatible con la API de transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- Conjunto de pesos multilingue que aprovecha el parentesco entre lenguas romanicas para mejorar la calidad en idiomas con menos recursos.
- No dispone de tool calling, modo agente, razonamiento multi-paso, vision ni audio; es estrictamente un modelo de traduccion textual.

## Casos de uso

- Localizacion de documentacion tecnica a lituano y leton: el modelo traduce fragmentos de la documentacion en espanol o frances y permite construir un pipeline de localizacion con revision humana posterior, gracias a su licencia permisiva.
- Traduccion de interfaz de usuario (i18n) en aplicaciones web: para cadenas cortas de catalan, espanol o italiano hacia lituano y leton, el modelo ofrece una base automatizada que el equipo de localizacion revisa, reduciendo costes frente a traduccion manual completa.
- Atencion al cliente en paises balticos: integrado como microservicio detras de un backend, permite traducir automaticamente consultas o respuestas entre espanol y lituano o leton en tiempo real.
- Procesamiento de resenas y contenido generado por usuarios: para clasificar o analizar opinion en lituano, se puede traducir primero al espanol o al frances y aplicar despues modelos de analisis de sentimiento entrenados en idiomas dominantes.
- Generacion de subtitulos y transcripciones: el modelo puede traducir lineas de subtitulos de frances, catalan o portugues a lituano y leton en procesos por lotes.
- Investigacion en traduccion automatica de bajo recursos: como baseline solido y reproducible para experimentos sobre lenguas balticas, dado que viene con evaluaciones publicadas sobre FLORES-101 y Tatoeba.
- Construccion de corpus paralelos sinteticos: el modelo permite generar traducciones masivas para aumentar datos de entrenamiento de otros sistemas o para imprimir encuestas multilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor (dataset FLORES-101 devtest y Tatoeba test v2021-08-07). No se dispone de cifras comparativas con otros modelos en la informacion proporcionada.

| Direccion | Dataset | BLEU | chr-F |
|---|---|---|---|
| cat-lav | flores101-devtest | 21,9 | 0,52215 |
| cat-lit | flores101-devtest | 20,2 | 0,52380 |
| fra-lav | flores101-devtest | 23,0 | 0,53390 |
| fra-lit | flores101-devtest | 21,1 | 0,53595 |
| glg-lav | flores101-devtest | 20,7 | 0,51043 |
| glg-lit | flores101-devtest | 19,9 | 0,51854 |
| ita-lav | flores101-devtest | 19,6 | 0,51065 |
| ita-lit | flores101-devtest | 17,4 | 0,51309 |
| por-lav | flores101-devtest | 22,9 | 0,53493 |
| por-lit | flores101-devtest | 21,8 | 0,53821 |
| spa-lav | flores101-devtest | 17,4 | 0,49290 |
| spa-lit | flores101-devtest | 16,2 | 0,49836 |
| ita-lit | tatoeba-test-v2021-08-07 | 40,9 | 0,67640 |
| spa-lit | tatoeba-test-v2021-08-07 | 45,9 | 0,68805 |

Los valores de BLEU sobre Tatoeba son sensiblemente superiores a los de FLORES-101, algo esperable dado que Tatoeba contiene oraciones cortas y de dominio general, mientras que FLORES-101 incluye frases largas y complejas de dominios diversos. Las direcciones desde espanol hacia lituano y leton obtienen los valores mas bajos (16,2 y 17,4 BLEU), lo que indica margen de mejora en esos pares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio de pesos ocupa 2,2 GB, por lo que en FP32 se necesita aproximadamente esa cifra de memoria (con margen para activaciones y buffers de secuencia) y en FP16 o BF16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva es suficiente; funcionaria en tarjetas de gama media y en GPU de datacenter (A100, H100) con gran holgura.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090, RTX 4090, RTX 3060 (12 GB), e incluso en tarjetas con 4 GB o menos usando precision reducida o cuantizacion (aunque no hay cuantizaciones publicadas oficialmente para este modelo).
- Opciones de despliegue: transformers (PyTorch y TensorFlow), servidores compatibles con la API de Hugging Face Inference Endpoints (tag endpoints_compatible); el formato subyacente de Marian tambien puede servirse con otras herramientas, aunque no se confirma en la informacion disponible compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Se trata de un modelo de traduccion por oracion, por lo que la latencia depende del hardware, la longitud de la frase y el tamano de batch.

## Comparativa con modelos similares

| Modelo | Direccion | Tamano del repo | Idiomas | Licencia | Benchmarks relevantes |
|---|---|---|---|---|---|
| opus-mt-tc-big-itc-bat | Italico -> baltico | 2,2 GB | 8 idiomas (12 pares) | Apache 2.0 / CC-BY 4.0 | FLORES BLEU 16,2-23,0; Tatoeba BLEU 40,9-45,9 |
| opus-mt-tc-big-* (otras variantes del proyecto) | dependen de la variante | no disponible | depende | Apache 2.0 / CC-BY 4.0 | no disponible en la informacion proporcionada |
| Modelos de traduccion comerciales (p. ej. APIs de traduccion) | multiples | no aplica (servicio) | amplio | propietaria | no disponible |
| NLLB-200 (Meta) | 200 idiomas | no disponible | 200 idiomas | CC-BY-NC (uso no comercial) | no disponible en la informacion proporcionada |

La informacion proporcionada no incluye datos de benchmarks ni tamano de modelos alternativos, por lo que la comparacion cuantitativa se limita a la licencia y la cobertura de idiomas. Frente a alternativas comerciales o a NLLB-200, la ventaja de este modelo es su licencia permisiva (Apache 2.0 o CC-BY 4.0), que permite uso comercial sin restricciones de no-comercialidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse sobre corpus OPUS, puede heredar sesgos de los textos paralelos originales (dominios institucionales, religiosos o de noticias).
- Riesgo de alucinacion: en traduccion automatica el fenomeno equivalente son omisiones, repeticiones o traducciones inventadas, especialmente en oraciones largas o fuera de dominio; el modelo no dispone de un mecanismo de verificacion.
- Limitaciones de contexto e idioma: el entrenamiento se orienta a traduccion por oracion, por lo que la coherencia a nivel de documento puede degradarse. Solo cubre las 12 direcciones italico -> baltico indicadas; no traduce en sentido inverso (baltico -> italico) ni entre idiomas dentro del mismo grupo.
- Restricciones de licencia: el modelo declara doble licencia Apache 2.0 o CC-BY 4.0, lo que permite uso comercial siempre que se cumplan los terminos de atribucion de CC-BY 4.0 si se opta por esa via.
- Caveats para produccion: los resultados de FLORES-101 en espanol -> lituano y espanol -> leton son los mas bajos del conjunto (16,2 y 17,4 BLEU), por lo que conviene validar la calidad en el dominio concreto antes de desplegar. No hay datos sobre cuantizacion oficial, latencia ni throughput, y el modelo no soporta requisitos modernos como tool calling o gestion de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-bat
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS (corpus): https://opus.nlpl.eu/
- OPUS-MT-train (pipeline de entrenamiento): https://github.com/Helsinki-NLP/Opus-MT-train
