# berilanadut/beril_wikipedia_50k_128k

## Resumen

`beril_wikipedia_50k_128k` es un tokenizer de tipo Byte-Level BPE entrenado específicamente sobre texto en turco extraído del corpus `wikimedia/wikipedia` (configuración `20231101.tr`). Lo publica el usuario `berilanadut` en Hugging Face bajo el formato estándar de `transformers`, y su propósito es servir como pieza de tokenización para modelos de lenguaje en turco, no como un modelo generativo completo.

El repositorio contiene únicamente los ficheros del tokenizer y metadatos de entrenamiento; no incluye pesos de un modelo de lenguaje. Se entrenó con 50.000 documentos y un vocabulario objetivo de 128.000 tokens, con una frecuencia mínima de merge BPE de 2. Su relevancia radica en que el turco es una lengua aglutinante y morfológicamente rica, donde los tokenizers genéricos multilingües suelen producir una fertilidad alta (muchos tokens por palabra); este tokenizer reporta una fertilidad de 1,5287 tokens por palabra sobre un conjunto de evaluación de 2.000 documentos.

Al tratarse de un artefacto de tokenización, las métricas y comparativas habituales de modelos (MMLU, HumanEval, etc.) no aplican; la evaluación se centra en eficiencia de tokenización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: no contiene pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (vocabulario y merges BPE); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El tokenizer utiliza Byte-Level BPE, una variante de BPE que opera sobre bytes en lugar de caracteres Unicode, lo que evita tokens desconocidos (OOV) y permite representar cualquier secuencia de bytes. El vocabulario objetivo es de 128.000 tokens y la frecuencia mínima de merge BPE se fijó en 2.

Los datos de entrenamiento provienen de `wikimedia/wikipedia`, configuración `20231101.tr`, split `train`, columna `text`, con 50.000 documentos. Durante el entrenamiento se descartaron coincidencias exactas con el texto de test (tras normalizar espacios) para evitar filtración. No se menciona uso de RLHF, DPO ni técnicas de alineación, ya que no es un modelo de lenguaje.

## Capacidades

- Tokenización y detokenización de texto en turco con Byte-Level BPE.
- Manejo de cualquier secuencia de bytes sin tokens desconocidos (gracias al esquema byte-level).
- Integración directa con `transformers` mediante `AutoTokenizer`.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- No genera texto, no razona, no soporta tool calling ni agentes: es exclusivamente un componente de tokenización.
- Capacidad multilingüe: no disponible; está orientado y evaluado solo en turco.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizer como base para preentrenar o afinar modelos desde cero, aprovechando su fertilidad de 1,5287 tokens por palabra para reducir la longitud de las secuencias y el coste computacional.
- Reducción de coste de inferencia en pipelines turcos: al tokenizar con mayor eficiencia que tokenizers multilingües genéricos, se acortan las secuencias de entrada y salida, lo que reduce el consumo de contexto y latencia en modelos desplegados.
- Preprocesamiento de corpus turcos para investigación: tokenizar grandes volúmenes de texto de Wikipedia o similares para análisis de frecuencia, estudios morfológicos o construcción de datasets.
- Evaluación comparativa de tokenizers: el repositorio forma parte de un estudio con 18 tokenizers y resultados comparativos, útil como referencia para decidir qué tokenizer emplear en un proyecto en turco.
- Integración en pipelines de `transformers`: cargar el tokenizer con `AutoTokenizer.from_pretrained` y usarlo en tareas downstream (clasificación, NER, etc.) que requieran tokenización en turco.
- Análisis de eficiencia de tokenización: medir fertilidad, caracteres por token y tokens por cada 1.000 palabras sobre nuevos corpus turcos para validar su idoneidad antes de adoptarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible (no aplica, al no ser un modelo generativo). La evaluación disponible es de eficiencia de tokenización sobre un conjunto de test de 2.000 documentos y 770.088 palabras separadas por espacios, procedente de un experimento previo con FineWeb-2:

| Metrica | Valor |
|---|---:|
| Fertilidad (token/palabra) | 1,5287 |
| Tokens por 1.000 palabras | 1.529 |
| Caracteres por token | 5,01 |

El autor advierte que esta evaluación procede de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midieron copias cercanas.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizer no requiere GPU y se ejecuta en CPU con consumo de memoria mínimo (del orden de megabytes para el vocabulario de 128.000 tokens).
- GPU recomendadas: no aplica.
- Cabe en cualquier máquina, incluida una CPU básica; no necesita GPU de consumo.
- Opciones de despliegue: carga con `transformers` (`AutoTokenizer`); puede integrarse en cualquier framework que use tokenizers de Hugging Face (vLLM, TGI, llama.cpp no aplican directamente porque no hay pesos de modelo, aunque el tokenizer puede acompañar a un modelo que lo use).
- Latencia y throughput: no disponibles; dependen del entorno, pero la tokenización de texto es habitualmente muy rápida en CPU.

## Comparativa con modelos similares

No se dispone de datos de otros tokenizers en la información proporcionada para una comparativa cuantitativa. El autor referencia un repositorio con resultados comparativos de 18 tokenizers (`berilanadut/turkce-bpe-tokenizer-deneyleri`), pero los valores concretos de los alternativos no están incluidos en esta ficha.

| Tokenizer | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beril_wikipedia_50k_128k | no aplica (tokenizer) | no aplica | Fertilidad 1,5287 (test FineWeb-2) | no disponible | Hugging Face |
| Alternativas turcas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento; solo tokeniza.
- Evaluado únicamente en turco; su comportamiento en otros idiomas no está medido.
- La evaluación de fertilidad se hizo sobre un conjunto de FineWeb-2 y el propio autor advierte que no representa otros tipos de texto; no se midieron copias cercanas.
- La licencia no está especificada en la información disponible, lo que impide confirmar condiciones de uso comercial; conviene consultar el repositorio antes de usarlo en producción.
- Sesgos conocidos: no disponibles; al derivar de Wikipedia, el vocabulario puede estar sesgado hacia el registro enciclopédico y no cubrir igual de bien jerga, redes sociales o dominios técnicos.
- Riesgo de alucinación: no aplica (no genera texto).
- El vocabulario de 128.000 tokens es grande; en modelos pequeños puede suponer una fracción elevada de los parámetros en la capa de embeddings.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_wikipedia_50k_128k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/06_beril_wikipedia_50k_32k_64k_128k.ipynb
- Resultados comparativos de 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experiencia: `metadata.json` (en el repositorio)
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
