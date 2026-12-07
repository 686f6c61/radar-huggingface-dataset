# Le-Kral/BioCLIP2_onnx

## Resumen

BioCLIP2_onnx es una conversión al formato ONNX del modelo BioCLIP 2, un modelo vision-language especializado en biología desarrollado originalmente por el Imageomics Institute (Universidad Estatal de Ohio). El repositorio, publicado por el usuario Le-Kral, contiene únicamente los pesos exportados a ONNX (1,2 GB), sin model card descriptiva más allá de la licencia MIT. No se aporta información sobre arquitectura, parámetros, contexto ni datos de entrenamiento en la información disponible.

BioCLIP 2 es la segunda iteración de la familia BioCLIP, construida sobre la arquitectura CLIP (ViT + encoder de texto) y entrenada sobre el dataset TreeOfLife-10M, un corpus de imágenes biológicas con taxonomía jerárquica. Su propósito es generar representaciones conjuntas imagen-texto para clasificación taxonómica, búsqueda por similitud y tareas de visión por computador en el dominio de la biodiversidad.

La relevancia de esta ficha radica en que el artefacto disponible es una exportación ONNX, útil para despliegue en entornos sin PyTorch (ONNX Runtime, navegadores, edge). No obstante, la ausencia de documentación, de métricas y de ejemplos de uso en el repositorio limita seriamente su evaluación directa; se recomienda contrastar con el repositorio oficial de BioCLIP 2 antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (encoder de visión ViT + encoder de texto transformer), según el modelo base BioCLIP 2; no detallado en el repositorio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del encoder de texto; típicamente 77 tokens en CLIP, no confirmado) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos ONNX; el repositorio no especifica precisión, probablemente FP32/FP16) |
| Idiomas soportados | no disponible (el encoder de texto de CLIP suele estar entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura concreta en el repositorio. Por la naturaleza del modelo base (BioCLIP 2), se trata de un modelo vision-language de tipo CLIP con un encoder de imagen basado en Vision Transformer y un encoder de texto transformer, entrenado con objetivos contrastivos imagen-texto. El entrenamiento original de BioCLIP 2 emplea el dataset TreeOfLife-10M (aproximadamente 10 millones de imágenes biológicas con anotaciones taxonómicas) y técnicas de aprendizaje jerárquico para alinear representaciones con la taxonomía biológica.

Este repositorio concreto no documenta el proceso de exportación a ONNX, la versión exacta del checkpoint de origen, ni si se aplicaron optimizaciones (fusión de operadores, quantización dinámica, etc.). Tampoco se indica si los pesos corresponden a FP32 o FP16. Cualquier afirmación sobre el entrenamiento debe remitirse a la publicación original de BioCLIP 2, no a este artefacto.

## Capacidades

- Representación conjunta imagen-texto (embedding multimodal) para búsqueda y clasificación.
- Clasificación taxonómica zero-shot y few-shot de imágenes biológicas mediante prompts textuales.
- Búsqueda por similitud imagen-imagen e imagen-texto en catálogos de especies.
- Extracción de embeddings de imagen para pipelines de recuperación (retrieval).
- Inferencia en ONNX Runtime, sin dependencia de PyTorch.
- No se documenta soporte de tool calling, agentes, thinking mode, audio ni generación de texto libre; es un modelo de embeddings, no un LLM generativo.
- Capacidades multilingües: no confirmadas; el encoder de texto de CLIP suele estar limitado al inglés.

## Casos de uso

- Clasificación automática de especies en imágenes de trampas cámara: se generan embeddings de cada imagen y se comparan con embeddings de prompts textuales ("a photo of a red fox") para asignar etiquetas taxonómicas sin reentrenamiento.
- Búsqueda semántica en bases de datos de biodiversidad: indexar embeddings de imágenes de herbarios o museos y permitir consultas en lenguaje natural para recuperar especímenes similares.
- Filtrado y curaduría de datasets biológicos: detectar imágenes mal etiquetadas comparando su embedding con el de la categoría declarada.
- Monitorización de fauna en proyectos de conservación: desplegar el modelo ONNX en dispositivos edge (Raspberry Pi, cámaras inteligentes) para prefiltrar imágenes relevantes antes de enviarlas a la nube.
- Aplicaciones móviles de identificación de especies: integrar el modelo en apps con ONNX Runtime Mobile para inferencia local sin conexión.
- Investigación en ecología computacional: usar los embeddings como features para modelos downstream (regresión de rasgos, clustering de comunidades, detección de especies raras).
- Sistemas de alerta temprana de especies invasoras: comparar embeddings de imágenes entrantes contra un banco de especies invasoras conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión, recall ni comparaciones con el modelo original. Para evaluar el rendimiento real se debe consultar la publicación de BioCLIP 2 y validar la exportación ONNX contra el checkpoint original.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,2 GB en disco; en inferencia FP32 se estima un consumo de VRAM en el rango de 2-4 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100 son suficientes.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más; también puede ejecutarse en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), ONNX Runtime Mobile, TensorRT (previa conversión), OpenVINO (previa conversión). No se distribuyen pesos en formato GGUF ni safetensors en este repositorio.
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño de lote. Para un ViT-B/16 típico en una RTX 4090 se esperan decenas de imágenes por segundo en FP16, pero no hay medición publicada para este artefacto.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| BioCLIP2_onnx (este repo) | CLIP biológico | no disponible | no disponible | MIT | ONNX | Hugging Face |
| BioCLIP 2 (original) | CLIP biológico | no disponible en esta ficha | no disponible | no disponible en esta ficha | PyTorch | Hugging Face (Imageomics) |
| CLIP ViT-B/32 (OpenAI) | CLIP generalista | ~150 M | 77 tokens | MIT | PyTorch, ONNX | Hugging Face |
| SigLIP (Google) | CLIP generalista | ~200-900 M | 64 tokens | Apache 2.0 | PyTorch, ONNX | Hugging Face |

La comparación con BioCLIP 2 original es la más relevante: este repositorio es una exportación del mismo, por lo que el rendimiento debería ser equivalente salvo diferencias introducidas por la conversión ONNX. Frente a CLIP o SigLIP generalistas, BioCLIP 2 está especializado en dominio biológico y debería superarles en clasificación taxonómica, aunque no hay métricas publicadas en este repositorio que lo confirmen.

## Limitaciones y advertencias

- Repositorio sin model card: no hay documentación sobre arquitectura, entrenamiento, precisión de la exportación ni ejemplos de uso.
- Sin métricas de validación: no se puede confirmar que la conversión ONNX reproduzca fielmente el comportamiento del checkpoint original.
- Riesgo de alucinación taxonómica: como todo modelo contrastivo, puede asignar especies plausibles pero incorrectas, especialmente en taxones poco representados.
- Sesgos del dataset TreeOfLife-10M: posible infrarrepresentación de ciertos grupos taxonómicos y sesgo geográfico.
- Idiomas: el encoder de texto probablemente solo funcione bien en inglés; no confirmado.
- Licencia MIT declarada, pero conviene verificar que la licencia del modelo base BioCLIP 2 permita la redistribución en este formato.
- No apto para generación de texto ni para tareas de razonamiento; es un modelo de embeddings.
- Uso en producción: requiere validación propia contra el modelo original y pruebas de robustez en el dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Le-Kral/BioCLIP2_onnx
- Modelo base BioCLIP 2 (Imageomics): no se ha proporcionado enlace en la información disponible
- Publicación de BioCLIP 2: no se ha proporcionado enlace en la información disponible
- Documentación de ONNX Runtime: no se ha proporcionado enlace en la información disponible
