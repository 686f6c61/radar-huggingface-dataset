# nathanb1/scm-dinov2-small-onnx

## Resumen

`nathanb1/scm-dinov2-small-onnx` es una exportación a formato ONNX del modelo de visión `facebook/dinov2-small` de Meta AI, publicada por el usuario nathanb1 dentro del ecosistema de herramientas SCM (`scm encoders pull`). No es un modelo nuevo: se trata de una conversión de pesos y grafo de cómputo para su uso con ONNX Runtime, con el objetivo de simplificar el despliegue en entornos de inferencia sin PyTorch.

El modelo subyacente, DINOv2-small, es un Vision Transformer (ViT) entrenado de forma auto-supervisada que produce representaciones visuales de propósito general a partir de imágenes de 224×224 píxeles. La exportación mantiene la arquitectura original (384 dimensiones de embedding, 257 tokens de secuencia: 1 token CLS más 256 parches de 14×14) y añade salidas auxiliares como las últimas cuatro capas normalizadas.

Su relevancia es práctica: ofrece una alternativa ligera (86,7 MB en disco) y portable para tareas de extracción de características visuales, búsqueda por similitud o clasificación con cabezales ligeros, con licencia Apache-2.0 y verificación numérica frente al modelo original en PyTorch (diferencia máxima absoluta de 1,83e-5 y similitud coseno de 1,0 en el embedding pooled).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2-small, exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada (el archivo `model.onnx` ocupa 86.713.391 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 224×224, secuencia de 257 tokens (1 CLS + 256 parches de 14×14) |
| Tipos de cuantizacion | No disponible; los tensores de entrada y salida son float32 |
| Idiomas soportados | No disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, batch dinamico, tamano espacial fijo a 224) |

## Arquitectura y entrenamiento

La arquitectura corresponde a DINOv2-small de Meta AI, un Vision Transformer con embedding de dimensión 384 y 257 tokens de secuencia para entradas de 224×224 (token CLS más 256 parches de 14×14). El grafo ONNX expone tres salidas: `last_hidden_state` con forma `[batch, 257, 384]`, `pooler_output` con forma `[batch, 384]` y `hidden_states_normed_last4` con forma `[batch, 4, 257, 384]`. La entrada es `pixel_values` en float32 con forma `[batch, 3, 224, 224]`.

El entrenamiento original de DINOv2 es auto-supervisado, sin etiquetas, combinando destilación de un modelo profesor con objetivos de auto-destilación; el paper de referencia es arXiv:2304.07193. La exportación se realizó con la herramienta `tools/encoders/onnx_export.py` de SCM (torch → ONNX, CPU), usando torch 2.15.0+cpu, transformers 4.57.6, onnx 1.23.2 y onnxruntime 1.32.0, y se verificó frente a PyTorch con una diferencia máxima absoluta de 1,83e-5 y similitud coseno de 1,0 en el embedding pooled. No se proporcionan datos sobre el número de tokens de entrenamiento ni sobre el dataset de DINOv2 en la información disponible.

## Capacidades

- Extracción de características visuales de propósito general a partir de imágenes RGB de 224×224.
- Generación de embeddings de imagen de 384 dimensiones (`pooler_output`) aptos para búsqueda por similitud, clustering y recuperación.
- Acceso a representaciones por parche (`last_hidden_state`) y a las últimas cuatro capas normalizadas (`hidden_states_normed_last4`), útil para cabezales de segmentación o clasificación densa.
- Soporte de batch dinámico en la dimensión de lote, lo que permite procesar lotes variables sin reexportar el grafo.
- Ejecución en CPU mediante ONNX Runtime; no requiere PyTorch en tiempo de inferencia.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Búsqueda visual por similitud: usar `pooler_output` como vector de 384 dimensiones para indexar un catálogo de imágenes y recuperar las más parecidas mediante distancia coseno o producto interior.
- Clasificación de imágenes con cabezales ligeros: congelar el encoder ONNX y entrenar una regresión logística o un MLP sobre los embeddings para tareas de clasificación con pocos datos.
- Deduplicación y agrupamiento de imágenes: calcular embeddings en lote y aplicar clustering (k-means, HDBSCAN) para detectar duplicados o agrupar contenido visual.
- Sistemas de recomendación visual: generar embeddings de productos o contenidos y alimentar un motor de recomendación basado en vecinos cercanos.
- Segmentación o detección con cabezales densos: aprovechar `last_hidden_state` o `hidden_states_normed_last4` para tareas por parche, como segmentación semántica ligera.
- Despliegue en entornos con restricciones de dependencias: al ser un único `model.onnx` de 86,7 MB ejecutable con ONNX Runtime, encaja en servicios en contenedores, edge o funciones serverless donde no se quiere instalar PyTorch.
- Verificación de integridad en pipelines: el repositorio incluye hashes SHA-256 de `model.onnx` y `manifest.json`, lo que permite validar la descarga en un pipeline de CI/CD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la verificación numérica de la exportación frente a PyTorch: diferencia máxima absoluta de 1,83e-5 y similitud coseno de 1,0 en el embedding pooled.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo `model.onnx` ocupa 86,7 MB y los tensores son float32, por lo que el consumo en memoria es reducido y cabe en CPU.
- GPU recomendadas: no se especifican; al ser un modelo pequeño de visión, cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, aunque no se aportan cifras de rendimiento.
- Cabe en GPU de consumo: sí, por tamaño (86,7 MB en disco y arquitectura small de 384 dimensiones), aunque no se proporcionan mediciones.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.32.0), con soporte de CPU y GPU; también puede consumirse desde el ecosistema SCM mediante `scm encoders pull`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `nathanb1/scm-dinov2-small-onnx` | No disponible (archivo ONNX de 86,7 MB) | Imagen 224×224, secuencia de 257 tokens | Apache-2.0 | ONNX (opset 17) | Exportación verificada frente a PyTorch |
| `facebook/dinov2-small` | No disponible en la informacion proporcionada | Imagen 224×224, secuencia de 257 tokens | Apache-2.0 | PyTorch / safetensors (no confirmado) | Modelo original de Meta AI del que deriva esta exportación |
| `facebook/dinov2-base` | No disponible en la informacion proporcionada | Imagen 224×224 | Apache-2.0 | PyTorch | Variante mayor de la familia DINOv2; no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Es una exportación de un modelo existente, no un modelo nuevo; cualquier limitación de DINOv2-small se hereda.
- El tamaño espacial de entrada está fijo a 224×224 en el grafo ONNX; no admite resoluciones arbitrarias sin reexportar.
- Solo se soporta batch dinámico; otras dimensiones no son dinámicas según la model card.
- Los tensores son float32; no se ofrece una versión cuantizada en el repositorio.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No se han publicado benchmarks de rendimiento en la información disponible, por lo que no se pueden comparar métricas de calidad frente a otras variantes.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el archivo `LICENSE` incluido en el repositorio y la atribución a Meta AI.
- El repositorio tiene muy pocas descargas (20) y ningún like, lo que sugiere que no es una exportación ampliamente validada por la comunidad.
- No se proporciona información sobre sesgos del modelo subyacente en la documentación disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nathanb1/scm-dinov2-small-onnx
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Paper DINOv2: https://arxiv.org/abs/2304.07193
