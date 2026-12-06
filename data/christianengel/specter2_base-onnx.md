# christianengel/specter2_base-ONNX

## Resumen

specter2_base-ONNX es una exportación a formato ONNX del modelo allenai/specter2_base, un encoder BERT especializado en generar embeddings de documentos científicos. Lo desarrolla christianengel como conversión técnica del modelo original de AllenAI, y resuelve un problema práctico: el modelo upstream solo se distribuía en formato PyTorch (`pytorch_model.bin`) sin ninguna exportación ONNX disponible en Hugging Face en el momento de la conversión.

El modelo subyacente tiene 109,9 millones de parámetros y genera representaciones vectoriales de papers científicos a partir de la concatenación de título, token separador y abstract, aplicando pooling sobre el token `[CLS]`. Es relevante porque permite desplegar búsqueda semántica y sistemas de recomendación de literatura científica en entornos de inferencia ligeros (onnxruntime, transformers.js) sin dependencia de PyTorch.

La exportación incluye tres variantes verificadas por paridad numérica contra la referencia FP32: FP32, FP16 y una cuantización de 8 bits con MatMulNBits (W8A32). El repositorio ocupa 0,8 GB e incluye tokenizador, lo que permite su uso directo con onnxruntime y con text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), exportado a ONNX |
| Parametros totales | 109,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncation en el ejemplo de uso) |
| Tipos de cuantizacion | FP32, FP16, W8A32 (MatMulNBits, 8 bits block-wise) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`, `onnx/model_q8_w8a32.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT de 109,9 M de parámetros, heredado íntegramente de allenai/specter2_base (revisión `3447645e1def9117997203454fa4495937bfbd83`). No se trata de un modelo generativo sino de un modelo de extracción de características: produce un embedding por documento aplicando pooling sobre el token `[CLS]` de la última capa oculta. La entrada esperada es la concatenación `title + [SEP] + abstract`, según la especificación de SPECTER2.

El autor no documenta detalles adicionales sobre el entrenamiento del modelo original (composición del dataset, número de tokens, uso de RLHF/DPO); esa información pertenece a la model card de allenai/specter2_base y no se incluye en la información disponible. La contribución técnica de esta ficha es la exportación: se verificó paridad numérica contra PyTorch FP32 sobre 8 pares de título y abstract, midiendo similitud coseno y diferencia absoluta máxima del embedding `[CLS]`. Se descartó la cuantización dinámica estándar QInt8 porque degradaba la similitud coseno mínima a 0,9536, y se optó por MatMulNBits W8A32, que mantiene 0,99985 de similitud coseno mínima.

## Capacidades

- Generación de embeddings de documentos científicos a partir de título y abstract, con pooling `[CLS]`.
- Búsqueda semántica y recuperación de literatura científica por similitud vectorial.
- Similitud y deduplicación de papers, clustering temático y recomendación de citas.
- Inferencia en CPU y GPU mediante onnxruntime (`CUDAExecutionProvider`, `CPUExecutionProvider`).
- Compatibilidad con transformers.js para ejecución en navegador o Node.js.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Soporte de cuantización de 8 bits para despliegues con memoria reducida.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un extractor de características.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Búsqueda semántica de literatura científica: indexar abstracts de un repositorio institucional con los embeddings generados y recuperar papers relevantes por similitud coseno, aprovechando la ventana de 512 tokens que cubre título y abstract completos en la mayoría de publicaciones.
- Motor de recomendación de papers: calcular la similitud entre el embedding de un artículo consultado y el resto del corpus para sugerir lecturas relacionadas, con la variante FP16 en GPU para reducir latencia.
- Deduplicación de registros bibliográficos: detectar entradas duplicadas en bases de datos de publicaciones comparando embeddings con un umbral de similitud coseno, usando la variante W8A32 para procesar grandes volúmenes con menor huella de memoria.
- Clustering y mapas temáticos de producción científica: agrupar miles de abstracts por similitud de embeddings para construir visualizaciones de áreas de investigación, ejecutable en CPU con onnxruntime sin GPU dedicada.
- Despliegue en el navegador: usar la variante ONNX con transformers.js para ofrecer búsqueda semántica de papers en una aplicación web sin backend de inferencia.
- Enriquecimiento de pipelines de datos científicos: integrar el modelo en un servicio de text-embeddings-inference para generar embeddings en lote de forma continua a medida que se ingieren nuevos papers.
- Filtrado previo en sistemas RAG científicos: usar los embeddings para seleccionar los pasajes más relevantes antes de pasarlos a un modelo generativo, reduciendo el contexto enviado al LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, etc.) en la información disponible. La model card solo reporta métricas de paridad y latencia de la exportación:

| Variante | Tamano | Coseno min vs PT | Coseno medio vs PT | Dif. abs. max | CPU p50 (256 tok) | RTX 3090 p50 (256 tok) |
|---|---:|---:|---:|---:|---:|---:|
| PyTorch FP32 (ref) | 440,0 MB | 1,000000 | 1,000000 | 0,000000 | 84,93 ms | no disponible |
| ONNX FP32 | 437,5 MB | 1,000000 | 1,000000 | 0,000006 | 84,17 ms | 7,49 ms |
| ONNX FP16 | 219,1 MB | 1,000000 | 1,000000 | 0,004184 | 99,11 ms | 7,44 ms |
| ONNX W8A32 (MatMulNBits) | 185,4 MB | 0,999846 | 0,999858 | 0,049872 | 79,42 ms | no disponible |

Mediciones a batch size 1 y longitud de secuencia 256, mediana (p50).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32, 0,3 GB en FP16 y 0,25 GB en W8A32, más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se han medido latencias en RTX 3090 (7,4-7,5 ms p50 a 256 tokens).
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: onnxruntime (Python), transformers.js (JavaScript), text-embeddings-inference y endpoints compatibles.
- Latencia estimada: en CPU, 79-99 ms p50 a 256 tokens según variante; en RTX 3090, aproximadamente 7,5 ms p50. El throughput escala con el tamaño de batch; no se documentan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| specter2_base-ONNX | 109,9 M | 512 | ONNX | Apache-2.0 | Exportación verificada por paridad, variantes FP32/FP16/W8A32 |
| allenai/specter2_base | 109,9 M | 512 | PyTorch | Apache-2.0 | Modelo original; sin exportación ONNX en el momento de la conversión |
| Modelos de embeddings cientificos alternativos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Modelo monolingüe: solo procesa inglés; los abstracts en otros idiomas degradarán la calidad de los embeddings.
- Ventana de contexto de 512 tokens: los abstracts más largos se truncan, lo que puede perder información relevante.
- Es un extractor de características, no un modelo generativo: no responde preguntas ni produce texto.
- Riesgo de sesgo heredado del corpus de entrenamiento original de SPECTER2 (literatura científica en inglés, con posibles sesgos de disciplina, geografía e idioma).
- No se documentan evaluaciones de sesgo ni de robustez específicas para esta exportación.
- La variante W8A32 introduce una diferencia absoluta máxima de 0,049872 frente a FP32; para aplicaciones sensibles a la precisión conviene validar el umbral de similitud con la variante FP16 o FP32.
- Licencia Apache-2.0: permite uso comercial, pero requiere mantener la atribución a allenai/specter2_base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de mantenimiento a largo plazo por parte del autor de la exportación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/christianengel/specter2_base-ONNX
- Modelo base: https://huggingface.co/allenai/specter2_base
