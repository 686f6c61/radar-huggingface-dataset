# mergisi/mergisi-Bilge-embedding-1B-GGUF

## Resumen

mergisi-Bilge-embedding-1B-GGUF es una cuantización no oficial en formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado por TÜBİTAK BİLGEM (Turquía). El modelo original es un encoder de 1.268.058.144 parámetros (aproximadamente 1,27 mil millones) orientado a la extracción de características y la generación de vectores de embedding de 2048 dimensiones mediante mean pooling. Esta versión GGUF, publicada por el usuario mergisi, permite ejecutar el modelo con llama.cpp en hardware de consumo sin necesidad de GPU dedicada de gama alta.

El modelo está especializado en turco (código de idioma `tr`) y su caso de uso principal son tareas de recuperación de información, búsqueda semántica y sistemas RAG en ese idioma. La cuantización Q4_K_M reduce el tamaño del archivo a 832 MB, haciendo viable el despliegue en entornos con recursos limitados. Es relevante ahora porque facilita el uso de un modelo de embeddings de calidad en turco dentro de pipelines de recuperación que hasta ahora dependían de modelos multilingües genéricos de mayor tamaño.

La ficha describe tanto el modelo original como esta cuantización específica, señalando las diferencias de tokenización introducidas durante la conversión a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings tipo encoder, inferido por la tarea `feature-extraction`) |
| Parametros totales | 1.268.058.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | turco (`tr`) |
| Licencia | TÜBİTAK Bilge Community License 1.0 (`bilge-community-1.0`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base BILGEM-AI/Bilge-embedding-1B más allá de su tarea de `feature-extraction` y su naturaleza de modelo de embeddings. Se sabe que produce vectores de 2048 dimensiones mediante mean pooling, lo que indica un encoder transformer con representaciones de dimensión 2048. No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La cuantización GGUF se realizó con llama.cpp sin fine-tuning adicional. Una innovación técnica destacable de esta conversión es la configuración del pre-tokenizador `tokenizer.ggml.pre` con el valor `ufakzeka`, el más cercano disponible en llama.cpp estándar. Sin embargo, existe una diferencia relevante: el modelo original agrupa los dígitos de tres en tres (por ejemplo, `1923` se tokeniza como `192` y `3`), mientras que esta versión los separa uno a uno, por lo que el texto con números se tokeniza de forma distinta salvo que el usuario agrupe manualmente los dígitos.

## Capacidades

- Generación de embeddings de texto de 2048 dimensiones mediante mean pooling.
- Extracción de características para tareas de recuperación de información y búsqueda semántica.
- Soporte específico del idioma turco.
- Uso como modelo de embedding para documentos en texto plano y consultas con un prompt específico.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Ejecución mediante llama.cpp en formato GGUF.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, al ser un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en turco: el modelo genera embeddings de 2048 dimensiones que permiten indexar un corpus de documentos turcos y recuperar los pasajes más relevantes para una consulta dada, usando el prompt de consulta específico del modelo original.
- Sistemas RAG (retrieval-augmented generation) en turco: se integra como componente de recuperación en pipelines que alimentan a un LLM generador, aprovechando la cuantización Q4_K_M para reducir el consumo de memoria en el servidor de recuperación.
- Clasificación de documentos por similitud: al comparar embeddings de documentos con embeddings de prototipos por categoría, se pueden construir clasificadores few-shot sin entrenamiento adicional.
- Deduplicación y agrupamiento de contenidos: los embeddings permiten detectar documentos casi duplicados o agrupar noticias y artículos por temática mediante clustering sobre los vectores.
- Motor de recomendación de contenido: se calcula la similitud entre el embedding del historial de un usuario y el de los ítems candidatos para ordenar recomendaciones en turco.
- Búsqueda en bases de conocimiento internas: empresas turcas pueden desplegar el modelo en local con llama.cpp para indexar documentación interna sin enviar datos a servicios externos, gracias a su tamaño reducido de 832 MB.
- Filtrado de moderación o relevancia: se usa la distancia coseno entre el embedding de una consulta y el de plantillas de referencia para enrutar peticiones en un sistema de atención al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el archivo Q4_K_M de 832 MB, más overhead del runtime de llama.cpp (del orden de 1,5-2 GB en total según el contexto y el batch).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores; incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con GGUF; no se indica soporte de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mergisi-Bilge-embedding-1B-GGUF | 1.268.058.144 | no disponible | turco | Bilge Community 1.0 | GGUF Q4_K_M |
| BILGEM-AI/Bilge-embedding-1B (original) | 1.268.058.144 | no disponible | turco | Bilge Community 1.0 | safetensors (presumible) |
| Alternativas multilingues de embeddings | no disponible | no disponible | multilingue | variable | variable |

La única comparativa directa disponible en la información es frente al modelo original BILGEM-AI/Bilge-embedding-1B, del que esta versión es una cuantización. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La tokenización de números difiere del modelo original: los dígitos se separan uno a uno en lugar de agruparse de tres en tres, lo que puede degradar la calidad de los embeddings en textos con cifras salvo que se agrupen manualmente.
- El modelo está especializado únicamente en turco; su uso en otros idiomas no está soportado y previsiblemente dará resultados pobres.
- Es una cuantización no oficial: no está afiliada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM, y la cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original.
- La licencia TÜBİTAK Bilge Community License 1.0 es de tipo "other" y puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE, NOTICE y TRADEMARK.md antes de desplegar en producción.
- No se dispone de información sobre la longitud de contexto máxima soportada, lo que limita la planificación de documentos largos.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de sesgos y alucinación en la recuperación: no hay datos publicados sobre sesgos del modelo ni sobre su comportamiento en dominios especializados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento de esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/mergisi/mergisi-Bilge-embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
