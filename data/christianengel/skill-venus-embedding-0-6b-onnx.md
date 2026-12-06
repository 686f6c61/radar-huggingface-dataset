# christianengel/Skill-Venus-Embedding-0.6B-ONNX

## Resumen

Skill-Venus-Embedding-0.6B-ONNX es la exportación a formato ONNX del modelo de embeddings `inclusionAI/Skill-Venus-Embedding-0.6B`, publicado por el usuario christianengel. El modelo original, desarrollado por inclusionAI, es un encoder de texto de 595,8 millones de parámetros construido sobre el backbone Qwen3-0.6B que produce embeddings de 1024 dimensiones normalizados en L2, tomando el último token no de relleno como representación de la secuencia. Está pensado para tareas de recuperación y búsqueda semántica, incluyendo dominios técnicos como código, SQL y robótica.

La relevancia de esta ficha concreta reside en que el repositorio no contiene pesos nuevos ni un modelo entrenado desde cero, sino grafos ONNX ya convertidos y verificados contra la referencia en PyTorch FP32. Esto permite desplegar el modelo sin depender de PyTorch, con inferencia sobre ONNX Runtime en CPU o GPU, y con el pooling y la normalización L2 ya incorporados en el propio grafo. Se ofrecen dos variantes: FP32 (2384,5 MB) y una cuantización W8A32 con pesos simétricos de 8 bits y activaciones en FP32 (1077,0 MB).

El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo base, y el repositorio ocupa 3,5 GB. La revisión del modelo original sobre la que se hizo la conversión es `33d060aee1b6f08623f4b65586d3aa74aabab74a`. No se han publicado datos de benchmarks de recuperación en la información disponible; la validación documentada se limita a la paridad numérica frente a la referencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone Qwen3-0.6B) con pooling de último token no de relleno y normalización L2 |
| Parametros totales | 595,8 M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (los ejemplos de uso truncan a 512 tokens; el backbone Qwen3 admite contextos mayores, pero no se especifica en la información) |
| Tipos de cuantizacion | FP32 y W8A32 (pesos simétricos de 8 bits con `MatMulNBits`, bloque 128, activaciones FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` + `model.onnx_data`; `onnx/model_q8_w8a32.onnx`) |
| Dimension del embedding | 1024, normalizado L2 (`sentence_embedding: float32[batch, 1024]`) |
| Runtime | onnxruntime (CPU y CUDA) |

## Arquitectura y entrenamiento

El modelo es un encoder de texto basado en el backbone Qwen3-0.6B, con 595,8 millones de parámetros y una dimensión de salida de 1024. La representación de cada secuencia se obtiene mediante pooling del último token no de relleno (last-non-pad token pooling) seguido de normalización L2, un esquema habitual en modelos de embeddings derivados de decoders causales reutilizados como encoders. Los grafos ONNX incorporan tanto el pooling como la normalización, de modo que la salida del grafo es directamente el vector normalizado y funciona igual con lotes rellenados a izquierda o a derecha.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card del repositorio ONNX se centra en el proceso de conversión y verificación, no en el entrenamiento. Sí se documenta una decisión técnica relevante: no se ofrece variante FP16 porque el backbone Qwen3-0.6B fue entrenado en BF16 y la conversión estándar a FP16 provoca desbordamiento en las activaciones (coseno mínimo de 0,00). Por ello se optó por W8A32, que mantiene activaciones FP32 y cuantiza solo los pesos, logrando una paridad de coseno medio de 0,9985 y un artefacto único de 1,08 GB.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones normalizados en L2, aptos para similitud coseno y búsqueda por producto interno.
- Recuperación semántica y búsqueda densa en dominios técnicos: código, SQL, robótica y lenguaje natural, según los casos de verificación del autor.
- Soporte de formato de instrucción: los ejemplos usan prefijos del tipo `Instruct: ...\nQuery: ...`, lo que sugiere entrenamiento orientado a instrucciones para recuperación.
- Procesamiento por lotes con relleno a izquierda o a derecha, gracias al pooling universal incorporado en el grafo.
- Inferencia en CPU y GPU mediante ONNX Runtime, sin dependencia de PyTorch en tiempo de ejecución.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica de código en repositorios: indexar fragmentos de código y consultas en lenguaje natural para un motor de búsqueda interna, aprovechando que el modelo fue verificado con consultas de código y SQL.
- Recuperación aumentada (RAG) sobre documentación técnica: generar embeddings de pasajes y preguntas para un pipeline de recuperación densa, con la variante W8A32 por su menor huella y mayor velocidad en CPU.
- Deduplicación y clustering de textos: calcular similitud coseno entre documentos para agrupar contenido redundante o detectar duplicados en grandes corpus.
- Búsqueda de comandos o APIs de robótica: mapear descripciones en lenguaje natural a fragmentos de código o comandos, dado el dominio de verificación del autor.
- Clasificación y filtrado por similitud: usar los embeddings como características de entrada para clasificadores ligeros o para filtrado de contenido por proximidad semántica.
- Despliegue en entornos sin GPU: servir el modelo con ONNX Runtime en CPU, donde la variante W8A32 ofrece 213,9 ms de latencia p50 para 128 tokens frente a 1099,9 ms en FP32.
- Servicio de embeddings en producción: integrar el grafo ONNX en un microservicio o en Text Embeddings Inference, ya que el repositorio está marcado como compatible con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de recuperación (MTEB u otros) en la información disponible. La única validación documentada es la paridad numérica frente a la referencia en PyTorch FP32 sobre 8 consultas y pasajes diversos, junto con medidas de latencia:

| Variante | Precision | Tamano | Coseno minimo | Coseno medio | Diferencia abs. max. | GPU p50 (128 tok) | CPU p50 (128 tok) |
|---|---|---:|---:|---:|---:|---:|---:|
| `onnx/model.onnx` | FP32 | 2384,5 MB | 1,000000 | 1,000000 | 0,000000 | 27,4 ms | 1099,9 ms |
| `onnx/model_q8_w8a32.onnx` | W8A32 (bloque 128) | 1077,0 MB | 0,998113 | 0,998496 | 0,020171 | 36,8 ms | 213,9 ms |

Referencia en PyTorch FP32 sobre CPU: 386,7 ms p50 para 128 tokens, lo que supone una aceleración de 1,81x con la variante W8A32 en CPU. Las mediciones GPU se realizaron con ONNX Runtime CUDA sobre una RTX 3090 y las de CPU sobre un Ryzen 9 5950X.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,4 GB en FP32 y 1,1 GB en W8A32 para los pesos; el consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: RTX 3090 (medida por el autor), así como A100, H100 o RTX 4090 para mayor throughput; cualquier GPU con al menos 4 GB de VRAM puede alojar la variante W8A32.
- Cabe en GPU de consumo: sí, tanto FP32 como W8A32 en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), Text Embeddings Inference (el repositorio está marcado como compatible con endpoints), y cualquier stack que acepte grafos ONNX.
- Latencia medida: 27,4 ms (FP32 GPU) y 36,8 ms (W8A32 GPU) p50 para 128 tokens; 1099,9 ms (FP32 CPU) y 213,9 ms (W8A32 CPU) p50 para 128 tokens.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|---|
| Skill-Venus-Embedding-0.6B-ONNX | 595,8 M | 1024 | no disponible | Apache-2.0 | ONNX | Exportación verificada, W8A32 incluida |
| inclusionAI/Skill-Venus-Embedding-0.6B | 595,8 M | 1024 | no disponible | Apache-2.0 | safetensors (PyTorch) | Modelo base original |
| Otros modelos de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación con alternativas de la misma categoría no puede completarse con datos verificables a partir de la información disponible; solo se documenta la relación con el modelo base del que deriva esta exportación.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad de recuperación (MTEB u otras); la validación se limita a paridad numérica frente a la referencia en PyTorch.
- La variante W8A32 introduce una desviación máxima absoluta de 0,020171 y un coseno mínimo de 0,998113 frente a FP32; para aplicaciones sensibles a pequeños cambios de ranking conviene evaluar ambas variantes.
- No se ofrece variante FP16 por desbordamiento de activaciones del backbone Qwen3-0.6B entrenado en BF16.
- No se especifican los idiomas soportados; el comportamiento multilingüe no está documentado.
- No se especifica la longitud máxima de contexto del modelo; los ejemplos truncan a 512 tokens, por lo que secuencias más largas pueden degradar la calidad del embedding.
- Riesgo de sesgos y alucinación: no documentado en la información disponible; al ser un modelo de embeddings, no genera texto, pero puede heredar sesgos del corpus de entrenamiento del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene conservar la atribución a inclusionAI como autor de los pesos y la arquitectura originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor de la conversión no es el desarrollador original; conviene verificar la integridad de los artefactos antes de usarlos en producción.

## Enlaces

- Repositorio ONNX: https://huggingface.co/christianengel/Skill-Venus-Embedding-0.6B-ONNX
- Modelo base: https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B
- Revisión del modelo base usada en la conversión: `33d060aee1b6f08623f4b65586d3aa74aabab74a`
- ONNX Runtime: https://onnxruntime.ai/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Sentence Transformers: https://www.sbert.net/
