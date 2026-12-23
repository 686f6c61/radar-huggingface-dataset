# Gaspery/granite-embedding-small-coreml

## Resumen

Gaspery/granite-embedding-small-coreml es una conversión a Core ML del modelo de embeddings de frase ibm-granite/granite-embedding-small-english-r2 de IBM, publicada por el usuario Gaspery. Se trata de un modelo de tipo encoder basado en arquitectura ModernBERT que genera representaciones vectoriales de 384 dimensiones para tareas de similitud semántica y búsqueda por significado, orientado a ejecutarse localmente en equipos con macOS 15 o posterior.

La conversión se ha realizado a 16 bits, con las máscaras de atención y los ángulos posicionales ajustados para operar en ese rango, sin reentrenar los pesos. El propósito declarado es permitir que una aplicación de búsqueda semántica de reuniones (GRØD) descargue el modelo y lo ejecute en el Mac del usuario, sin depender de servicios en la nube.

Su relevancia radica en que demuestra un flujo de despliegue de embeddings open source en hardware de consumo Apple mediante Core ML, con una fidelidad numérica verificada frente al modelo base (similitud coseno de al menos 0,9999 en 4.722 textos) y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (entrada de 2 a 2.048 tokens, sin padding) |
| Tipos de cuantizacion | Core ML a 16 bits |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (librería coreml); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es IBM Granite Embedding Small English R2, un encoder de la familia ModernBERT especializado en generar embeddings de frase para similitud semántica. La conversión de Gaspery mantiene los pesos sin reentrenar y transforma el grafo a Core ML en precisión de 16 bits, recalculando las máscaras de atención y los ángulos posicionales para que quepan en ese formato.

La entrada es un único texto por inferencia con `input_ids`, entre 2 y 2.048 tokens, con los tokens de apertura y cierre añadidos por el tokenizador de IBM y sin padding. La salida es un vector `embedding` de 384 números que debe normalizarse a longitud unitaria antes de comparar. La validación reportada por el autor compara 4.722 textos frente al modelo base, con similitud coseno igual o superior a 0,9999 en todos los casos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden al modelo original de IBM y no aparecen en la información proporcionada.

## Capacidades

- Generación de embeddings de frase de 384 dimensiones para similitud semántica y recuperación de información.
- Búsqueda por significado sobre textos en inglés, con ventana de hasta 2.048 tokens por documento.
- Ejecución local en macOS 15 o posterior mediante Core ML, configurada para CPU (`cpuOnly`).
- Inferencia de un texto cada vez, sin procesamiento por lotes con padding.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un modelo exclusivamente de representación.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica de reuniones en local: el modelo convierte transcripciones y notas en vectores de 384 dimensiones que se comparan por similitud coseno, permitiendo recuperar fragmentos por significado sin enviar datos a la nube, que es el caso declarado por el autor (aplicación GRØD en Mac).
- Indexación de documentación interna en inglés: se generan embeddings de hasta 2.048 tokens por fragmento para construir un índice vectorial consultable desde una aplicación de escritorio.
- Deduplicación y agrupación de textos: la similitud coseno entre embeddings permite detectar duplicados o clusters temáticos en corpus de tickets, correos o artículos.
- Clasificación zero-shot por prototipos: comparar la embedding de un texto con las de etiquetas descriptivas para asignar categorías sin entrenamiento adicional.
- Filtrado de relevancia en pipelines de RAG: el modelo actúa como recuperador o reranker ligero en inglés dentro de un sistema mayor, ejecutándose en el propio equipo del usuario.
- Prototipado de aplicaciones de escritorio en Apple Silicon: al estar en Core ML, se integra en apps Swift o en flujos de macOS sin servidor de inferencia dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la fidelidad frente al modelo base: similitud coseno de 0,9999 o más en 4.722 textos comparados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el modelo se ejecuta en CPU con pesos de 16 bits, por lo que el consumo de memoria es reducido.
- GPU recomendadas: no aplica; la conversión está configurada para `cpuOnly` en Core ML.
- Cabe en hardware de consumo: sí, en equipos Apple con macOS 15 o posterior (Mac con Apple Silicon o Intel compatible con Core ML).
- Opciones de despliegue: Core ML en macOS; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gaspery/granite-embedding-small-coreml | no disponible | 2.048 tokens | 384 | Apache 2.0 | Core ML (macOS) |
| ibm-granite/granite-embedding-small-english-r2 | no disponible | 2.048 tokens (modelo base) | 384 | Apache 2.0 | Hugging Face (formato original) |
| Otros modelos de embeddings en inglés de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base de IBM: misma arquitectura, mismos pesos y misma dimensión de salida, con la diferencia de que la versión de Gaspery está empaquetada para Core ML en 16 bits y orientada a ejecución local en macOS. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no debe usarse para recuperación o similitud en otros idiomas.
- Procesa un único texto por inferencia y sin padding, lo que limita el procesamiento por lotes eficiente.
- La salida debe normalizarse a longitud unitaria antes de calcular similitud coseno; omitirlo produce comparaciones incorrectas.
- Requiere macOS 15 o posterior y está configurado para CPU, sin aceleración por GPU declarada.
- Al ser un modelo de embeddings, no genera texto ni razona: no es adecuado para tareas generativas, agentes o tool calling.
- Riesgo de alucinación no aplica en sentido generativo, pero la recuperación semántica puede devolver fragmentos poco relevantes si los textos superan el contexto de 2.048 tokens o están fuera de dominio.
- Licencia Apache 2.0: permite uso comercial con atribución; deben conservarse los archivos `LICENSE` y `NOTICE` del repositorio.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: es una conversión reciente y poco validada por la comunidad, por lo que conviene verificar su comportamiento en el caso de uso concreto antes de llevarla a producción.

## Enlaces

- Hugging Face: https://huggingface.co/Gaspery/granite-embedding-small-coreml
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Repositorio de Granite de IBM: https://github.com/ibm-granite
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
