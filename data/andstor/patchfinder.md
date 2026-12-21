# andstor/PatchFinder

## Resumen

PatchFinder es un modelo de clasificación de texto especializado en seguridad de software, desarrollado por el usuario andstor y publicado en Hugging Face. Su función es puntuar la probabilidad de que un commit de código fuente corrija una vulnerabilidad descrita en un CVE. Dado un texto con la descripción de la vulnerabilidad, el mensaje de commit y el diff de Git en bruto, el modelo devuelve una probabilidad entre 0 y 1, donde valores más altos indican mayor relevancia prevista respecto a la vulnerabilidad descrita.

El modelo se construye a partir de un encoder CodeReviewer de Microsoft afinado con una cabeza de clasificación lineal, lo que da un total de aproximadamente 109,7 millones de parámetros. Se distribuye en formato safetensors con código personalizado de Transformers, y su tamaño de repositorio es de unos 0,4 GB. Es relevante ahora porque automatiza la priorización de parches de seguridad: en lugar de revisar manualmente cientos de commits candidatos para un CVE, permite ordenar y filtrar candidatos mediante una puntuación de relevancia.

La arquitectura es un encoder transformer de doble entrada: codifica por separado la descripción de la vulnerabilidad (hasta 128 tokens) y la combinación de mensaje de commit y diff (hasta 512 tokens), concatena las representaciones del primer token y aplica una cabeza lineal con sigmoide. No incluye la fase de recuperación de candidatos (Phase-1); el usuario debe proporcionar los commits a puntuar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (CodeReviewer) con cabeza de clasificación lineal |
| Parametros totales | 109.697.665 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens para la descripción y 512 tokens para mensaje + diff (incluyendo tokens especiales) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo usa tokenización NLTK en inglés para el preprocesamiento) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PatchFinder emplea un encoder transformer basado en CodeReviewer de Microsoft, afinado para una tarea de clasificación binaria de relevancia CVE-commit. El preprocesamiento elimina el contexto del diff, reescribe las cabeceras de hunk, conserva diffs mínimos por archivo y mantiene las primeras 1.000 líneas del diff procesado. Después aplica tokenización de palabras en inglés con NLTK de forma separada a la descripción, el mensaje de commit y el diff, une el mensaje normalizado y el diff con un espacio, y codifica la descripción hasta 128 tokens y la combinación mensaje+diff hasta 512 tokens con truncamiento y padding fijo.

El modelo codifica ambas entradas por separado con el encoder compartido, concatena las representaciones del primer token y las pasa por una cabeza lineal de clasificación entrenada, aplicando sigmoide para obtener la probabilidad. El dropout se desactiva durante la inferencia. Todos los archivos modificados contribuyen a una única entrada combinada de commit; no se promedian embeddings por archivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El repositorio incluye los pesos, el tokenizador, el código de preprocesamiento y los datos del tokenizador de frases en inglés de NLTK necesarios para la inferencia.

## Capacidades

- Puntuación de relevancia CVE-commit: devuelve una probabilidad entre 0 y 1 para cada par descripción-diff.
- Ranking de commits candidatos: ordena una lista de commits por probabilidad decreciente para un mismo CVE.
- Procesamiento de diffs de Git en bruto con normalización automática (eliminación de contexto, reescritura de hunk headers, límite de 1.000 líneas).
- Clasificación de texto con pipeline de Transformers (`text-classification`) y soporte de `trust_remote_code`.
- Inferencia en CPU o GPU (CUDA).
- Uso local y offline tras guardar el pipeline completo con `save_pretrained`.
- Interfaz de alto nivel que acepta diccionarios con los campos `desc`, `commit_message` y `diff`, o listas de ellos.
- Interfaz avanzada mediante `AutoModel` / `AutoModelForSequenceClassification` que devuelve logits de forma `[number_of_pairs, 1]`.
- No aplica umbral de clasificación ni devuelve etiquetas; el usuario debe seleccionar y validar su propio umbral.

## Casos de uso

- Priorización de parches de seguridad: dado un CVE y una lista de commits candidatos de un repositorio, el modelo puntúa cada par y permite ordenar los commits por probabilidad de corregir la vulnerabilidad, reduciendo el número de parches que un analista debe revisar manualmente.
- Automatización de triaje en pipelines de seguridad: integrar el modelo en un flujo que, tras la publicación de un CVE, extraiga commits recientes del repositorio afectado y filtre automáticamente los más relevantes para revisión humana.
- Enriquecimiento de bases de datos de vulnerabilidades: asociar descripciones de CVE con commits concretos de corrección, generando vínculos candidatos que luego se validan con revisión manual.
- Detección de parches no anunciados: localizar commits que corrigen vulnerabilidades sin referencia explícita a un CVE, usando la descripción de la vulnerabilidad como consulta y puntuando los commits del repositorio.
- Auditoría de dependencias y código heredado: puntuar commits históricos de un proyecto para identificar correcciones de seguridad que puedan haberse pasado por alto en la gestión de parches.
- Investigación en seguridad de software: generar conjuntos de datos etiquetados de pares CVE-commit para entrenar o evaluar otros modelos de detección de vulnerabilidades.
- Análisis forense de incidentes: dado un CVE recién divulgado, ordenar los commits de un rango temporal para identificar rápidamente el parche potencial y evaluar su impacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 109,7 millones de parámetros y el repositorio ocupa 0,4 GB; en precisión completa (fp32) los pesos ocupan aproximadamente 0,44 GB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en CPU sin problemas para volúmenes moderados.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4090 o incluso GPUs de gama baja, y también en CPU.
- Opciones de despliegue: pipeline de Transformers con `trust_remote_code=True`, carga mediante `AutoModel` / `AutoModelForSequenceClassification`, y guardado local con `save_pretrained` para uso offline. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El pipeline procesa listas de forma secuencial con `batch_size=1` por defecto; no se soportan lotes mayores en el pipeline. Se recomienda cargar el pipeline una vez y reutilizarlo para múltiples llamadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es CodeReviewer de Microsoft, pero no se han publicado datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Las puntuaciones son estimaciones del modelo, no garantías de seguridad calibradas; es necesario validar el rendimiento sobre los datos previstos y revisar los resultados.
- El modelo no aplica umbral de clasificación ni devuelve etiquetas; el usuario debe seleccionar y validar su propio umbral para decisiones binarias.
- La descripción de la vulnerabilidad es obligatoria: un diff por sí solo no es suficiente, ya que la puntuación está condicionada por `desc`.
- El preprocesamiento utiliza tokenización de palabras en inglés con NLTK, lo que puede limitar el rendimiento con descripciones o mensajes en otros idiomas.
- La longitud de entrada está limitada a 128 tokens para la descripción y 512 tokens para mensaje + diff; los diffs más largos se truncan a las primeras 1.000 líneas procesadas.
- El pipeline procesa las listas de forma secuencial y no soporta lotes mayores que `batch_size=1`.
- El modelo no incluye la fase de recuperación de candidatos (Phase-1); el usuario debe proporcionar los commits a puntuar.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- El uso de `trust_remote_code=True` ejecuta código personalizado del repositorio; se recomienda revisar el código antes de habilitarlo y fijar una revisión concreta (`revision="<commit SHA>"`) para reproducibilidad.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andstor/PatchFinder
- Modelo base CodeReviewer: https://huggingface.co/microsoft/codereviewer
