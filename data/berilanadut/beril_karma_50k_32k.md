# berilanadut/beril_karma_50k_32k

## Resumen
`beril_karma_50k_32k` es un tokenizador Byte-Level BPE entrenado especificamente sobre texto en turco, publicado por el usuario berilanadut en Hugging Face. No es un modelo generativo: el repositorio contiene exclusivamente los ficheros del tokenizador y metadatos de entrenamiento, sin pesos de modelo ni pipeline de inferencia asociado.

Se entrena con 50.000 documentos (25.000 de FineWeb-2 config `tur_Latn` y 25.000 de Wikipedia en turco, dump `20231101.tr`) y un vocabulario objetivo de 32.000 tokens, con frecuencia minima de fusion BPE de 2. Sobre un conjunto de evaluacion de 2.000 documentos y 770.088 palabras separadas por espacios, alcanza una fertility de 1,6871 tokens por palabra y 4,54 caracteres por token, lo que indica una eficiencia de compresion razonable para turco escrito en alfabeto latino.

Su relevancia es practica: el turco es una lengua aglutinante con morfologia rica, donde tokenizadores genericos multilingues suelen fragmentar excesivamente las palabras. Un tokenizador especifico permite reducir el numero de tokens por secuencia, lo que impacta directamente en coste de contexto y velocidad de entrenamiento e inferencia de modelos del lenguaje en turco. Es util para quien vaya a entrenar o hacer fine-tuning de modelos de lenguaje en este idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (sin pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no tiene ventana de contexto) |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizador de `transformers` (vocabulario y merges); no se publican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento
Se trata de un tokenizador Byte-Level BPE, una variante de BPE que opera sobre la representacion en bytes del texto y garantiza cobertura de cualquier secuencia de entrada sin tokens desconocidos. El vocabulario objetivo es de 32.000 tokens, con un minimo de frecuencia de fusion de 2.

Los datos de entrenamiento provienen de dos fuentes: 25.000 documentos de `HuggingFaceFW/fineweb-2` con config `tur_Latn` y split `train`, y 25.000 documentos de `wikimedia/wikipedia` con config `20231101.tr` y split `train`, ambos sobre la columna `text`. Segun la model card, durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en espacios en blanco, una medida para mitigar fugas del conjunto de evaluacion.

La evaluacion se realiza siempre sobre los mismos 2.000 documentos reservados en el primer experimento con FineWeb-2. No se menciona ninguna fase de RLHF, DPO ni entrenamiento adicional de modelo; el repositorio se declara explicitamente limitado al entrenamiento del tokenizador.

## Capacidades
- Segmentacion de texto turco en subunidades BPE con vocabulario de 32.000 tokens.
- Codificacion y decodificacion sin tokens desconocidos gracias al esquema byte-level.
- Eficiencia medida de 1,6871 tokens por palabra y 4,54 caracteres por token sobre el conjunto de evaluacion reservado.
- Compatibilidad con la libreria `transformers` mediante `AutoTokenizer`.
- Uso como componente previo en el entrenamiento o fine-tuning de modelos de lenguaje en turco.
- No dispone de generacion de texto, razonamiento, tool calling, capacidades de agente, vision, audio ni modo de pensamiento: al no incluir pesos de modelo, no ejecuta ninguna tarea cognitiva.

## Casos de uso
- Entrenamiento de modelos de lenguaje en turco desde cero: el tokenizador reduce el numero de tokens por palabra frente a vocabularios multilingues genericos, lo que disminuye la longitud efectiva de las secuencias y el coste computacional por paso de entrenamiento.
- Fine-tuning de modelos base en tareas turcas: al tokenizar consistentemente morfemas y sufijos, mejora la estabilidad de la representacion de palabras aglutinadas en clasificacion, NER o analisis de sentimiento.
- Integracion en pipelines de preprocesamiento NLP: se usa como primera etapa de tokenizacion en procesadores propios que alimentan embeddings o modelos de clasificacion.
- Medicion de eficiencia de tokenizacion: sirve como herramienta de referencia para comparar fertility frente a otros tokenizadores turcos o multilingues en corpus propios.
- Construccion de datasets tokenizados para modelos de contexto largo: al tener 4,54 caracteres por token, se maximiza el contenido textual util empaquetado dentro de un presupuesto fijo de tokens.
- Investigacion sobre morfologia turca: los merges resultantes permiten analizar que subpalabras corresponden a sufijos derivativos y flexivos, y asi estudiar la segmentacion automatica de morfemas.
- Normalizacion de corpus turcos: el esquema byte-level asegura que caracteres especiales (letras como `ğ`, `ş`, `ı`) no provoquen perdida de informacion al pasar por un pipeline de tokenizacion y detokenizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de evaluacion de tokenizacion, no de modelos generativos.

| Metrica | Valor |
|---|---|
| Fertility (token/kelido) | 1,6871 |
| Tokens por 1.000 palabras | 1687 |
| Caracteres por token | 4,54 |
| Conjunto de evaluacion | 2.000 documentos, 770.088 palabras separadas por espacios |
| Vocabulario | 32.000 tokens |
| Documentos de entrenamiento | 50.000 |

## Requisitos de hardware
- VRAM para inferencia: no aplica; un tokenizador no requiere GPU y funciona en CPU con uso de memoria en el orden de megabytes.
- GPU recomendadas: ninguna especifica; el proceso de `tokenize`/`encode` es CPU-bound y trivial para cargas habituales.
- Cabe en cualquier consumer GPU, y tambien en entornos sin GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`). En el repositorio no se documentan ficheros GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI, dado que esos sistemas sirven modelos con pesos.
- Latencia y throughput: no disponibles; no se publican cifras medidas de throughput de tokenizacion.

## Comparativa con modelos similares
La informacion disponible solo menciona una comparativa previa con 18 tokenizadores en el repositorio `berilanadut/turkce-bpe-tokenizer-deneyleri`, aunque los resultados concretos de esa comparacion no aparecen en la informacion disponible.

| Aspecto | beril_karma_50k_32k | Tokenizador generico multilingue de un LLM | Otros tokenizadores del proyecto `turkce-bpe-tokenizer-deneyleri` |
|---|---|---|---|
| Tipo | Byte-level BPE | BPE/SentencePiece multilingue | Byte-level BPE en turco |
| Vocabulario | 32.000 | Tipicamente 32K-150K | Varios (hasta 128K segun los experimentos citados) |
| Idiomas | Turco | Multilingue | Turco |
| Corpus de entrenamiento | 50.000 docs (FineWeb-2 + Wikipedia) | No disponible | No disponible |
| Fertility reportada | 1,6871 | No disponible | No disponible en la informacion recibida |
| Licencia | No disponible | Variable | No disponible |

No se dispone de datos suficientes para comparar numericamente con alternativas concretas publicadas.

## Limitaciones y advertencias
- No contiene pesos de modelo: no puede generar texto ni resolver tareas; solo segmenta texto.
- La evaluacion se hace exclusivamente sobre texto de FineWeb-2, y la propia model card advierte de que el rendimiento en otros generos textuales puede diferir.
- La fertility reportada podria estar afectada por la proximidad entre los datos de evaluacion y el dominio de entrenamiento; la model card indica que las copias cercanas no se midieron de forma separada.
- Licencia no disponible: no se puede verificar si el uso comercial esta permitido, por lo que conviene consultar con el autor antes de integrarlo en produccion.
- Solo soporta turco; el uso con otros idiomas degradara la eficiencia.
- No hay informacion sobre sesgos del vocabulario o sobre el impacto de la tokenizacion en minorias linguisticas o en variantes dialectales del turco.
- Depende de la definicion de "palabra separada por espacios" empleada para calcular la fertility, metrica que puede no alinearse con corpus que usen otra convencion de separacion.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_50k_32k
- Proyecto de experimentos y comparativas: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final de experimentos (Karma 200K y comparativa de 18 tokenizadores): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadata de experimentos: https://huggingface.co/berilanadut/beril_karma_50k_32k/blob/main/metadata.json
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia en turco: https://huggingface.co/datasets/wikimedia/wikipedia
