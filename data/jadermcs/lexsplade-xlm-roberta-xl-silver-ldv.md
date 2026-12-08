# jadermcs/lexsplade-xlm-roberta-xl-silver-ldv

## Resumen

LexSPLADE (xlm-roberta-xl, silver, defining vocabulary) es un codificador léxico disperso (sparse encoder) desarrollado por jadermcs que representa el significado de una palabra en contexto mediante un vector disperso restringido al vocabulario definitorio de Longman (LDV, Longman Defining Vocabulary), el conjunto de unas 2.000 palabras con las que el diccionario Longman redacta todas sus definiciones. Dado un enunciado con una palabra marcada, el modelo devuelve un vector cuyas dimensiones no nulas son siempre tokens que deletrean palabras del LDV, de modo que el vector se puede leer como una lista de palabras al estilo de una definición.

El modelo parte de facebook/xlm-roberta-xl (3.500 millones de parámetros) y se afina con LoRA sobre 31.914 pares de palabra en contexto de la misma lema, verificados con LLM (silver) y el conjunto de entrenamiento de MCL-WiC. La restricción del vocabulario de salida a 1.622 tokens de XLM-R (el 0,6 % del vocabulario de 250.000) es la innovación central: reduce el ruido y hace interpretables las representaciones, manteniendo un rendimiento en desambiguación léxica cercano al de modelos sin restricción.

Es relevante para tareas de desambiguación de sentido de palabra (WSD), semántica léxica y recuperación de información léxica, además de como componente interpretable en pipelines de NLP. La licencia es Apache 2.0 y está entrenado únicamente con datos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-XL) con cabeza MLM y pooling de span objetivo; codificador disperso SPLADE |
| Parametros totales | 3.480.498.324 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por `max_seq_length` de XLM-R; el dato concreto no se especifica en la información proporcionada) |
| Tipos de cuantizacion | no disponible (el autor recomienda bf16, ~7 GB) |
| Idiomas soportados | en (inglés; el autor indica explícitamente que no está pensado para otros idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería sentence-transformers; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en facebook/xlm-roberta-xl (3.500 millones de parámetros) con un módulo personalizado (`modeling_lexsplade.py`) que implementa el pooling del span objetivo. La cabeza MLM se aplica únicamente sobre los tokens marcados con las etiquetas `<t>` y `</t>`, se centran los logits por token (z = 2,5: se resta la media y se suma 2,5 veces la desviación típica antes de la ReLU) y se restringe la salida a los 1.622 tokens de XLM-R que deletrean palabras del LDV (de las 2.188 palabras LDV, 1.622 resuelven a tokens completos). Este diseño evita materializar un tensor de logits de `[batch, seq, 250k]`.

El afinado usa LoRA con r = 16 y tasa de aprendizaje 2e-4, con la base en bf16; los embeddings de marcador y la cabeza MLM se entrenan por completo y los adaptadores se fusionan en el checkpoint final. El objetivo combina pérdida AnglE sobre los vectores dispersos de la palabra objetivo, un regularizador SPLADE de FLOPS (1e-3) y un término Barlow Twins sobre la representación densa del span. Se usan 31.914 pares de palabra en contexto de la misma lema (silver verificado con LLM más el conjunto de entrenamiento de MCL-WiC). Las salidas enmascaran tokens especiales, stop words y tokens sin letra ni dígito. Semilla 42 (mejor de tres semillas). El enmascarado de stop words usa una lista en inglés.

## Capacidades

- Codificación dispersa de palabras en contexto: devuelve un vector de 250.000 dimensiones con como máximo 1.622 dimensiones no nulas.
- Desambiguación de sentido de palabra (WSD) mediante similitud coseno entre vectores de la misma palabra en contextos distintos.
- Representación interpretable: cada dimensión no nula corresponde a una palabra del vocabulario definitorio de Longman, legible como una definición.
- Extracción de características (pipeline `feature-extraction`).
- Similitud léxica contextualizada entre ocurrencias de una misma lema.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingües: no (solo inglés).
- Capacidad especial: restricción de vocabulario de salida y pooling de span objetivo con etiquetas think (marcadores `<t>` y `</t>`).

## Casos de uso

- Desambiguación de sentido de palabra en pipelines de NLP: dado un término marcado en una oración, se obtiene un vector disperso que se compara por similitud coseno con el de otra ocurrencia; sirve para asignar sentidos o agrupar acepciones.
- Construcción de diccionarios y glosas automáticas: como cada dimensión es una palabra del LDV, el vector se puede leer como una definición corta, útil para generar glosas o enriquecer recursos léxicos.
- Búsqueda léxica interpretable: indexar solo los 1.622 ids permitidos y usar los vectores dispersos en un motor de recuperación léxica (estilo SPLADE) con bajo coste de almacenamiento.
- Análisis de similitud semántica entre ocurrencias: comparar el uso de una palabra en distintos documentos o corpus para detectar cambios de sentido o acepciones novedosas.
- Evaluación de sistemas de WSD: usar el modelo como referencia o componente en la evaluación de MCL-WiC y conjuntos crosslemma.
- Anotación asistida de corpus léxicos: precomputar vectores para pares de ocurrencias y priorizar candidatos para revisión humana en tareas de anotación de sentidos.
- Investigación en semántica distribucional interpretable: estudiar cómo se distribuyen las dimensiones del LDV para distintas acepciones y contextos.

## Benchmarks y rendimiento

Los datos de evaluación son del autor. AP es la precisión media de la similitud coseno; la exactitud se mide en el mejor umbral de cada partición.

| Conjunto | Exactitud | AP |
|---|---|---|
| MCL-WiC test (en) | 93,10 | 97,75 |
| MCL-WiC dev (en) | 91,70 | 96,39 |
| crosslemma dev | 88,61 | 95,69 |

Sobre tres semillas (42, 43, 44), la misma receta da un AP en MCL-WiC test de 97,10 ± 0,57 (dev 96,39 ± 0,09; crosslemma 95,00 ± 0,60); este checkpoint es el mejor de los tres, por 0,9 sobre los otros dos. Frente a la receta XL sin restricción (97,55 ± 0,35 / 96,70 ± 0,15 / 95,25 ± 0,39), la restricción cuesta 0,45 de AP en test de media. Queda a la altura de un RoBERTa-large sin restricción (97,08 ± 0,13) usando el 0,6 % del vocabulario. Media de dimensiones no nulas por uso en MCL-WiC test: 186 de 1.622.

## Requisitos de hardware

- VRAM estimada: ~7 GB en bf16 para los 3.500 millones de parámetros; en fp32 serían ~14 GB. No se proporcionan datos de cuantización a 8 o 4 bits.
- GPU recomendadas: A100, H100 o GPUs con al menos 8-16 GB de VRAM para bf16; una RTX 4090 (24 GB) es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 (por ejemplo RTX 3070/4060 Ti en adelante), siempre que se use bf16.
- Opciones de despliegue: sentence-transformers con `SparseEncoder` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (es un encoder, no un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MCL-WiC test AP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lexsplade-xlm-roberta-xl-silver-ldv (este) | 3,5 B | no disponible | 97,75 (mejor semilla); 97,10 ± 0,57 en 3 semillas | apache-2.0 | Hugging Face |
| lexsplade-xlm-roberta-xl-silver (sin restricción) | 3,5 B | no disponible | 97,55 ± 0,35 (3 semillas) | no disponible en la información | Hugging Face |
| lexsplade-roberta-large-silver-ldv | no disponible (RoBERTa-large) | no disponible | no disponible | no disponible en la información | Hugging Face |
| lexsplade-bert-large-silver-ldv | no disponible (BERT-large) | no disponible | no disponible | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo con datos en inglés; el enmascarado de stop words usa una lista inglesa y el autor indica que no está pensado para texto no inglés. Para otros idiomas remite a la variante `xllexeme`.
- El marcado con `<t>` y `</t>` debe quedar dentro de `max_seq_length`; si los marcadores se truncan, el pooling recae sobre toda la oración y devuelve un embedding de oración en lugar de uno de palabra.
- Requiere `trust_remote_code=True` por el módulo personalizado de pooling; conviene auditar el código antes de desplegarlo en producción.
- Vectores de 250.000 dimensiones: deben mantenerse dispersos o indexar solo los 1.622 ids permitidos para evitar un consumo de memoria desproporcionado.
- La restricción al LDV cuesta 0,45 de AP en test de media frente a la variante sin restricción, y limita la expresividad del vector a palabras del vocabulario definitorio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la representación puede ser poco informativa en contextos ambiguos o con palabras fuera del LDV.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al derivar de XLM-R y de datos silver verificados con LLM, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base facebook/xlm-roberta-xl.
- Solo 50 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jadermcs/lexsplade-xlm-roberta-xl-silver-ldv
- Modelo base: https://huggingface.co/facebook/xlm-roberta-xl
- Variante sin restricción: https://huggingface.co/jadermcs/lexsplade-xlm-roberta-xl-silver
- Variante multilingüe: https://huggingface.co/jadermcs/lexsplade-xlm-roberta-xl-silver-xllexeme
- Variante RoBERTa-large: https://huggingface.co/jadermcs/lexsplade-roberta-large-silver-ldv
- Variante BERT-large: https://huggingface.co/jadermcs/lexsplade-bert-large-silver-ldv
