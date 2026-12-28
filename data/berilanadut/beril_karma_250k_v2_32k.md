# berilanadut/beril_karma_250k_v2_32k

## Resumen

`beril_karma_250k_v2_32k` es un tokenizer Byte-Level BPE para turco con un vocabulario de 32.000 tokens, desarrollado por el usuario berilanadut. No es un modelo de lenguaje: el repositorio contiene únicamente el tokenizer, sin pesos de red neuronal, y está pensado para servir como pieza base en el entrenamiento o la tokenización de modelos de lenguaje en turco.

La versión v2 amplía un experimento previo denominado Karma 200K. Se entrenó sobre 250.000 documentos y 597.599.158 caracteres procedentes de siete fuentes en turco: FineWeb-2, Wikipedia, THD Temporal, reseñas de cine, foros, corpus académico y corpus jurídico. El objetivo es reducir la fragmentación de tokens (fertility) en turco, un idioma aglutinante con sufijos y apóstrofos que penaliza especialmente a los tokenizers entrenados principalmente en inglés.

Su relevancia es práctica para cualquiera que entrene o evalúe modelos en turco: proporciona una referencia reproducible con métricas de fertility por dominio, verificación de ida y vuelta sin pérdida y un conjunto de test independiente. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje; sin pesos) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica; los documentos de entrenamiento se truncaron a 20.000 caracteres) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de tokenizer: archivos de vocabulario y merges) |

## Arquitectura y entrenamiento

El tokenizer utiliza Byte-Level BPE con un vocabulario de 32.000 tokens, frecuencia mínima de 2, y tokens especiales `<|endoftext|>`, `<|pad|>` y `<|unk|>`. Incluye una regla de pre-segmentación específica para sufijos turcos con apóstrofo, pensada para no romper palabras como `İstanbul'daki`. El pipeline de datos aplica normalización NFC, limpieza de HTML, normalización de espacios y deduplicación de texto completo, con un límite de 20.000 caracteres por documento.

El corpus de entrenamiento suma 250.000 documentos y 597.599.158 caracteres distribuidos en siete fuentes: 100.000 documentos de FineWeb-2 (262.428.224 caracteres), 60.000 de Wikipedia (148.274.585), 35.000 de THD Temporal (111.652.652), 15.000 de ForumSohbetleri (33.856.488), 25.000 de AkademikDerlem (31.836.348), 10.000 del corpus jurídico turco (8.853.129) y 5.000 de reseñas de cine (697.732). Se reservaron 1.750 documentos de test (250 por fuente).

## Capacidades

- Tokenización y detokenización de texto en turco con vocabulario de 32.000 tokens.
- Segmentación específica de sufijos turcos con apóstrofo mediante regla de pre-tokenización.
- Normalización NFC y reconstrucción sin pérdida verificada: 2000/2000 documentos en el test antiguo y 1750/1750 en el nuevo.
- Cero tokens desconocidos en los conjuntos de test antiguo y nuevo.
- Compatible con la librería `transformers` mediante `AutoTokenizer.from_pretrained`.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: al no contener pesos, no es un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizer como pieza base para preentrenar o ajustar modelos con vocabulario adaptado al turco, reduciendo el número de tokens por palabra frente a tokenizers multilingües genéricos.
- Evaluación comparativa de tokenizers: aprovechar los tres conjuntos de test (antiguo, nuevo e independiente) y las métricas de fertility publicadas para comparar este tokenizer con alternativas como los tokenizers de mBERT, XLM-R o Llama.
- Preprocesamiento de corpus jurídicos y académicos en turco: la fertility más baja se da en el corpus jurídico (1,4339) y en el académico (1,4901), por lo que es adecuado para pipelines que procesen documentación legal o científica.
- Procesamiento de conversaciones de foro: con fertility de 1,5389 en ForumSohbetleri, el tokenizer resulta eficiente para indexar o analizar hilos de discusión en turco.
- Construcción de datasets tokenizados para investigación: la verificación de ida y vuelta sin pérdida permite tokenizar y reconstruir textos sin degradación, útil para pipelines reproducibles.
- Análisis de reseñas de cine y productos: aunque la fertility en reseñas de cine es la más alta del conjunto (1,8242), el tokenizer sigue siendo utilizable para clasificación o análisis de sentimiento en turco.
- Integración en endpoints compatibles: el repositorio está etiquetado como `endpoints_compatible`, lo que facilita su despliegue en infraestructura de Hugging Face para servicios de tokenización.

## Benchmarks y rendimiento

El autor publica métricas de fertility (tokens por palabra) en tres conjuntos de test:

| Test | Documentos | Fertility |
|---|---:|---:|
| Antiguo (FineWeb-2) | 2.000 | 1,6461 |
| Nuevo (7 fuentes, 250 por fuente) | 1.750 | 1,5781 |
| Fuente independiente (masal, diálogo, reseñas de producto) | 450 | 1,6983 |

Desglose por fuente en el test nuevo:

| Fuente | Fertility |
|---|---:|
| FineWeb-2 | 1,6232 |
| Wikipedia | 1,6921 |
| THD Temporal | 1,6099 |
| Reseñas de cine | 1,8242 |
| ForumSohbetleri | 1,5389 |
| AkademikDerlem | 1,4901 |
| Corpus jurídico turco | 1,4339 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el repositorio no contiene un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizer no requiere GPU y se ejecuta en CPU con memoria mínima (del orden de decenas de MB para el vocabulario y las merges).
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU y en CPU: sí, por la naturaleza del artefacto.
- Opciones de despliegue: librería `transformers` (`AutoTokenizer`), y endpoints compatibles según la etiqueta del repositorio. No aplica vLLM, llama.cpp, Ollama ni TGI, que requieren pesos de modelo.
- Latencia y throughput: no disponibles; dependen del hardware y del volumen de texto a tokenizar.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada sobre otros tokenizers turcos (por ejemplo, los tokenizers de modelos multilingües como mBERT, XLM-R o Llama) en los mismos conjuntos de test. El autor enlaza un repositorio con resultados de 21 tokenizers en tres test, pero los valores concretos de esa comparación no están incluidos en la información disponible.

| Tokenizer | Vocabulario | Idioma principal | Licencia | Datos comparativos |
|---|---|---|---|---|
| beril_karma_250k_v2_32k | 32.000 | Turco | No disponible | Fertility 1,5781 (test nuevo) |
| Alternativas turcas o multilingües | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento; solo tokeniza.
- La licencia no está especificada, por lo que el uso comercial queda en un limbo legal hasta que el autor la defina.
- El entrenamiento se limita al turco; no hay garantía de buen comportamiento en otros idiomas.
- La fertility en reseñas de cine (1,8242) y Wikipedia (1,6921) es peor que en el corpus jurídico (1,4339), lo que indica sesgo hacia dominios formales.
- El conjunto de test independiente excluye coincidencias exactas normalizadas, pero no elimina por completo copias cercanas ni solapamientos entre fuentes del corpus antiguo.
- Los documentos se truncaron a 20.000 caracteres durante el entrenamiento, lo que puede afectar a la segmentación de textos muy largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_250k_v2_32k
- Notebook de entrenamiento v2: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/turkce_bpe_tokenizer_v2_gelistirme.ipynb
- Comparativa de 21 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de entrenamiento: metadata.json (en el repositorio)
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset THD Temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset Turkish Movie Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
- Dataset ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset AkademikDerlem: https://huggingface.co/datasets/turkish-nlp-suite/AkademikDerlem
- Dataset Turkish Law Corpus: https://huggingface.co/datasets/CtnkyaABC/turkish-law-corpus
- Dataset masallar (test independiente): https://huggingface.co/datasets/umutphp/masallar
- Dataset Turkish Dialog (test independiente): https://huggingface.co/datasets/TFLai/Turkish-Dialog-Dataset
- Dataset Turkish Product Reviews (test independiente): https://huggingface.co/datasets/boun-tabilab/Turkish-Product-Reviews
