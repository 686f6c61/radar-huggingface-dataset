# alinawazmahar/sindhi-tokenizer

## Resumen

El sindhi-tokenizer es un tokenizador de subpalabras de código abierto para el idioma sindhi (escritura persoárabe), desarrollado por Ali Nawaz, Muqadas Fareed, Soonh Sadaf y Attaullah Sahito (Universidad Shaikh Ayaz, Shikarpur, Pakistán). Se trata de un modelo SentencePiece con algoritmo Unigram y byte-fallback, entrenado sobre aproximadamente 1,46 millones de frases procedentes de cuatro fuentes, entre ellas Wikipedia y el corpus sindhi-llm-corpus. No es un modelo de lenguaje: no contiene pesos neuronales, sino el vocabulario y el modelo de segmentación necesarios para convertir texto sindhi en tokens e identificadores, y viceversa.

El modelo se publica en cuatro tamanos de vocabulario (32.000, 64.000, 100.000 y 150.000), siendo 64.000 el recomendado por defecto. Su relevancia radica en que los tokenizadores multilingües genéricos segmentan el sindhi de forma muy ineficiente: según la evaluación del proyecto, el 64k logra una fertilidad media de 1,147 tokens por palabra y un 88,6% de palabras retenidas como token único, frente a 1,512/65,4% de XLM-RoBERTa y 2,896/18,2% de Llama 3.2. Esto reduce la longitud efectiva de las secuencias y el coste computacional al integrarlo en un LLM orientado al sindhi.

El proyecto incluye una evaluación comparativa de 18 tokenizadores candidatos (14 líneas base y las 4 variantes propias) sobre cuatro registros textuales, con cinco métricas y sin muestreo. La licencia del modelo es CC BY-SA 4.0, mientras que el código del repositorio GitHub se distribuye bajo MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SentencePiece Unigram (modelo de segmentación de subpalabras, sin pesos neuronales) |
| Parámetros totales | no disponible (no es un modelo neuronal; el tamaño depende del vocabulario) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica (tokenizador) |
| Tipos de cuantización | no aplica |
| Idiomas soportados | sindhi (`sd`), escritura árabe/persoárabe |
| Licencia | CC BY-SA 4.0 (modelo); MIT (código del repositorio GitHub) |
| Formato de pesos | `.model` y `.vocab` de SentencePiece (cargables con `SentencePieceProcessor`) |
| Tamanos de vocabulario | 32.000, 64.000 (por defecto), 100.000, 150.000 |
| Byte fallback | Sí (`byte_fallback=True`), caracteres desconocidos se convierten en tokens `<0xNN>` |
| Cobertura de caracteres | `character_coverage=1.0` |
| Corpus de entrenamiento | ~1,46 millones de frases de cuatro fuentes |
| Librería | `sentencepiece` |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo Unigram de SentencePiece, que modela la probabilidad de cada segmentación y selecciona la más probable según un vocabulario aprendido. Se entrenó con `character_coverage=1.0`, lo que garantiza que las nueve letras específicas del sindhi nunca se descarten del vocabulario, y con `byte_fallback=True`, de modo que cualquier carácter fuera del vocabulario se representa mediante tokens de byte `<0xNN>` en lugar de generar `<unk>`. El corpus de entrenamiento consta de aproximadamente 1,46 millones de frases procedentes de cuatro fuentes, entre ellas el dataset `wikimedia/wikipedia` y `shaikhsalman/sindhi-llm-corpus`.

El proyecto no emplea RLHF ni DPO, al no tratarse de un modelo generativo. La innovación destacable es el diseno específico para una lengua de bajos recursos con escritura persoárabe: la combinación de cobertura total de caracteres, byte-fallback y un vocabulario ajustado al sindhi permite reducir la fertilidad y maximizar la retención de palabras como token único, lo que se traduce en secuencias más cortas para modelos downstream. La evaluación se realizó sobre 18 candidatos y cuatro registros textuales con cinco métricas, sin muestreo.

## Capacidades

- Segmentación de texto sindhi en subpalabras y conversión a identificadores (`encode` con `out_type=str` o `out_type=int`).
- Decodificación de identificadores a texto (`decode`).
- Manejo de caracteres desconocidos mediante byte-fallback, sin emitir tokens `<unk>`.
- Cobertura completa de las nueve letras específicas del sindhi.
- Cuatro tamanos de vocabulario intercambiables según el compromiso entre tamano de la tabla de embeddings y calidad de segmentación.
- Integración directa con la librería `sentencepiece` y con `huggingface_hub` para la descarga de ficheros.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento (no es un modelo generativo).
- Capacidad multilingüe limitada al sindhi; no validado para otras lenguas ni para sindhi en escritura devanagari.

## Casos de uso

- Preprocesamiento para entrenamiento de LLM en sindhi: el tokenizador 64k reduce la longitud de las secuencias gracias a su fertilidad de 1,147 tokens por palabra, lo que disminuye el coste de entrenamiento y permite aprovechar mejor la ventana de contexto del modelo.
- Ampliación del vocabulario de un modelo multilingüe existente: sustituir o complementar el tokenizador original por el sindhi 64k para mejorar la eficiencia en este idioma sin reentrenar desde cero.
- Construcción de pipelines de NLP sindhi: análisis morfológico, etiquetado POS o clasificación de texto que requieran una segmentación coherente con la morfología de la lengua.
- Indexación y búsqueda de documentos en sindhi: la tokenización consistente facilita la construcción de índices invertidos y la recuperación de información sobre corpus sindhi.
- Sistemas de traducción automática: usar el tokenizador como componente de preprocesamiento y postprocesamiento en pares de idiomas con sindhi, reduciendo la fragmentación de palabras.
- Investigación en lenguas de bajos recursos: servir de línea base reproducible para comparar estrategias de tokenización en sindhi, con métricas documentadas (fertilidad, retención de token único, tasa UNK, byte-fallback y pérdida de longitud en round-trip).
- Preparación de corpus para modelos de lenguaje sindhi: normalización y segmentación previas a la tokenización final de un LLM, con garantía de que no se pierden caracteres específicos del alfabeto.

## Benchmarks y rendimiento

| Métrica (media de 4 registros) | Sindhi 64k | XLM-RoBERTa | Llama 3.2 |
|---|---|---|---|
| Fertilidad (tokens por palabra) | 1,147 | 1,512 | 2,896 |
| Palabras retenidas como token único | 88,6% | 65,4% | 18,2% |
| Tasa UNK | 0,000% | no disponible | no disponible |
| Tasa de byte-fallback (64k) | 0,138% de tokens | no disponible | no disponible |
| Pérdida de longitud normalizada en round-trip | 0,0000% | no disponible | no disponible |

Datos adicionales de la model card: en el registro FLORES+, el tokenizador 32k obtiene una fertilidad de 1,233 frente a 1,193 de TinyLlama_Sindhi, siendo la única excepción en la que el 32k no supera a las demás variantes. Los tamanos 64k, 100k y 150k presentan la menor fertilidad y la mayor retención de token único en todos los registros evaluados.

## Requisitos de hardware

- VRAM para inferencia: despreciable; el tokenizador es un fichero de vocabulario y no requiere GPU.
- GPU recomendadas: no aplica; la segmentación se ejecuta en CPU.
- Cabe en cualquier equipo consumer: sí, sin requisitos gráficos.
- Opciones de despliegue: `sentencepiece` (Python), `huggingface_hub` para la descarga de ficheros, y cualquier pipeline de NLP que acepte tokenizadores SentencePiece.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo Unigram en CPU, la latencia por frase es de orden de microsegundos a milisegundos según la longitud.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Fertilidad (media) | Retención token único | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sindhi Tokenizer 64k | SentencePiece Unigram, byte-fallback | 64.000 | 1,147 | 88,6% | CC BY-SA 4.0 | Hugging Face |
| XLM-RoBERTa | SentencePiece BPE multilingüe | 250.000 | 1,512 | 65,4% | MIT | Hugging Face |
| Llama 3.2 | BPE multilingüe | 128.256 | 2,896 | 18,2% | Llama 3.2 Community License | Hugging Face |
| TinyLlama_Sindhi | BPE ajustado a sindhi | no disponible | 1,193 (FLORES+) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni contiene pesos neuronales; solo segmenta y reconstruye texto.
- No validado para reconocimiento de voz ni síntesis de voz.
- No validado para sindhi en escritura devanagari.
- No probado aún dentro de un modelo downstream, por lo que el impacto real en tareas finales está por confirmar.
- La comprobación de round-trip reporta 0,0000% de pérdida de longitud normalizada, pero es una comprobación basada en longitud: puede no detectar sustituciones de igual longitud o reordenamientos de caracteres, por lo que no garantiza identidad carácter a carácter.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial del vocabulario o de modelos que lo incorporen.
- Riesgo de sesgos del corpus de entrenamiento (Wikipedia y corpus sindhi), que puede infrarepresentar determinados registros o variantes dialectales.
- La tasa de byte-fallback del 0,138% implica que una pequena fracción de tokens se representa como bytes, lo que puede afectar ligeramente a la eficiencia en textos con caracteres poco frecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/alinawazmahar/sindhi-tokenizer
- Repositorio GitHub: https://github.com/alinawazcode/sindhi-tokenizer
- Documentación: https://alinawazcode.github.io/sindhi-tokenizer/
- Borrador del manuscrito (no publicado): https://github.com/alinawazcode/sindhi-tokenizer/blob/main/docs/paper.md
- Explicación técnica: https://github.com/alinawazcode/sindhi-tokenizer/blob/main/docs/explainer.md
- Demo interactiva: https://github.com/alinawazcode/sindhi-tokenizer/blob/main/demo/app.py
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset sindhi-llm-corpus: https://huggingface.co/datasets/shaikhsalman/sindhi-llm-corpus
