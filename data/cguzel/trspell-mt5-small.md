# cguzel/trspell-mt5-small

## Resumen

trspell-mt5-small es un modelo de corrección ortográfica en turco desarrollado por Ceren Güzel Turhan (cguzel) y publicado junto al artículo *Leveraging Large Language Models for Spelling Correction in Turkish* (PeerJ Computer Science, 2025). Se trata de un fine-tuning de google/mt5-small sobre el corpus NoisyWikiTr, un conjunto de frases de Wikipedia en turco con errores sintéticos inyectados. El modelo recibe una frase con faltas de ortografía y devuelve la frase corregida mediante generación seq2seq.

Arquitectura encoder-decoder de tipo T5 multilingüe con 8 capas en encoder y 8 en decoder, dimensión de modelo 512 y aproximadamente 300 millones de parámetros, la mayor parte concentrados en el vocabulario SentencePiece multilingüe de 250 000 tokens. La ventana de entrada práctica es de 256 tokens, suficiente para procesar frases individuales pero no párrafos completos.

Su relevancia es acotada y muy específica: cubre una tarea de normalización lingüística para turco, un idioma con relativamente pocos recursos especializados en corrección ortográfica, y lo hace con un modelo pequeño (300 M) que puede ejecutarse en hardware modesto. No es un modelo de propósito general ni compite en razonamiento, código o matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5), 8 capas encoder + 8 capas decoder, d_model 512 |
| Parametros totales | 300.176.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar vía transformers/bitsandbytes o conversión a GGUF, no documentada por el autor) |
| Idiomas soportados | turco (tr); el tokenizador base mT5 cubre 101 idiomas, pero el fine-tuning es solo turco |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/mt5-small, un T5 multilingüe preentrenado sobre mC4 (101 idiomas, incluido el turco). La arquitectura es encoder-decoder estándar con atención completa, sin innovaciones como atención lineal, decodificación especulativa o mezcla de expertos. El tokenizador SentencePiece multilingüe cubre todas las letras turcas (ı, ğ, ş, ç, ö, ü, İ), lo que evita problemas de fragmentación en caracteres específicos del idioma.

El fine-tuning se realizó sobre el split de entrenamiento de NoisyWikiTr: 687 000 frases de Wikipedia en turco con aproximadamente un 10 % de tokens corrompidos mediante eliminación, inserción, transposición, sustitución, errores vocálicos, faltas comunes y divisiones de palabra. La validación usó el split de validación (85 000 frases). No se documenta en la información disponible el uso de RLHF, DPO ni objetivos de entrenamiento adicionales más allá del cross-entropy seq2seq estándar. El preprocesado de entrada exige minúsculas con reglas turcas (I → ı, İ → i) y eliminación de dígitos, puntuación y apóstrofos.

## Capacidades

- Corrección ortográfica de frases en turco: recibe texto con errores y genera la versión corregida.
- Manejo de errores de eliminación, inserción, transposición, sustitución, vocálicos, faltas comunes y divisiones de palabra.
- Generación seq2seq con búsqueda por haz (el ejemplo de la model card usa num_beams=5).
- Procesamiento de frases de hasta 256 tokens.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüe solo a nivel de tokenizador; el comportamiento entrenado es exclusivamente turco.
- No corrige gramática, solo ortografía.

## Casos de uso

- Normalización previa a pipelines de NLP en turco: limpiar texto de entrada (reseñas, tuits, comentarios) antes de pasarlo a un clasificador o a un modelo de embeddings, reduciendo el ruido ortográfico que degrada las métricas.
- Preprocesado de corpus para entrenamiento: corregir de forma automática grandes volúmenes de texto turco recopilado de la web antes de usarlo en el preentrenamiento o fine-tuning de otros modelos.
- Corrección en editores y correctores ortográficos: integrar el modelo como servicio de backend que recibe una frase y devuelve la versión corregida, con latencia baja al ser un modelo de 300 M.
- Limpieza de datos de atención al cliente: normalizar transcripciones de chat o correos en turco para facilitar el análisis de sentimiento o la extracción de entidades.
- Enriquecimiento de datasets de investigación: generar pares ruido-limpio para estudiar robustez ortográfica de otros modelos en turco.
- Filtrado de calidad en motores de búsqueda o índices documentales: corregir consultas de usuario antes de la búsqueda para mejorar la coincidencia con documentos bien escritos.
- Moderación de contenido: normalizar mensajes antes de aplicar clasificadores de toxicidad, evitando que errores ortográficos evadan los filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 5 del artículo (PeerJ Computer Science 11:e2889) para los resultados en el test set de NoisyWikiTr con ruido uniforme y realista, pero no reproduce las cifras. El autor indica que, en el artículo, el modelo trspell-t5-efficient-small obtiene la mejor corrección de palabras con ruido realista, sin detallar el rendimiento comparativo de trspell-mt5-small.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB de pesos; en fp16 alrededor de 0,6 GB; en int8 en torno a 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU consumer e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), vLLM, TGI, llama.cpp/Ollama previa conversión a GGUF (no documentada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (300 M) y la generación con haz de 5, se espera latencia de decenas de milisegundos por frase en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cguzel/trspell-mt5-small | 300 M | 256 tokens | Corrección ortográfica turca | apache-2.0 | Hugging Face |
| cguzel/trspell-t5-efficient-small | no disponible | no disponible | Corrección ortográfica turca | no disponible | Hugging Face |
| google/mt5-small (base) | 300 M | 512 tokens | Generación multilingüe general | apache-2.0 | Hugging Face |
| google/mt5-base (base) | 580 M | 512 tokens | Generación multilingüe general | apache-2.0 | Hugging Face |

El autor indica que trspell-t5-efficient-small obtiene mejores resultados en corrección de palabras con ruido realista, por lo que es la alternativa directa dentro del mismo proyecto. Los modelos mT5 base no están especializados en corrección ortográfica y requerirían fine-tuning para esta tarea.

## Limitaciones y advertencias

- Entrenado y evaluado con errores sintéticos; el rendimiento con erratas reales puede diferir del reportado.
- Solo corrige ortografía, no gramática ni estilo.
- Entradas largas se truncan a 256 tokens; es necesario dividir textos largos en frases.
- Requiere un preprocesado específico (minúsculas con reglas turcas, sin dígitos, puntuación ni apóstrofos); usarlo con texto sin normalizar puede degradar la salida.
- Riesgo de alucinación: al ser un modelo generativo seq2seq, puede introducir cambios no solicitados o alterar palabras correctas, especialmente fuera de la distribución de entrenamiento.
- Sesgos heredados del corpus Wikipedia en turco y del preentrenamiento mC4, que pueden reflejar desequilibrios temáticos o de registro.
- Licencia apache-2.0 permite uso comercial, pero no hay garantías del autor sobre idoneidad en producción.
- No apto para tareas de razonamiento, código, matemáticas ni diálogo general.
- El modelo tiene 0 likes y 561 descargas en el momento de la consulta, lo que sugiere validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguzel/trspell-mt5-small
- Artículo: https://doi.org/10.7717/peerj-cs.2889
- Código: https://github.com/cgturhan/trspell
- Dataset NoisyWikiTr: https://huggingface.co/datasets/cguzel/NoisyWikiTr
- Modelo base: https://huggingface.co/google/mt5-small
- Modelo alternativo del mismo autor: https://huggingface.co/cguzel/trspell-t5-efficient-small
