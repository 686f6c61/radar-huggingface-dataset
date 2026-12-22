# KeithPemb05/khmerpile-unigram-32k

## Resumen

KhmerPile Unigram 32k es un tokenizador SentencePiece de tipo Unigram con un vocabulario de 32.000 piezas, desarrollado por KeithPemb05 y entrenado sobre 400.000 frases del corpus KhmerPile. Su proposito es proporcionar una segmentacion eficiente para el idioma jemer (codigo `km`), un idioma de bajos recursos donde los tokenizadores multilingues genericos suelen fragmentar el texto en exceso y consumir presupuesto de contexto de forma ineficiente.

El tokenizador emplea normalizacion de identidad y byte fallback, de modo que puede codificar cualquier secuencia de bytes aunque no aparezca en el vocabulario. En documentos reservados de KhmerPile promedia 5,4 caracteres por token, y en FLORES-200 el lado jemer (sin espacios de ancho cero) requiere 55.884 tokens frente a los 52.409 que GPT-4o necesita para el lado ingles, lo que indica una eficiencia de compresion cercana a la de un tokenizador de referencia para un idioma de bajos recursos.

Es relevante porque los tokenizadores especializados son la primera pieza critica al entrenar o adaptar modelos de lenguaje para jemer: reducen la longitud efectiva de las secuencias, disminuyen el coste de entrenamiento e inferencia y mejoran la calidad de la representacion. El repositorio incluye ademas la version del vocabulario en texto plano dividida en 18 partes para un codificador Viterbi en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SentencePiece Unigram (no es un modelo de lenguaje) |
| Parametros totales | No aplica (vocabulario de 32.000 piezas) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no tiene ventana de contexto propia) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Jemer (`km`) |
| Licencia | ODC-BY |
| Formato de pesos | Modelo SentencePiece (`.model`/`.vocab`) y vocabulario en texto plano TSV dividido en 18 partes en la carpeta `web/` |

## Arquitectura y entrenamiento

Se trata de un tokenizador SentencePiece con algoritmo Unigram y un vocabulario de 32.000 piezas. La normalizacion es de identidad (no se aplica normalizacion Unicode adicional) y se habilita byte fallback, lo que garantiza cobertura de cualquier byte de entrada mediante tokens de byte cuando una secuencia no se puede segmentar con las piezas del vocabulario.

El entrenamiento se realizo sobre 400.000 frases extraidas del corpus KhmerPile (dataset `sovannpanhaseng/khmer-pile`). No se dispone de informacion sobre hiperparametros de entrenamiento, semilla, numero de iteraciones de EM ni composicion detallada del corpus mas alla de la cifra de frases indicada. El autor reporta una media de 5,4 caracteres por token en documentos reservados de KhmerPile y un recuento de 55.884 tokens en FLORES-200 para el lado jemer tras eliminar espacios de ancho cero, comparado con 52.409 tokens para el lado ingles con GPT-4o.

## Capacidades

- Segmentacion de texto jemer en subpalabras con un vocabulario de 32.000 piezas.
- Codificacion y decodificacion sin perdida gracias al byte fallback, que cubre caracteres fuera del vocabulario.
- Normalizacion de identidad: el texto de entrada no se altera antes de la segmentacion.
- Codificacion en navegador mediante el vocabulario TSV dividido en 18 partes y un codificador Viterbi incluido en la carpeta `web/`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales, al no ser un modelo de lenguaje.
- Soporte multilingue limitado al jemer; no se declaran otros idiomas.

## Casos de uso

- Preprocesado de corpus jemer para entrenamiento de modelos de lenguaje: el tokenizador reduce la longitud de las secuencias a 5,4 caracteres por token de media, lo que disminuye el coste computacional y permite aprovechar mejor la ventana de contexto durante el preentrenamiento.
- Evaluacion comparativa de tokenizadores: los recuentos en FLORES-200 (55.884 tokens para jemer frente a 52.409 para ingles con GPT-4o) sirven como metrica objetiva para decidir si conviene usar este tokenizador en lugar de uno multilingue generico.
- Tokenizacion en el navegador: la carpeta `web/` con el vocabulario en 18 partes y el codificador Viterbi permite integrar la segmentacion en aplicaciones web sin enviar el texto a un servidor, util en demos y herramientas de analisis linguistico.
- Construccion de pipelines de traduccion automatica jemer-ingles: al alinear la longitud en tokens con el lado ingles, se facilita el entrenamiento de modelos encoder-decoder con presupuestos de secuencia equilibrados.
- Procesamiento de texto para motores de busqueda y recuperacion: la segmentacion consistente en subpalabras mejora la indexacion y el emparejamiento de consultas en jemer.
- Analisis de frecuencia y estudios linguisticos: el vocabulario TSV con piezas y puntuaciones permite inspeccionar que morfemas y subcadenas son mas frecuentes en el corpus KhmerPile.
- Integracion en modelos existentes que necesiten adaptacion al jemer: sustituir el tokenizador multilingue por uno especializado reduce el numero de tokens por documento y puede mejorar la perplexidad efectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos reportados por el autor son:

| Metrica | Valor |
|---|---|
| Caracteres por token (media en documentos reservados de KhmerPile) | 5,4 |
| Tokens necesarios en FLORES-200 (jemer, sin U+200B) | 55.884 |
| Tokens necesarios en FLORES-200 (ingles, GPT-4o, referencia) | 52.409 |

## Requisitos de hardware

- El tokenizador es un componente ligero: el modelo SentencePiece de 32.000 piezas ocupa del orden de unos pocos cientos de kilobytes a pocos megabytes en disco, y su inferencia se ejecuta en CPU sin necesidad de GPU.
- No requiere VRAM dedicada; puede ejecutarse en cualquier maquina, incluidos dispositivos de bajo consumo y navegadores.
- Opciones de despliegue: la libreria `sentencepiece` (Python/C++), `tokenizers` de Hugging Face con conversion desde SentencePiece, y el codificador Viterbi en JavaScript incluido en `web/`.
- Latencia y throughput: no se han publicado mediciones. Al ser un tokenizador Unigram con 32.000 piezas, la segmentacion es lineal en la longitud del texto y del orden de microsegundos a milisegundos por frase en CPU.
- No cabe hablar de cuantizacion ni de GPU recomendadas, ya que no es un modelo neuronal de inferencia.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KhmerPile Unigram 32k | SentencePiece Unigram | 32.000 | Jemer | ODC-BY | Hugging Face (KeithPemb05) |
| Tokenizador de GPT-4o (referencia citada) | No disponible | No disponible | Multilingue | Propietaria | No disponible |
| Tokenizadores multilingues genericos (p. ej. los de familias LLM abiertas) | BPE/Unigram | Tipicamente 32k-256k | Decenas de idiomas | Variable | Variable |

No se dispone de datos publicados para comparar directamente este tokenizador con alternativas especificas para jemer en terminos de caracteres por token o recuento en FLORES-200; la unica comparacion disponible es la cifra de GPT-4o en el lado ingles citada por el autor.

## Limitaciones y advertencias

- Limitacion conocida declarada por el autor: KhmerPile no contiene espacios de ancho cero (U+200B), por lo que el tokenizador los codifica como bytes brutos. Es necesario eliminarlos antes de la codificacion para evitar un aumento innecesario del numero de tokens.
- Cobertura limitada al jemer: no esta entrenado ni evaluado para otros idiomas, por lo que su uso en textos multilingues producira segmentaciones pobres.
- Normalizacion de identidad: no se aplica normalizacion Unicode, de modo que variantes de composicion o caracteres equivalentes pueden tokenizarse de forma distinta.
- Licencia ODC-BY: permite uso comercial con atribucion; es necesario citar la fuente y respetar las condiciones de la licencia de datos abiertos.
- Riesgo de sobreajuste al dominio de KhmerPile: la eficiencia de 5,4 caracteres por token se midio en documentos del mismo corpus; en otros dominios (tecnico, legal, redes sociales) la compresion puede degradarse.
- Al no ser un modelo de lenguaje, no genera texto ni razona; cualquier expectativa de capacidades generativas es improcedente.
- No se han publicado evaluaciones independientes ni resultados de benchmarks que validen las cifras reportadas por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KeithPemb05/khmerpile-unigram-32k
- Demo del codificador en navegador: https://khmerpile-lens.vercel.app
- Dataset de entrenamiento: https://huggingface.co/datasets/sovannpanhaseng/khmer-pile
