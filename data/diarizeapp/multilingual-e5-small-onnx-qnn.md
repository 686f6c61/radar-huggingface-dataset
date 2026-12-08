# diarizeapp/multilingual-e5-small-onnx-qnn

## Resumen

`diarizeapp/multilingual-e5-small-onnx-qnn` es una conversión precompilada del modelo de embeddings `intfloat/multilingual-e5-small` a formato ONNX con el Execution Provider QNN de Qualcomm, dirigida específicamente al Hexagon HTP del SoC Snapdragon X Elite. El modelo base es un transformer BERT pequeño (familia E5) orientado a la generación de embeddings de frases multilingües, y esta conversión lo empaqueta en "buckets" de longitud de secuencia fija (64, 128 y 256 tokens) con el grafo completamente compilado para la NPU, sin nodos de fallback a CPU.

El objetivo de esta conversión es permitir la extracción de embeddings vectoriales íntegramente en la NPU de portátiles Windows on ARM con Snapdragon X Elite, dentro de la aplicación Diarize Director's Studio del autor. Es relevante para desarrolladores que necesiten ejecutar búsqueda semántica, clustering o diarización ligera en hardware ARM con aceleración NPU y bajo consumo, evitando la sobrecarga de un runtime de inferencia generalista.

La conversión mantiene una fidelidad numérica prácticamente exacta respecto a PyTorch (coseno medio de 0.999999) y ofrece latencias p50 de 5,76 ms, 9,62 ms y 20,97 ms para los buckets de 64, 128 y 256 tokens respectivamente. El repo ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (modelo base intfloat/multilingual-e5-small) |
| Parametros totales | 118 M (heredados del modelo E5-small; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Buckets fijos de 64, 128 y 256 tokens (secuencia máxima empaquetada) |
| Tipos de cuantizacion | FP16 (precompilado para Hexagon HTP) |
| Idiomas soportados | Multilingüe (heredado del modelo base; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX con EPContext QNN (encoder_b64_qnn_ctx.onnx, encoder_b128_qnn_ctx.onnx, encoder_b256_qnn_ctx.onnx) |

## Arquitectura y entrenamiento

El modelo subyacente es `intfloat/multilingual-e5-small`, un transformer de tipo BERT pequeño entrenado con el objetivo de embeddings de frases E5 (EmbEddings from bidirEctional Encoder rEpresentations), que combina aprendizaje contrastivo sobre pares texto-texto con datos multilingües. Esta versión concreta no añade entrenamiento: es una conversión de inferencia que preserva los pesos del modelo original y los compila para el Hexagon HTP mediante el QNN Execution Provider de ONNX Runtime.

La innovación técnica de esta distribución es el empaquetado en buckets de longitud fija (64, 128 y 256) con EPContext precompilado, lo que elimina la compilación en tiempo de ejecución y garantiza `other_nodes == 0`, es decir, el 100% del grafo se ejecuta en la NPU sin nodos de fallback a CPU. El autor reporta una fidelidad de coseno medio de 0.999999 frente a la implementación en PyTorch en los tres buckets, lo que indica que la conversión FP16 apenas introduce degradación numérica. No se documentan detalles sobre el proceso de cuantización más allá del formato FP16 ni sobre el dataset de calibración.

## Capacidades

- Generación de embeddings de frases y textos para búsqueda semántica y similitud vectorial.
- Extracción de características (`feature-extraction`) multilingüe, heredada del modelo E5-small.
- Ejecución íntegra en NPU Hexagon HTP del Snapdragon X Elite, sin nodos de CPU.
- Soporte de secuencias de hasta 256 tokens mediante buckets precompilados (64, 128 y 256).
- Adecuado para tareas de diarización y clustering de hablantes en la aplicación Diarize Director's Studio.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica local en portátiles Windows on ARM: el modelo genera embeddings de consultas y documentos en la NPU con latencias de 5-21 ms, permitiendo índices vectoriales en tiempo real sin cargar la CPU ni la GPU.
- Diarización de hablantes asistida: dentro de Diarize Director's Studio, los embeddings de segmentos de audio transcritos permiten agrupar intervenciones por hablante usando similitud de coseno, con el bucket de 64 o 128 tokens para segmentos cortos.
- Clasificación y clustering de textos multilingües en el borde: agrupar tickets, correos o reseñas por temática ejecutando el encoder en la NPU y reduciendo el consumo energético frente a alternativas en CPU.
- Deduplicación y detección de near-duplicates en corpus multilingües: calcular embeddings de cada documento y comparar por similitud, aprovechando la fidelidad numérica de la conversión (coseno 0.999999) para mantener consistencia con pipelines basados en PyTorch.
- RAG ligero en aplicaciones de escritorio: indexar y recuperar fragmentos de documentación local en un portátil Snapdragon X Elite sin depender de servicios en la nube, usando el bucket de 256 tokens para pasajes más largos.
- Filtrado y enrutamiento de contenido en aplicaciones de accesibilidad o productividad: clasificar texto por intención o temática en tiempo real en la NPU mientras la CPU atiende otras tareas de la aplicación.

## Benchmarks y rendimiento

La model card únicamente reporta métricas de fidelidad y latencia de la conversión, no benchmarks de calidad de embeddings (MMLU, MTEB, etc.).

| Bucket | Wrapper | Tamano binario | Nodos CPU fallback | Coseno medio vs PyTorch | Latencia NPU p50 |
|---:|---|---:|---:|---:|---:|
| 64 | encoder_b64_qnn_ctx.onnx | 44,0 MB | 0 | 0,999999 | 5,76 ms |
| 128 | encoder_b128_qnn_ctx.onnx | 44,9 MB | 0 | 0,999999 | 9,62 ms |
| 256 | encoder_b256_qnn_ctx.onnx | 46,9 MB | 0 | 0,999999 | 20,97 ms |

No se han publicado resultados de benchmarks de calidad (MTEB u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm Snapdragon X Elite con NPU Hexagon HTP; la conversión está compilada específicamente para esta plataforma.
- VRAM/uso de memoria: no disponible; el modelo se ejecuta en la NPU y los binarios ocupan entre 44 y 47 MB cada uno.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el artefacto está compilado para QNN/Hexagon y no para CUDA.
- GPU de consumo: no aplicable; no cabe esperar ejecución en GPUs de consumo porque el EPContext está ligado al HTP de Qualcomm.
- Opciones de despliegue: ONNX Runtime con el Execution Provider QNN en Windows on ARM; requiere el SDK/runtime de Qualcomm compatible con Snapdragon X Elite.
- Latencia: p50 de 5,76 ms (bucket 64), 9,62 ms (bucket 128) y 20,97 ms (bucket 256) según el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/multilingual-e5-small-onnx-qnn | 118 M (heredado) | Buckets 64/128/256 | ONNX QNN EPContext | MIT | Hugging Face |
| intfloat/multilingual-e5-small | 118 M | 512 tokens | safetensors / PyTorch | MIT | Hugging Face |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | safetensors / PyTorch | MIT | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 118 M | 128 tokens | safetensors / PyTorch | Apache 2.0 | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia; no se dispone de datos de rendimiento comparativo (MTEB) en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para el Hexagon HTP del Snapdragon X Elite; no es portable a otras NPU, GPUs o CPUs sin recompilación.
- La longitud de secuencia está limitada a buckets fijos de 64, 128 o 256 tokens; entradas más largas requieren truncado o segmentación.
- No se documentan los idiomas concretos cubiertos, aunque el modelo base es multilingüe; conviene validar el rendimiento en el idioma objetivo.
- Al ser un modelo de embeddings, puede producir similitudes engañosas en dominios muy especializados; no genera texto ni razona.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base E5-small, no evaluado en esta conversión.
- La licencia MIT se aplica a esta conversión; deben respetarse también las condiciones del modelo base `intfloat/multilingual-e5-small`.
- No se han publicado evaluaciones de calidad de embeddings (MTEB) específicas para esta conversión; la única métrica es la fidelidad numérica frente a PyTorch.
- El uso en producción requiere verificar la compatibilidad del runtime QNN y del driver de la NPU en el dispositivo destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/multilingual-e5-small-onnx-qnn
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Paper E5 (Multilingual E5 Text Embeddings): https://arxiv.org/abs/2402.05672
- ONNX Runtime QNN Execution Provider: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
