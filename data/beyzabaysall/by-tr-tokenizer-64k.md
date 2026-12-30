# Beyzabaysall/by-tr-tokenizer-64k

## Resumen

by-tr-tokenizer-64k es un tokenizador de tipo byte-level BPE con un vocabulario de 64 000 tokens, especializado en turco y publicado por Beyzabaysall (comunidad Magibu, diciembre de 2026) como parte de la tarea «Görev 02». No es un modelo de lenguaje: es el componente de tokenizacion que se acopla a un LLM para codificar y decodificar texto en turco, con el objetivo de reducir el numero de tokens necesarios frente a tokenizadores multilingues genericos.

El interes practico esta en su cobertura de dominios y su evaluacion sobre texto no visto: se entreno con 39,8 millones de caracteres procedentes de siete ambitos (web, foro, noticias, jurisprudencia, articulos academicos, cuentos infantiles y subtitulos), y reporta 204,2 tokens por cada 1000 caracteres en el conjunto de test y 212,3 tokens por cada 1000 caracteres en 590 documentos publicados despues del entrenamiento (2,3 millones de caracteres). La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (libreria `tokenizers` de Hugging Face) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (tokenizador sin ventana de contexto; el limite lo fija el modelo que lo use) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Vocabulario y fichero de configuracion de `tokenizers`; `AutoTokenizer` de Transformers |

Datos adicionales del vocabulario: tamano de 64k tokens, normalizacion NFC, regla de apóstrofo (por ejemplo `Türkiye'de` se segmenta en `Türkiye` + `'de`), `min_frequency=2` y tokens especiales `<pad>`, `<unk>`, `<s>`, `</s>`.

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte (byte-level BPE), lo que garantiza que cualquier secuencia de bytes sea representable y evita tokens desconocidos. El entrenamiento se realizo con la libreria `tokenizers` de Hugging Face, aplicando normalizacion Unicode NFC y una regla de separacion en apóstrofos para tratar sufijos posesivos y de caso en turco (lengua aglutinante). El vocabulario resultante es de 64 000 tokens, con frecuencia minima 2.

El corpus de entrenamiento comprende 39,8 millones de caracteres repartidos en siete dominios, con un 90 % para entrenamiento y un 10 % reservado para test por dominio: web (BellaTurca OzenliDerlem), foro (ForumSohbetleri), noticias (TR-News), jurisprudencia (decisiones del Yargıtay), articulos academicos (DergiPark, abstracts tr-en), cuentos infantiles (masallar) y subtitulos en turco (OpenSubtitles 2024). No se reporta uso de RLHF, DPO ni tecnicas de alineacion, al no ser aplicables a un tokenizador.

## Capacidades

- Segmentacion y codificacion de texto en turco con vocabulario de 64k tokens.
- Normalizacion Unicode NFC y regla de apóstrofo para segmentar correctamente sufijos adheridos a nombres propios.
- Codificacion lossless: el texto se recupera identico tras texto -> token -> texto en todos los documentos no vistos evaluados.
- Ausencia de `<unk>` en los datos evaluados, gracias al esquema byte-level.
- Compatible con `AutoTokenizer` de Transformers y, por tanto, con el resto del ecosistema (vLLM, TGI, llama.cpp y similares) cuando se use junto a un modelo.
- No incluye capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Ajuste fino o preentrenamiento de LLM en turco: sustituir un tokenizador multilingue generico por este para reducir la longitud de secuencia y, con ella, el coste de entrenamiento e inferencia en corpus turcos.
- Modelos especializados en turco legal: el entrenamiento incluye decisiones del Yargıtay, de modo que el vocabulario cubre terminologia jurisprudencial con menos fragmentacion.
- Procesamiento de noticias en turco: los documentos de agencias (AA, TRT Haber, BBC Türkçe, DW Türkçe) se codifican a 198,5 tokens por 1000 caracteres, adecuado para indexado y clasificacion a gran escala.
- Analisis de foros y contenido generado por usuarios: el dominio ForumSohbetleri del corpus aporta vocabulario informal y coloquial que los tokenizadores genericos fragmentan mas.
- Sistemas de resumen o traduccion sobre articulos academicos turcos (DergiPark tr-en): el vocabulario cubre vocabulario tecnico y titulos bilingues.
- Subtitulado y transcripcion: el dominio OpenSubtitles aporta cobertura de habla informal y segmentos cortos, util en pipelines de asr y subtitulado.
- Tokenizacion determinista en pipelines de evaluacion reproducibles: al ser lossless y sin tokens desconocidos, sirve para construir benchmarks turcos comparables.

## Benchmarks y rendimiento

La model card reporta metricas de eficiencia de tokenizacion (menos tokens = mejor):

| Conjunto | Tokens por 1000 caracteres | Tokens por palabra |
|---|---:|---:|
| Test (10 % reservado de los 7 dominios) | 204,2 | 1,49 |
| Texto no visto (13-27 diciembre de 2026) | 212,3 | 1,60 |
| No visto: noticias (AA, TRT Haber, BBC Türkçe, DW Türkçe) | 198,5 | no disponible |
| No visto: Boletin Oficial (Resmî Gazete) | 202,1 | no disponible |
| No visto: nuevos articulos de Wikipedia | 242,5 | no disponible |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que no se trata de un modelo de lenguaje. Tampoco hay comparacion numerica con otros tokenizadores turcos.

## Requisitos de hardware

- Inferencia: el tokenizador es puro preprocesado; no requiere GPU y sus requisitos de memoria son minimos (el fichero de vocabulario de 64k tokens ocupa, en orden de magnitud, unos pocos MB).
- Ejecucion en CPU: adecuado para portatiles y entornos con recursos limitados; el coste dominante es el del modelo de lenguaje al que acompania.
- GPU recomendadas: no aplica al tokenizador; la eleccion de GPU la determina el LLM que utilice este vocabulario.
- Despliegue: carga mediante `AutoTokenizer.from_pretrained("Beyzabaysall/by-tr-tokenizer-64k")`; compatible con Transformers y, al seguir el formato estandar, con vLLM, TGI, llama.cpp y Ollama cuando se empaqueta junto a un modelo que use el mismo vocabulario (en esos entornos habria que construir previamente los ficheros de conversion).
- Latencia y throughput: no disponibles de forma explicita; con vocabulario de 64k y BPE byte-level, los tiempos de codificacion son despreciables frente al coste de inferencia del modelo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| by-tr-tokenizer-64k | 64 000 | byte-level BPE | tr | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Tokenizador de BERT turco (dbmdz/bert-base-turkish-cased) | ~31-32k | WordPiece | tr | no disponible en la informacion | Ampliamente usado en la comunidad |
| Tokenizador multilingue de Llama 3 | ~128k | BPE | multilingue | licencia de la familia Llama | Usado por defecto en modelos Llama |
| Tokenizador de Mistral / GPT estandar | ~32k-200k | BPE | multilingue | segun modelo | Ampliamente disponible |

La comparacion relevante es de eficiencia en turco: el autor reporta 1,60 tokens por palabra en texto no visto, pero no se han publicado tablas comparativas frente a los tokenizadores anteriores en la informacion disponible, por lo que no es posible cuantificar la mejora respecto a alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde instrucciones; solo codifica y decodifica.
- Cobertura limitada al turco (`tr`) segun sus etiquetas; su comportamiento en otras lenguas (incluidas lenguas turquicas relacionadas) no se ha documentado.
- El peor resultado sobre texto no visto aparece en nuevos articulos de Wikipedia (242,5 tokens por 1000 caracteres), lo que indica mayor fragmentacion en textos enciclopedicos con nombre propios y terminologia extranjerizante.
- El corpus de entrenamiento procede de fuentes publicas, con el sesgo de dominio y de estilo que ello implica; el dominio web puede infrarrepresentar registros muy tecnicos o lengua antigua.
- Riesgo de alucinacion: no procede directamente del tokenizador, pero un vocabulario nuevo puede perjudicar a un LLM preentrenado con otro tokenizador si no se reajustan los embeddings correspondientes.
- Repositorio muy reciente (creado el 27 de diciembre de 2026) con 0 descargas y 0 likes: no existe aun validacion externa ni mantenimiento demostrado.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones de las fuentes del corpus (Yargıtay, OpenSubtitles, Wikipedia) si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beyzabaysall/by-tr-tokenizer-64k
- BellaTurca (web): https://huggingface.co/datasets/turkish-nlp-suite/BellaTurca
- ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- TR-News: https://huggingface.co/datasets/batubayk/TR-News
- Yargıtay kararları: https://huggingface.co/datasets/altaidevorg/yargitay-karar-data-raw
- DergiPark tr-en abstracts: https://huggingface.co/datasets/musapeker/dergipark-tr-en-abstracts
- Masallar: https://huggingface.co/datasets/umutphp/masallar
- OpenSubtitles v2024: https://huggingface.co/datasets/alamios/OpenSubtitles-v2024
