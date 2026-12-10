# MWirelabs/ne-speechembed

## Resumen

NE-SpeechEmbed es un modelo de recuperación (retrieval) voz-texto desarrollado por MWire Labs, orientado a lenguas del noreste de la India. Se trata de un modelo bi-encoder que proyecta audio y texto a un espacio común de 768 dimensiones, lo que permite buscar una transcripción a partir de un audio o viceversa mediante similitud coseno. Es, según su model card, el primer modelo de recuperación voz-texto específico para este conjunto de lenguas de bajos recursos.

La arquitectura combina un codificador de voz basado en Whisper-medium, afinado sobre el corpus NE-ASR (checkpoint-8000), con un codificador de texto xlm-roberta-base. Ambos se conectan mediante proyecciones lineales (1024→768 para voz, 768→768 para texto) y se entrenan con una pérdida InfoNCE con temperatura aprendida. Los embeddings resultantes se normalizan L2.

El modelo cubre ocho lenguas del noreste de la India (khasi, garo, mizo, nagamese, kokborok, asamés, wancho y chakma), aunque los resultados de recuperación publicados solo cubren cinco de ellas y son modestos: el R@1 oscila entre el 5 % y el 8 % en una reserva de 100 muestras, frente al 1 % de una línea base aleatoria. Su relevancia radica en abrir la recuperación multimodal para lenguas con escasos recursos digitales, más que en ofrecer un rendimiento de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder voz-texto: Whisper-medium (encoder de voz) + xlm-roberta-base (encoder de texto) con proyecciones lineales |
| Parametros totales | no disponible (el repo ocupa 5,9 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | as (asamés), kha (khasi), grt (garo); la model card añade mizo, nagamese, kokborok, wancho y chakma |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 5,9 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder multimodal. La rama de voz parte de Whisper-medium afinado para reconocimiento automático de habla sobre NE-ASR (checkpoint-8000), y la rama de texto parte de xlm-roberta-base. Cada rama se remata con una capa lineal que lleva la representación a un espacio compartido de 768 dimensiones: Linear(1024→768) para la salida del encoder de voz y Linear(768→768) para la del encoder de texto. Los embeddings finales se normalizan L2, de modo que la similitud coseno equivale al producto escalar.

El entrenamiento utiliza una pérdida InfoNCE con temperatura aprendida sobre 73 476 pares voz-texto procedentes de los corpus propietarios de MWire y del corpus Vaani. No se detalla en la información disponible la composición exacta del dataset por lengua, el número de épocas ni si hubo etapas adicionales de ajuste. La innovación principal es la adaptación de encoders preentrenados de gran difusión (Whisper y XLM-R) a un espacio de recuperación cruzada para lenguas de bajos recursos, en lugar de entrenar desde cero.

## Capacidades

- Recuperación voz-texto: dada una consulta de audio, devuelve los textos más similares del índice; y a la inversa, dada una consulta de texto, recupera los audios correspondientes.
- Generación de embeddings de 768 dimensiones, normalizados L2, aptos para búsqueda por similitud coseno.
- Cobertura multilingüe de ocho lenguas del noreste de la India según la model card (khasi, garo, mizo, nagamese, kokborok, asamés, wancho y chakma).
- Uso como extractor de características para tareas descendentes: clasificación, agrupamiento o verificación voz-texto.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un modelo de representación, no un modelo generativo.
- No dispone de modo de razonamiento, visión ni audio generativo.

## Casos de uso

- Búsqueda de transcripciones por audio en archivos de radio comunitaria: se indexan las transcripciones y se consulta con fragmentos de audio en khasi o garo para localizar el segmento correspondiente.
- Construcción de corpus paralelos voz-texto para lenguas de bajos recursos: el modelo permite alinear automáticamente grabaciones con sus transcripciones y ampliar datasets de ASR o traducción.
- Verificación de locutor y de contenido en archivística lingüística: comparar un audio nuevo con un catálogo de grabaciones etiquetadas para asignar metadatos.
- Recuperación aumentada en asistentes de voz para lenguas minoritarias: dado un audio de consulta, recuperar respuestas o documentos de una base de conocimiento textual.
- Análisis de contenido en plataformas de medios: agrupar fragmentos de audio por temática usando los embeddings y técnicas de clustering.
- Evaluación de sistemas ASR: medir la coherencia semántica entre la salida del ASR y la transcripción de referencia mediante la similitud de embeddings, sin depender de métricas de palabras.
- Filtrado y deduplicación de grabaciones: detectar audios duplicados o casi duplicados comparando sus embeddings.

## Benchmarks y rendimiento

Resultados de recuperación publicados en la model card sobre una reserva de 100 muestras:

| Lengua | R@1 | R@5 | R@10 |
|---|---|---|---|
| Khasi | 5,0 % | 19,0 % | 27,0 % |
| Garo | 7,0 % | 21,0 % | 33,0 % |
| Mizo | 5,0 % | 17,0 % | 30,0 % |
| Nagamese | 5,0 % | 19,0 % | 30,0 % |
| Kokborok | 8,0 % | 24,0 % | 35,0 % |
| Aleatorio | 1,0 % | 5,0 % | 10,0 % |

No se han publicado resultados para asamés, wancho ni chakma, ni comparaciones con otros modelos de recuperación voz-texto en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con un repo de 5,9 GB en precisión de 16 bits, la inferencia completa requiere del orden de 6-8 GB de VRAM, aunque esta cifra es una estimación a partir del tamaño del repo y no un dato publicado.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o superiores; para lotes grandes o indexación masiva se recomendarían A100 o H100.
- Cabe en GPU de consumo: probablemente sí, en modelos con 8 GB o más de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: no disponible. Al ser un bi-encoder con dos torres, el despliegue típico requeriría un framework de inferencia (PyTorch, ONNX Runtime) y un índice vectorial externo (FAISS, Qdrant, Milvus); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NE-SpeechEmbed | Bi-encoder voz-texto | 8 lenguas del NE de la India | no disponible | CC-BY-4.0 | Hugging Face (13 descargas) |
| Whisper-medium | ASR (no retrieval) | Multilingüe (99 idiomas) | 30 s de audio | MIT | Hugging Face, ampliamente desplegado |
| XLM-RoBERTa-base | Encoder de texto | 100 idiomas | 512 tokens | MIT | Hugging Face |
| Otros modelos de recuperación voz-texto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones directas de rendimiento con alternativas de recuperación voz-texto en la información proporcionada; los componentes base (Whisper-medium y XLM-RoBERTa-base) se incluyen como referencia de las piezas que componen el modelo.

## Limitaciones y advertencias

- Rendimiento de recuperación bajo: el R@1 máximo es del 8 % y el R@10 no supera el 35 % en una reserva de solo 100 muestras, lo que limita su uso en producción sin un re-ranking posterior.
- Evaluación reducida: los resultados se basan en 100 muestras y no cubren todas las lenguas anunciadas (faltan asamés, wancho y chakma).
- Datos de entrenamiento parcialmente propietarios: los corpus de MWire no son públicos, lo que dificulta la reproducibilidad.
- Sesgos desconocidos: no se documenta análisis de sesgos por género, dialecto o variedad regional; las lenguas de bajos recursos suelen presentar desequilibrios en la representación.
- Riesgo de falsos positivos en recuperación: con R@1 tan bajo, un sistema que dependa solo de este modelo devolverá con frecuencia resultados incorrectos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los corpus de entrenamiento (Vaani y MWire) por si imponen restricciones adicionales.
- Ausencia de soporte documentado para cuantización o despliegue en formatos ligeros, lo que complica su integración en entornos de bajos recursos.
- Modelo de representación, no generativo: no puede sustituir a un LLM en tareas de respuesta o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MWirelabs/ne-speechembed
- Paper citado (NE-MultiSpeech, EMNLP 2026): https://aclanthology.org/2026.emnlp-main.2471/
- Whisper-medium (encoder de voz base): https://huggingface.co/openai/whisper-medium
- XLM-RoBERTa-base (encoder de texto base): https://huggingface.co/FacebookAI/xlm-roberta-base
