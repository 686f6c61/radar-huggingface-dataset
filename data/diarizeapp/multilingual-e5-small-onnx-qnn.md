# diarizeapp/multilingual-e5-small-onnx-qnn

## Resumen

Multilingual-E5-Small (Qualcomm Hexagon HTP QNN EPContext) es una conversión precompilada del modelo de embeddings `intfloat/multilingual-e5-small` para ejecutarse íntegramente en la NPU Hexagon de los procesadores Qualcomm Snapdragon X Elite. Lo publica el autor `diarizeapp` como artefacto auxiliar de su aplicación Diarize Director's Studio, y su función es acelerar el cálculo de embeddings multilingües en hardware ARM para Windows sin recurrir a la GPU ni a la CPU.

El modelo base es un transformer tipo BERT de pequeño tamaño (aproximadamente 118 millones de parámetros) orientado a la generación de representaciones vectoriales de frases y pasajes, con soporte multilingüe y una ventana de contexto de 512 tokens. Esta versión concreta no reentrena ni modifica los pesos: únicamente los empaqueta en formato ONNX con contextos EPContext de QNN, con precisión FP16 y tres variantes de longitud de secuencia (64, 128 y 256 tokens).

Su relevancia es práctica: demuestra un caso de despliegue 100 % en NPU (`other_nodes == 0`) con una fidelidad numérica prácticamente idéntica a PyTorch (coseno medio de 0.999999) y latencias de 5,76 a 20,97 ms según el bucket. Es un artefacto muy específico, no un modelo de propósito general, y su utilidad queda circunscrita a pipelines de embeddings sobre Snapdragon X Elite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (modelo base `intfloat/multilingual-e5-small`) |
| Parametros totales | no disponible (el modelo base E5-small ronda los 118 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | buckets de 64, 128 y 256 tokens (el modelo base admite hasta 512) |
| Tipos de cuantizacion | FP16 (precompilado para Hexagon HTP); no se documentan otras variantes |
| Idiomas soportados | multilingue (el modelo base E5 cubre alrededor de 100 idiomas; no se detalla la lista en la informacion disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX con EPContext de QNN (`encoder_b64_qnn_ctx.onnx`, `encoder_b128_qnn_ctx.onnx`, `encoder_b256_qnn_ctx.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es `intfloat/multilingual-e5-small`, un encoder transformer bidireccional de la familia BERT entrenado con objetivos contrastivos para embeddings de texto. Esta publicación no incluye información sobre el dataset de entrenamiento, el número de tokens ni si hubo fases de ajuste fino con RLHF o DPO; esos detalles corresponden a la model card del modelo original, no a este repositorio.

La innovación técnica de este artefacto está en el empaquetado: se generan tres binarios ONNX con contextos EPContext precompilados para el backend QNN del Hexagon HTP, con precisión FP16 y sin nodos de fallback a CPU (`other_nodes == 0`). El resultado son tres wrappers de 44,0 MB (bucket 64), 44,9 MB (bucket 128) y 46,9 MB (bucket 256), con una fidelidad frente a PyTorch de 0.999999 en coseno medio. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de embeddings de frases y pasajes para búsqueda semántica, similitud y agrupamiento.
- Soporte multilingüe heredado del modelo base E5, sin lista de idiomas detallada en la información disponible.
- Ejecución íntegra en NPU Hexagon del Snapdragon X Elite, sin nodos en CPU.
- Tres buckets de secuencia (64, 128 y 256 tokens) para ajustar latencia y memoria al caso de uso.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un encoder de embeddings.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio ARM: el modelo indexa y consulta documentos en el propio dispositivo usando la NPU, con latencias de 5,76 ms por frase corta en el bucket de 64 tokens.
- Deduplicación y agrupamiento de textos multilingües: útil para consolidar registros, correos o tickets en un pipeline que corre en segundo plano sin consumir GPU.
- Diarización y etiquetado de hablantes: es el caso de uso declarado por el autor, integrado en Diarize Director's Studio para generar representaciones de segmentos de audio transcritos.
- Clasificación de intenciones en asistentes de voz: los embeddings de utterances cortas encajan en el bucket de 64 tokens con latencia inferior a 6 ms.
- Filtrado de contenido y moderación en local: comparar la similitud de mensajes frente a un conjunto de referencia sin enviar datos a la nube.
- Recuperación aumentada (RAG) en portátiles Snapdragon: indexación de fragmentos de hasta 256 tokens para un almacén vectorial local en aplicaciones de productividad.
- Detección de plagio o similitud entre documentos: comparación por coseno de embeddings de pasajes de hasta 256 tokens en el dispositivo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de fidelidad y latencia en NPU, no de calidad en tareas estándar (MMLU, MTEB, etc.).

| Bucket | Binario | Tamano | Nodos en CPU | Coseno medio vs PyTorch | p50 en NPU |
|---:|---|---:|---:|---:|---:|
| 64 | `encoder_b64_qnn_ctx.onnx` | 44,0 MB | 0 | 0.999999 | 5,76 ms |
| 128 | `encoder_b128_qnn_ctx.onnx` | 44,9 MB | 0 | 0.999999 | 9,62 ms |
| 256 | `encoder_b256_qnn_ctx.onnx` | 46,9 MB | 0 | 0.999999 | 20,97 ms |

No se han publicado resultados de benchmarks de calidad (MTEB u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: procesador Qualcomm Snapdragon X Elite con NPU Hexagon HTP; los binarios están precompilados para ese backend y no son portables a otras NPU sin recompilación.
- VRAM: no aplica; el modelo se ejecuta en la NPU y el repositorio ocupa 0,3 GB en disco.
- GPU: no requiere GPU dedicada; no se documenta soporte para A100, H100 ni RTX 4090 en esta variante.
- GPU de consumo: irrelevante para este artefacto, diseñado para NPU integrada.
- Despliegue: ONNX Runtime con el execution provider QNN y los EPContext precompilados; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 de 5,76 ms (bucket 64), 9,62 ms (bucket 128) y 20,97 ms (bucket 256) en Snapdragon X Elite.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `diarizeapp/multilingual-e5-small-onnx-qnn` | no disponible (base E5-small) | buckets de 64, 128 y 256 | NPU Hexagon (Snapdragon X Elite) | MIT | Hugging Face |
| `intfloat/multilingual-e5-small` | no disponible | 512 tokens | CPU/GPU (PyTorch) | MIT | Hugging Face |
| Otras conversiones ONNX de E5-small | no disponible | según exportacion | CPU/GPU (ONNX Runtime) | MIT | Hugging Face |

La comparación con alternativas de la misma categoría (por ejemplo, otros encoders multilingües pequeños como LaBSE o paraphrase-multilingual-MiniLM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Específico de hardware: solo funciona en Snapdragon X Elite con el backend QNN y Hexagon HTP; no es portable a otras NPU ni a GPU sin recompilar.
- Longitud limitada: los buckets llegan a 256 tokens, por debajo de los 512 del modelo base; textos más largos requieren troceado.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling.
- Sesgos: no se documentan análisis de sesgo para esta conversión; hereda los del modelo base E5, no evaluados aquí.
- Alucinación: no aplica en el sentido generativo, pero la similitud semántica puede producir falsos positivos en tareas de recuperación o deduplicación.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias de ONNX Runtime y QNN.
- Madurez: repositorio con 21 descargas, 0 likes y publicado el 30 de noviembre de 2026; sin señales de mantenimiento ni de comunidad.
- Producción: la fidelidad numérica es alta (0.999999), pero no hay benchmarks de calidad de embeddings publicados para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/multilingual-e5-small-onnx-qnn
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
