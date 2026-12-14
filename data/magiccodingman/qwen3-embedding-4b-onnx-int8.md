# magiccodingman/Qwen3-Embedding-4B-ONNX-INT8

## Resumen

Qwen3-Embedding-4B-ONNX-INT8 es una derivación técnica del modelo de embeddings Qwen3-Embedding-4B, publicado por el usuario magiccodingman. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación del export ONNX cuantizado en INT8 (perfil AVX2) que Qwen distribuye oficialmente. La modificación consiste en externalizar los tensores inline del grafo ONNX a un fichero `model.onnx_data`, manteniendo los pesos con la misma codificación entera que el original y sin reentrenar ni recuantizar.

El modelo resuelve un problema de ingeniería concreto: el export ONNX original fallaba al cargarse en versiones de ONNX Runtime entorno a la 1.32, mientras que la variante con datos externos sí carga y ejecuta bajo el perfil de CPU fijado. Está pensado como candidato para recuperación de documentación técnica en Linux x64 sobre CPU, procesando una única secuencia sin padding de hasta 512 tokens y devolviendo embeddings normalizados de 2.560 dimensiones almacenados en FP16 little-endian.

La relevancia es acotada pero práctica: ofrece un artefacto reproducible con manifiesto de adquisición y digests SHA-256 verificables, útil para pipelines de búsqueda semántica en entornos sin GPU. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, base Qwen3-Embedding-4B) |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por secuencia (límite del perfil de inferencia documentado) |
| Tipos de cuantizacion | INT8 (quint8, perfil AVX2 del export ONNX); vectores de salida en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`model.onnx_data`), tokenizer sin cambios |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Embedding-4B, un transformer encoder de 4.000 millones de parámetros orientado a la generación de representaciones vectoriales (feature-extraction). Esta derivación no introduce cambios arquitectónicos: hereda la topología del modelo base y se limita a reorganizar el grafo ONNX. Los tensores inline del export original se reescriben en un fichero externo `model.onnx_data`, con los bloques de inicializadores alineados a 4.096 bytes y referenciados por el grafo mediante offset y longitud.

No hubo reentrenamiento ni recuantización. La cuantización INT8 procede del export oficial AVX2 de Qwen (`model_quint8_avx2.onnx`, 4.031.013.220 bytes). El tokenizer es idéntico al upstream y su SHA-256 coincide con el registrado en el manifiesto de adquisición. La transformación se validó cargando el par modelo + datos externos bajo el perfil de CPU fijado, tras fallar el modelo inline en la prueba con ORT 1.32.

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y recuperación de información.
- Salida de `sentence_embedding` normalizada de 2.560 dimensiones.
- Procesamiento de una única secuencia sin padding de hasta 512 tokens.
- Almacenamiento de vectores en FP16 little-endian para reducir huella de memoria.
- Ejecución en CPU x86-64 con soporte AVX2 mediante ONNX Runtime.
- Verificación de integridad mediante manifiesto con tamaños y digests SHA-256 de los tres ficheros (modelo, datos externos y tokenizer).
- No soporta tool calling, agentes, visión ni modo thinking: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y fragmentos de hasta 512 tokens, generar embeddings normalizados y recuperar por similitud coseno en un servicio CPU sin GPU.
- Motor de recuperación en pipelines RAG: usar el modelo como encoder del lado de consulta y de documento en sistemas de generación aumentada, aprovechando la salida de 2.560 dimensiones para mayor granularidad semántica.
- Deduplicación y clustering de tickets: agrupar incidencias similares calculando distancias entre embeddings de descripciones cortas en un entorno Linux x64.
- Moderación y clasificación por similitud: comparar mensajes contra un conjunto de referencia etiquetado usando vecinos más cercanos sobre los vectores normalizados.
- Búsqueda en bases de conocimiento internas: desplegar el modelo en un contenedor CPU con ONNX Runtime y servir embeddings bajo demanda para un buscador corporativo.
- Evaluación reproducible de recuperación: al incluir manifiesto con SHA-256, sirve para experimentos que requieren fijar exactamente el artefacto y el perfil de inferencia.
- Prototipado sin infraestructura GPU: permite validar una arquitectura de búsqueda semántica completa en estaciones de trabajo convencionales antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el artefacto está orientado a inferencia en CPU.
- Tamaño en disco: aproximadamente 4,0 GB para el repositorio completo (modelo ONNX más datos externos).
- CPU: x86-64 con AVX2, sobre Linux x64; el perfil de inferencia está fijado a ese runtime.
- GPU: no documentadas; el export es específico del perfil AVX2 de CPU.
- Consumer GPU: no procede para este artefacto concreto.
- Despliegue: ONNX Runtime (versión fijada en el perfil; el modelo inline falló en ORT 1.32). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restricción operativa: procesa una sola secuencia sin padding; los controles del autor detectaron diferencias al compartir lote distintas entradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-4B-ONNX-INT8 (este) | 4B | 512 tokens | ONNX + datos externos, INT8 | Apache-2.0 | Derivación con datos externalizados para carga en ORT |
| Qwen/Qwen3-Embedding-4B (upstream) | 4B | no disponible en esta ficha | safetensors / ONNX inline | Apache-2.0 | Modelo base oficial; el export AVX2 inline falló en ORT 1.32 |
| Otros modelos de embeddings de 4B | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Solo procesa una secuencia sin padding de hasta 512 tokens; no admite batching heterogéneo fiable según los controles del autor.
- El artefacto requiere los tres ficheros juntos (modelo, `model.onnx_data` y tokenizer); usar uno solo rompe la carga.
- No se ha reentrenado ni recuantizado: cualquier limitación del modelo base Qwen3-Embedding-4B se hereda.
- Idiomas soportados no documentados en esta ficha; conviene consultar la model card upstream.
- Perfil de ejecución restringido a Linux x64 con AVX2 y una versión concreta de ONNX Runtime.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los vectores pueden producir recuperaciones semánticamente engañosas en dominios fuera de distribución.
- Sesgos: no documentados; se heredan los del corpus de entrenamiento del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero debe mantenerse la atribución a Qwen y revisar los términos del modelo base.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magiccodingman/Qwen3-Embedding-4B-ONNX-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Revisión upstream fijada: https://huggingface.co/Qwen/Qwen3-Embedding-4B/tree/1e989783831283ef06a82c1fe647cf42ce3284b7
- Manifiesto de adquisición: https://huggingface.co/magiccodingman/Qwen3-Embedding-4B-ONNX-INT8/blob/main/acquisition.json
- Licencia: https://huggingface.co/magiccodingman/Qwen3-Embedding-4B-ONNX-INT8/blob/main/LICENSE
