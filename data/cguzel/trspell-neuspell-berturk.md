# cguzel/trspell-neuspell-berturk

## Resumen

trspell-neuspell-berturk es un modelo de corrección ortográfica del turco desarrollado por Ceren Güzel Turhan (usuario cguzel en Hugging Face) y publicado junto al artículo "Leveraging large language models for spelling correction in Turkish" en PeerJ Computer Science. Se trata de un fine-tuning del encoder BERTurk (`dbmdz/bert-base-turkish-128k-uncased`) sobre el conjunto de datos NoisyWikiTr, empleando el toolkit NeuSpell y su implementación `BertChecker`. El modelo resuelve la tarea de corrección a nivel de palabra: para cada token de entrada predice la palabra correcta a partir de un vocabulario de salida fijo, usando la oración completa como contexto.

La relevancia del modelo reside en que aborda una lengua con recursos limitados como el turco, cuya morfología aglutinante y reglas fonéticas (armonía vocálica) complican los correctores genéricos. El checkpoint se distribuye como un artefacto de NeuSpell, no como un modelo estándar de `transformers`, lo que condiciona su integración en producción. El repositorio ocupa 2,3 GB e incluye los pesos del `BertChecker` y el vocabulario de salida en `vocab.pkl`.

No se dispone de datos sobre el número de parámetros totales del modelo base ni de la longitud máxima de contexto en la información proporcionada; el modelo base es un BERT con vocabulario de 128k tokens sin distinción de mayúsculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERTurk) con cabeza de clasificación a nivel de palabra (NeuSpell `BertChecker`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) más `vocab.pkl`; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-128k-uncased`, un encoder BERT para turco con vocabulario de 128.000 tokens y sin distinción de mayúsculas. Sobre esa base se añade una cabeza de clasificación a nivel de palabra que, para cada token de entrada, predice la palabra corregida dentro de un vocabulario cerrado construido a partir de los datos de entrenamiento (`vocab.pkl`). La inferencia se realiza mediante `BertChecker` de NeuSpell, que procesa la oración completa como contexto antes de emitir una corrección por palabra.

El entrenamiento se llevó a cabo con el split de entrenamiento de NoisyWikiTr, compuesto por 687.000 oraciones de Wikipedia en turco con aproximadamente un 10 % de tokens corruptos mediante operaciones de borrado, inserción, transposición, sustitución, errores vocálicos, faltas comunes y separación de palabras. La validación empleó el split de validación de 85.000 oraciones. El ajuste fino se realizó con `BertChecker.finetune` del fork de NeuSpell adaptado al turco publicado en el repositorio trspell. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Corrección ortográfica a nivel de palabra en turco, con la oración completa como contexto.
- Detección y corrección de errores de borrado, inserción, transposición y sustitución de caracteres.
- Corrección de errores vocálicos derivados de las reglas de armonía vocálica del turco.
- Corrección de faltas comunes y de errores de separación de palabras en la entrada.
- Procesamiento por lotes mediante `checker.correct_strings([...])`.
- Normalización de entrada con reglas turcas (I → ı, İ → i), sin dígitos, puntuación ni apóstrofos.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento.
- No es un modelo generativo: no produce texto libre, solo sustituye palabras por entradas del vocabulario fijo.

## Casos de uso

- Preprocesado de corpus turcos para NLP: normalizar texto de Wikipedia, redes sociales o foros antes de alimentar pipelines de análisis de sentimiento o clasificación, corrigiendo errores de tecleo y variantes ortográficas.
- Limpieza de datos en proyectos de investigación lingüística: el modelo permite reducir el ruido ortográfico en corpus anotados manualmente sin alterar la estructura gramatical de las oraciones.
- Corrección en sistemas de búsqueda interna: aplicar el corrector a las consultas de usuario en turco para aumentar la tasa de coincidencia con el índice documental, ya que el modelo corrige cada palabra usando el contexto de la consulta completa.
- Normalización previa a TTS o ASR: corregir transcripciones o textos de entrada antes de sintetizar voz en turco, evitando pronunciaciones erróneas por faltas ortográficas.
- Enriquecimiento de datasets para entrenamiento de modelos mayores: usar las salidas corregidas como pseudoetiquetas o como paso de limpieza en la construcción de corpus turcos de mayor calidad.
- Moderación de contenido y filtrado por palabras clave: normalizar el texto de los usuarios antes de aplicar listas de términos prohibidos, de modo que las variantes mal escritas no evadan el filtro.
- Herramientas de asistencia a la escritura en turco: integrar el corrector en editores o extensiones para sugerir la palabra correcta a partir del contexto de la frase, siempre que el término esté presente en `vocab.pkl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la Tabla 5 del artículo (PeerJ Computer Science 11:e2889, 2025) para los resultados sobre el conjunto de test de NoisyWikiTr con ruido uniforme y realista, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 2,3 GB, lo que da una referencia del orden de magnitud de los pesos en precisión completa.
- GPU recomendadas: no se especifican; al ser un encoder BERT de tamaño base, es probable que quepa en GPUs de consumo, pero no se confirma en la documentación.
- El ejemplo de la model card utiliza explícitamente `BertChecker(device="cpu")`, por lo que la inferencia en CPU está soportada.
- Opciones de despliegue: únicamente mediante el toolkit NeuSpell (fork trspell) instalado con `pip install git+https://github.com/cgturhan/trspell`. No es compatible con `AutoModel` de `transformers`, ni con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros correctores ortográficos del turco ni con modelos de la misma categoría.

## Limitaciones y advertencias

- Entrenado y evaluado sobre errores sintéticos de NoisyWikiTr; el rendimiento sobre erratas reales puede diferir.
- Corrige únicamente ortografía, no gramática ni sintaxis.
- Solo puede emitir palabras presentes en `vocab.pkl`; las palabras raras o no vistas pueden quedar sin corregir o sustituirse incorrectamente.
- Modelo a nivel de palabra: no corrige errores que separan o unen palabras (errores de separación), pese a que el entrenamiento incluye ese tipo de corrupción.
- La entrada debe normalizarse como en el entrenamiento (minúsculas con reglas turcas, sin dígitos, puntuación ni apóstrofos); no hacerlo puede degradar la corrección.
- No es un modelo de `transformers`: requiere el fork de NeuSpell y no funciona con `AutoModel`, lo que limita su integración en stacks estándar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de sustitución incorrecta de palabras válidas por entradas del vocabulario.
- Licencia MIT, que permite uso comercial; conviene revisar igualmente las condiciones del modelo base BERTurk y del dataset NoisyWikiTr.
- No se documentan sesgos específicos ni cobertura dialectal; el corpus de entrenamiento es Wikipedia, lo que puede introducir un sesgo hacia el registro enciclopédico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguzel/trspell-neuspell-berturk
- Artículo (PeerJ Computer Science): https://doi.org/10.7717/peerj-cs.2889
- Código (fork de NeuSpell para turco): https://github.com/cgturhan/trspell
- Dataset NoisyWikiTr: https://huggingface.co/datasets/cguzel/NoisyWikiTr
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- Toolkit NeuSpell original: https://github.com/neuspell/neuspell
