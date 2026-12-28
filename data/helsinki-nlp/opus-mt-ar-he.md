# Helsinki-NLP/opus-mt-ar-he

## Resumen

`Helsinki-NLP/opus-mt-ar-he` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion en tecnologias del lenguaje de la Universidad de Helsinki (Helsinki-NLP). Traduce texto de arabe a hebreo en una unica direccion, dentro de la familia de modelos de traduccion del reto Tatoeba-Challenge. Resuelve el problema de la traduccion automatica de alta calidad entre dos idiomas semiticos con recursos limitados, un par que la mayoria de sistemas comerciales cubre con modelos mucho mas grandes y cerrados.

El modelo emplea una arquitectura transformer encoder-decoder de MarianNMT, entrenada con pesos publicados el 3 de julio de 2020 y portada a Hugging Face en marzo de 2022. Es un modelo ligero, de un solo par de idiomas (no multilingue en origen ni en destino), con preprocesamiento basado en normalizacion y SentencePiece con vocabularios de 32 000 tokens para origen y destino. El repositorio ocupa aproximadamente 0,9 GB, lo que permite desplegarlo en hardware modesto y ejecutarlo en CPU o en GPUs de consumo.

Su relevancia actual radica en que es una alternativa abierta, con licencia Apache 2.0 y disponible para uso comercial, para traducir entre arabe y hebreo en entornos donde no se quiere depender de APIs propietarias, y en que sirve como pieza base en pipelines de traduccion multilingue o en estudios comparativos de MT neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianNMT) |
| Parametros totales | No disponible (el repositorio ocupa 0,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de traduccion por frases/oraciones; el README no indica longitud maxima) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (origen, con variantes dialectales: apc, apc_Latn, ara, arq, arq_Latn, arz, afb, ara_Latn) y hebreo (heb, destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch para transformers (repo de 0,9 GB); pesos originales tambien en opus-2020-07-03.zip |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la implementacion MarianNMT, con atencion completa estandar (no usa mecanismos lineales ni SSM). El texto de entrada se normaliza y se tokeniza con SentencePiece; el modelo utiliza dos vocabularios separados de 32 000 tokens (`spm32k,spm32k`), uno para el lado arabe y otro para el hebreo. La entrada cubre varias variantes del arabe (arabe estandar y dialectos como `apc`, `arq`, `arz`, `afb`), mientras que la salida se limita a hebreo (`heb`). No es un modelo multilingue en el sentido de compartir un unico vocabulario para muchos idiomas, sino un sistema de par unico con origen ampliado.

El entrenamiento se realizo en el marco del reto Tatoeba-Challenge de OPUS-MT, con datos de OPUS y el conjunto de Tatoeba, y los pesos originales se publicaron el 3 de julio de 2020. El README no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; este es un modelo supervisado de traduccion, sin etapa de ajuste por preferencias documentada. La innovacion tecnica destacable es la propia receta OPUS-MT: modelos pequenos, entrenados de forma reproducible y publicados con pesos, scripts y conjuntos de evaluacion abiertos, lo que facilita la investigacion y el despliegue.

## Capacidades

- Traduccion automatica de texto de arabe a hebreo, en direccion unica (no traduce de hebreo a arabe).
- Acepta entrada en arabe estandar y en varias variantes dialectales arabes (apc, apc_Latn, ara, arq, arq_Latn, arz, afb, ara_Latn).
- Generacion de texto de salida en hebreo (script hebreo).
- Procesamiento por oraciones o frases; no es un modelo conversacional ni de razonamiento general.
- No dispone de tool calling, function calling, soporte de agentes ni multi-step reasoning.
- No tiene capacidades de vision, audio ni modo de razonamiento (no hay etiquetas think).
- Compatible con el pipeline `translation` de `transformers` y con endpoints inferidos (tag `endpoints_compatible`).

## Casos de uso

- Traduccion de contenido editorial arabe a hebreo: el modelo permite traducir articulos, noticias o documentos de arabe a hebreo en lotes, con calidad medida en Tatoeba (BLEU 40,4), adecuada para una primera version o para revision humana posterior.
- Localizacion de interfaces y contenidos web: se puede integrar en un servicio de traduccion por lotes para traducir cadenas de interfaz y textos de producto de arabe a hebreo, al ser un modelo ligero que cabe en una GPU de consumo o incluso en CPU.
- Atencion al cliente multilingue en Oriente Proximo: como componente de un pipeline que traduzca mensajes entrantes en arabe a hebreo para agentes o sistemas internos, reduciendo la dependencia de APIs propietarias.
- Investigacion en traduccion automatica de pares de bajos recursos: sirve como punto de partida o linea base reproducible (pesos abiertos, test set y scores publicados) para experimentos con arabe y hebreo.
- Pipeline de analisis de documentos historicos o legales: traduccion de arabe a hebreo previa a la indexacion o a un analisis posterior, usando el modelo como etapa de preprocesamiento.
- Traduccion de subtitulos o transcripciones: el modelo traduce frases cortas, por lo que puede aplicarse a segmentos de subtitulos o transcripciones de audio ya transcritas, con una evaluacion automatica posterior para filtrar errores.
- Sistemas de traduccion hibrida en produccion: combinarlo con un modelo mayor o con un corrector posterior para pares arabe-hebreo cuando se busca un coste bajo de inferencia y una licencia permisiva.

## Benchmarks y rendimiento

El README publica resultados sobre el conjunto de test de Tatoeba (Tatoeba-test.ara.heb):

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.ara.heb | 40,4 | 0,605 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, FLORES, WMT u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,9 GB en pesos PyTorch, por lo que una ejecucion en fp32 requiere del orden de 1 GB de memoria para los pesos, ademas de memoria para activaciones (no cuantificado en la informacion disponible).
- GPU recomendadas: al ser un modelo pequeno, es adecuado para GPUs de consumo; no hay datos de rendimiento especificos para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo y en CPU: por tamano del repositorio (0,9 GB) es viable en GPUs consumer y en ejecucion CPU, aunque no se publican latencias ni throughput medidas.
- Opciones de despliegue: transformers (pipeline `translation`), con tag `endpoints_compatible`; no se confirma soporte documentado de vLLM, llama.cpp, Ollama o TGI en la informacion disponible, si bien al ser un modelo Marian de transformers puede exportarse a otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Direccion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ar-he | Arabe -> hebreo | No disponible (repo 0,9 GB) | No disponible | Apache 2.0 | Hugging Face, abierto |
| No disponible | — | — | — | — | — |

No se dispone en la informacion proporcionada de otros modelos comparables para el par arabe-hebreo con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Traduccion unidireccional: solo arabe -> hebreo; no debe usarse en sentido inverso.
- Modelo de par unico y orientado a frases: no es un modelo conversacional y puede degradar la calidad en entradas muy largas o con contexto interoracional, aunque no se especifica una longitud maxima en la informacion disponible.
- Riesgo de alucinacion y errores de traduccion: como todo modelo NMT, puede producir omisiones, repeticiones o traducciones incorrectas, especialmente con dialectos arabes poco representados o texto ruidoso.
- Cobertura dialectal irregular: el origen incluye varias variantes arabes, pero no todas estan igual representadas y la evaluacion publicada es sobre Tatoeba, no sobre dominios reales.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda citar el articulo de OPUS-MT y revisar los terminos de los datos de entrenamiento si el uso es critico.
- Sin informacion sobre sesgos: el README no documenta evaluaciones de sesgo ni de seguridad; en produccion conviene validar con datos propios y revision humana.
- Caveat de produccion: los resultados de BLEU 40,4 y chr-F 0,605 corresponden a Tatoeba-test, un conjunto pequeno; no extrapolar directamente a otros dominios sin una evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ar-he
- README OPUS del par ara-heb: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/ara-heb/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-heb/opus-2020-07-03.zip
- Test set traducido: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-heb/opus-2020-07-03.test.txt
- Scores de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-heb/opus-2020-07-03.eval.txt
- Articulo de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
