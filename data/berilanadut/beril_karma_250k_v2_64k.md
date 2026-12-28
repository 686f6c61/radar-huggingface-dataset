# berilanadut/beril_karma_250k_v2_64k

## Resumen

`beril_karma_250k_v2_64k` es un tokenizador Byte-Level BPE para turco, desarrollado por el usuario berilanadut y publicado en Hugging Face. Cuenta con un vocabulario de 64.000 tokens y se presenta como la version mejorada del experimento previo Karma 200K. No es un modelo de lenguaje: el repositorio contiene unicamente el tokenizador, sin pesos de red neuronal.

El tokenizador se entreno sobre 250.000 documentos (597.599.158 caracteres) procedentes de siete fuentes en turco: FineWeb-2, Wikipedia, thd-temporal, resenas de peliculas, foros, corpus academico y corpus juridico. Aplica normalizacion NFC, limpieza de HTML, deduplicacion exacta y una regla de pre-segmentacion especifica para sufijos turcos con apostrofo.

Su relevancia practica radica en la evaluacion de fertility reportada: 1,4530 en el nuevo conjunto de test (1.750 documentos) y 1,5766 en un conjunto independiente de 450 documentos de fuentes no usadas en entrenamiento, con cero tokens desconocidos y verificacion de ida y vuelta sin perdida en 1.750/1.750 documentos. Es una referencia util para quien necesite un tokenizador turco propio y quiera comparar su eficiencia de compresion antes de entrenar un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | tokenizador de `transformers` (ficheros de vocabulario y merges; no se indica formato explicito) |

## Arquitectura y entrenamiento

Se trata de un tokenizador Byte-Level BPE con un vocabulario de 64.000 tokens, entrenado con frecuencia minima de 2. Incluye los tokens especiales `<|endoftext|>`, `<|pad|>` y `<|unk|>`. El preprocesado aplica normalizacion NFC, eliminacion de HTML, ajuste de espacios en blanco y deduplicacion de texto completo; cada documento se trunca a un maximo de 20.000 caracteres. Se incorpora una regla de pre-segmentacion especifica para los sufijos turcos con apostrofo.

El corpus de entrenamiento suma 250.000 documentos y 597.599.158 caracteres distribuidos en siete fuentes: FineWeb-2 (100.000 documentos, 262.428.224 caracteres), Wikipedia (60.000, 148.274.585), thd-temporal (35.000, 111.652.652), ForumSohbetleri (15.000, 33.856.488), AkademikDerlem (25.000, 31.836.348), turkish-law-corpus (10.000, 8.853.129) y Turkish-Movie-Review (5.000, 697.732). Se reservaron 250 documentos de test por fuente (1.750 en total).

## Capacidades

- Tokenizacion de texto en turco con vocabulario de 64.000 tokens.
- Pre-segmentacion adaptada a sufijos turcos con apostrofo (por ejemplo, formas tipo "İstanbul'daki").
- Gestion de tokens especiales de relleno, fin de texto y desconocido.
- Reversion sin perdida tras normalizacion NFC, verificada en 1.750/1.750 documentos de test y 2.000/2.000 del test antiguo.
- Cero tokens desconocidos en los conjuntos de test evaluados.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizador como base para un modelo desde cero, aprovechando su fertility de 1,4530 en el nuevo test para reducir la longitud de las secuencias y el coste de entrenamiento.
- Ajuste fino de modelos existentes con vocabulario turco: sustituir tokenizadores genericos por uno especializado en turco para mejorar la compresion de texto en dominios como foros, derecho o resenas.
- Preprocesado de corpus juridicos turcos: la fertility de 1,3338 en turkish-law-corpus lo hace adecuado para pipelines de procesamiento de documentos legales.
- Procesamiento de contenido academico: con fertility de 1,3759 en AkademikDerlem, es util para indexar y analizar articulos y tesis en turco.
- Analisis de conversaciones de foro: fertility de 1,4110 en ForumSohbetleri, adecuado para sistemas de moderacion o clasificacion de hilos.
- Evaluacion comparativa de tokenizadores: el repositorio de experimentos del autor incluye resultados de 21 tokenizadores en tres tests, lo que permite usar este como referencia en estudios de eficiencia de tokenizacion.
- Sistemas de busqueda y recuperacion en turco: la tokenizacion consistente y sin tokens desconocidos facilita la construccion de indices invertidos.

## Benchmarks y rendimiento

| Test | Documentos | Fertility |
|---|---:|---:|
| Estandar antiguo (FineWeb-2) | 2.000 | 1,5088 |
| Estandar nuevo (7 fuentes) | 1.750 | 1,4530 |
| Fuente independiente | 450 | 1,5766 |

Resultados por fuente en el test nuevo:

| Fuente | Fertility |
|---|---:|
| HuggingFaceFW/fineweb-2 | 1,4862 |
| wikimedia/wikipedia | 1,5474 |
| p0uy4/thd-temporal | 1,4867 |
| asparius/Turkish-Movie-Review | 1,6506 |
| turkish-nlp-suite/ForumSohbetleri | 1,4110 |
| turkish-nlp-suite/AkademikDerlem | 1,3759 |
| CtnkyaABC/turkish-law-corpus | 1,3338 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque el repositorio no contiene pesos de modelo.

## Requisitos de hardware

- Al ser un tokenizador y no un modelo de lenguaje, no requiere GPU para su uso en inferencia.
- Consumo de memoria despreciable (unos pocos MB para el vocabulario y las reglas de merges).
- Se ejecuta en CPU en cualquier maquina, incluidos portatiles y entornos de CI.
- Despliegue mediante la libreria `transformers` con `AutoTokenizer.from_pretrained`.
- Latencia y throughput dependen del volumen de texto a tokenizar; no se han publicado mediciones especificas.

## Comparativa con modelos similares

No se dispone de datos de otros tokenizadores turcos en la informacion proporcionada para construir una comparativa cuantitativa. El autor referencia un repositorio con resultados de 21 tokenizadores en tres tests (`berilanadut/turkce-bpe-tokenizer-deneyleri`), pero los valores concretos de esos modelos no aparecen en la informacion disponible.

| Modelo | Tipo | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| beril_karma_250k_v2_64k | Tokenizador BPE | 64.000 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento, codigo o vision.
- La licencia no esta especificada en la informacion disponible, lo que impide confirmar si se permite uso comercial.
- El conjunto de test independiente (450 documentos) no excluye por completo copias cercanas de los corpus de entrenamiento antiguos ni solapamientos entre fuentes, segun la propia model card.
- El entrenamiento se limita al turco; no hay evaluacion multilingue.
- La fertility en resenas de peliculas (1,6506) es la mas alta de todas las fuentes evaluadas, lo que indica menor eficiencia de compresion en ese dominio.
- Los documentos se truncan a 20.000 caracteres durante el entrenamiento, por lo que la cobertura de patrones en textos muy largos puede ser limitada.
- No se proporcionan datos de sesgo ni de robustez frente a dominios no representados (por ejemplo, turco coloquial no escrito o jerga tecnica reciente).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_250k_v2_64k
- Repositorio de experimentos y comparativa de 21 tokenizadores: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook de entrenamiento v2: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/turkce_bpe_tokenizer_v2_gelistirme.ipynb
- Metadata de entrenamiento: metadata.json (en el repositorio)
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset p0uy4/thd-temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset asparius/Turkish-Movie-Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
- Dataset turkish-nlp-suite/ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset turkish-nlp-suite/AkademikDerlem: https://huggingface.co/datasets/turkish-nlp-suite/AkademikDerlem
- Dataset CtnkyaABC/turkish-law-corpus: https://huggingface.co/datasets/CtnkyaABC/turkish-law-corpus
- Dataset umutphp/masallar (test independiente): https://huggingface.co/datasets/umutphp/masallar
- Dataset TFLai/Turkish-Dialog-Dataset (test independiente): https://huggingface.co/datasets/TFLai/Turkish-Dialog-Dataset
- Dataset boun-tabilab/Turkish-Product-Reviews (test independiente): https://huggingface.co/datasets/boun-tabilab/Turkish-Product-Reviews
