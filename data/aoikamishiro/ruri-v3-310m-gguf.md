# aoikamishiro/ruri-v3-310m-GGUF

## Resumen

ruri-v3-310m-GGUF es la conversión a formato GGUF (F16) del modelo de embeddings `cl-nagoya/ruri-v3-310m`, realizada por el usuario aoikamishiro para su uso con llama.cpp. El modelo original, desarrollado por cl-nagoya (Nagoya University), es un encoder de tipo ModernBERT especializado en japonés y orientado a tareas de extracción de características y recuperación de información (retrieval). Con 314.611.968 parámetros, produce representaciones vectoriales de texto que permiten búsqueda semántica sobre corpus en japonés.

La relevancia de esta conversión radica en que habilita la inferencia del modelo en CPU mediante llama.cpp sin dependencias de PyTorch, manteniendo una equivalencia numérica prácticamente exacta con el modelo original (coseno medio de 1.00000 en textos sin saltos de línea). El autor ajustó la exportación del tokenizador Unigram para que llama.cpp lo procese correctamente y documenta una limitación importante: las diferencias en cómo se tokenizan saltos de línea y tabuladores respecto al original.

El modelo está pensado exclusivamente para generar embeddings y no para generación de texto. Su licencia es Apache 2.0 y el idioma soportado es únicamente el japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder basado en transformer, según etiquetas del repositorio) |
| Parametros totales | 314.611.968 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | F16 (único archivo GGUF publicado) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base `cl-nagoya/ruri-v3-310m` es un encoder de la familia ModernBERT, etiquetado en el repositorio como `modernbert`. Con 314,6 millones de parámetros, está orientado a la extracción de características y a la producción de embeddings para búsqueda semántica y retrieval de texto en japonés. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF/DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica relevante de esta publicación es la conversión a GGUF: el autor empleó el script `convert_hf_to_gguf.py` de llama.cpp (commit `7b923e60af99239b876f33c192b736623ab573cf`) sobre la revisión `18b60fb8c2b9df296fb4212bb7d23ef94e579cd3` del modelo original, modificando únicamente la exportación del tokenizador. Dado que el tokenizador original es Unigram, se configuró `tokenizer.ggml.model` como `t5` (la implementación de Unigram en llama.cpp) y se desactivó el prefijo de espacio inicial. Los pesos se convirtieron a F16 sin entrenamiento adicional. El autor advierte que llama.cpp no descompone en tokens de bytes los caracteres fuera del vocabulario, por lo que saltos de línea, tabuladores, emojis y algunos kanji (como «𠮷») se tokenizan de forma distinta al modelo original.

## Capacidades

- Extracción de características y generación de embeddings de texto en japonés.
- Recuperación de información (retrieval) mediante similitud vectorial; el modelo requiere prefijos específicos (`検索クエリ: ` para consultas y `検索文書: ` para documentos, según la model card).
- Compatibilidad con inferencia en CPU a través de llama.cpp en modo embedding (`--embedding`).
- Soporte de endpoints compatibles (etiqueta `endpoints_compatible` del repositorio).
- No es un modelo de generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling, soporte de agentes ni capacidades de visión o audio.
- Uso multilingüe limitado: el idioma declarado es únicamente japonés.

## Casos de uso

- Búsqueda semántica sobre corpus en japonés: indexar documentos como embeddings y recuperar por similitud; el modelo está diseñado para retrieval y funciona con los prefijos de consulta y documento indicados.
- Motor de búsqueda interna documental: desplegar `llama-server --embedding` en CPU para generar embeddings de un catálogo de documentos técnicos en japonés y servir consultas de retrieval sin GPU.
- Sistemas de recomendación basados en texto: vectorizar descripciones, titulares o fichas de producto en japonés y calcular vecinos más cercanos.
- Detección de duplicados y clustering temático: agrupar grandes volumens de texto japonés por similitud coseno de sus embeddings.
- Clasificación de documentos/augmentación de features: usar los vectores como entrada para clasificadores descendentes o recuperación aumentada (RAG) con corpus japonés.
- Despliegue en entornos con restricciones de hardware: al ser un GGUF de F16 ejecutable con llama.cpp, puede integrarse en sistemas sin GPU o en nodos CPU.
- Filtrado de duplicados en pipelines de datos de entrenamiento en japonés: comparar embeddings para detectar contenido redundante.

## Benchmarks y rendimiento

El autor publica una comparativa entre el GGUF en llama-server (CPU) y el modelo original en Transformers (float32), centrada en equivalencia numérica, no en calidad de retrieval:

| Comparación | Resultado |
|---|---|
| Coincidencia de segmentación (100 documentos técnicos japoneses sin saltos de línea y 12 consultas) | 112 / 112 |
| Similitud coseno de embeddings | media 1.00000, mínima 1.00000 |
| Coincidencia de top-10 en retrieval (12 consultas) | 10 de 10 en las 12 consultas |
| Similitud con 60 documentos con saltos de línea (sin normalizar) | media 0.98725, mínima 0.97075 |
| Misma comparación tras sustituir saltos de línea por espacios en ambos modelos | media 0.99993, mínima 0.99789 |

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB u otros) en la información disponible. El autor indica explícitamente que no se verificó en GPU.

## Requisitos de hardware

- VRAM estimada en FP16: alrededor de 0,63 GB solo de pesos (314,6 M × 2 bytes), más overhead de contexto y buffers de llama.cpp; caben fácilmente en cualquier GPU consumer.
- GPU compatibles: cualquier GPU consumer con ≥2 GB de VRAM sirve para F16 en inferencia de embedding; no se requiere A100/H100.
- CPU: es el escenario validado por el autor, dado que la comparativa se hizo con llama-server en CPU.
- Opciones de despliegue: `llama-server` de llama.cpp con `--embedding -c 8192 -b 8192 -ub 8192`; el formato GGUF también permite otros frontales de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.
- Restricción práctica: sustituir saltos de línea y tabuladores por espacios antes de pasar el texto para evitar diferencias de tokenización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| aoikamishiro/ruri-v3-310m-GGUF | 314,6 M | 8192 en el ejemplo de uso | japonés | Apache 2.0 | GGUF (F16) | Conversión no oficial para llama.cpp |
| cl-nagoya/ruri-v3-310m | 314,6 M (metadatos) | no disponible | japonés | Apache 2.0 | pesos Transformers | Modelo base original, en Transformers |
| Otras variantes ruri-v3 | no disponible | no disponible | japonés | Apache 2.0 | no disponible | Existen otros tamaños en la familia ruri-v3, sin datos concretos aquí |

No se dispone de datos factuales sobre modelos comparables adicionales (por ejemplo, encoders japoneses de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede responder preguntas ni generar texto.
- Tokenización divergente con saltos de línea, tabuladores, emojis y algunos kanji (como «𠮷»): llama.cpp no los descompone en tokens de bytes, por lo que conviene normalizarlos a espacios antes de la inferencia.
- La comparativa de equivalencia se realizó en CPU con float32 de referencia; no se verificó en GPU.
- Uso limitado al japonés; el rendimiento en otros idiomas no está cubierto por la documentación.
- Riesgo de sesgos: no documentados en la model card proporcionada, pero el modelo se entrenó presumiblemente sobre datos en japonés y hereda los sesgos del corpus original.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir vecinos incorrectos en consultas fuera de dominio.
- La conversión es no oficial: el autor advierte que no es una distribución oficial de cl-nagoya, por lo que la trazabilidad depende de respetar la revisión y el commit indicados.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de copyright y la licencia, y no otorga garantías.
- Para retrieval correcto hay que aplicar los prefijos exactos (`検索クエリ: ` y `検索文書: `) y consultar la model card del modelo base para el resto de prefijos.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/aoikamishiro/ruri-v3-310m-GGUF
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m
