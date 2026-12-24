# GhaythMahadin/embeddinggemma-300M-GGUF

## Resumen
EmbeddingGemma 300M (GGUF, Q8_0) es una conversión a formato GGUF del modelo de embeddings EmbeddingGemma 300M de Google, publicada por el usuario GhaythMahadin como copia de respaldo para su uso como motor local gratuito (referido en la model card como "مرصد التحقق", en árabe). El modelo resuelve la tarea de extracción de características (feature-extraction), es decir, generar representaciones vectoriales de textos para tareas de búsqueda semántica, recuperación aumentada (RAG), clustering y clasificación.

El repositorio contiene un único fichero cuantizado en Q8_0 (unos 0,3 GB) pensado para ejecutarse con llama.cpp, sin necesidad de GPU ni de dependencias pesadas. Su interés radica en la combinación de un tamaño reducido (307.581.696 parámetros) con una licencia Gemma y un formato de cuantización que permite desplegar embeddings de calidad en entornos locales, portátiles o con grandes volúmenes de documentos indexados.

La información pública del repo es mínima: no se documentan idiomas, pipeline ni resultados de evaluación, y el número de descargas y likes es cero en el momento de la consulta. La ficha refleja exclusivamente los datos disponibles en el Hub y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 307.581.696 (aprox. 300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma License, Google) |
| Formato de pesos | GGUF (fichero `embeddinggemma-300M-Q8_0.gguf`) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna ni el proceso de entrenamiento. Se trata de una cuantización Q8_0 derivada de `ggml-org/embeddinggemma-300M-GGUF`, que a su vez es la conversión del modelo EmbeddingGemma 300M de Google. No se especifican datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones técnicas en la información disponible.

El fichero cuantizado se identificó con SHA-256 `b5ce9d77a3fc4b3b39ccb5643c36777911cc4eb46a66962eadfa3f5f60490d63`. Al estar orientado a `llama.cpp`, el modelo está pensado para extracción de embeddings en inferencia local mediante dicho runtime.

## Capacidades
- Extracción de características: generación de embeddings de texto (pipeline `feature-extraction`).
- Búsqueda semántica y recuperación de documentos para pipelines RAG.
- Agrupamiento (clustering) y deduplicación semántica de textos.
- Clasificación de textos y detección de similitud mediante vectores.
- Ejecución local con llama.cpp, sin GPU obligatoria.
- Compatible con endpoints (`endpoints_compatible` en los tags del repo).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión o audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Búsqueda semántica en bases de conocimiento internas: indexar documentos con vectores Q8_0 generados por el modelo y recuperar pasajes por similitud coseno en un motor local, al no requerir servicios externos.
- Recuperación aumentada (RAG) en entornos con restricciones de privacidad: el tamaño reducido (0,3 GB) permite ejecutar la fase de embedding en el propio servidor del cliente sin enviar datos a la nube.
- Deduplicación de registros: comparar embeddings de millones de entradas para detectar duplicados semánticos en catálogos, tickets o noticias, aprovechando que el formato GGUF permite procesamiento por lotes.
- Clasificación de correos o tickets: entrenar un clasificador ligero (regresión logística o k-NN) sobre los embeddings del modelo para enrutar peticiones a departamentos.
- Motor de búsqueda en dispositivos de bajos recursos: al caber en memoria RAM de un portátil o en un contenedor pequeño, es adecuado para aplicaciones de escritorio con búsqueda semántica sin GPU.
- Recomendación basada en contenido: generar embeddings de descripciones de productos o artículos y calcular vecinos más cercanos para sugerir contenidos similares.
- Monitorización de similitud en producción: comparar versiones de documentos para detectar cambios sustanciales entre releases en pipelines de CI o de publicación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Tampoco se aportan mediciones de latencia o throughput.

## Requisitos de hardware
- VRAM/RAM para inferencia: el fichero Q8_0 ocupa 0,3 GB; en CPU se recomienda al menos 1-2 GB de RAM libre para cargar el modelo y gestionar lotes.
- GPU: no se especifican GPU recomendadas en la documentación; al ser Q8_0 y de 300M de parámetros, es viable en GPU de gama media e incluso en integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con más de 1 GB de VRAM (GTX 10xx en adelante, RTX 20xx/30xx/40xx, Apple Silicon).
- Despliegue: llama.cpp (formato nativo) y tooling compatible con GGUF; no se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GhaythMahadin/embeddinggemma-300M-GGUF | ~300M | no disponible | Gemma | GGUF (Q8_0) | Copia de respaldo local, sin documentación de evaluación |
| ggml-org/embeddinggemma-300M-GGUF | ~300M | no disponible | Gemma | GGUF | Modelo base declarado en el repo |
| EmbeddingGemma 300M (Google) | ~300M | no disponible | Gemma | safetensors (original) | Modelo original de Google; no verificado en la información proporcionada |

No se dispone de datos de rendimiento (por ejemplo MMLU, MTEB) para comparar, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias
- Información documental mínima: no se detallan arquitectura, contexto, idiomas ni planes de evaluación; conviene validar el comportamiento en el caso de uso antes de producción.
- Origen no oficial: es una copia de respaldo de un tercero sobre la base `ggml-org/embeddinggemma-300M-GGUF`; no hay garantías de mantenimiento ni de actualizaciones.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que incluyen obligaciones y condiciones que deben revisarse antes de integrar en productos.
- Riesgo de sesgos y alucinación inherentes a modelos de lenguaje pequeños; en tareas de embeddings, pueden trasladarse problemas de representación a resultados de búsqueda o clasificación.
- Cuantización Q8_0: pequeñas pérdidas de precisión frente al modelo en precisión completa; el repo no incluye otras cuantizaciones para comparar.
- Compatibilidad limitada: orientado a `llama.cpp`, sin constancia de soporte para otros runtimes (vLLM, TGI, Ollama).
- No se documentan idiomas soportados; el uso en castellano u otros idiomas debe probarse empíricamente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GhaythMahadin/embeddinggemma-300M-GGUF
- Modelo base GGUF: https://huggingface.co/ggml-org/embeddinggemma-300M-GGUF
