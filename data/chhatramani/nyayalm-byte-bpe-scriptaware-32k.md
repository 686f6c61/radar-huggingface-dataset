# chhatramani/nyayalm-byte-bpe-scriptaware-32k

## Resumen

`chhatramani/nyayalm-byte-bpe-scriptaware-32k` es un tokenizador independiente de tipo byte-level BPE con vocabulario de 32.000 entradas, desarrollado por Chhatramani Yadav en el contexto del proyecto NyayaLM (Nepal). No contiene pesos de modelo: su única función es convertir texto en identificadores para entrenar o servir modelos de lenguaje centrados en nepalí, inglés y nepalí romanizado.

El repositorio se publica bajo el nombre `scriptaware`, pero la model card aclara que el pre-tokenizador real es el estándar de GPT-2 `ByteLevel(add_prefix_space=False, use_regex=True)`, que puede separar las marcas combinantes del devanagari de sus letras base. El vocabulario incluye los 256 símbolos de byte, 31.741 merges aprendidos y tres tokens de control, sin token desconocido ni marcador automático de inicio de secuencia.

Su relevancia radica en que cubre un hueco poco atendido: la tokenización eficiente de nepalí jurídico y romanizado junto con inglés, con métricas de eficiencia publicadas (4,309 tokens por palabra en nepalí y 1,270 en inglés) y un corpus de entrenamiento trazable de 480.520 filas y 718.271.505 bytes UTF-8 procedente de 17 repositorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con pre-tokenizador GPT-2 (`ByteLevel(add_prefix_space=False, use_regex=True)`) y normalización NFKC previa |
| Parametros totales | No aplica (no contiene pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; la model card indica que el ajuste de 8.192 es metadatos del tokenizador y que la capacidad de contexto la determina el modelo |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepalí (ne), inglés (en) y nepalí romanizado |
| Licencia | no disponible |
| Formato de pesos | No aplica; artefacto de tokenizador cargable con `transformers.AutoTokenizer` |

Detalles del vocabulario: 32.000 entradas compuestas por 256 símbolos de byte, 31.741 merges aprendidos y tres tokens de control. No hay IDs de relleno ni token desconocido.

| ID | Token | Función |
|---:|---|---|
| 0 | `<\|endoftext\|>` | Padding |
| 1 | `<\|im_start\|>` | Inicio de mensaje de chat |
| 2 | `<\|im_end\|>` | Fin de mensaje y EOS |

## Arquitectura y entrenamiento

El tokenizador aplica normalización NFKC antes del pre-tokenizado a nivel de byte y aprende 31.741 merges BPE sobre un corpus de 480.520 filas deduplicadas (718.271.505 bytes UTF-8) procedente de 17 repositorios de Hugging Face. El muestreo se hizo con límites por fuente en orden de fichero, filtrando filas explícitas de validación, excluyendo vistas duplicadas de datasets y mezclando con semilla 42 antes de reservar ejemplos de evaluación. Las etiquetas de idioma provienen de metadatos de la fuente o del subconjunto seleccionado y son aproximadas en texto bilingüe.

La composición del corpus combina texto jurídico nepalí (sentencias del Tribunal Supremo, leyes y regulaciones, diccionario jurídico), corpus general en nepalí y romanizado, y texto en inglés. Las fuentes principales por número de filas son `agentlans/high-quality-english-sentences` (119.678), `himalaya-ai/nepali-tokenizer-corpus` (63.978), `chhatramani/Nepal_Legal_Acts_Regulation_Corpus_Structured` (47.128), `Salesforce/wikitext` (38.360) y `chhatramani/nepali-corpus-200k` (26.610). Los detalles de revisiones, campos, límites, tamaños de split y hashes están en `corpus_stats.json`, y las mediciones exactas y versiones de software en `tokenizer_meta.json`.

La evaluación publicada mide eficiencia de codificación y reconstrucción, no razonamiento jurídico:

| Muestra | Ejemplos | Tokens | Tokens por palabra | Bytes UTF-8 por token | Round trips NFKC |
|---|---:|---:|---:|---:|---:|
| Nepalí | 500 | 107.539 | 4,309 | 3,897 | 500 |
| Inglés | 500 | 24.793 | 1,270 | 4,661 | 500 |
| Nepalí romanizado | 300 | 12.477 | 1,811 | 4,062 | 300 |
| Mixto | 300 | 14.559 | 3,033 | 4,001 | 300 |

Los ejemplos son prefijos de como máximo 400 caracteres de filas reservadas; los mixtos recombinan prefijos de ocho palabras de los conjuntos inglés y nepalí y son dependientes entre sí. La comprobación de fuga no excluye todos los casi duplicados, pasajes compartidos u otros fragmentos del mismo caso.

## Capacidades

- Tokenización de nepalí en escritura devanagari, inglés y nepalí romanizado en un único vocabulario de 32.000 entradas.
- Pre-tokenizado con regex de GPT-2 que puede separar marcas combinantes del devanagari de sus letras base.
- Normalización NFKC previa al pre-tokenizado, con round trip completo en las 1.600 muestras evaluadas; puede alterar grafías Unicode.
- Plantilla de chat con soporte para mensajes de sistema, usuario y asistente mediante los tokens `<|im_start|>` y `<|im_end|>`.
- Token de padding (`<|endoftext|>`, ID 0) y EOS (`<|im_end|>`, ID 2); la codificación simple no añade EOS, por lo que hay que insertar `tok.eos_token_id` entre documentos empaquetados.
- Sin token desconocido: cualquier byte es representable, lo que evita pérdidas en texto fuera de dominio.
- Integración directa con `transformers.AutoTokenizer` y, según los tags del repositorio, con endpoints compatibles.
- No ofrece generación de texto, razonamiento, código, visión ni tool calling: es un artefacto de tokenización, no un modelo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en nepalí e inglés: el tokenizador sirve como pieza base para preentrenar o afinar modelos desde cero sobre corpus mixtos, con ratios publicados de 4,309 tokens por palabra en nepalí y 1,270 en inglés que permiten estimar presupuesto de cómputo y longitud de secuencia.
- Modelos jurídicos nepalíes: al incluir corpus de sentencias del Tribunal Supremo, leyes y diccionario jurídico, el vocabulario cubre terminología legal en devanagari con menos fragmentación, lo que reduce la longitud efectiva de documentos largos.
- Procesamiento de nepalí romanizado: chats, reseñas y QA de comercio electrónico escritos en caracteres latinos se codifican con 1,811 tokens por palabra, útil para sistemas de atención al cliente o análisis de opiniones en ese registro.
- Tokenización de texto bilingüe nepalí-inglés: en documentos mixtos (por ejemplo, contratos o artículos con citas en inglés) el ratio medido es de 3,033 tokens por palabra, adecuado para pipelines de clasificación o extracción sobre corpus legales bilingües.
- Preprocesado de datasets para investigación: el repositorio documenta hashes, revisiones y estadísticas en `corpus_stats.json`, lo que facilita reproducir experimentos y auditar la composición del corpus de entrenamiento.
- Empaquetado de documentos para preentrenamiento: con EOS explícito y token de padding definido, se puede construir un pipeline determinista de secuencias empaquetadas con máscara de pérdida en el padding.
- Evaluación de eficiencia de tokenizadores: las métricas por idioma permiten comparar este vocabulario con otros tokenizadores nepalíes antes de decidir cuál usar en un proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. Las únicas métricas publicadas son de eficiencia de codificación y reconstrucción del tokenizador:

| Muestra | Tokens por palabra | Bytes UTF-8 por token | Round trips NFKC |
|---|---:|---:|---:|
| Nepalí | 4,309 | 3,897 | 500/500 |
| Inglés | 1,270 | 4,661 | 500/500 |
| Nepalí romanizado | 1,811 | 4,062 | 300/300 |
| Mixto | 3,033 | 4,001 | 300/300 |

La model card advierte explícitamente de que estas mediciones no evalúan razonamiento jurídico.

## Requisitos de hardware

- VRAM: no aplica; un tokenizador no requiere GPU y ocupa del orden de unos pocos cientos de kilobytes en disco y memoria.
- GPU recomendadas: ninguna; la carga con `AutoTokenizer.from_pretrained` funciona en CPU.
- GPU de consumo: irrelevante para el tokenizador en sí; el hardware dependerá del modelo que se entrene o sirva con este vocabulario.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles según los tags del repositorio; no se documentan ficheros GGUF ni integración con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizador | Tamaño de vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---:|---|---|---|
| chhatramani/nyayalm-byte-bpe-scriptaware-32k | 32.000 | ne, en, nepalí romanizado | no disponible | Hugging Face, 0 descargas, 0 likes |
| himalaya-ai/nepali-tokenizer-corpus (corpus usado como fuente) | no disponible | nepalí | no disponible | Hugging Face (dataset) |
| Tokenizadores GPT-2 estándar | 50.257 | principalmente inglés | no disponible en esta ficha | Ampliamente disponibles |

No se dispone de datos comparativos de rendimiento frente a otros tokenizadores nepalíes en la información proporcionada. Como referencia estructural, el vocabulario de 32.000 entradas es más pequeño que el de GPT-2 (50.257), lo que reduce el tamaño de la matriz de embeddings del modelo que lo use a cambio de una mayor fragmentación en inglés.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; cualquier expectativa de inferencia generativa es incorrecta.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El nombre del repositorio incluye `scriptaware`, pero el pre-tokenizador real es el estándar de GPT-2; no hay lógica específica de scripts más allá del regex de GPT-2.
- La normalización NFKC puede cambiar grafías Unicode del texto original.
- La codificación simple no añade EOS: hay que insertar `tok.eos_token_id` entre documentos empaquetados y enmascarar el padding en la pérdida.
- Los IDs de token difieren de vocabularios NyayaLM anteriores, por lo que hay que recodificar los datasets antes de entrenar un modelo nuevo.
- El ajuste de longitud de 8.192 es metadatos del tokenizador y no implica capacidad de contexto.
- Las etiquetas de idioma del corpus son aproximadas en texto bilingüe y las fuentes grandes pueden tener sesgo de orden.
- La comprobación de fuga entre entrenamiento y evaluación no excluye casi duplicados ni pasajes compartidos.
- Las métricas publicadas miden eficiencia de codificación, no calidad lingüística ni jurídica.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-32k
- Datasets citados en la model card:
  - https://huggingface.co/datasets/Salesforce/wikitext
  - https://huggingface.co/datasets/agentlans/high-quality-english-sentences
  - https://huggingface.co/datasets/asal10/nepal-supremecourt-judgments-cleaned
  - https://huggingface.co/datasets/chhatramani/Nepal_Legal_Acts_Regulation_Corpus_Structured
  - https://huggingface.co/datasets/chhatramani/NyayaLM_final_pretraning_dataset_medium
  - https://huggingface.co/datasets/chhatramani/nepal-legal-dictionary-pretraining-corpus
  - https://huggingface.co/datasets/chhatramani/nepal_legal_acts_corpus_english
  - https://huggingface.co/datasets/chhatramani/nepal_legal_acts_corpus_nepali
  - https://huggingface.co/datasets/chhatramani/nepali-corpus-200k
  - https://huggingface.co/datasets/chhatramani/nepali-vyakaran-pretraining-corpus
  - https://huggingface.co/datasets/dineshkarki/ecommerce-qa-nepali-roman-sharegpt
  - https://huggingface.co/datasets/gahann/Nepali_law_articles_corpus
  - https://huggingface.co/datasets/himalaya-ai/gpt2-pretrain-corpus
  - https://huggingface.co/datasets/himalaya-ai/nepali-tokenizer-corpus
  - https://huggingface.co/datasets/himalaya-ai/sangraha_nepali
  - https://huggingface.co/datasets/manojbaniya/roman-nepali-alpaca
  - https://huggingface.co/datasets/nabin2004/Wikipedia_Nepali_Articles_Dump_Dataset_Text_corpus
- Ficheros de metadatos en el repositorio: `corpus_stats.json` y `tokenizer_meta.json` (enlaces relativos al repositorio de Hugging Face)
