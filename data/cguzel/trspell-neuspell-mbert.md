# cguzel/trspell-neuspell-mbert

## Resumen

trspell-neuspell-mbert es un modelo de corrección ortográfica del turco desarrollado por Ceren Güzel Turhan y publicado en Hugging Face bajo el identificador cguzel/trspell-neuspell-mbert. Se trata de un ajuste fino de bert-base-multilingual-uncased sobre el corpus NoisyWikiTr, un conjunto de 687.000 frases de Wikipedia en turco con aproximadamente un 10 % de tokens corruptos de forma sintética. El modelo no es un transformer generativo al uso: es un checkpoint del toolkit NeuSpell (concretamente la clase BertChecker) que formula la corrección como una tarea de clasificación a nivel de palabra, prediciendo para cada token de entrada la palabra correcta dentro de un vocabulario cerrado construido a partir de los datos de entrenamiento.

El modelo acompaña al artículo *Leveraging Large Language Models for Spelling Correction in Turkish* (PeerJ Computer Science, 2025) y su relevancia radica en ser una pieza especializada dentro del ecosistema de corrección ortográfica turca: cubre un idioma con relativamente pocos recursos NLP y lo hace con una licencia permisiva (Apache 2.0) y un tamaño manejable (2,1 GB en el repositorio). No obstante, es importante entender su naturaleza: no es un modelo de propósito general, sino un corrector de palabras que requiere cargarse con NeuSpell y no con AutoModel de transformers.

La arquitectura subyacente es un encoder transformer BERT multilingüe (uncased) con una cabeza de clasificación a nivel de palabra sobre el vocabulario de salida. El contexto de entrada está limitado por la ventana estándar de BERT (512 tokens), aunque en la práctica se usa a nivel de frase. El modelo solo soporta turco y está pensado para integrarse en pipelines de preprocesamiento o postprocesado de texto, no para generación libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT multilingue uncased) con cabeza de clasificacion a nivel de palabra (NeuSpell BertChecker) |
| Parametros totales | no disponible (el repo ocupa 2,1 GB, coherente con los ~178M de bert-base-multilingual-uncased mas el vocabulario de salida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana estandar de BERT; uso practico a nivel de frase) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | pytorch_model.bin (checkpoint NeuSpell) + vocab.pkl (vocabulario de salida) |

## Arquitectura y entrenamiento

El modelo parte de bert-base-multilingual-uncased, un encoder transformer de 12 capas y aproximadamente 178 millones de parámetros, y le añade una cabeza de clasificación a nivel de palabra sobre un vocabulario cerrado (vocab.pkl) construido a partir del split de entrenamiento de NoisyWikiTr. La formulación es la de NeuSpell BertChecker: para cada palabra de la frase de entrada, el modelo utiliza la representación contextual del token (incluyendo el contexto de toda la oración) para predecir la palabra corregida dentro del vocabulario de salida. No se trata, por tanto, de un modelo seq2seq ni de un modelo de lenguaje: no genera texto libre, sino que reemplaza tokens.

El entrenamiento se realizó con el método finetune de NeuSpell sobre el split de entrenamiento de NoisyWikiTr, compuesto por 687.000 frases de Wikipedia en turco con aproximadamente un 10 % de tokens corruptos mediante operaciones de deleción, inserción, transposición, sustitución, errores vocálicos, faltas comunes y divisiones de palabras. La validación se hizo sobre el split de validación de NoisyWikiTr (85.000 frases). No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en una tarea de clasificación supervisada. Tampoco se detalla el número exacto de tokens de entrenamiento ni la composición precisa del vocabulario de salida.

Una innovación práctica destacable es el uso del contexto completo de la frase para desambiguar correcciones, algo que los correctores basados en diccionario o en n-gramas no pueden hacer. Sin embargo, el tokenizador uncased multilingüe elimina los diacríticos del turco (ö→o, ğ→g, ü→u, ş→s, ç→c), de modo que la salida queda aplanada; el propio autor recomienda la variante trspell-neuspell-berturk para preservar los caracteres turcos.

## Capacidades

- Corrección ortográfica a nivel de palabra en turco: para cada token de entrada predice la palabra correcta dentro de un vocabulario cerrado.
- Uso del contexto de la frase completa para desambiguar correcciones (no es un corrector basado en diccionario).
- Manejo de errores sintéticos de diversa tipología: deleción, inserción, transposición, sustitución, errores vocálicos, faltas comunes y divisiones de palabras.
- Procesamiento por lotes mediante correct_strings([...]) para corregir listas de frases.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de propósito general.
- No soporta visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no, solo turco (aunque el encoder base sea multilingüe, el ajuste y el vocabulario de salida son específicos de turco).
- No realiza corrección gramatical, solo ortográfica.

## Casos de uso

- Preprocesamiento de corpus turcos para NLP: normalizar texto de Wikipedia, redes sociales o foros antes de alimentar modelos de clasificación, NER o análisis de sentimiento, reduciendo el ruido ortográfico que degrada las métricas.
- Postprocesado de salidas de OCR en turco: corregir los errores de reconocimiento de caracteres a nivel de palabra aprovechando el contexto de la frase, algo que un corrector de diccionario no puede hacer.
- Limpieza de reseñas y comentarios de usuarios: corregir faltas ortográficas en textos generados por usuarios antes de analizarlos, mejorando la calidad de los embeddings y de los modelos downstream.
- Normalización de transcripciones de ASR en turco: corregir errores de reconocimiento de voz a nivel de palabra en las transcripciones antes de indexarlas o analizarlas.
- Enriquecimiento de motores de búsqueda en turco: normalizar las consultas de los usuarios para mejorar la coincidencia con documentos indexados, especialmente en dominios con mucha variabilidad ortográfica.
- Construcción de datasets de entrenamiento: usar el modelo para limpiar corpus turcos ruidosos y generar pares (texto ruidoso, texto limpio) que sirvan para entrenar otros correctores o modelos de lenguaje.
- Herramientas de asistencia a la escritura: integrar el corrector en editores o plataformas de publicación para señalar y corregir palabras mal escritas en turco, con la salvedad de que la salida pierde diacríticos si se usa esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 5 del artículo (PeerJ Computer Science 11:e2889, 2025) para los resultados sobre el test set de NoisyWikiTr con ruido uniforme y realista, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,1 GB en disco; en FP32 requiere aproximadamente 2-3 GB de VRAM, y en FP16 alrededor de 1-1,5 GB. El vocabulario de salida (vocab.pkl) añade un consumo adicional de memoria RAM que no se detalla.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problemas. Para lotes grandes, una A100 o H100 no aportan ventajas significativas dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.). También funciona en CPU, como muestra el ejemplo de la model card (device="cpu").
- Opciones de despliegue: el modelo debe cargarse con NeuSpell (fork trspell), no con AutoModel de transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y probablemente no sean aplicables dado que no es un modelo generativo.
- Latencia y throughput estimados: no disponible. Al ser un encoder BERT de tamaño base, la latencia por frase debería ser de milisegundos en GPU y de decenas de milisegundos en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| trspell-neuspell-mbert | ~178M (BERT base) | 512 tokens | Turco | Clasificacion a nivel de palabra (NeuSpell) | Apache 2.0 | Hugging Face |
| trspell-neuspell-berturk | no disponible | 512 tokens (BERTurk) | Turco | Clasificacion a nivel de palabra (NeuSpell), preserva diacriticos | no disponible | Hugging Face |
| Corrector basado en diccionario (p. ej. hunspell-tr) | no aplica | no aplica | Turco | Reglas y diccionario | Variable (GPL/LGPL) | Amplia |
| Modelo generativo multilingue (p. ej. mT5 fine-tuned) | Variable (cientos de millones a miles de millones) | 512-1024 tokens | Multiples | Seq2seq generativo | Variable | Hugging Face |

La comparación principal es con la variante trspell-neuspell-berturk del mismo autor, que usa BERTurk como base y preserva los caracteres turcos, lo que la hace preferible para producción en turco. Frente a correctores basados en diccionario, este modelo aprovecha el contexto de la frase, lo que mejora la desambiguación, pero depende de un vocabulario cerrado. Frente a modelos generativos multilingües ajustados para corrección, es mucho más ligero y barato de desplegar, aunque menos flexible y limitado a turco.

## Limitaciones y advertencias

- Entrenado y evaluado sobre errores sintéticos: el rendimiento sobre erratas reales puede diferir del reportado en el artículo.
- Solo corrige ortografía, no gramática: no detecta ni corrige errores de concordancia, sintaxis o estilo.
- Vocabulario de salida cerrado: el modelo solo puede emitir palabras presentes en vocab.pkl; las palabras raras o no vistas pueden no corregirse o corregirse incorrectamente.
- Modelo a nivel de palabra: no puede arreglar errores que dividen o unen palabras (errores de separación), a pesar de que el corpus de entrenamiento incluye divisiones de palabras.
- Pérdida de diacríticos: el tokenizador uncased multilingüe aplana los caracteres turcos (ö→o, ğ→g, ü→u, ş→s, ç→c), lo que puede ser inaceptable en producción; para preservarlos hay que usar trspell-neuspell-berturk.
- Requiere normalización específica de la entrada: minúsculas con reglas turcas (I→ı, İ→i), sin dígitos, puntuación ni apóstrofos, tal como se hizo en el entrenamiento.
- No es un modelo de transformers estándar: hay que cargarlo con NeuSpell (fork trspell), lo que complica su integración en pipelines convencionales y su despliegue con servidores de inferencia habituales.
- Riesgo de alucinación: al ser un clasificador sobre vocabulario cerrado, no genera texto libre, pero puede sustituir una palabra correcta por otra del vocabulario si el contexto es ambiguo.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre Wikipedia en turco, puede reflejar los sesgos de dominio y de registro de esa fuente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias del modelo base (bert-base-multilingual-uncased, Apache 2.0) y de las dependencias de NeuSpell.
- Advertencia de producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación comunitaria; conviene evaluarlo en el dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguzel/trspell-neuspell-mbert
- Variante con BERTurk: https://huggingface.co/cguzel/trspell-neuspell-berturk
- Dataset NoisyWikiTr: https://huggingface.co/datasets/cguzel/NoisyWikiTr
- Articulo (PeerJ Computer Science): https://doi.org/10.7717/peerj-cs.2889
- Codigo (fork de NeuSpell para turco): https://github.com/cgturhan/trspell
- Repositorio original de NeuSpell: https://github.com/neuspell/neuspell
- Modelo base: https://huggingface.co/bert-base-multilingual-uncased
