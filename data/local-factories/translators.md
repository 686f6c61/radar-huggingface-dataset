# local-factories/translators

## Resumen

`local-factories/translators` no es un modelo entrenado, sino un repositorio espejo que agrupa copias byte a byte (mismo SHA-256) de 18 modelos de traducción automática publicados por el grupo Helsinki-NLP dentro del proyecto OPUS-MT. El autor del repositorio, local-factories, declara explícitamente que no ha reentrenado, convertido ni editado ningún archivo: cada carpeta contiene los pesos y el README originales del fabricante. Su función es servir como punto de descarga alternativo para pipelines que necesitan varios pares de idiomas en un único repositorio.

Los modelos incluidos son traductores neuronales especializados por par de idiomas, la mayoría basados en la arquitectura MarianNMT (transformer encoder-decoder de tamaño pequeño, típicamente entre 70 y 80 millones de parámetros en las variantes estándar y algo más en las variantes `tc-big`). Cubren pares como árabe-inglés, inglés-alemán, inglés-español, inglés-francés, inglés-italiano, inglés-neerlandés, inglés-ruso, inglés-chino, español-inglés, japonés-inglés y chino-inglés, entre otros.

La relevancia de este repositorio es logística más que técnica: permite obtener en una sola descarga un conjunto heterogéneo de traductores con licencias mixtas (Apache-2.0 y CC BY 4.0) y con el crédito de autoría documentado en `CREDITS.md`. No aporta mejoras de rendimiento ni una arquitectura nueva; su valor está en la trazabilidad de las revisiones originales y en la disponibilidad de los textos de licencia en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianNMT (transformer encoder-decoder) en la mayoria de las carpetas; variantes `tc-big` de mayor tamano |
| Parametros totales | no disponible (varia por carpeta; las variantes estandar de OPUS-MT rondan 70-80 M, las `tc-big` son mayores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene los pesos originales en safetensors) |
| Idiomas soportados | 18 pares de traduccion: ar-en, en-de, en-es, en-fr, en-id, en-it, en-nl, en-ru, en-sv, en-uk, en-zh, es-en, ja-en, en-ar (tc-big), en-pt (tc-big), en-tr (tc-big), zh-en, en-ja (tatoeba) |
| Licencia | mixta por carpeta: Apache-2.0 y CC BY 4.0 (textos en `LICENSES.md`, `LICENSE-CC-BY-4.0` y `LICENSE-APACHE`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada carpeta contiene un modelo independiente de traduccion automatica neuronal, no un unico modelo multilingue. La mayoria corresponden a la familia OPUS-MT de Helsinki-NLP, construida sobre MarianNMT: un transformer encoder-decoder con atencion multi-cabeza, entrenado de forma supervisada sobre corpus paralelos compilados en el ecosistema OPUS. Las variantes con prefijo `tc-big` son versiones de mayor capacidad entrenadas con mas datos y orientadas a pares con menos recursos, como arabe-ingles, portugues-ingles y turco-ingles.

El repositorio no documenta el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo etapas de RLHF o DPO; esa informacion, si existe, esta en las model cards originales de cada modelo enlazado. Tampoco se describe ninguna innovacion tecnica adicional: el autor insiste en que los archivos son copias sin modificar, por lo que las caracteristicas tecnicas son las del fabricante original. Las revisiones citadas (por ejemplo `c5b2a50d` para opus-mt-ar-en o `6183067f` para opus-mt-en-de) permiten reproducir exactamente el estado del arte publicado en cada caso.

## Capacidades

- Traduccion automatica de texto entre pares de idiomas concretos, un modelo por direccion.
- Cobertura de pares europeos (en-de, en-fr, en-it, en-nl, en-es, es-en, en-sv, en-ru, en-uk), asiaticos (en-zh, zh-en, ja-en, en-ja) y de Oriente Medio (ar-en, en-ar).
- Variantes de mayor capacidad (`tc-big`) para arabe-ingles, portugues-ingles y turco-ingles.
- Uso como componente de pipelines de traduccion por lotes o en linea mediante la libreria Transformers.
- No incluye tool calling, function calling, razonamiento multi-paso, agentes ni modo thinking.
- No incluye vision, audio ni capacidades multimodales.
- Capacidades multilingues limitadas a los pares listados; no es un modelo generico multilingue.

## Casos de uso

- Traduccion de documentacion tecnica en-ingles y en-es: cargar `opus-mt-en-es` con Transformers y procesar lotes de parrafos; el modelo esta especializado en ese par y evita el sesgo de traduccion literal de modelos genericos.
- Localizacion de interfaz de usuario en-de y en-fr: usar las carpetas correspondientes para traducir cadenas cortas con latencia baja en CPU, adecuado para entornos sin GPU.
- Atencion al cliente multilingue: encadenar `opus-mt-es-en` con `opus-mt-en-ar` o `opus-mt-en-zh` para cubrir consultas de usuarios en varios idiomas con un unico repositorio de referencia.
- Traduccion de articulos cientificos en-ru y en-zh: los pares en-ruso y en-chino permiten preprocesar corpus academicos antes de indexarlos en un buscador interno.
- Procesamiento de corpus paralelos para investigacion: descargar todas las carpetas y usar las revisiones fijadas para reproducir experimentos de traduccion automatica con versiones inmutables.
- Traduccion de soporte para comercio electronico en-it y en-nl: integrar los modelos en un servicio de traduccion de fichas de producto con un contenedor por idioma.
- Traduccion japones-ingles de resenas de usuario: `opus-mt-ja-en` y `opus-tatoeba-en-ja` permiten cubrir ambas direcciones en un flujo de analisis de sentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio espejo no incluye metricas BLEU, COMET ni comparaciones de rendimiento; habria que consultar las model cards originales de cada modelo de Helsinki-NLP enlazadas en el README.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; al tratarse de modelos MarianNMT pequenos, las variantes estandar suelen caber en menos de 1 GB en fp32, pero el repositorio no publica cifras.
- GPU recomendadas: no disponible; por el tamano tipico de OPUS-MT, una GPU consumer moderna es suficiente para las variantes estandar.
- Cabe en GPU consumer: probablemente si para las variantes estandar, no confirmado para las `tc-big`; el repositorio no lo especifica.
- Opciones de despliegue: Transformers con MarianMT, y en general los runners compatibles con safetensors; el repositorio no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| local-factories/translators (espejo) | no disponible (agrega 18 modelos) | no disponible | mixta por carpeta (Apache-2.0 / CC BY 4.0) | Hugging Face |
| Helsinki-NLP/opus-mt-* (originales) | ~70-80 M en variantes estandar | no disponible | Apache-2.0 o CC BY 4.0 segun modelo | Hugging Face |
| NLLB-200 (Meta) | 600 M a 54 B | no disponible | CC BY-NC 4.0 (no comercial) | Hugging Face |
| M2M-100 (Meta) | 418 M a 12 B | no disponible | MIT | Hugging Face |

La comparativa con NLLB-200 y M2M-100 es orientativa: son modelos multilingues unicos que cubren muchos pares con un solo conjunto de pesos, mientras que este repositorio agrega traductores especializados por par. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por local-factories: cualquier problema de calidad, sesgo o alucinacion proviene de los modelos originales de Helsinki-NLP.
- Licencia mixta: algunas carpetas son Apache-2.0 y otras CC BY 4.0; el uso comercial requiere revisar la licencia de cada carpeta concreta y conservar la atribucion indicada en `CREDITS.md`.
- El autor declara no estar afiliado ni respaldado por Helsinki-NLP; no hay garantia de soporte ni de actualizacion.
- Cobertura limitada a los 18 pares listados; no sirve como traductor universal.
- Sin datos publicados de benchmarks, contexto maximo ni comportamiento en dominios especializados.
- Riesgo de traduccion literal y perdida de matices en textos tecnicos o con jerga, comun en modelos MarianNMT de tamano pequeno.
- No se documentan sesgos de genero, dialecto ni dominio; deben evaluarse por par de idiomas antes de usarlo en produccion.
- El repositorio incluye los README originales, pero no una model card propia con instrucciones de uso; hay que consultar la documentacion de cada modelo origen.

## Enlaces

- Repositorio espejo: https://huggingface.co/local-factories/translators
- Textos de licencia: https://huggingface.co/local-factories/translators/blob/main/LICENSES.md
- Creditos: https://huggingface.co/local-factories/translators/blob/main/CREDITS.md
- Helsinki-NLP/opus-mt-ar-en: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Helsinki-NLP/opus-mt-en-de: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Helsinki-NLP/opus-mt-en-es: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Helsinki-NLP/opus-mt-en-fr: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Helsinki-NLP/opus-mt-en-id: https://huggingface.co/Helsinki-NLP/opus-mt-en-id
- Helsinki-NLP/opus-mt-en-it: https://huggingface.co/Helsinki-NLP/opus-mt-en-it
- Helsinki-NLP/opus-mt-en-nl: https://huggingface.co/Helsinki-NLP/opus-mt-en-nl
- Helsinki-NLP/opus-mt-en-ru: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- Helsinki-NLP/opus-mt-en-sv: https://huggingface.co/Helsinki-NLP/opus-mt-en-sv
- Helsinki-NLP/opus-mt-en-uk: https://huggingface.co/Helsinki-NLP/opus-mt-en-uk
- Helsinki-NLP/opus-mt-en-zh: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Helsinki-NLP/opus-mt-es-en: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Helsinki-NLP/opus-mt-ja-en: https://huggingface.co/Helsinki-NLP/opus-mt-ja-en
- Helsinki-NLP/opus-mt-tc-big-en-ar: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ar
- Helsinki-NLP/opus-mt-tc-big-en-pt: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Helsinki-NLP/opus-mt-tc-big-en-tr: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Helsinki-NLP/opus-mt-zh-en: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Helsinki-NLP/opus-tatoeba-en-ja: https://huggingface.co/Helsinki-NLP/opus-tatoeba-en-ja
