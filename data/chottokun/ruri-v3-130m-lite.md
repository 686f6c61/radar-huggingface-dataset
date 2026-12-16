# Chottokun/ruri-v3-130m-lite

## Resumen

ruri-v3-130m-lite es una conversión optimizada del modelo de embeddings japonés cl-nagoya/ruri-v3-130m, desarrollado por Chottokun sobre el trabajo original del laboratorio de PLN de la Universidad de Nagoya. Se trata de un modelo de extracción de características (feature-extraction) basado en ModernBERT con 130 millones de parámetros y vectores de 512 dimensiones, diseñado para generar embeddings de frases y documentos en japonés.

Su principal aportación es la eliminación completa de la dependencia de PyTorch y Transformers: la inferencia se realiza exclusivamente con sentencepiece_lite, onnxruntime y numpy, lo que reduce el peso del entorno de ejecución a unos pocos cientos de megabytes frente a los gigabytes habituales. Esto lo hace adecuado para entornos serverless (AWS Lambda, Google Cloud Run) y dispositivos edge con arranque en frío instantáneo.

La conversión mantiene equivalencia matemática con el modelo original (similitud coseno de 1.0000 frente a las salidas oficiales en PyTorch con mean pooling y normalización L2) y ofrece conmutación automática entre ONNX FP16 en GPU modernas y FP32 en CPU o GPUs Pascal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 130 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX FP32 y ONNX FP16 |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16); tokenizador en FlatBuffers (.spm.fb) |

## Arquitectura y entrenamiento

El modelo deriva de cl-nagoya/ruri-v3-130m, un encoder basado en ModernBERT de 130 millones de parámetros que produce embeddings de 512 dimensiones. La inferencia aplica mean pooling seguido de normalización L2, y utiliza prefijos de tarea oficiales de ruri-v3 (por ejemplo, "検索クエリ:" para consultas y "文章:" para documentos) para distinguir el rol de cada texto en tareas de recuperación.

La versión lite no reentrena el modelo: convierte los pesos originales en Safetensors a ONNX en precisión FP32 y FP16, transforma el modelo SentencePiece oficial a serialización FlatBuffers y añade una implementación de inferencia independiente (ruri_v3_lite.py) desacoplada de PyTorch y Transformers. El tokenizador emplea SentencePiece Lite con Safe Boundary Pre-tokenization (SBP) y mmap de FlatBuffers sin copia, lo que según el autor es unas 13,4 veces más rápido que los Fast Tokenizers de Hugging Face (aproximadamente 3,4 µs por frase). La selección de precisión es adaptativa: consulta la Compute Capability de la GPU mediante ctypes y carga FP16 en Ampere/Ada/Hopper (RTX 3060 en adelante) o FP32 en Pascal (GTX 1080) y CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO.

## Capacidades

- Generación de embeddings de frases y documentos en japonés con vectores normalizados de 512 dimensiones.
- Similitud semántica entre textos mediante producto escalar (similitud coseno).
- Recuperación de información (retrieval) con prefijos de tarea específicos para consultas y documentos.
- Tokenización multihilo rápida con SentencePiece Lite y Safe Boundary Pre-tokenization.
- Ejecución sin PyTorch ni Transformers, solo con sentencepiece_lite, onnxruntime y numpy.
- Conmutación automática FP16/FP32 según el hardware detectado.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en japonés: indexar documentos con el prefijo "文章:" y consultas con "検索クエリ:", y recuperar los más relevantes por similitud coseno. El modelo está entrenado específicamente para este patrón de prefijos.
- Funciones serverless de recuperación: al no requerir PyTorch, el paquete cabe en los límites de tamaño de AWS Lambda o Cloud Run y arranca en frío en milisegundos, ideal para endpoints de búsqueda bajo demanda.
- Deduplicación y clustering de textos: generar embeddings de un corpus japonés y agrupar por similitud para eliminar duplicados o clasificar documentos sin etiquetas.
- Sistemas RAG en japonés: usar los embeddings como componente de recuperación en pipelines de generación aumentada, combinándolos con un modelo generativo que consuma los fragmentos recuperados.
- Filtrado de contenido y moderación: comparar mensajes entrantes contra embeddings de referencia de contenido prohibido o spam para detectar coincidencias semánticas.
- Recomendación de artículos o productos: calcular la similitud entre la descripción de un ítem y el historial o preferencias del usuario expresadas en texto japonés.
- Búsqueda en dispositivos edge: desplegar en equipos con CPU sin GPU ni entorno de aprendizaje profundo, aprovechando la carga FP32 y el tokenizador ligero para aplicaciones offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la equivalencia numérica con el modelo original (similitud coseno de 1.0000 frente a las salidas de PyTorch) y la velocidad del tokenizador (aproximadamente 3,4 µs por frase, 13,4 veces más rápido que los Fast Tokenizers de Hugging Face). No se han facilitado cifras de latencia de inferencia ni throughput del encoder ONNX.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 130 millones de parámetros; en FP32 ocupa aproximadamente 520 MB de pesos y en FP16 unos 260 MB, más el overhead de activaciones y del runtime ONNX.
- GPU recomendadas: RTX 3060 o superior (Ampere, Ada, Hopper) para aprovechar FP16 y Tensor Cores; GTX 1080 (Pascal) funciona en FP32.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: onnxruntime (CPU) u onnxruntime-gpu (CUDA) con el wrapper ruri_v3_lite; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles para la inferencia del encoder; solo se conoce el rendimiento del tokenizador (aproximadamente 3,4 µs por frase).
- El wheel de sentencepiece_lite incluido es cp311-abi3 para Linux manylinux_2_28 x86_64 y funciona en Python 3.11 a 3.14+.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensiones | Licencia | Runtime |
|---|---|---|---|---|---|
| ruri-v3-130m-lite | 130 M | no disponible | 512 | Apache 2.0 | ONNX + sentencepiece_lite (sin PyTorch) |
| cl-nagoya/ruri-v3-130m | 130 M | no disponible | 512 | Apache 2.0 | PyTorch + Transformers |
| Otros modelos de embeddings japoneses | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original del que deriva, ya que la información disponible no incluye otros modelos de embeddings japoneses con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta japonés; no está entrenado ni validado para otros idiomas.
- Es un modelo de embeddings, no generativo: no produce texto, no hace tool calling ni razonamiento.
- Riesgo de alucinación no aplicable en el sentido generativo, pero la calidad de la recuperación depende de usar los prefijos de tarea correctos ("検索クエリ:" y "文章:"); omitirlos puede degradar la similitud.
- La longitud máxima de contexto no está documentada en la información disponible, lo que impide planificar el truncado de documentos largos con precisión.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener los avisos de copyright y las notas de modificación de los componentes upstream (ruri-v3-130m de la Universidad de Nagoya y SentencePiece de Google).
- El wheel precompilado de sentencepiece_lite solo cubre Linux x86_64 con Python 3.11+; en otras plataformas (macOS, Windows, ARM) sería necesario compilar o buscar alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni informes de producción.
- La conmutación automática FP16/FP32 depende de la detección de Compute Capability vía ctypes; en entornos con drivers o GPUs no estándar conviene verificar manualmente la precisión cargada.

## Enlaces

- Hugging Face: https://huggingface.co/Chottokun/ruri-v3-130m-lite
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-130m
- Paper de Ruri (arXiv): https://arxiv.org/abs/2409.07737
- SentencePiece Lite: https://google.github.io/sentencepiece/lite/
- Repositorio de SentencePiece: https://github.com/google/sentencepiece
- Paper de SentencePiece: https://aclanthology.org/D18-2012
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
