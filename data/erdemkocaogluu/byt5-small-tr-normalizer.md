# erdemKocaogluu/byt5-small-tr-normalizer

## Resumen

byt5-small-tr-normalizer es un modelo de normalización de texto en turco desarrollado por erdemKocaogluu mediante fine-tuning de google/byt5-small. Su tarea es reescribir frases en turco informal, con faltas de ortografía, sin diacríticos o con rasgos dialectales hacia turco estándar escrito, preservando el significado y el orden de las palabras. Resuelve un problema muy concreto: el texto que la gente teclea deprisa (sin diacríticos, con contracciones coloquiales, en ASCII puro) no es apto como entrada para pipelines de NLP que esperan turco canónico.

El modelo emplea una arquitectura T5 encoder-decoder con tokenizador byte-level: cada byte UTF-8 es un token, sin vocabulario BPE. Esa decisión lo hace robusto a la ortografía no estándar, que es precisamente el objetivo de la tarea. Tiene 299.637.760 parámetros y está entrenado exclusivamente con seis corpus públicos de pares ruidoso/limpio en turco, sin generación sintética de datos.

Es relevante para quien construya preprocesado de texto turco, corrección gramatical o limpieza de corpus de redes sociales y foros. Su licencia CC BY-NC-SA 4.0 restringe el uso comercial, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (byT5, tokenizador byte-level) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa max_length=384 en generación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de google/byt5-small, un transformer encoder-decoder de tipo T5 en el que el tokenizador opera a nivel de byte: no hay vocabulario ni fusiones BPE, cada byte UTF-8 cuenta como token. Esto implica que el modelo razona directamente sobre caracteres y es intrínsecamente tolerante a grafías no estándar, algo idóneo para normalización de texto ruidoso.

El entrenamiento usó pares ruidoso/limpio de seis fuentes públicas: Turkish-OSCAR-GEC (MIT, corpus principal), Turkish-GPT-GEC (MIT), turkish-text-normalization-1m (CC0-1.0), turkish_typo_validation (Apache-2.0), trspell/NoisyWikiTr y noisy-sentences-dataset (ambos derivados de Wikipedia, CC BY-SA 3.0). No se generaron datos sintéticos. Durante el entrenamiento se evaluaron checkpoints sobre una partición de validación con una puntuación combinada que equilibra la corrección de frases ruidosas (Q_good = 1 - (0.6·CER + 0.4·WER)) y la tasa de frases correctas dejadas intactas, para penalizar la sobrecorrección. Se seleccionó el checkpoint con mayor puntuación y se verificaron sus pesos por hash antes de publicarlos. La model card no detalla número de tokens de entrenamiento, hiperparámetros ni si hubo RLHF o DPO.

## Capacidades

- Normalización de texto turco: reescribe frases informales, con erratas, sin diacríticos o dialectales a turco estándar.
- Corrección gramatical y ortográfica a nivel de carácter y palabra.
- Restauración de diacríticos turcos ausentes (por ejemplo, "alcam" a "alacağım").
- Expansión de contracciones coloquiales del verbo turco.
- Preservación del significado y del orden de palabras de la entrada.
- Entrada con prefijo obligatorio "düzelt: " antes de la frase a normalizar.
- Generación seq2seq con beam search configurable (num_beams).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de transformación de texto acotado a su tarea.

## Casos de uso

- Preprocesado de pipelines NLP en turco: normalizar comentarios de redes sociales, foros y chats antes de pasarlos a un analizador de sentimiento o a un clasificador, de modo que las erratas y la ausencia de diacríticos no degraden las métricas.
- Limpieza de corpus web: procesar texto extraído de rastreo web con grafías irregulares para construir corpus de entrenamiento o evaluación en turco canónico.
- Corrección en herramientas de escritura: integrar el modelo como corrector de frases tecleadas en aplicaciones de mensajería o editores, reescribiendo la entrada a turco estándar.
- Normalización de consultas en buscadores: convertir búsquedas informales ("araç lsansı nasl alacaım") a forma canónica antes de la recuperación, mejorando la coincidencia léxica.
- Preparación de datos para TTS o subtitulado: estandarizar transcripciones coloquiales para que los sistemas de síntesis de voz pronuncien correctamente.
- Enriquecimiento de datasets de corrección gramatical: generar pares ruidoso/limpio adicionales a partir de texto real para ampliar corpus de GEC turco.
- Moderación de contenido: normalizar mensajes antes de aplicar filtros léxicos, ya que las variantes ortográficas evaden las listas de palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la métrica interna de selección de checkpoints (Q_good combinando CER y WER, más la tasa de frases correctas sin modificar), pero no aporta valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,2 GB para los pesos (299,6 M de parámetros), más memoria de activaciones; en fp16 aproximadamente 0,6 GB de pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala; para uso individual basta una GPU consumer.
- Opciones de despliegue: transformers con AutoModelForSeq2SeqLM, vLLM, TGI, o exportación a ONNX; llama.cpp y Ollama no son la vía natural para un T5 seq2seq de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido y el uso de num_beams=1 en el ejemplo sugieren inferencia rápida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byt5-small-tr-normalizer | 299,6 M | no disponible | Normalización de turco | CC BY-NC-SA 4.0 | Hugging Face |
| google/byt5-small (base) | ~300 M | no disponible | Texto a texto genérico | Apache 2.0 | Hugging Face |
| Modelos GEC turcos de asimokby (Turkish-OSCAR-GEC) | no disponible | no disponible | Corrección gramatical turca | MIT (dataset) | Hugging Face (datasets) |

La comparación con alternativas específicas de normalización de turco no está disponible en la información proporcionada. Frente al byt5-small base, este modelo añade el fine-tune específico para la tarea y la convención de prefijo "düzelt: ", a costa de una licencia más restrictiva (CC BY-NC-SA frente a Apache 2.0).

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia con atribución.
- Solo turco: no está entrenado ni evaluado para otros idiomas.
- Riesgo de sobrecorrección: aunque el entrenamiento penaliza modificar frases ya correctas, puede alterar texto válido; conviene validar la tasa de frases sin cambios en el dominio de destino.
- Riesgo de alucinación acotado pero existente: al ser un modelo de transformación anclado a la entrada, el riesgo de reproducir texto memorizado es menor que en un generador libre, pero no nulo.
- Dependencia del prefijo "düzelt: ": omitirlo degrada la calidad de la salida.
- Longitud de entrada limitada en la práctica por el uso de max_length=384 en generación; no hay contexto largo documentado.
- Origen de datos con derechos poco claros: Turkish-OSCAR-GEC se apoya en OSCAR (texto rastreado de Common Crawl) y la etiqueta MIT es declaración del subidor, no una cesión clara de derechos sobre el texto subyacente; parte de los datos deriva de Wikipedia bajo CC BY-SA 3.0 con obligación de atribución.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta justificar su elección en producción.
- Modelo pequeño con pocas descargas (59) y 2 likes: escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erdemKocaogluu/byt5-small-tr-normalizer
- Modelo base: https://huggingface.co/google/byt5-small
- Dataset Turkish-OSCAR-GEC: https://huggingface.co/datasets/asimokby/Turkish-OSCAR-GEC
- Dataset Turkish-GPT-GEC: https://huggingface.co/datasets/asimokby/Turkish-GPT-GEC
- Dataset turkish-text-normalization-1m: https://huggingface.co/datasets/GoktugD/turkish-text-normalization-1m
- Dataset turkish_typo_validation: https://huggingface.co/datasets/burakaytan/turkish_typo_validation
- Repositorio trspell (NoisyWikiTr): https://github.com/cgturhan/trspell
- Repositorio noisy-sentences-dataset: https://github.com/radi-cho/noisy-sentences-dataset
- Corpus OSCAR: https://huggingface.co/datasets/oscar-corpus
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
