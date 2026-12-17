# encoder-lab/multilingual-e5-small-onnx-q8

## Resumen

`encoder-lab/multilingual-e5-small-onnx-q8` es una exportación cuantizada a INT8 dinámico (formato ONNX) del modelo de embeddings `intfloat/multilingual-e5-small`, empaquetada para inferencia en navegador mediante `@huggingface/transformers` (transformers.js). El modelo original es un encoder basado en BERT orientado a `feature-extraction`, es decir, a generar representaciones vectoriales de texto para tareas de recuperación y similitud semántica.

La relevancia de esta variante radica en su tamaño reducido (el artefacto `onnx/model_quantized.onnx` ocupa 112,97 MB) y en su cuantización INT8 por canal con una fidelidad media de similitud coseno de 0,9958 frente al modelo FP32, lo que permite ejecutar búsqueda semántica y recuperación de información completamente en el cliente, sin backend, con un coste de memoria muy bajo.

El repositorio está publicado por EncoderLab y se utiliza en su Retrieval Playground interactivo. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), modelo base `intfloat/multilingual-e5-small` |
| Parametros totales | no disponible (no indicado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico por canal (`q8`, AVX2 via `optimum.onnxruntime`) |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero la ficha no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 112,97 MB) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer de tipo BERT, derivado de `intfloat/multilingual-e5-small`, especializado en `feature-extraction`. La conversión a ONNX se realizó con cuantización INT8 dinámica por canal mediante `optimum.onnxruntime`, con soporte AVX2, y se empaquetó para su uso con `@huggingface/transformers` en navegador.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO del modelo base. La innovación técnica destacable de esta variante es la cuantización INT8 con una fidelidad media de similitud coseno de 0,9958 respecto al modelo FP32, lo que permite reducir el tamaño del artefacto a 112,97 MB manteniendo prácticamente la calidad de los embeddings.

## Capacidades

- Generación de embeddings de texto para recuperación y similitud semántica (`feature-extraction`).
- Búsqueda semántica y recuperación de información (retrieval) mediante representaciones vectoriales.
- Convención E5: requiere prefijo `"query: "` en consultas y `"passage: "` en pasajes de documento.
- Pooling por media (`pooling: 'mean'`) y normalización (`normalize: true`) de los vectores de salida.
- Inferencia en navegador/cliente mediante transformers.js, sin servidor.
- Capacidades multilingües: el modelo base es multilingüe, aunque la ficha no detalla la lista de idiomas.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento (es un encoder de embeddings).

## Casos de uso

- Búsqueda semántica en el navegador: el modelo genera embeddings de consultas y documentos directamente en el cliente, permitiendo búsqueda sobre índices locales sin enviar datos a un servidor, gracias a su tamaño de 112,97 MB y su ejecución con transformers.js.
- Recuperación aumentada (RAG) en aplicaciones web ligeras: se usa para vectorizar pasajes (`"passage: "`) y consultas (`"query: "`) en pipelines de RAG que corren en el cliente o en entornos con recursos limitados.
- Clasificación y agrupamiento de textos por similitud: los embeddings normalizados permiten clustering y deduplicación de documentos mediante distancia coseno.
- Sistemas de recomendación de contenido: comparación de similitud semántica entre ítems y preferencias del usuario usando los vectores generados.
- Filtrado y moderación de contenido basado en similitud: detección de textos cercanos a patrones conocidos mediante comparación de embeddings.
- Búsqueda dentro de documentación técnica o bases de conocimiento offline: al ejecutarse en navegador, es adecuado para aplicaciones de escritorio web o PWA que necesitan búsqueda semántica sin conexión.
- Prototipado rápido en el Retrieval Playground de EncoderLab: el propio autor lo emplea para demostraciones interactivas de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento proporcionado es la fidelidad de cuantización: similitud coseno media de 0,9958 entre FP32 e INT8.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto ONNX cuantizado ocupa 112,97 MB; el modelo base `multilingual-e5-small` es pequeño y cabe holgadamente en memoria de cualquier equipo moderno.
- GPU recomendadas: no se especifican; al ser un modelo pequeño y orientado a ejecución en navegador, funciona en CPU.
- Cabe en GPU consumer: sí, con amplio margen (el modelo base small es de tamaño reducido).
- Opciones de despliegue: `@huggingface/transformers` (transformers.js) en navegador/JS; el formato ONNX también es compatible con ONNX Runtime en otros entornos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| encoder-lab/multilingual-e5-small-onnx-q8 | no disponible (base small) | no disponible | ONNX INT8 (112,97 MB) | MIT | Variante cuantizada para navegador |
| intfloat/multilingual-e5-small | no disponible | no disponible | safetensors (modelo base) | MIT | Modelo original FP32; mayor tamano, misma arquitectura |
| intfloat/multilingual-e5-base | no disponible | no disponible | safetensors | MIT | Version base de la familia E5, mayor capacidad |

No se dispone de datos de parámetros, contexto ni benchmarks en la información proporcionada para completar una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un generador de texto: no produce respuestas ni razonamiento, solo vectores.
- Requiere respetar la convención de prefijos E5 (`"query: "` y `"passage: "`); usarlo sin prefijos degrada la calidad de la recuperación.
- La cuantización INT8 introduce una pérdida mínima pero no nula (similitud coseno media de 0,9958 frente a FP32).
- No se detalla la lista de idiomas soportados ni la longitud máxima de contexto en la información disponible.
- Al estar orientado a transformers.js/navegador, el soporte en otros runtimes depende de la compatibilidad ONNX.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero los embeddings pueden reflejar sesgos del modelo base.
- Licencia MIT: permite uso comercial, pero los pesos y la arquitectura subyacentes mantienen la licencia del modelo original `intfloat/multilingual-e5-small`.

## Enlaces

- Hugging Face: https://huggingface.co/encoder-lab/multilingual-e5-small-onnx-q8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- EncoderLab Retrieval Playground: https://encoderlab.dev/playground
