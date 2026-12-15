# Chottokun/ruri-v3-310m-lite

## Resumen

ruri-v3-310m-lite es una conversión optimizada del modelo de embeddings japonés cl-nagoya/ruri-v3-310m, desarrollada por el usuario Chottokun. Se trata de un modelo de extracción de características (feature-extraction) basado en ModernBERT que genera embeddings de 768 dimensiones para similitud semántica de texto en japonés. Su principal particularidad es que elimina por completo la dependencia de PyTorch y Transformers, funcionando exclusivamente con sentencepiece_lite, onnxruntime y numpy.

El modelo resuelve un problema práctico de despliegue: el peso de las dependencias de PyTorch (varios gigabytes) dificulta el uso en entornos serverless y de borde. Esta versión distribuye los pesos en formato ONNX (FP32 y FP16) y el tokenizador en formato FlatBuffers, con una implementación de inferencia independiente que mantiene equivalencia matemática con el modelo original (similitud coseno de 1.0000 frente a las salidas de PyTorch).

Es relevante porque demuestra una vía para llevar modelos de embeddings de calidad a entornos con restricciones severas de tamaño y arranque en frío, manteniendo la licencia Apache 2.0 del modelo base y sin requerir compilación de código C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 310M (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y FP16 (formatos ONNX) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16); tokenizador en FlatBuffers (.spm.fb) |

## Arquitectura y entrenamiento

El modelo deriva de cl-nagoya/ruri-v3-310m, un modelo de embeddings japonés basado en ModernBERT con dimensión de salida de 768. La arquitectura es un encoder transformer que produce representaciones vectoriales mediante mean pooling y normalización L2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

La innovación técnica de esta versión lite reside en la conversión y el empaquetado: los pesos originales en safetensors se convirtieron a ONNX en FP32 y FP16, el modelo SentencePiece se serializó en FlatBuffers para acceso mmap sin copia, y se añadió una implementación de inferencia independiente (ruri_v3_lite.py) que decodifica sin PyTorch. El tokenizador emplea SentencePiece Lite con Safe Boundary Pre-tokenization (SBP), lo que según el autor lo hace más de 13,4 veces más rápido que los Fast Tokenizers estándar de Hugging Face (aproximadamente 3,4 µs por frase). Además, selecciona automáticamente FP16 en GPUs modernas (RTX 3060 o superior, Ampere/Ada/Hopper) para aprovechar los Tensor Cores, y FP32 en Pascal (GTX 1080) o CPU.

## Capacidades

- Generación de embeddings de texto en japonés con dimensión de 768.
- Similitud semántica entre frases y documentos mediante producto escalar de vectores normalizados.
- Soporte de prefijos de tarea oficiales de ruri-v3 (por ejemplo, "検索クエリ:" para consultas y "文章:" para documentos).
- Inferencia 100% libre de PyTorch (Zero-Torch) con dependencias mínimas: sentencepiece_lite, onnxruntime, numpy y huggingface_hub.
- Tokenización multihilo ultrarrápida con SentencePiece Lite y FlatBuffers mmap.
- Selección automática de precisión (FP16/FP32) según la capacidad de cómputo de la GPU detectada vía ctypes.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en japonés: el modelo genera embeddings de consultas y documentos que permiten recuperar resultados por similitud coseno, usando los prefijos de tarea oficiales para separar consultas de pasajes.
- Sistemas de recuperación aumentada (RAG) en japonés: integrado en pipelines de recuperación documental, produce vectores de 768 dimensiones compatibles con bases vectoriales como FAISS o Qdrant sin necesidad de instalar PyTorch.
- Funciones serverless y entornos de borde: al eliminar PyTorch y no requerir compilación, el modelo es adecuado para AWS Lambda o Cloud Run con arranque en frío casi instantáneo y un footprint de dependencias mínimo.
- Deduplicación y agrupamiento de textos: permite calcular similitud entre documentos japoneses para eliminar duplicados o agrupar contenidos temáticamente.
- Clasificación de texto por similitud: comparando embeddings de entradas contra prototipos de cada clase se pueden construir clasificadores sin entrenamiento adicional.
- Sistemas de recomendación de contenido: los embeddings de artículos o productos japoneses permiten calcular vecinos más cercanos para sugerir contenido relacionado.
- Moderación o detección de similitud de contenido: comparar textos nuevos contra una base de referencia para detectar duplicados o contenido cercano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento proporcionada es la equivalencia matemática: similitud coseno de 1.0000 frente a las salidas oficiales de PyTorch (Mean Pooling + L2 normalization), y una velocidad de tokenización de aproximadamente 3,4 µs por frase (más de 13,4 veces más rápida que los Fast Tokenizers estándar de Hugging Face).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 310M parámetros, en FP32 serían aproximadamente 1,24 GB de pesos y en FP16 unos 620 MB, más overhead de activaciones.
- GPU recomendadas: RTX 3060 o superior (Ampere/Ada/Hopper) para FP16 con Tensor Cores; GTX 1080 (Pascal) o CPU usan FP32.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM en FP16; también funciona en CPU.
- Opciones de despliegue: onnxruntime (CPU) u onnxruntime-gpu (CUDA), con el wrapper ruri_v3_lite.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible para inferencia completa; solo se conoce el dato de tokenización (~3,4 µs por frase).
- El wheel precompilado (cp311-abi3) funciona en Python 3.11, 3.12, 3.13 y 3.14+ sobre Linux manylinux_2_28 x86_64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Chottokun/ruri-v3-310m-lite | 310M | no disponible | 768 | Apache 2.0 | ONNX (FP32/FP16) | Zero-Torch, solo japonés |
| cl-nagoya/ruri-v3-310m | 310M | no disponible | 768 | Apache 2.0 | safetensors | Modelo base original, requiere PyTorch |
| Otros modelos de embeddings japoneses | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta japonés; no está entrenado ni validado para otros idiomas.
- Es un modelo de embeddings, no un modelo generativo: no produce texto, no razona ni ejecuta tool calling.
- Riesgo de alucinación no aplica directamente, pero la calidad de la similitud semántica depende del dominio y del uso correcto de los prefijos de tarea; omitirlos puede degradar los resultados.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar el truncado de documentos largos con precisión.
- El modelo base es de 2024 y esta conversión se creó en 2026; no hay evidencia publicada de evaluaciones independientes sobre la versión lite.
- Aunque la licencia Apache 2.0 permite uso comercial, se deben mantener los avisos de modificación de la Sección 4 respecto al modelo base (Nagoya University NLP Laboratory) y a SentencePiece (Google LLC).
- El wheel precompilado está limitado a Linux x86_64 con Python 3.11+ (abi3); en otras plataformas habría que compilar o buscar alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de su funcionamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chottokun/ruri-v3-310m-lite
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Paper de Ruri (arXiv): https://arxiv.org/abs/2409.07737
- SentencePiece Lite: https://google.github.io/sentencepiece/lite/
- Repositorio de SentencePiece: https://github.com/google/sentencepiece
- Paper de SentencePiece (ACL): https://aclanthology.org/D18-2012
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
