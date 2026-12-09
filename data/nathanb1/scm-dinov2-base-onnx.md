# nathanb1/scm-dinov2-base-onnx

## Resumen

`nathanb1/scm-dinov2-base-onnx` es una exportación a ONNX del modelo de visión `facebook/dinov2-base` de Meta AI, publicada por el usuario nathanb1. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de formato pensada para su uso dentro de la herramienta SCM (concretamente mediante el comando `scm encoders pull`). El modelo subyacente, DINOv2, es un encoder visual basado en Vision Transformer entrenado con aprendizaje auto-supervisado que produce representaciones densas de imágenes sin necesidad de etiquetas.

La relevancia de esta ficha es acotada: el artefacto aporta un grafo ONNX con batch dinámico y resolución espacial fija de 224×224, verificado numéricamente contra la implementación en PyTorch con un error máximo absoluto de 1,10e-5 y una similitud coseno de 0,99999988 en el embedding pooled. Esto lo hace útil para pipelines de inferencia en CPU o entornos sin PyTorch, pero no aporta capacidades nuevas respecto al modelo original.

El modelo base tiene 86 millones de parámetros (ViT-Base), una dimensión de embedding de 768 y una secuencia de 257 tokens (1 token CLS más 256 parches de 14×14). La licencia es Apache-2.0, heredada del modelo original de Meta AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base) auto-supervisado, exportado a ONNX |
| Parametros totales | 86 millones (modelo base DINOv2-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 257 tokens (1 CLS + 256 parches) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es float32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 343.098.000 bytes) + `manifest.json` |

## Arquitectura y entrenamiento

El modelo subyacente es DINOv2-Base, un Vision Transformer con parches de 14×14, dimensión oculta de 768 y 12 capas de atención. Se entrenó con un objetivo auto-supervisado que combina destilación de un profesor (self-distillation) con pérdidas de imagen a nivel de parche, sin usar etiquetas. La exportación a ONNX se realizó con `tools/encoders/onnx_export.py` de SCM, usando torch 2.15.0+cpu, transformers 4.57.6, onnx 1.23.2 y onnxruntime 1.32.0, con opset 17.

El grafo tiene batch dinámico pero tamaño espacial fijo en 224. Las entradas son `pixel_values` en float32 `[batch, 3, 224, 224]` y las salidas son `last_hidden_state` `[batch, 257, 768]`, `pooler_output` `[batch, 768]` y `hidden_states_normed_last4` `[batch, 4, 257, 768]`. La verificación contra PyTorch reporta un error máximo absoluto de 1,10e-5 y una similitud coseno de 0,99999988 en el embedding pooled.

## Capacidades

- Extracción de características visuales densas a nivel de parche (256 tokens por imagen de 224×224).
- Generación de un embedding global pooled de 768 dimensiones por imagen.
- Exposición de las últimas cuatro capas de estados ocultos normalizados (`hidden_states_normed_last4`), útil para tareas que requieren múltiples niveles de representación.
- Inferencia por lotes con batch dinámico.
- Ejecución en CPU mediante ONNX Runtime, sin dependencia de PyTorch en producción.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es exclusivamente un encoder visual.

## Casos de uso

- Búsqueda visual por similitud: usar `pooler_output` como embedding de imagen para indexar y recuperar imágenes en un motor vectorial, aprovechando la calidad de las representaciones auto-supervisadas de DINOv2.
- Clasificación de imágenes con pocas etiquetas: congelar el encoder ONNX y entrenar un clasificador lineal sobre los embeddings pooled, lo que reduce coste de entrenamiento y permite desplegar en CPU.
- Segmentación semántica densa: emplear `last_hidden_state` y `hidden_states_normed_last4` como entrada a cabezales ligeros de segmentación por parche.
- Detección de duplicados y near-duplicates en catálogos de imágenes: comparar embeddings pooled con similitud coseno en un pipeline por lotes.
- Preprocesado en pipelines sin PyTorch: integrar el grafo ONNX en servicios escritos en C++, C# o Java mediante ONNX Runtime para extraer features en entornos donde instalar torch no es viable.
- Moderación de contenido visual: usar los embeddings como señal de entrada a clasificadores auxiliares para filtrar imágenes en flujos de subida.
- Extracción de características para modelos multimodales: servir como torre visual congelada en arquitecturas que consumen `pooler_output` o los estados ocultos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de verificación de la exportación (max-abs 1,10e-5 y coseno 0,99999988 frente a PyTorch), no resultados de tareas como ImageNet o segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo es float32 con 343 MB de pesos; en GPU requiere aproximadamente 0,4-0,6 GB para batch pequeño, y en CPU el uso de RAM es del orden de 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas RTX 3060, RTX 4090, A100 y H100; el modelo no aprovecha GPUs de gama alta por su reducido tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante), aunque el artefacto está pensado para CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y conversión adicional a otros runtimes ONNX si se necesita. No se distribuye en formato GGUF ni como pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scm-dinov2-base-onnx | 86 M | imagen 224×224 fija | ONNX | Apache-2.0 | Hugging Face (0 descargas) |
| facebook/dinov2-base | 86 M | imagen 224×224 (flexible en PyTorch) | safetensors / PyTorch | Apache-2.0 | Hugging Face (oficial Meta AI) |
| facebook/dinov2-small | 22 M | imagen 224×224 | safetensors / PyTorch | Apache-2.0 | Hugging Face (oficial Meta AI) |
| openai/clip-vit-base-patch32 | 88 M (torre visual) | imagen 224×224 + texto | safetensors / PyTorch | MIT | Hugging Face (oficial OpenAI) |

La comparación relevante es contra el modelo original `facebook/dinov2-base`: misma arquitectura y pesos, pero el artefacto aquí descrito solo admite resolución 224 fija y no incluye cabezales de tarea. Frente a CLIP, DINOv2 no alinea imagen y texto, por lo que no sirve para búsqueda texto-imagen sin un adaptador adicional.

## Limitaciones y advertencias

- Resolución espacial fija en 224×224: no admite entradas de mayor resolución sin reexportar el grafo, lo que limita tareas de detección fina o documentos.
- Es un encoder, no un modelo generativo: no produce texto, no responde preguntas y no soporta instrucciones.
- El repositorio tiene 0 descargas y 0 likes, y no procede de un canal oficial de Meta AI; conviene verificar el hash SHA-256 del `model.onnx` antes de usarlo en producción.
- Los sesgos del modelo base DINOv2 (derivados de los datos de entrenamiento no documentados en esta ficha) se heredan sin cambios.
- No se documentan sesgos específicos, riesgos de alucinación (no aplica, al no generar texto) ni limitaciones idiomáticas en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la cita del paper original.
- El autor no documenta el proceso de entrenamiento ni los datos del modelo base; cualquier afirmación sobre calidad debe contrastarse con la model card oficial de `facebook/dinov2-base`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-dinov2-base-onnx
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Repositorio oficial DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
