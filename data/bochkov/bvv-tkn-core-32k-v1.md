# Bochkov/BVV-TKN-Core-32K-v1

## Resumen

BVV-TKN-Core-32K-v1 es un artefacto de tokenizador desarrollado por el usuario Bochkov, publicado en Hugging Face y etiquetado como investigación y uso educativo. No se trata de un modelo de lenguaje: el repositorio contiene únicamente un `tokenizer.json` sin pesos neuronales, sin checkpoint y sin necesidad de GPU para su ejecución. Su vocabulario ordinario tiene 32.512 entradas, con 32.256 merges BPE binarios y el alfabeto completo de 256 bytes individuales.

El tokenizador se construye a partir de la intersección estricta de trece vocabularios de bytes canónicos extraídos de tokenizadores publicados previamente (entre ellos los de Kimi-K3.1-Pro, DeepSeek-V4-Pro, LongCat-2.5, Ergo y Mistral-Large-4-1T-A52B), complementada con prerrequisitos de construcción UTF-8. No se empleó ningún corpus de texto adicional para entrenamiento directo de frecuencias de pares, lo que lo convierte en un caso de síntesis de vocabulario "corpus-free" más que en un tokenizador entrenado de forma convencional.

Su relevancia es metodológica: sirve como referencia estructural para estudiar composición de vocabularios multilingües, segmentación a nivel de byte/UTF-8 y evaluación intrínseca de eficiencia de representación. Los datos publicados en la model card muestran una macro BPT de 3,03 sobre ruso, inglés y chino, y de 2,16 en una evaluación adicional de 40 idiomas, sin fallos de reconstrucción exacta en 9.919 documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de rango dinámico (byte-level, algoritmo dynamic-rank) |
| Parametros totales | No aplica: el artefacto no contiene pesos neuronales |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: no es un modelo de lenguaje. El nombre "32K" se refiere al tamaño del vocabulario (32.512 tokens ordinarios), no a un contexto |
| Tipos de cuantizacion | No disponible (sin pesos que cuantizar) |
| Idiomas soportados | Multilingüe por diseño byte-level; evaluación publicada en 40 idiomas |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (librería `tokenizers` de Hugging Face) |

Propiedades adicionales declaradas en la model card: versión de release 1.0, vocabulario ordinario de 32.512 entradas, 32.256 merges BPE binarios, alfabeto inicial de bytes de 256 entradas, 0 tokens especiales registrados (sin BOS, EOS, PAD ni tokens de chat), normalización identidad, pre-tokenización por regex deshabilitada y sin entrenamiento adicional por frecuencias.

## Arquitectura y entrenamiento

El tokenizador sigue un esquema byte-level: parte del alfabeto completo de 256 bytes individuales y aplica 32.256 operaciones de merge BPE binarias según un ranking dinámico, sin fase previa de normalización ni segmentación por expresiones regulares. La construcción no se apoya en un corpus de texto para contar frecuencias de pares; en su lugar, el pipeline de investigación extrae vocabularios de bytes canónicos de trece tokenizadores publicados, calcula su intersección estricta, recupera prerrequisitos de construcción UTF-8 y ensambla el vocabulario con un presupuesto fijo. Las variantes ejecutables de BPE emplean además evidencia de ranking normalizada de las fuentes y construcción de merges con dependencias ordenadas.

La validación cubre 9.919 documentos de Wikipedia (1.437 en la evaluación principal de ruso, inglés y chino; 8.482 adicionales repartidos en 40 ediciones lingüísticas), con resultados publicados en `evaluation.json`. No hay datos disponibles sobre RLHF, DPO ni ningún proceso de alineación, dado que no existe modelo entrenado.

## Capacidades

- Segmentación BPE byte-level sin dependencias de PyTorch, GPU ni checkpoint remoto; basta el paquete `tokenizers` y `huggingface_hub`.
- Codificación y decodificación con reconstrucción exacta verificada: 0 fallos en 9.919 documentos.
- Cobertura multilingüe intrínseca: evaluación en 40 idiomas con escrituras latina, cirílica, árabe, índica, de Asia oriental y otras.
- Soporte de reconstrucción byte a byte de texto UTF-8 completo, incluidos emojis y secuencias combinadas (la model card incluye un ejemplo con texto en inglés, ruso y chino y un emoji de familia).
- Métrica intrínseca publicada: macro BPT de 3,03 en ruso/inglés/chino (ruso 3,08; inglés 3,66; chino 2,55) y macro BPT de 2,16 en el conjunto de 40 idiomas.
- Verificación estructural: 256/256 bytes individuales presentes, 32.004 entradas UTF-8 válidas de forma autónoma y 508 entradas UTF-8 incompletas.
- Soporte de tool calling: no disponible (no procede en un tokenizador).
- Soporte de agentes y razonamiento multi-paso: no disponible (no procede).
- Capacidad de texto, razonamiento, código, matemáticas, visión o audio: no disponible (el artefacto no genera texto).

## Casos de uso

- Evaluación intrínseca comparada de tokenizadores multilingües: usar el artefacto como línea base frente a tokenizadores BPE convencionales midiendo BPT sobre corpus propios, ya que la model card documenta la metodología exacta (bytes UTF-8 frente a tokens) y proporciona `evaluation.json` con desglose por idioma.
- Investigación sobre composición de vocabularios: cuantificar cómo afecta la intersección de trece vocabularios publicados a la cobertura byte a byte y a la eficiencia de representación en distintos sistemas de escritura, análisis habilitado por el registro de 256/256 bytes y las entradas parciales UTF-8.
- Experimentos de segmentación a nivel de byte y UTF-8: estudiar cuándo un merge BPE genera secuencias UTF-8 incompletas (508 entradas del vocabulario) y cómo eso afecta a la reconstrucción en corpus con emojis o caracteres combinados.
- Formación de tokenizadores con embeddings inicializados desde cero: el artefacto sirve como punto de partida para entrenar un modelo pequeño (por ejemplo, en experimentos docentes de lenguajes del modelo) siempre que las matrices de embeddings se inicialicen o adapten explícitamente, como advierte la model card.
- Material docente sobre tokenización: servir como ejemplo reproducible de pipeline de construcción sin corpus, con código de inicio en la model card que demuestra codificación y decodificación con aserción de identidad exacta.
- Auditoría de artefactos y cadenas de procedencia: verificar los hashes de commit de los trece tokenizadores fuente listados en la model card para reproducir o criticar la construcción del vocabulario en contextos académicos.

## Benchmarks y rendimiento

Evaluación intrínseca sobre Wikipedia (snapshot de noviembre de 2023), reconstruida directamente a partir de corpus locales congelados durante la preparación del release.

**Evaluación principal (ruso, inglés y chino):**

| Idioma | Bytes por token |
|---|---:|
| Ruso | 3,080046 |
| Inglés | 3,659907 |
| Chino | 2,550920 |
| **Macro BPT** | **3,030557** |

| Métrica | Valor |
|---|---:|
| Documentos | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens | 2.078.862 |
| Fallos de reconstrucción exacta | 0 |

**Evaluación multilingüe adicional:**

| Métrica | Valor |
|---|---:|
| Idiomas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 20.159.963 |
| Macro BPT | 2,157875 |
| Mediana de BPT por idioma | 2,388228 |
| Percentil 10 de BPT | 1,656336 |
| Fallos de reconstrucción exacta | 0 |

**Verificación estructural:**

| Comprobación | Resultado |
|---|---:|
| Alfabeto de bytes completo | 256/256 |
| Entradas UTF-8 válidas de forma autónoma | 32.004 |
| Entradas UTF-8 incompletas | 508 |
| Documentos verificados (total) | 9.919 |
| Fallos de reconstrucción exacta | 0 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) porque el artefacto no incluye modelo neuronal. La model card indica explícitamente que las mediciones concernen la eficiencia intrínseca de representación y no establecen calidad de modelos downstream ni rendimiento de inferencia. La macro BPT se define como la recíproca de la media aritmética de los recuentos de tokens por idioma divididos por sus bytes UTF-8 de entrada correspondientes; una BPT mayor indica secuencias más cortas para una cantidad fija de bytes.

## Requisitos de hardware

- VRAM para inferencia: 0 (no requiere GPU; la model card indica "GPU required: No").
- GPU recomendadas: ninguna; la ejecución es estrictamente CPU. El código de la model card solo necesita `tokenizers` y `huggingface_hub`.
- Cabe en cualquier equipo consumer: sí, en ordenadores portátiles y máquinas sin acelerador.
- Opciones de despliegue: el artefacto se carga con la librería `tokenizers` de Hugging Face mediante `Tokenizer.from_file` o `hf_hub_download`. No hay opciones nativas de vLLM, llama.cpp, Ollama o TGI para este artefacto, ya que no es un modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card no publica tiempos de codificación ni de decodificación; la mayor parte del trabajo rondaría describimientos de 20 millones de tokens sobre 43 MB de texto durante la evaluación, pero no se cifran velocidades.

## Comparativa con modelos similares

| Artefacto | Tipo | Vocabulario | Idiomas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| BVV-TKN-Core-32K-v1 | Tokenizador BPE byte-level | 32.512 ordinarios + 256 bytes | 40 evaluados | No disponible | No aplica | Hugging Face |
| Tokenizadores de Kimi-K3.1-Pro | Tokenizador de modelo LLM | No disponible | No disponible | No disponible | No disponible | Hugging Face (fuente de vocabulario) |
| Tokenizadores de DeepSeek-V4-Pro | Tokenizador de modelo LLM | No disponible | No disponible | No disponible | No disponible | Hugging Face (fuente de vocabulario) |
| Tokenizadores de LongCat-2.5 | Tokenizador de modelo LLM | No disponible | No disponible | No disponible | No disponible | Hugging Face (fuente de vocabulario) |

La comparativa con alternativas reales de la misma categoría (tokenizadores BPE multilingües de código abierto con vocabulario de ~32K, como los empleados por Llama, Mistral o Qwen) no está disponible en la información proporcionada: la model card no publica cifras comparativas frente a esos artefactos. Las filas de la tabla anterior figuran como fuentes de vocabulario y no como términos de comparación de rendimiento.

## Limitaciones y advertencias

- No se proporciona ningún modelo neuronal preentrenado: el repositorio contiene solo un artefacto de tokenizador.
- Los IDs de los tokens no son directamente compatibles con las matrices de embeddings de los modelos fuente: haría falta re-asignar o adaptar explícitamente los embeddings antes de aprovechar el vocabulario en un entrenamiento.
- No hay tokens especiales registrados: no existen BOS, EOS, PAD ni símbolos de control de chat en este release de tokens ordinarios, y no se incluye plantilla de conversación.
- Rendimiento medido únicamente en Wikipedia: el comportamiento en otros dominios (código, conversación, documentos técnicos, corpus legales) requiere evaluación independiente.
- No se reclama calidad de modelo downstream: mejor compresión intrínseca no implica necesariamente mejor rendimiento del modelo entrenado sobre ese vocabulario, como advierte explícitamente la model card.
- Las pruebas adicionales reutilizan los documentos originales de evaluación y no constituyen conjuntos de prueba independientes nuevos.
- Los datos de licencia no están disponibles, por lo que el uso comercial queda sin cobertura legal clara hasta que el autor la declare.
- Sesgos conocidos: no disponibles en la información proporcionada; no obstante, al derivar de la intersección de trece vocabularios ajenos, cualquier sesgo de composición proviene de esas fuentes.
- Riesgo de alucinación: no aplica en el sentido habitual (el artefacto no genera texto), pero las secuencias que produce dependen de los merges BPE, y las 508 entradas UTF-8 incompletas pueden complicar la reconstrucción en modelos que usen el vocabulario sin las debidas precauciones.
- La documentación del repositorio incluye un identificador de arXiv (2612.48750) en las etiquetas de la ficha de Hugging Face, pero no está enlazado a un artículo en la model card: su disponibilidad y contenido no se han verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Core-32K-v1
- Dataset de evaluación (Wikimedia Wikipedia, snapshot de noviembre de 2023): https://huggingface.co/datasets/wikimedia/wikipedia
- Tokenizador fuente Kimi-K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- Tokenizador fuente DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/tree/b5968e9190ef611bbf34a7229255be88a0e937c1
- Tokenizador fuente LongCat-2.5: https://huggingface.co/meituan-longcat/LongCat-2.5/tree/60032d966e6369b822f0e61d2eff01368d38b111
- Tokenizador fuente Ergo: https://huggingface.co/Amazon-FMR/Ergo/tree/6c3135eb42c8ef2ae46eb693e1a503f57432ff26
- Tokenizador fuente Mistral-Large-4-1T-A52B: enlace truncado en la información proporcionada, no disponible
- Otras fuentes citadas en la model card: no disponibles (listado incompleto en la información proporcionada)
- Documentación de la librería `tokenizers` de Hugging Face: no disponible en la información proporcionada
- Paper asociado (identificador 2612.48750 mencionado en las etiquetas): no disponible enlace verificado
