# berilanadut/beril_karma_250k_v2_128k

## Resumen

`beril_karma_250k_v2_128k` es un tokenizer Byte-Level BPE entrenado sobre texto en turco, con un vocabulario de 128.000 tokens. Lo publica el usuario `berilanadut` en Hugging Face y se presenta como la version mejorada del experimento previo "Karma 200K". No es un modelo de lenguaje: el propio repositorio indica que contiene exclusivamente el tokenizer y no pesos de un modelo.

El tokenizer se entrena sobre 250.000 documentos (unos 597,6 millones de caracteres) procedentes de siete fuentes en turco, que cubren texto web, Wikipedia, corpus temporal, resenas de cine, foros, articulos academicos y corpus juridico. La model card reporta una fertility de 1,3669 en su nuevo conjunto de test de 1.750 documentos y 1,4854 en un conjunto independiente de 450 documentos, con cero tokens desconocidos y verificacion de ida y vuelta sin perdidas en 2.000/2.000 y 1.750/1.750 documentos.

Su relevancia es practica para quien construye modelos o pipelines en turco: un vocabulario de 128.000 tokens con pre-segmentacion especifica para sufijos turcos con apostrofo puede reducir la longitud de las secuencias y mejorar el aprovechamiento de la ventana de contexto en modelos entrenados con este tokenizer. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un recurso experimental sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizer); no disponible como modelo |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el sufijo "128k" del nombre corresponde al tamano de vocabulario, no a contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (no contiene pesos de modelo) |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE con vocabulario de 128.000 tokens, frecuencia minima BPE de 2 y tokens especiales `<|endoftext|>`, `<|pad|>` y `<|unk|>`. El preprocesado aplicado al corpus incluye normalizacion NFC, limpieza de HTML, normalizacion de espacios y deduplicacion exacta de texto completo; cada documento se trunca a un maximo de 20.000 caracteres. Se incorpora una regla de pre-segmentacion especifica para sufijos turcos con apostrofo, un detalle relevante en turco por la frecuencia de construcciones como "İstanbul'daki".

El corpus de entrenamiento suma 250.000 documentos y 597.599.158 caracteres, distribuidos en siete fuentes: `HuggingFaceFW/fineweb-2` (100.000 documentos, 262,4 M de caracteres), `wikimedia/wikipedia` (60.000; 148,3 M), `p0uy4/thd-temporal` (35.000; 111,7 M), `turkish-nlp-suite/AkademikDerlem` (25.000; 31,8 M), `turkish-nlp-suite/ForumSohbetleri` (15.000; 33,9 M), `CtnkyaABC/turkish-law-corpus` (10.000; 8,9 M) y `asparius/Turkish-Movie-Review` (5.000; 0,7 M). De cada fuente se reservan 250 documentos para test, lo que da un total de 1.750 documentos de evaluacion.

## Capacidades

- Tokenizacion y detokenizacion de texto en turco con normalizacion NFC y retorno sin perdidas verificado.
- Vocabulario de 128.000 tokens orientado a reducir la fertility en turco frente a tokenizers multilingues genericos.
- Pre-segmentacion especifica de sufijos turcos con apostrofo.
- Gestion de tokens especiales de fin de texto, relleno y desconocido.
- Compatibilidad con la libreria `transformers` mediante `AutoTokenizer`.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente, porque no es un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizer como base para preentrenar o ajustar modelos desde cero, aprovechando la fertility de 1,3669 para reducir la longitud media de las secuencias y el coste de computo por documento.
- Evaluacion comparativa de tokenizers: emplearlo como referencia en estudios de fertility junto a los otros 20 tokenizers del repositorio de experimentos del autor, con los tres conjuntos de test ya definidos.
- Procesamiento de corpus juridicos en turco: la fertility de 1,2688 en `CtnkyaABC/turkish-law-corpus` lo hace adecuado para pipelines de indexacion y analisis de textos legales.
- Analisis de foros y conversacion informal: fertility de 1,3228 en `ForumSohbetleri`, util para clasificacion de mensajes, moderacion o analisis de sentimiento en redes y foros turcos.
- Procesamiento de articulos academicos: fertility de 1,2966 en `AkademikDerlem`, aplicable a recuperacion de informacion y resumen de literatura cientifica en turco.
- Preprocesado de resenas de cine y producto: con fertility de 1,5154 en resenas de cine, sirve para tareas de analisis de opinion, aunque es el dominio con peor resultado del conjunto.
- Tokenizacion de consultas en buscadores en turco: la regla de pre-segmentacion de sufijos con apostrofo mejora el tratamiento de nombres propios y toponimos frecuentes en busquedas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el repositorio no contiene un modelo. La evaluacion disponible es de fertility del tokenizer:

| Test | Documentos | Fertility |
|---|---:|---:|
| Estandar (FineWeb-2, conjunto historico) | 2.000 | 1,4109 |
| Nuevo (7 fuentes, 250 por fuente) | 1.750 | 1,3669 |
| Fuente independiente (masallar, dialogo, resenas) | 450 | 1,4854 |

Desglose del nuevo test por fuente:

| Fuente | Fertility |
|---|---:|
| HuggingFaceFW/fineweb-2 | 1,3934 |
| wikimedia/wikipedia | 1,4398 |
| p0uy4/thd-temporal | 1,4021 |
| asparius/Turkish-Movie-Review | 1,5154 |
| turkish-nlp-suite/ForumSohbetleri | 1,3228 |
| turkish-nlp-suite/AkademikDerlem | 1,2966 |
| CtnkyaABC/turkish-law-corpus | 1,2688 |

El numero de tokens desconocidos es cero en los conjuntos estandar y nuevo. La verificacion de ida y vuelta tras normalizacion NFC se confirma en 2.000/2.000 y 1.750/1.750 documentos.

## Requisitos de hardware

- No requiere GPU: es un tokenizer y se ejecuta en CPU.
- Memoria estimada: del orden de decenas de megabytes para cargar el vocabulario de 128.000 tokens en memoria; no se proporciona una cifra exacta en la informacion disponible.
- Despliegue: mediante `transformers` (`AutoTokenizer.from_pretrained`) o cualquier runtime que cargue tokenizers de Hugging Face; no aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo.
- Latencia y throughput: no disponibles; dependen del entorno y del volumen de texto a tokenizar.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados de otros tokenizers en la informacion proporcionada. La model card menciona que el autor publica resultados de 21 tokenizers en tres tests en el repositorio `berilanadut/turkce-bpe-tokenizer-deneyleri`, pero no se incluyen aqui las cifras de esos competidores.

| Aspecto | beril_karma_250k_v2_128k | Alternativas |
|---|---|---|
| Tipo | Tokenizer Byte-Level BPE | No disponible |
| Vocabulario | 128.000 tokens | No disponible |
| Idioma | Turco | No disponible |
| Licencia | No disponible | No disponible |
| Rendimiento (fertility) | 1,3669 (nuevo test) | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza.
- La licencia no esta declarada, por lo que el uso comercial queda sin garantia legal hasta que el autor la especifique.
- El repositorio tiene 0 descargas y 0 likes: no hay validacion externa ni uso reportado.
- La fertility empeora en resenas de cine (1,5154) y en el conjunto independiente (1,4854), lo que sugiere menor cobertura en dominios coloquiales o de opinion.
- La model card advierte de que las copias cercanas o solapamientos entre fuentes de los corpus de entrenamiento antiguos no se excluyeron por completo, lo que puede inflar ligeramente los resultados de evaluacion.
- El conjunto independiente de 450 documentos es pequeno y no cubre todos los dominios.
- Al estar especializado en turco, no es adecuado para texto en otros idiomas.
- El sufijo "128k" del nombre se refiere al vocabulario, no a una ventana de contexto; confundirlo puede llevar a errores de integracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_250k_v2_128k
- Repositorio de experimentos y comparativa de 21 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook de entrenamiento v2: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/turkce_bpe_tokenizer_v2_gelistirme.ipynb
- Metadatos de entrenamiento: https://huggingface.co/berilanadut/beril_karma_250k_v2_128k/blob/main/metadata.json
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset THD temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset Turkish Movie Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
- Dataset ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset AkademikDerlem: https://huggingface.co/datasets/turkish-nlp-suite/AkademikDerlem
- Dataset turkish-law-corpus: https://huggingface.co/datasets/CtnkyaABC/turkish-law-corpus
- Dataset masallar (test independiente): https://huggingface.co/datasets/umutphp/masallar
- Dataset Turkish Dialog (test independiente): https://huggingface.co/datasets/TFLai/Turkish-Dialog-Dataset
- Dataset Turkish Product Reviews (test independiente): https://huggingface.co/datasets/boun-tabilab/Turkish-Product-Reviews
