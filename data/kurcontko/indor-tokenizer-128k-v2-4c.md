# kurcontko/indor-tokenizer-128k-v2.4c

## Resumen

Indor Tokenizer 128K V2.4c es un tokenizador de tipo Unigram desarrollado por el usuario kurcontko bajo licencia Apache 2.0, diseñado específicamente para polaco, inglés y código fuente. Cuenta con un vocabulario de 131 072 entradas y está pensado como componente de preprocesado para modelos de lenguaje que necesiten cubrir esos tres dominios con una tasa de compresión de tokens superior a la de alternativas como Slayer v9.1 128K o la propia versión 64K del mismo tokenizador.

No se trata de un modelo de lenguaje completo, sino de un tokenizador distribuido a través de la librería Transformers como artefacto independiente. Su relevancia radica en la mejora de eficiencia de compresión: según la model card, con pesos iguales por dominio necesita de media un 8,47 % menos de tokens que la variante 64K y un 15,61 % menos que Slayer v9.1 128K sobre un corpus de 1 512 documentos. Esto se traduce directamente en menor coste de inferencia y mayor longitud efectiva de contexto para los modelos que lo adopten.

La versión V2.4c incorpora compatibilidad parcial con la variante 64K (los primeros 65 536 fragmentos conservan ID y pesos) y con Indor 128K V2 (123 882 fragmentos comunes, de los cuales 39 034 mantienen el mismo ID), lo que facilita la migración desde iteraciones anteriores. El tokenizador incluye además un codificador opcional en C para procesado por lotes de alta velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (SentencePiece-style) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | Polaco (pl), inglés (en) y código fuente |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json, tokenizer.model; codificador C opcional compilable (libindor.so) |
| Tamano de vocabulario | 131 072 entradas |
| Tokens especiales | bos=1, eos=0, pad=2 |
| Librería | transformers (compatible con 4.57.6 y 5.17.0) |
| SHA-256 de tokenizer.json | 1aa001e2e8edc335e2503f9c2a146963fa2ed13ea41303a5961262ee320b3ad7 |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo Unigram, un modelo probabilístico de segmentación que selecciona la tokenización de máxima verosimilitud entre las posibles descomposiciones de una cadena. A diferencia de BPE, Unigram parte de un vocabulario grande y lo poda de forma iterativa maximizando la verosimilitud sobre el corpus de entrenamiento, lo que suele producir segmentaciones más estables en lenguas morfológicamente ricas como el polaco.

Según la model card, el corpus de evaluación y ajuste está compuesto por 1 512 documentos: 448 en polaco, 480 en inglés y 584 archivos de código, organizados en 17 bloques. El vocabulario se entrenó con pesos equilibrados entre los tres dominios (un tercio cada uno). El diseño busca preservar la compatibilidad hacia atrás: los primeros 65 536 fragmentos mantienen el ID y los pesos de la versión V2.4c 64K, y 123 882 fragmentos son comunes con Indor 128K V2, de los cuales 39 034 conservan el mismo ID. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de regularización o sampling específicas.

Como innovación destacable, el paquete incluye un codificador en C (`indor_fast.py` con compilación a `libindor.so`) para codificación por lotes de alta velocidad, verificado contra Hugging Face con coincidencia exacta de IDs en 158 968 casos. La compilación se probó en macOS ARM64.

## Capacidades

- Tokenización de texto en polaco e inglés con cobertura explícita de ambos idiomas.
- Tokenización de código fuente, con un 23,62 % de ahorro de tokens frente a Slayer v9.1 128K en el bloque de código evaluado.
- Soporte de tokens especiales (bos, eos, pad) y de la opción `split_special_tokens=True` para tratar secuencias como `<|pad|>` de forma literal en texto crudo.
- Reversibilidad garantizada: `decode(encode(text))` reproduce exactamente el texto de entrada en los ejemplos de la model card.
- Codificación por lotes de alto rendimiento mediante el enlace C opcional (`IndorEncoder.encode_ordinary_batch`).
- Compatibilidad parcial con versiones anteriores (V2.4c 64K e Indor 128K V2) para migración progresiva.
- No incluye capacidades de generación, razonamiento, visión ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Preprocesado de corpus polacos para entrenamiento de modelos de lenguaje: el tokenizador reduce un 12,62 % el número de tokens frente a la variante 64K en documentos polacos, lo que disminuye el coste computacional de entrenamiento y permite secuencias más largas dentro de una misma ventana de contexto.
- Tokenización de repositorios de código en pipelines de análisis estático: con un 20,77 % menos de tokens que Indor V2 128K en el bloque de código, es adecuado para indexar grandes volúmenes de código fuente en sistemas de búsqueda semántica o de detección de duplicados.
- Sistemas de recuperación aumentada (RAG) bilingües polaco-inglés: la compresión equilibrada entre ambos idiomas permite indexar más documentos por unidad de contexto y reducir el coste de las llamadas al modelo generativo subyacente.
- Migración de modelos existentes entrenados con Indor 64K: al conservar los primeros 65 536 fragmentos con el mismo ID y pesos, se puede ampliar la matriz de embeddings y la cabeza de salida a 131 072 filas y entrenar solo las filas nuevas, reduciendo el coste de adaptación.
- Procesado por lotes de alta velocidad en producción: el codificador C (`libindor.so`) permite codificar lotes de textos con rendimiento superior al de la implementación Python de Transformers, útil en servicios de ingesta masiva de documentos.
- Análisis de logs y texto técnico mixto (polaco, inglés y fragmentos de código): el vocabulario cubre los tres dominios con pesos equilibrados, lo que evita la fragmentación excesiva que sufren tokenizadores entrenados solo en lenguaje natural al procesar código embebido.
- Evaluación comparativa de tokenizadores: sirve como referencia para medir la eficiencia de compresión de nuevos tokenizadores sobre un corpus reproducible de 1 512 documentos.

## Benchmarks y rendimiento

La model card proporciona datos de compresión de tokens (no de precisión de tareas, al no ser un modelo generativo). La tabla muestra el porcentaje de tokens ahorrados sobre los mismos 1 512 documentos, con media ponderada a un tercio por dominio:

| Oszczędność względem (ahorro frente a) | Polaco | Inglés | Código | Media |
|---|---:|---:|---:|---:|
| Indor V2.4c 64K | 12,62 % | 8,25 % | 4,55 % | 8,47 % |
| Indor V2 128K | 5,38 % | 5,87 % | 20,77 % | 10,67 % |
| Slayer v9.1 128K | 13,18 % | 10,02 % | 23,62 % | 15,61 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el tokenizador reside en CPU y ocupa unos pocos megabytes en memoria (vocabulario de 131 072 entradas).
- GPU recomendadas: no aplica; la tokenización es una operación de CPU. Puede ejecutarse en cualquier CPU x86-64 o ARM64.
- Cabe en cualquier equipo consumer: sí, sin requisitos de GPU.
- Opciones de despliegue: Transformers (Python), codificador C nativo (`libindor.so`) para integración en pipelines de alto rendimiento, y cualquier runtime que consuma `tokenizer.json` (por ejemplo, tokenizers de Hugging Face).
- Latencia y throughput: no se publican cifras concretas en la información disponible; el codificador C se ofrece precisamente para acelerar la codificación por lotes respecto a la implementación Python.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Ahorro medio vs. este modelo | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Indor 128K V2.4c (este) | 131 072 | pl, en, código | — | Apache 2.0 | Hugging Face |
| Indor 64K V2.4c | 65 536 | pl, en, código | +8,47 % (este modelo usa menos tokens) | Apache 2.0 | Hugging Face |
| Indor 128K V2 | 131 072 (aprox.) | pl, en, código | +10,67 % | no disponible en la información | Hugging Face |
| Slayer v9.1 128K | 131 072 (aprox.) | no disponible | +15,61 % | no disponible en la información | no disponible |

Los porcentajes de la columna "ahorro medio" indican cuántos tokens adicionales necesitaría cada alternativa para representar el mismo corpus, según la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde a instrucciones ni soporta tool calling. Solo tokeniza y detokeniza.
- Cobertura lingüística limitada a polaco, inglés y código; no se garantiza un rendimiento adecuado en castellano, catalán, gallego, euskera u otros idiomas.
- El acceso al repositorio requiere autenticación (`token=True` en `from_pretrained`), según indica la model card.
- Los nuevos IDs del vocabulario 128K deben almacenarse en `uint32` o en un tipo entero más ancho; usar `uint16` provocaría desbordamiento.
- La migración desde un modelo 64K exige ampliar la matriz de embeddings y la cabeza de salida a 131 072 filas y entrenar las filas nuevas; no es una sustitución directa sin reentrenamiento.
- El codificador C solo se ha probado en macOS ARM64 según la model card; su compilación en otras plataformas no está verificada en la información disponible.
- No se documentan sesgos específicos del vocabulario ni tasas de fragmentación para textos fuera de los dominios evaluados.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican garantías ni condiciones adicionales más allá de las de dicha licencia.

## Enlaces

- Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.4c
- Variante 64K: https://huggingface.co/kurcontko/indor-tokenizer-64k-v2.4c
- Licencia Apache 2.0: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.4c/blob/main/LICENSE
