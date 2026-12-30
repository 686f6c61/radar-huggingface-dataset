# Beyzabaysall/by-tr-tokenizer-32k

## Resumen

`by-tr-tokenizer-32k` es un tokenizer byte-level BPE de vocabulario de 32 000 unidades, especializado en turco y publicado por Beyzabaysall en el marco del reto Magibu (Görev 02) en diciembre de 2026. No es un modelo de lenguaje completo, sino el componente de tokenizacion que segmenta texto turco en subpalabras antes de alimentar una red neuronal.

Su interes practico esta en la eficiencia de segmentacion en turco, idioma con morfologia aglutinante que penaliza los vocabularios genericos: el autor reporta 218,7 tokens por cada 1 000 caracteres en el conjunto de test propio y 230,0 tokens por 1 000 caracteres sobre 590 documentos publicados con posterioridad al entrenamiento (2,3 millones de caracteres), lo que indica capacidad de generalizacion fuera del corpus.

El tokenizador aplica normalizacion NFC, una regla de corte en apostrofes (`Türkiye'de` → `Türkiye` + `'de`) y `min_frequency=2`, con los tokens especiales `<pad>`, `<unk>`, `<s>` y `</s>`. Se distribuye bajo licencia Apache 2.0 y con 0 descargas y 0 likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el contexto lo fija el modelo que consuma el tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador `tokenizers` de Hugging Face (`tokenizer.json`, `tokenizer_config.json`); no disponible la lista completa de ficheros |
| Tamano de vocabulario | 32 000 tokens (indicaido en el nombre del repositorio) |
| Normalizacion | NFC |
| Tokens especiales | `<pad>`, `<unk>`, `<s>`, `</s>` |
| Frecuencia minima | `min_frequency=2` |

## Arquitectura y entrenamiento

El tokenizador es un BPE a nivel de byte (byte-level BPE) con vocabulario de 32 000 unidades, implementado con la libreria `tokenizers` de Hugging Face. La normalizacion es NFC y se aplica una regla de segmentacion en apostrofes que separa la base de los sufijos posesivos o de caso en nombres propios, de modo que `Türkiye'de` se descompone en `Türkiye` + `'de`. Los tokens especiales definidos son `<pad>`, `<unk>`, `<s>` y `</s>`.

El corpus de entrenamiento suma 39,8 millones de caracteres distribuidos en siete dominios, con un reparto 90 % entrenamiento / 10 % test por dominio: web (BellaTurca / OzenliDerlem), foros (ForumSohbetleri), noticias (TR-News), ambito juridico (sentencias del Yargıtay), ambito academico (resumenes de DergiPark), cuentos populares (masallar) y subtitulos en turco (OpenSubtitles 2024). No se indica en la informacion disponible si hubo tecnicas adicionales de truncado o adaptacion de vocabulario.

## Capacidades

- Segmentacion de texto turco en subpalabras mediante byte-level BPE con vocabulario de 32 000 tokens.
- Codificacion y decodificacion sin perdida: segun el autor, los 590 documentos de evaluacion fuera de muestra se reconstruyen byte a byte y el tokenizador no genera `<unk>`.
- Normalizacion NFC del texto de entrada antes de segmentar.
- Tratamiento especifico de apostrofes en nombres propios y sufijos (`Türkiye'de` → `Türkiye` + `'de`), util para evitar fragmentaciones incorrectas en turco.
- Gestion de tokens especiales de control de secuencia (`<pad>`, `<unk>`, `<s>`, `</s>`), compatible con la API `AutoTokenizer` de Transformers.
- Cobertura de registros muy distintos: web, foros, noticias, lenguaje juridico, texto academico, cuentos y subtitulos.
- No ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades multimodales: no es un modelo de lenguaje.

## Casos de uso

- Preprocesado de corpus turcos para entrenar modelos de lenguaje desde cero: un vocabulario de 32 000 tokens con 1,59 tokens por palabra en datos de test reduce la longitud efectiva de secuencia frente a tokenizadores multilingues de vocabulario grande, lo que abarata el entrenamiento y amplia la ventana efectiva de contexto.
- Entrenamiento de modelos especificos de turco para analisis juridico: el corpus incluye sentencias del Yargıtay y el tokenizador aplica la regla de apostrofes, adecuada para citas y referencias legales con nombres propios.
- Sistemas de analisis de sentimiento y clasificacion de texto en foros y subtitulos: los registros conversacionales usados en el entrenamiento (ForumSohbetleri, OpenSubtitles) suponen una segmentacion mas compacta que la de tokenizadores genericos en lenguaje informal.
- Indexacion y busqueda documental en noticias en turco: la evaluacion sobre 590 documentos de prensa publicados despues del entrenamiento (214,8 tokens por 1 000 caracteres en noticias) respalda su uso en pipelines de recuperacion que trabajen con corpus recientes.
- Preprocesado academico multilingue (resumenes turco-ingles de DergiPark): el tokenizador maneja el lado turco del corpus y puede integrarse en un pipeline bilingue para traduccion automatica o generacion de resumenes.
- Investigacion comparativa de tokenizadores: la metrica publicada de tokens por 1 000 caracteres en datos propios, fuera de muestra y por dominio (214,8 en noticias, 218,8 en Boletín Oficial, 263,2 en articulos nuevos de Wikipedia) sirve como linea base para evaluar otros tokenizadores turcos.
- Prototipos de servidores de inferencia en turco: al ser compatible con `AutoTokenizer`, se puede sustituir el tokenizador de un modelo existente por este para experimentos de eficiencia, siempre que se reentrene o adapte la matriz de embeddings.

## Benchmarks y rendimiento

Los unicos datos publicados son de eficiencia de segmentacion (menos tokens por unidad de texto es mejor):

| Metrica | 1 000 caracteres | Tokens por palabra |
|---|---:|---:|
| Conjunto de test (10 % reservado de los 7 dominios) | 218,7 | 1,59 |
| Texto fuera de muestra (13-27 de diciembre de 2026) | 230,0 | 1,73 |

Desglose del conjunto fuera de muestra (590 documentos, 2,3 millones de caracteres):

| Subconjunto | Tokens por 1 000 caracteres |
|---|---:|
| Noticias (AA, TRT Haber, BBC Türkçe, DW Türkçe) | 214,8 |
| Resmî Gazete | 218,8 |
| Articulos nuevos de Wikipedia | 263,2 |

No se han publicado resultados de benchmarks en la informacion disponible sobre otros tokenizadores de referencia, tareas aguas abajo ni perplejidad de modelos entrenados con este tokenizador.

## Requisitos de hardware

- Inferencia de GPU: no aplica; el tokenizador se ejecuta en CPU y no requiere VRAM.
- Memoria: el vocabulario de 32 000 entradas ocupa del orden de decenas de megabytes en RAM, muy por debajo de cualquier GPU de consumo.
- GPU recomendadas: ninguna en particular; el cuello de botella en un pipeline completo sera el modelo de lenguaje que use este tokenizador, no el tokenizador en si.
- Despliegue: se usa via `transformers.AutoTokenizer`, `tokenizers` en Python, Rust o Node, y en los frentes de servidores de inferencia (vLLM, TGI) que acepten un directorio de tokenizador compatible con Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | `by-tr-tokenizer-32k` | Tokenizadores multilingues genericos (p. ej. los de Llama o Mistral) | Tokenizadores turcos especificos de otros autores |
|---|---|---|---|
| Tamano de vocabulario | 32 000 | 32 000-256 000 | No disponible |
| Especializacion | Turco, byte-level BPE | Multilingue | Turco |
| Eficiencia en turco | 218,7-230,0 tokens / 1 000 caracteres | No disponible en la informacion proporcionada | No disponible |
| Regla de apostrofes | Si | Habitualmente no | No disponible |
| Licencia | Apache 2.0 | Sujeta a la licencia del modelo progenitor | No disponible |
| Descargas / adopcion | 0 descargas, 0 likes | Ampliamente adoptados | No disponible |

No se dispone de datos numericos de los tokenizadores alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa queda pendiente.

## Limitaciones y advertencias

- Es un tokenizador: no genera texto ni resuelve tareas linguisticas por si mismo. Sin un modelo entrenado sobre su vocabulario, su utilidad es nula.
- Idioma unico: la etiqueta de idiomas es `tr`; no se ha evaluado su comportamiento en otros idiomas y la segmentacion de texto no turco sera previsiblemente ineficiente.
- Los resultados de rendimiento son autoinformados por el autor en la model card y no han sido verificados por terceros.
- 263,2 tokens por 1 000 caracteres en articulos nuevos de Wikipedia es la cifra mas alta de la evaluacion fuera de muestra, lo que sugiere peor cobertura en registro enciclopedico y terminologia emergente.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y conservacion de avisos; no se han documentado restricciones adicionales en la informacion disponible.
- Al reemplazar el tokenizador de un modelo preentrenado existente hay que tener en cuenta que los identificadores de los embeddings dejan de ser compatibles y requiere reentrenamiento o reajuste.
- No se detalla la composicion exacta de los subconjuntos de entrenamiento (proporcion por dominio ni volumen de tokens), lo que dificulta auditar posibles sesgos de dominio en la segmentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beyzabaysall/by-tr-tokenizer-32k
- Dataset BellaTurca (turkish-nlp-suite): https://huggingface.co/datasets/turkish-nlp-suite/BellaTurca
- Dataset ForumSohbetleri (turkish-nlp-suite): https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset TR-News: https://huggingface.co/datasets/batubayk/TR-News
- Dataset de sentencias del Yargıtay: https://huggingface.co/datasets/altaidevorg/yargitay-karar-data-raw
- Dataset DergiPark: https://huggingface.co/datasets/musapeker/dergipark-tr-en-abstracts
- Dataset masallar: https://huggingface.co/datasets/umutphp/masallar
- Dataset OpenSubtitles 2024: https://huggingface.co/datasets/alamios/OpenSubtitles-v2024
