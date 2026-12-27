# Beyzabaysall/by-tr-tokenizer-32k

## Resumen

by-tr-tokenizer-32k es un tokenizador BPE a nivel de byte (byte-level BPE) para turco, con un vocabulario de 32.000 entradas, publicado por Beyzabaysall en diciembre de 2026. No es un modelo de lenguaje: es la pieza de tokenizacion que se situa delante de un modelo generativo y que determina cuantos tokens consume cada caracter de texto turco. Se distribuye con licencia Apache 2.0.

El tokenizador se entrena con la libreria `tokenizers` de Hugging Face sobre 39,8 millones de caracteres repartidos en siete dominios (web, foro, noticias, jurisprudencia, articulos academicos, cuentos y subtitulos en turco), con normalizacion NFC, una regla especifica de corte en apostrofos (`Türkiye'de` se separa en `Türkiye` y `'de`) y frecuencia minima de 2. Los tokens especiales definidos son `<pad>`, `<unk>`, `<s>` y `</s>`.

Su relevancia es practica para cualquiera que entrene o ajuste modelos en turco: el turco es una lengua aglutinante y un tokenizador mal ajustado infla el coste de contexto y empeora la calidad. El autor reporta 218,7 tokens por cada 1.000 caracteres en las particiones de test de los siete dominios, sin generar `<unk>`, si bien advierte de que esas particiones provienen de las mismas fuentes que el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (libreria `tokenizers`) |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (codigo `tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Vocabulario BPE de `tokenizers` (tokenizer.json / tokenizer_config.json, cargable con `AutoTokenizer`) |

## Arquitectura y entrenamiento

Algoritmo BPE a nivel de byte sin fusiones aprendidas exclusivamente sobre texto turco, con normalizacion Unicode NFC previa y una regla de pre-tokenizacion que trocea en el apostrofo para separar sufijos de nombres propios y siglas. Vocabulario de 32.000 unidades, `min_frequency=2` y tokens especiales `<pad>`, `<unk>`, `<s>` y `</s>`.

El corpus de entrenamiento suma 39,8 millones de caracteres, con un 90 % dedicado a entrenamiento y un 10 % a test en cada uno de los siete dominios: web (BellaTurca OzenliDerlem), foro (ForumSohbetleri), noticias (TR-News), jurisprudencia (decisiones de Yargitay), articulos academicos (DergiPark), cuentos (masallar) y subtitulos en turco (OpenSubtitles v2024). No se menciona entrenamiento con RLHF, DPO ni etapas de reentrenamiento posteriores; no aplica a un tokenizador.

## Capacidades

- Segmentacion de texto turco en subpalabras (BPE a nivel de byte), sin tokens desconocidos segun el autor sobre los datos evaluados.
- Normalizacion NFC de caracteres turcos (ç, ğ, ı, İ, ö, ş, ü).
- Separacion consistente de sufijos flexionados y cliticos propios del turco.
- Regla de corte en apostrofo para nombres propios y siglas.
- Soporte de tokens especiales de pad, inicio y fin de secuencia, integrables en tuberias de entrenamiento con `AutoTokenizer`.
- Uso como componente minimo en notebooks de desarrollo con Python, mediante `AutoTokenizer`.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni ninguna capacidad de modelo de lenguaje por si mismo.

## Casos de uso

- Adaptacion de modelos de lenguaje en turco: usar el tokenizador para preprocesar corpus antes de entrenar o ajustar un modelo, midiendo la compresion real (tokens por caracter) y ajustando la longitud maxima de secuencia en consecuencia.
- Analisis de la eficiencia de tokenizacion: comparar 218,7 tokens/1.000 caracteres frente a tokenizadores multilingues genericos para decidir cual reduce el coste de ventana de contexto en un proyecto.
- Busqueda y recuperacion en turco: emplear las subpalabras para indexar documentos (noticias, jurisprudencia, articulos) y construir indices invertidos o embeddings de subpalabra en sistemas RAG.
- Clasificacion de textos legales o periodisticos: segmentar decisiones de Yargitay o TR-News en subpalabras y alimentar clasificadores que aprovechan la morfologia aglutinante.
- Normalizacion en tuberias de generacion de voz o subtitulado: generar representaciones de texto consistente para la alineacion con subtitulos (OpenSubtitles) y transcripciones, controlando las variantes de apostrofos.
- Experimentacion docente o de investigacion sobre tokenizacion: reproducir el flujo completo (normalizacion NFC, pre-tokenizacion en apostrofo, frecuencia minima, evaluacion sobre particiones de 7 dominios) como referencia metodologica.
- Integracion como dependencia fija de un pipeline de Hugging Face: cargar el tokenizador con `AutoTokenizer.from_pretrained` y reutilizarlo en scripts de evaluacion y despliegue de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es el ratio de compresion reportado por el autor: 218,7 tokens cada 1.000 caracteres en las particiones de test de los siete dominios, y la ausencia de tokens `<unk>` en esos datos.

## Requisitos de hardware

- VRAM: no aplica; un tokenizador BPE de 32.000 entradas es una tabla de fusiones y un vocabulario, con huella de memoria del orden de unos pocos megabytes, sin necesidad de GPU.
- GPU recomendadas: no aplica; funciona en CPU. Las GPU (A100, H100, RTX 4090, etc.) solo son necesarias para el modelo de lenguaje al que accompana.
- Cabe en tarjeta consumer: si, y en cualquier maquina, incluso sin GPU dedicada.
- Opciones de despliegue: cualquier entorno compatible con Hugging Face `tokenizers` y `transformers` (`AutoTokenizer` en PyTorch/Transformers), y exportacion a JSON para uso en servidores de inferencia como vLLM o TGI si el modelo asociado lo requiere.
- Latencia y throughput estimados: no disponibles; en la practica la segmentacion es de microsegundos a milisegundos por texto corto, limitada por la CPU y por el tamano del lote, no por memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| by-tr-tokenizer-32k | Tokenizador BPE byte-level | 32.000 | Turco | Apache 2.0 | Hugging Face |
| Tokenizadores multilingues de uso comun (p. ej. SentencePiece/BPE de Llama o Qwen) | Tokenizador BPE/SentencePiece | 128.000 o 150.000 aprox. | Multilingue | Segun modelo base | Hugging Face |
| No disponible (no se ha encontrado un tokenizador turco comparable en la informacion proporcionada) | - | - | - | - | - |

Observacion: frente a tokenizadores multilingues de vocabularios muy grandes, este reduce el vocabulario a 32.000 entradas orientadas exclusivamente a turco, lo que suele mejorar la compresion en esta lengua pero obliga a alinear el vocabulario con el modelo base. No hay datos comparativos de ratio de tokens proporcionados para otros tokenizadores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades conversacionales; usarlo como modelo en una tuberia de inferencia no tiene sentido.
- El autor advierte explicitamente de que el conjunto de test proviene de las mismas fuentes que el entrenamiento, por lo que el ratio de 218,7 tokens/1.000 caracteres y la ausencia de `<unk>` deben tratarse como resultados optimistas hasta que se publiquen evaluaciones sobre texto no visto.
- Solo esta diseñado para turco; su comportamiento en otros idiomas no esta documentado.
- La regla de corte en apostrofo puede fragmentar nombres propios o siglas de forma distinta a otros tokenizadores, lo que implica reentrenar o ajustar modelos que usen este vocabulario.
- La licencia Apache 2.0 permite uso comercial, pero cualquier modelo base sobre el que se aplique el tokenizador tiene su propia licencia que debe revisarse por separado.
- Ausencia de datos de versionado o changelog detallados; el repositorio se creo y actualizo el 27 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.
- La validacion del tokenizador esta limitada a la documentacion del autor; conviene comprobar manualmente la tokenizacion de textos turcos con sufijos complejos y de caracteres no vistos antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beyzabaysall/by-tr-tokenizer-32k
- Dataset BellaTurca OzenliDerlem: https://huggingface.co/datasets/turkish-nlp-suite/BellaTurca
- Dataset ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset TR-News: https://huggingface.co/datasets/batubayk/TR-News
- Dataset de decisiones de Yargitay: https://huggingface.co/datasets/altaidevorg/yargitay-karar-data-raw
- Dataset DergiPark: https://huggingface.co/datasets/musapeker/dergipark-tr-en-abstracts
- Dataset masallar: https://huggingface.co/datasets/umutphp/masallar
- Dataset OpenSubtitles v2024 (TR): https://huggingface.co/datasets/alamios/OpenSubtitles-v2024
