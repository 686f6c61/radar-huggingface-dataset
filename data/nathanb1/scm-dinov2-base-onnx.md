# nathanb1/scm-dinov2-base-onnx

## Resumen

`nathanb1/scm-dinov2-base-onnx` es una exportación a formato ONNX del modelo de visión `facebook/dinov2-base` de Meta AI, realizada con la herramienta `tools/encoders/onnx_export.py` del proyecto SCM y pensada para su consumo mediante el comando `scm encoders pull`. No es un modelo nuevo: es una conversión de pesos y grafo del encoder DINOv2-Base (revisión `f9e44c814b77203eaa57a6bdbbd535f21ede1415`) a ONNX opset 17, con lote dinámico y resolución espacial fija de 224×224.

DINOv2 es un transformer de visión (ViT-Base, 12 capas, dimensión 768) entrenado de forma auto-supervisada para producir representaciones visuales robustas sin etiquetas, útiles como backbone congelado en clasificación, recuperación, segmentación y tareas densas. La relevancia de esta ficha concreta es de despliegue: permite ejecutar el encoder con ONNX Runtime en CPU sin depender de PyTorch, con una verificación numérica frente al modelo original (diferencia máxima absoluta de 1,10e-5 y similitud coseno de 0,99999988 en el embedding pooled).

El repositorio ocupa 0,3 GB y contiene únicamente `model.onnx` (343.098.000 bytes) y `manifest.json` (630 bytes), ambos con hash SHA-256 publicado. La licencia es Apache-2.0, heredada del modelo fuente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base) DINOv2, exportado a ONNX |
| Parámetros totales | 86 millones (ViT-Base de DINOv2; no se indica el recuento exacto en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 224×224 píxeles, secuencia de 257 tokens (1 CLS + 256 parches de 14×14) |
| Tipos de cuantización | no disponible (los pesos del grafo ONNX son float32; el tag `quantized` de Hugging Face apunta a la conversión, no a una cuantización numérica declarada) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, lote dinámico, tamaño espacial fijo 224) |

## Arquitectura y entrenamiento

El modelo subyacente es DINOv2-Base, un ViT-Base con 12 capas de atención y dimensión de embedding 768, entrenado por Meta AI con un objetivo auto-supervisado que combina destilación self-distillation (DINO) con pérdidas de tipo iBOT y regularización de características. El entrenamiento se realizó sobre un corpus curado de imágenes sin etiquetas (LVD-142M según el paper arXiv:2304.07193); la model card de esta exportación no detalla hiperparámetros, número de tokens vistos ni si hubo fases de ajuste supervisado.

La exportación a ONNX se hizo con `torch 2.15.0+cpu`, `transformers 4.57.6`, `onnx 1.23.2` y `onnxruntime 1.32.0`, en CPU, con opset 17. El grafo expone tres salidas: `last_hidden_state` de forma `[batch, 257, 768]`, `pooler_output` de forma `[batch, 768]` y `hidden_states_normed_last4` de forma `[batch, 4, 257, 768]`, lo que permite usar tanto el embedding global como características intermedias de las cuatro últimas capas normalizadas. La entrada es `pixel_values` en float32 con forma `[batch, 3, 224, 224]`.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen de 768 dimensiones (`pooler_output`) y representaciones por parche (`last_hidden_state`).
- Características multi-capa: expone las cuatro últimas capas normalizadas (`hidden_states_normed_last4`), útiles para tareas densas como segmentación o correspondencia de píxeles.
- Procesamiento por lotes: el eje de batch es dinámico en el grafo ONNX.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un encoder puramente visual.
- No incluye cabezal de clasificación ni modo de pensamiento; requiere cabezales o adaptadores añadidos por el usuario para tareas supervisadas.

## Casos de uso

- Búsqueda y recuperación de imágenes: usar `pooler_output` como vector de 768 dimensiones e indexarlo en un motor vectorial (FAISS, Qdrant, Milvus) para búsqueda por similitud coseno; el modelo es adecuado porque DINOv2 produce embeddings que generalizan bien sin ajuste fino.
- Clasificación de imágenes con backbone congelado: extraer características por lote y entrenar una regresión logística o un MLP ligero encima; reduce coste de entrenamiento al no requerir backpropagation a través del ViT.
- Segmentación y tareas densas: consumir `hidden_states_normed_last4` como entrada de cabezales tipo DPT o decodificadores ligeros para segmentación semántica o estimación de profundidad.
- Control de calidad visual en pipelines industriales: ejecutar el encoder en CPU con ONNX Runtime para detectar desviaciones respecto a una distribución de referencia comparando embeddings de piezas o productos.
- Moderación y filtrado de contenido visual: calcular embeddings de imágenes subidas y compararlos contra un conjunto de referencia etiquetado para marcar duplicados o contenido no deseado.
- Deduplicación de datasets de imágenes: agrupar imágenes casi idénticas por similitud de embeddings antes de entrenar otros modelos, con la ventaja de que la inferencia en CPU evita ocupar GPUs.
- Servicio de características como microservicio: desplegar `model.onnx` detrás de un servidor ONNX Runtime o Triton con lote dinámico para servir embeddings a múltiples aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la verificación de fidelidad de la exportación frente al modelo PyTorch original: diferencia máxima absoluta de 1,10e-5 y similitud coseno de 0,99999988 en el embedding pooled.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX en float32 ocupa aproximadamente 343 MB, por lo que la inferencia requiere del orden de 0,5 a 1 GB de memoria, dependiendo del tamaño de lote y de los búferes intermedios de ONNX Runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una RTX 3060 ejecutan el modelo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; también funciona en CPU, que es el entorno para el que se exportó.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), Triton Inference Server, servidores compatibles con ONNX, o el propio comando `scm encoders pull` del proyecto SCM. No se distribuye en GGUF ni en formato para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible; no se publican medidas de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nathanb1/scm-dinov2-base-onnx` | 86 M (ViT-Base) | Imagen 224×224, 257 tokens | ONNX opset 17 | Apache-2.0 | Hugging Face, 18 descargas |
| `facebook/dinov2-base` | 86 M (ViT-Base) | Imagen 224×224 (resoluciones variables en PyTorch) | PyTorch / safetensors | Apache-2.0 | Hugging Face, modelo oficial de Meta AI |
| `facebook/dinov2-small` | 22 M (ViT-Small) | Imagen 224×224 | PyTorch / safetensors | Apache-2.0 | Hugging Face, modelo oficial de Meta AI |
| `google/vit-base-patch16-224` | 86 M (ViT-Base) | Imagen 224×224, 197 tokens (parches 16×16) | PyTorch / safetensors | Apache-2.0 | Hugging Face, referencia supervisada en ImageNet |

La ventaja diferencial de esta ficha frente a `facebook/dinov2-base` es el formato ONNX con lote dinámico y salidas adicionales de las cuatro últimas capas; frente a `google/vit-base-patch16-224`, DINOv2 ofrece características auto-supervisadas que suelen transferir mejor sin ajuste fino, a costa de una secuencia algo más larga (257 frente a 197 tokens) por usar parches de 14×14.

## Limitaciones y advertencias

- Es un encoder de propósito general sin cabezal de tarea: no produce etiquetas ni texto por sí solo; cualquier uso supervisado requiere entrenar o añadir un cabezal.
- Resolución espacial fija en 224×224: el grafo no admite entradas de otra resolución sin reexportar, lo que limita tareas que se benefician de mayor resolución (documentos, imágenes médicas, detección de objetos pequeños).
- El eje de batch es dinámico, pero no se documenta el comportamiento con lotes muy grandes ni el consumo de memoria asociado.
- Sesgos conocidos: no se documentan en la model card; al heredar de DINOv2, arrastra los sesgos del corpus de imágenes de entrenamiento de Meta AI, no auditados en esta ficha.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los embeddings pueden producir similitudes engañosas en dominios muy alejados del entrenamiento (imágenes médicas, satelitales de alta resolución, etc.).
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; el texto de la licencia está incluido en el repositorio.
- Caveat de producción: el repositorio tiene 18 descargas y 0 likes, sin pipeline declarado ni idiomas; conviene validar la fidelidad numérica en el entorno propio antes de desplegar, aunque el autor reporta la verificación frente a PyTorch.
- El tag `quantized` de Hugging Face puede inducir a error: no se declara una cuantización numérica de los pesos, que permanecen en float32 en el grafo ONNX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nathanb1/scm-dinov2-base-onnx
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Repositorio oficial de DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
- ONNX Runtime: https://onnxruntime.ai/
- Especificación ONNX: https://onnx.ai/
