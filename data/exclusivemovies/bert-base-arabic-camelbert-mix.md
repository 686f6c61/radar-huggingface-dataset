# ExclusiveMovies/bert-base-arabic-camelbert-mix

## Resumen

`bert-base-arabic-camelbert-mix` es un modelo de lenguaje enmascarado (masked language modeling) basado en la arquitectura BERT y preentrenado por CAMeL-Lab sobre una mezcla de árabe clásico (CA), árabe dialectal (DA) y árabe estándar moderno (MSA). El repositorio aquí descrito es una réplica publicada por el usuario ExclusiveMovies bajo el identificador `ExclusiveMovies/bert-base-arabic-camelbert-mix`, derivada del modelo original `CAMeL-Lab/bert-base-arabic-camelbert-mix` y con una licencia propia denominada `proprietary-exclusive-movies-ltd`.

El modelo resuelve el problema de disponer de representaciones contextuales del árabe que cubran simultáneamente registros formales y dialectales, algo relevante porque la mayoría de los modelos árabes se entrenan solo con MSA o solo con dialecto. Con 109.081.344 parámetros y un vocabulario WordPiece de 30.000 tokens, está pensado principalmente para fine-tuning en tareas como NER, etiquetado morfosintáctico (POS), análisis de sentimiento, identificación de dialecto o clasificación de poesía, así como para fill-mask directo.

Su relevancia actual es limitada pero concreta: es un encoder ligero y multiformato (PyTorch, TensorFlow y JAX, con pesos safetensors) que se puede ejecutar en GPU de consumo y sirve como base para tareas discriminativas en árabe donde no se necesita un modelo generativo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), configuración base |
| Parametros totales | 109.081.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en el 90 % de los pasos de preentrenamiento y 512 tokens en el 10 % restante; la longitud máxima soportada por BERT base es 512 tokens |
| Tipos de cuantizacion | no disponible en la información proporcionada; al ser un modelo de 109 M de parámetros es convertible a FP16, INT8 e INT4 mediante herramientas estándar (no confirmado por el autor) |
| Idiomas soportados | árabe (`ar`), en sus variantes árabe clásico, árabe estándar moderno y dialectos (egipcio, del Golfo y levantino) |
| Licencia | `proprietary-exclusive-movies-ltd` (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | safetensors, además de pesos PyTorch, TensorFlow y JAX según las etiquetas del repositorio; tamaño del repo 1,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT original de Google: encoder transformer bidireccional con atención completa y máscara de lenguaje enmascarado más predicción de frase siguiente como objetivos de preentrenamiento. El preentrenamiento se realizó con la implementación original de BERT, siguiendo sus hiperparámetros salvo indicación contraria, sobre una única TPU en la nube `v3-8` durante un millón de pasos. Los primeros 90.000 pasos usaron un tamaño de lote de 1.024 y el resto, un lote de 256; el 90 % de los pasos empleó secuencias de 128 tokens y el 10 % restante, de 512. Se aplicó whole word masking con factor de duplicación 10.

Los datos de entrenamiento suman 167 GB y 17.300 millones de palabras, combinando MSA (Arabic Gigaword quinta edición, corpus Abu El-Khair, corpus OSIAN, Wikipedia árabe y la versión sin mezclar de OSCAR), DA (colección de datos dialectales descrita en el paper) y CA (OpenITI versión 2020.1.2). El preprocesado elimina caracteres inválidos, normaliza espacios en blanco, descarta líneas sin caracteres árabes y elimina diacríticos y kashida con CAMeL Tools; después segmenta en frases con un segmentador heurístico. El tokenizador WordPiece se entrenó sobre todo el conjunto con vocabulario de 30.000 tokens, sin pasar a minúsculas ni eliminar acentos. El model card no documenta fases de RLHF, DPO ni ajuste por instrucciones, algo esperable en un encoder MLM.

## Capacidades

- Relleno de máscaras (fill-mask) en árabe: predice el token enmascarado en una frase con puntuaciones de probabilidad, como se muestra en el ejemplo del model card con la frase `الهدف من الحياة هو [MASK] .`.
- Extracción de características contextuales (embeddings de token y de secuencia) mediante `AutoModel` en PyTorch o `TFAutoModel` en TensorFlow.
- Clasificación de secuencias y etiquetado de tokens tras fine-tuning: NER, POS tagging, análisis de sentimiento, identificación de dialecto y clasificación de poesía, según los usos previstos declarados por el autor.
- Cobertura multirregistro del árabe: clásico, estándar moderno y dialectos egipcio, del Golfo y levantino.
- Soporte de tool calling / function calling: no disponible; no es una capacidad de un modelo MLM.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no está entrenado para generación libre ni para razonamiento encadenado.
- Capacidades especiales como modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reconocimiento de entidades nombradas (NER) en textos árabes: se afina la cabeza de clasificación de tokens sobre el encoder para extraer personas, organizaciones y lugares; el preentrenamiento mixto CA/DA/MSA ayuda a que rinda tanto en noticias en MSA como en publicaciones dialectales.
- Etiquetado morfosintáctico (POS tagging): se usa como encoder base con una capa lineal por token; la tokenización WordPiece sin normalizar acentos ni mayúsculas (el árabe no tiene mayúsculas) conserva información morfológica relevante.
- Identificación de dialecto árabe: se añade una cabeza de clasificación de secuencia para distinguir egipcio, del Golfo, levantino, MSA y clásico; el corpus mixto de 17.300 millones de palabras da al modelo exposición a las cinco variantes.
- Análisis de sentimiento en redes sociales: se afina sobre tuits o comentarios dialectales; el modelo está expuesto a DA y no solo a MSA, lo que reduce la degradación habitual al procesar texto informal.
- Clasificación y filtrado de poesía árabe clásica: con datos de OpenITI en el preentrenamiento, el encoder capta vocabulario clásico y se puede afinar para clasificar género, métrica o autoría.
- Búsqueda semántica y deduplicación documental: se extraen embeddings de secuencia (`[CLS]` o pooling medio) para indexar y recuperar documentos árabes; su tamaño de 109 M de parámetros permite generar embeddings en CPU o en una GPU de consumo a bajo coste.
- Fill-mask como utilidad de anotación asistida: para sugerir términos faltantes en transcripciones o para validar hipótesis léxicas en corpus históricos, usando el pipeline `fill-mask` con la etiqueta `[MASK]`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 los pesos ocupan aproximadamente 0,44 GB (109 M de parámetros × 4 bytes) más activaciones; en FP16, unos 0,22 GB; cuantizado a INT8, unos 0,11 GB. El tamaño total del repositorio (1,7 GB) incluye los pesos en varios formatos, pero la inferencia solo carga uno.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre, por ejemplo RTX 3060, RTX 4060 o RTX 4090; en entornos de servidor, A100 o H100 funcionan pero están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna y también en CPU, dado que el modelo tiene 109 M de parámetros y la longitud de secuencia habitual es 128-512 tokens.
- Opciones de despliegue: `transformers` (PyTorch, TensorFlow o JAX) mediante `pipeline('fill-mask')` o `AutoModel`; es compatible con endpoints del Hub según la etiqueta `endpoints_compatible`. No hay evidencia en la información proporcionada de pesos GGUF para llama.cpp u Ollama, ni de configuración específica para vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ExclusiveMovies/bert-base-arabic-camelbert-mix` (esta ficha) | 109.081.344 | 512 tokens (preentrenado con 128/512) | `proprietary-exclusive-movies-ltd` | Hugging Face |
| `CAMeL-Lab/bert-base-arabic-camelbert-mix` (original) | no disponible en la ficha, pero misma arquitectura BERT base | 512 tokens | según el repositorio original de CAMeL-Lab (no disponible en la información proporcionada) | Hugging Face |
| `CAMeL-Lab/bert-base-arabic-camelbert-msa` | mismo tamaño base; 12.600 millones de palabras MSA | 512 tokens | no disponible | Hugging Face |
| `CAMeL-Lab/bert-base-arabic-camelbert-da` | mismo tamaño base; 5.800 millones de palabras dialectales | 512 tokens | no disponible | Hugging Face |

La diferencia principal entre esta réplica y el modelo original es la licencia (`proprietary-exclusive-movies-ltd` frente a la condición de `other` del repositorio de CAMeL-Lab) y el mantenimiento del repositorio por un usuario distinto; los datos de entrenamiento publicados corresponden al modelo original de CAMeL-Lab.

## Limitaciones y advertencias

- Sesgos: el modelo se preentrenó con corpus árabes heterogéneos (noticias, Wikipedia, OSCAR, OpenITI) cuyos sesgos demográficos, políticos y religiosos pueden reflejarse en los embeddings; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: al ser un encoder MLM, no genera texto libre, pero las predicciones de fill-mask pueden ser incorrectas o culturalmente sesgadas; las puntuaciones del ejemplo son bajas (la predicción principal alcanza 0,108 de probabilidad).
- Limitación de contexto: 512 tokens como máximo; el preentrenamiento usó secuencias de 128 tokens en el 90 % de los pasos, por lo que el rendimiento en secuencias largas puede ser inferior.
- Idiomas: solo árabe. No se documenta soporte de otros idiomas y el modelo no está entrenado para código ni para texto en alfabetos no árabes.
- Licencia: la licencia `proprietary-exclusive-movies-ltd` no es de código abierto y no viene acompañada de un texto de licencia en la información proporcionada; antes de un uso comercial hay que verificar las condiciones del repositorio y del modelo original de CAMeL-Lab, porque el preentrenamiento y los datos provienen de ese proyecto.
- Restricciones de corpus: incluye datos del LDC (Arabic Gigaword, quinta edición), que tienen condiciones de uso propias; la redistribución y el uso comercial pueden estar sujetos a esas restricciones incluso si los pesos se distribuyen con otra licencia.
- Producción: es una réplica publicada por un usuario externo (`ExclusiveMovies`) con 131 descargas y 0 likes; no hay garantía de mantenimiento ni de integridad de pesos frente al repositorio original. Para producción conviene validar contra `CAMeL-Lab/bert-base-arabic-camelbert-mix`.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/bert-base-arabic-camelbert-mix
- Modelo original: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper: https://arxiv.org/abs/2103.06678
- Repositorio de fine-tuning: https://github.com/CAMeL-Lab/CAMeLBERT
- Implementación original de BERT: https://github.com/google-research/bert
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Tokenizers de Hugging Face: https://github.com/huggingface/tokenizers
- Arabic Gigaword, quinta edición: https://catalog.ldc.upenn.edu/LDC2011T11
- Corpus Abu El-Khair: http://www.abuelkhair.net/index.php/en/arabic/abu-el-khair-corpus
- Corpus OSIAN: https://vlo.clarin.eu/search?1&q=osian
- Wikipedia árabe: https://archive.org/details/arwiki-20190201
- OSCAR corpus: https://oscar-corpus.com/
- OpenITI (versión 2020.1.2): https://zenodo.org/record/3891466
