# Chottokun/multilingual-e5-base-lite

## Resumen

`multilingual-e5-base-lite` es una reempaquetación del modelo de embeddings `intfloat/multilingual-e5-base` de Microsoft, publicada por el usuario Chottokun, que permite ejecutar el modelo sin PyTorch ni Transformers (enfoque "zero-torch"). El modelo original es un transformer de tipo encoder con 278 millones de parámetros, entrenado para generar representaciones vectoriales de texto multilingües mediante similitud semántica, y esta variante lo convierte a formato ONNX (FP32, FP16 e INT8 sin FP16) y sustituye el tokenizador oficial por una versión FlatBuffers (`.spm.fb`) procesada con la librería `sentencepiece_lite`.

La relevancia de esta ficha radica en que elimina la dependencia de PyTorch y Transformers, reduciendo el peso del entorno de ejecución y facilitando el despliegue en entornos con restricciones de tamaño o de compilación (sin necesidad de compilar C++ en tiempo de instalación, ya que se distribuyen wheels precompiladas). El repositorio ocupa 3,7 GB e incluye los pesos en varios formatos de cuantización, además de la implementación de inferencia `lite_embed.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base: intfloat/multilingual-e5-base) |
| Parametros totales | 278 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16, INT8_Wo_FP16 |
| Idiomas soportados | No disponibles (el modelo base es multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX (archivo único, sin datos externos) y tokenizador FlatBuffers (.spm.fb) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo `intfloat/multilingual-e5-base`, un transformer encoder de 278 millones de parámetros diseñado para generar embeddings de texto. El entrenamiento original se describe en el informe técnico "Multilingual E5 Text Embeddings: A Technical Report" (arXiv:2402.05672), aunque la model card de esta variante no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal de esta reempaquetación es la eliminación completa de PyTorch y Transformers: los pesos se convierten a ONNX en tres precisiones (FP32, FP16 e INT8_Wo_FP16), el tokenizador oficial de SentencePiece se serializa en formato FlatBuffers y se procesa con `sentencepiece_lite`, y se añade una implementación de inferencia independiente (`lite_embed.py`). Además, se permutan las filas de la matriz de embeddings de tokens al espacio de IDs nativo de SentencePiece (los IDs de Hugging Face difieren de los de SentencePiece en este modelo) y se añade una fila de padding dedicada, calculando los position IDs de forma explícita para mantener la semántica posicional del modelo original.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda vectorial (pipeline `feature-extraction`).
- Soporte de prefijos específicos: `query: ` para consultas y `passage: ` para documentos, tal como requiere el modelo E5.
- Inferencia en CPU y GPU mediante ONNX Runtime, con políticas de precisión configurables (`gpu_precision=fp16` por defecto, `cpu_precision=int8_wo_fp16` por defecto).
- Tokenización sin dependencia de PyTorch mediante `sentencepiece_lite` con formato FlatBuffers.
- Capacidades multilingües heredadas del modelo base (los idiomas concretos no están listados en la model card).
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en bases de conocimiento: el modelo genera embeddings de consultas (`encode_query`) y de documentos (`encode_passages`) que se comparan por producto escalar, permitiendo recuperar pasajes relevantes sin depender de coincidencia exacta de palabras.
- Sistemas de recomendación de contenido: se vectorizan artículos, productos o publicaciones y se calculan similitudes para sugerir elementos relacionados, aprovechando la naturaleza multilingüe del modelo base.
- Deduplicación y agrupación de textos: al convertir documentos en vectores, se pueden detectar duplicados o clusters temáticos mediante umbrales de similitud coseno.
- Clasificación de texto zero-shot: comparando el embedding de un texto con embeddings de etiquetas descriptivas se puede asignar categorías sin entrenamiento adicional.
- Despliegue en entornos sin PyTorch: al requerir solo ONNX Runtime, numpy y huggingface_hub, es adecuado para contenedores ligeros, funciones serverless o sistemas embebidos donde instalar PyTorch es inviable.
- Búsqueda multilingüe transfronteriza: el modelo base E5 está entrenado para alinear representaciones entre idiomas, por lo que permite consultar en un idioma y recuperar documentos en otro.
- RAG (retrieval-augmented generation): como componente de recuperación en pipelines de generación aumentada, indexando fragmentos de documentación y recuperando los más similares a la pregunta del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta métricas de fidelidad de la cuantización: para `cpu_precision=int8_wo_fp16` (327,2 MiB) se indica `mean_cos=0.99542` y `min_cos=0.99414` respecto a la precisión de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 278 millones de parámetros, por lo que en FP16 ocuparía aproximadamente 0,55 GB de pesos y en INT8 alrededor de 0,28 GB (327,2 MiB según la model card para `int8_wo_fp16`).
- GPU recomendadas: no se especifican en la información disponible; al ser un modelo de 278M de parámetros, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues de mayor escala.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (los requisitos exactos no están documentados).
- Opciones de despliegue: ONNX Runtime (vía `lite_embed.LiteEmbedder`), con instalación mediante `uv pip install` de la wheel `sentencepiece_lite` y dependencias `onnxruntime`, `numpy` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chottokun/multilingual-e5-base-lite | 278M (base) | No disponible | MIT | ONNX + FlatBuffers | Zero-torch, sin PyTorch/Transformers |
| intfloat/multilingual-e5-base | 278M | No disponible | MIT | Safetensors (PyTorch) | Modelo original de Microsoft |
| intfloat/multilingual-e5-small | No disponible | No disponible | MIT | Safetensors | Variante pequeña de la familia E5 |
| intfloat/multilingual-e5-large | No disponible | No disponible | MIT | Safetensors | Variante grande de la familia E5 |

La comparativa se limita a la familia E5 porque la información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el modelo base de Microsoft, podría presentar los sesgos propios de los corpus multilingües de entrenamiento.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de embeddings, pero los vectores generados pueden producir recuperaciones imprecisas si los textos son ambiguos o muy cortos.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada y los idiomas concretos soportados no se listan en la model card (aunque el modelo base es multilingüe).
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; se incluye una copia completa de la licencia del modelo base en el repositorio.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, por lo que su madurez y mantenimiento no están contrastados; la precisión por defecto en CPU es INT8 (`int8_wo_fp16`) con una pérdida mínima de similitud coseno (mean_cos=0.99542), pero si se requiere precisión FP32 estricta debe indicarse `precision="fp32"`; el tokenizador requiere la wheel `sentencepiece_lite` específica para Linux x86_64 (`cp311-abi3`), lo que limita la portabilidad a otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/Chottokun/multilingual-e5-base-lite
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Informe técnico E5: https://arxiv.org/abs/2402.05672
- SentencePiece (GitHub): https://github.com/google/sentencepiece
- Licencia MIT: https://opensource.org/licenses/MIT
