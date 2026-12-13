# iogioele/bge-m3-det-int8

## Resumen

bge-m3-det-int8 es una exportación en int8 del modelo de embeddings BAAI/bge-m3, publicada por el usuario iogioele. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los pesos originales de BAAI a un formato propietario orientado a un runtime determinista que, según el autor, produce los mismos vectores tanto en CPU como en GPU. El modelo base, BGE-M3, es un encoder de embeddings multilingüe desarrollado por BAAI que cubre recuperación densa, dispersa y multi-vector sobre contextos de hasta 8192 tokens.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes, y la model card es extremadamente escueta. El artefacto principal es un fichero con extensión `.det8` (no es un checkpoint de PyTorch ni un modelo ONNX), lo que implica que solo es utilizable con el runtime específico del autor, no documentado en la información disponible. El tamaño del repositorio es de 1,3 GB, coherente con una cuantización int8 del encoder de BGE-M3.

Para cualquier uso en producción se recomienda partir del modelo original BAAI/bge-m3, que cuenta con soporte amplio en Sentence Transformers, FlagEmbedding y vLLM, y considerar esta exportación únicamente si se necesita el comportamiento determinista cross-device que promete el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (heredada de BGE-M3); detalles de la exportación no disponibles |
| Parametros totales | no disponible (el modelo base BGE-M3 tiene aproximadamente 568 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en esta exportación; el modelo base soporta hasta 8192 tokens |
| Tipos de cuantizacion | int8 (formato propietario `.det8`, no ONNX ni PyTorch) |
| Idiomas soportados | no disponibles en la model card; el modelo base es multilingüe (más de 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | `.det8` (runtime determinista propietario del autor); no es safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de BGE-M3, un encoder transformer diseñado para generar embeddings de frases y pasajes con tres modos de recuperación: densa (similitud coseno sobre un vector único), dispersa (pesos léxicos por token) y multi-vector (estilo ColBERT). El modelo original fue entrenado por BAAI con un objetivo de entrenamiento auto-supervisado y ajuste sobre datos de recuperación multilingüe, y se describe en el paper arXiv:2402.03216.

Esta exportación concreta no aporta información sobre el proceso de conversión: la model card solo indica que es una exportación int8 para un runtime determinista y proporciona el SHA-256 del fichero `bge-m3-5617a9f-v2-asym-sq05.det8`. El nombre del fichero sugiere una cuantización asimétrica ("asym") con un factor de escala ("sq05"), pero no hay documentación pública que detalle el esquema de cuantización, la calibración ni las métricas de degradación respecto al modelo original. No se documenta ningún proceso de RLHF, DPO ni fine-tuning adicional sobre BGE-M3.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información, heredadas del modelo base BGE-M3.
- Recuperación densa, dispersa y multi-vector (las tres funcionalidades de BGE-M3), siempre que el runtime del autor las exponga; no confirmado en la información disponible.
- Soporte multilingüe heredado del modelo base (más de 100 idiomas según BAAI); no verificado en esta exportación.
- Determinismo cross-device: el autor afirma que produce los mismos vectores en CPU y GPU, lo que facilita la reproducibilidad en pipelines de evaluación.
- No se documenta soporte de tool calling, agentes, generación de texto, razonamiento, código, visión ni audio; es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en producción con requisito de reproducibilidad: si un equipo necesita que los vectores calculados en CPU durante la indexación coincidan bit a bit con los calculados en GPU en consulta, esta exportación promete ese comportamiento; conviene validarlo contra el modelo original antes de adoptarlo.
- Evaluación de sistemas RAG con comparaciones deterministas: al fijar los embeddings, se elimina la variabilidad numérica entre ejecuciones y se facilita la comparación de pipelines de recuperación.
- Deduplicación de documentos a gran escala: los embeddings de BGE-M3 permiten agrupar documentos similares; la cuantización int8 reduce el espacio de almacenamiento del índice.
- Clasificación y clustering de textos multilingües: usando los embeddings como features para modelos downstream, aprovechando la cobertura idiomática del modelo base.
- Recuperación híbrida (densa + dispersa): si el runtime expone los tres modos de BGE-M3, se puede construir un sistema de búsqueda híbrida sin depender de dos modelos separados.
- Reproducción de experimentos académicos: el determinismo facilita que terceros repliquen resultados de recuperación publicados con BGE-M3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recuperación (nDCG, Recall@k), ni comparación de calidad respecto al modelo original BGE-M3, ni datos de latencia o throughput del runtime `.det8`.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,3 GB, lo que sugiere que la inferencia en int8 puede caber en GPUs consumer con 4-8 GB, pero no hay confirmación del autor.
- GPU recomendadas: no disponibles; el modelo base BGE-M3 se ejecuta sin problemas en RTX 3090, RTX 4090, A100 y H100, pero el runtime `.det8` no documenta compatibilidad.
- GPU consumer: probablemente sí por tamaño, pero no verificado.
- Opciones de despliegue: solo el runtime determinista del autor según la model card; no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni Sentence Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| iogioele/bge-m3-det-int8 | no disponible (base ~568 M) | no disponible (base 8192) | no disponible (base multilingüe) | MIT | `.det8` propietario | 0 descargas, runtime no documentado |
| BAAI/bge-m3 | ~568 M | 8192 | más de 100 | MIT | safetensors, PyTorch | Amplia, con FlagEmbedding y Sentence Transformers |
| intfloat/multilingual-e5-large | ~560 M | 512 | multilingüe | MIT | safetensors, PyTorch | Amplia, integrado en Sentence Transformers |
| jinaai/jina-embeddings-v3 | ~570 M | 8192 | multilingüe | CC BY-NC 4.0 (no comercial) | safetensors, PyTorch | Amplia, con trust_remote_code |

La comparativa se basa en características públicas de los modelos alternativos; no hay datos de rendimiento de esta exportación para comparar calidad de recuperación.

## Limitaciones y advertencias

- La model card es mínima: no documenta el esquema de cuantización, la calibración, la degradación esperada ni el runtime necesario para cargar el fichero `.det8`.
- El formato `.det8` no es estándar; sin el runtime del autor, el fichero es inutilizable. No se enlaza el repositorio del runtime en la información disponible.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni de validación por terceros.
- No se han publicado evaluaciones de calidad; la cuantización int8 puede degradar la precisión de los embeddings respecto al modelo original, especialmente en recuperación multi-vector.
- El modelo base BGE-M3 tiene limitaciones conocidas: sesgos heredados de los corpus de entrenamiento, riesgo de recuperar pasajes léxicamente similares pero semánticamente irrelevantes, y menor rendimiento en idiomas de bajos recursos.
- Aunque la licencia es MIT, conviene verificar que la conversión respeta los términos del modelo original y que el runtime del autor tiene licencia compatible para uso comercial.
- Para producción se recomienda usar BAAI/bge-m3 directamente o una cuantización estándar (ONNX int8, GGUF) con herramientas consolidadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iogioele/bge-m3-det-int8
- Modelo base BGE-M3: https://huggingface.co/BAAI/bge-m3
- Paper BGE-M3: https://arxiv.org/abs/2402.03216
