# ariurez/pplx-embed-v2-context-9b-GGUF

## Resumen

`pplx-embed-v2-context-9b-GGUF` es una conversión a formato GGUF, solo texto, del modelo de embeddings contextuales `perplexity-ai/pplx-embed-v2-context-9b` de Perplexity AI, publicada por el usuario `ariurez`. El modelo original es un codificador de 9B de parámetros (7.945.073.152 parámetros según los metadatos del Hub) orientado a extracción de características y generación de embeddings contextuales de documentos y consultas, tarea clave en pipelines de recuperación aumentada (RAG) y búsqueda semántica.

La conversión elimina la torre de visión del modelo original y conserva la proyección de salida en FP32 en ambas cuantizaciones. El autor advierte de que la salida GGUF son vectores por token ya proyectados, y que para reproducir los embeddings contextuales del modelo original hay que seguir la tokenización de consulta y documento del modelo base, promediar sobre los spans de tokens correctos, aplicar `round(127 * tanh(x))` y normalizar L2 a 2048 o 1024 dimensiones. El pooling medio estándar del servidor no es suficiente.

Es relevante porque permite ejecutar un modelo de embeddings de casi 8.000 millones de parámetros en entornos con `llama.cpp`, algo imposible con los pesos originales en precisión completa en hardware de consumo, a costa de requerir un pipeline de postprocesado específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings contextuales, base transformer; torre de visión eliminada en esta conversión) |
| Parametros totales | 7.945.073.152 (9B nominales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (dos cuantizaciones publicadas; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 15.0 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `perplexity-ai/pplx-embed-v2-context-9b` en la información proporcionada. Por la nomenclatura y la etiqueta `contextual-embeddings`, se trata de un modelo de embeddings que produce representaciones dependientes del contexto (vectores por token proyectados) en lugar de un único vector por secuencia, lo que exige promediar sobre spans de tokens concretos para obtener el embedding final.

La conversión a GGUF, realizada por `ariurez`, omite la torre de visión del modelo original y mantiene la proyección de salida en FP32 en ambas cuantizaciones. El autor indica que fue probada con `llama.cpp` sin modificar en el commit `e31e6819bec09ae00af5a2a25ea3d90ba03bd36c` y con el pooling desactivado, y que el pipeline de reproducción requiere tokenización específica de consulta y documento, promediado por spans, cuantización `round(127 * tanh(x))` y normalización L2 a 2048 o 1024 dimensiones.

## Capacidades

- Generación de embeddings contextuales de texto (pipeline `feature-extraction`).
- Producción de vectores por token proyectados, aptos para construir embeddings de consulta y de documento mediante promediado por spans.
- Soporte de dimensiones de salida de 2048 y 1024 tras normalización L2.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- Capacidad multimodal (visión) del modelo base no disponible en esta conversión: la torre de visión se ha eliminado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica y RAG: usar el modelo para indexar documentos y consultas en un sistema de recuperación; su naturaleza contextual permite representaciones más precisas que modelos de embeddings estáticos, siempre que se implemente el postprocesado de promediado por spans y normalización L2 descrito por el autor.
- Reordenación (reranking) de pasajes recuperados: calcular similitud coseno entre el embedding de la consulta y los embeddings de los candidatos para reordenar resultados de un primer recuperador léxico o denso.
- Deduplicación y clustering de documentos: generar embeddings normalizados a 1024 o 2048 dimensiones y agrupar documentos similares en pipelines de curación de datos.
- Clasificación zero-shot por similitud: comparar el embedding de un texto contra embeddings de etiquetas descriptivas para clasificar sin entrenamiento supervisado.
- Detección de similitud en bases de conocimiento internas: desplegar con `llama.cpp` en infraestructura propia y servir embeddings a través de la API compatible de `llama.cpp` para alimentar un índice vectorial.
- Evaluación de calidad de recuperación: usar el modelo como referencia para medir la cobertura semántica de un corpus antes de entrenar un recuperador específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 7.945.073.152 parámetros, en cuantización de 4 bits se situaría aproximadamente en 4-5 GB de pesos, y en 8 bits en torno a 8-9 GB, más overhead de contexto y activaciones (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) en cuantizaciones bajas, y en A100/H100 sin problema; no confirmado en la información.
- Compatibilidad con GPU de consumo: probable en cuantizaciones de 4-8 bits según el tamaño del repo (15.0 GB en total para las dos cuantizaciones publicadas), pero no verificado.
- Opciones de despliegue: `llama.cpp` (probado en el commit `e31e6819bec09ae00af5a2a25ea3d90ba03bd36c` con pooling desactivado); endpoints compatibles del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ariurez/pplx-embed-v2-context-9b-GGUF | 7.945.073.152 | no disponible | GGUF | MIT | Conversión solo texto; requiere postprocesado específico |
| perplexity-ai/pplx-embed-v2-context-9b | no disponible | no disponible | no disponible | no disponible | Modelo base original, con torre de visión |
| Otros modelos de embeddings | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El pooling medio estándar del servidor de `llama.cpp` no es suficiente para reproducir los embeddings contextuales; es obligatorio implementar el pipeline de tokenización, promediado por spans, `round(127 * tanh(x))` y normalización L2.
- La torre de visión del modelo base ha sido eliminada: no hay capacidades multimodales.
- No se documentan idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-17: no hay evidencia de uso en producción ni validación comunitaria.
- La licencia MIT del repositorio de conversión no garantiza que los términos del modelo base sean idénticos; conviene verificar la licencia de `perplexity-ai/pplx-embed-v2-context-9b` antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de embeddings, el riesgo se traslada a sesgos en la recuperación y similitud semántica.
- No se han publicado benchmarks que permitan estimar la calidad de los embeddings frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ariurez/pplx-embed-v2-context-9b-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-9b
- Revisión del modelo base referenciada: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-9b/tree/dab89ff203fc943c4ca16e51c5882ff92790d758
- `llama.cpp` (commit de prueba): https://github.com/ggml-org/llama.cpp/commit/e31e6819bec09ae00af5a2a25ea3d90ba03bd36c
