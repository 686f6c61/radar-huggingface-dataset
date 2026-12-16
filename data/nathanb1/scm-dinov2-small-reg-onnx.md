# nathanb1/scm-dinov2-small-reg-onnx

## Resumen

`nathanb1/scm-dinov2-small-reg-onnx` es una exportación a ONNX del modelo de visión `facebook/dinov2-with-registers-small` de Meta AI, publicada por el usuario nathanb1 para su uso con la herramienta SCM (`scm encoders pull`). No es un modelo generativo de texto, sino un encoder visual de propósito general que produce embeddings de imagen y características por parche, pensado para alimentar pipelines de recuperación, clasificación o segmentación.

El modelo subyacente emplea la arquitectura DINOv2 con *register tokens* (cuatro tokens adicionales que mejoran la calidad de las representaciones), con un tamaño de aproximadamente 22 millones de parámetros y una entrada fija de 224×224 píxeles. La exportación ONNX fija la dimensión espacial en 224 y permite batch dinámico, con opset 17, y ha sido verificada frente a la implementación en PyTorch con una diferencia máxima absoluta de 8,82e-6 y coseno de 1,0 en el embedding agregado.

Su relevancia radica en que ofrece una alternativa ligera (86,7 MB en disco) y portable para desplegar un encoder visual de alta calidad sin depender de PyTorch en producción, manteniendo la licencia Apache-2.0 del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2 con register tokens (4 tokens de registro) |
| Parámetros totales | No disponible de forma explícita (modelo base: dinov2-with-registers-small, ~22 M según la familia DINOv2-small) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija 224×224, secuencia de 261 tokens (1 CLS + 4 registros + 256 parches de 14×14) |
| Tipos de cuantización | No disponible (exportación en float32; el tag indica `base_model:quantized` pero no se detalla el esquema) |
| Idiomas soportados | No disponible (modelo visual, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, batch dinámico, tamaño espacial fijo 224) |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov2-with-registers-small`, un Vision Transformer entrenado por Meta AI con el método DINOv2 de aprendizaje autosupervisado (destilación de un modelo profesor y objetivos de auto-destilación). La variante "with registers" añade cuatro tokens de registro al conjunto de tokens de entrada, una técnica introducida para eliminar artefactos en los mapas de atención y mejorar la calidad de las características densas. La entrada se divide en parches de 14×14 píxeles sobre una imagen de 224×224, generando 256 tokens de parche más 1 token CLS y 4 tokens de registro, lo que da una secuencia de 261 tokens.

La exportación a ONNX se realizó con la herramienta `tools/encoders/onnx_export.py` de SCM (conversión torch → ONNX en CPU), usando torch 2.15.0+cpu, transformers 4.57.6, onnx 1.23.2 y onnxruntime 1.32.0. La verificación frente a PyTorch en el embedding agregado reporta una diferencia máxima absoluta de 8,82e-6 y una similitud coseno de 1,0. El grafo expone tres salidas: `last_hidden_state` (float32, [batch, 261, 384]), `pooler_output` (float32, [batch, 384]) y `hidden_states_normed_last4` (float32, [batch, 4, 261, 384]).

## Capacidades

- Extracción de características visuales densas por parche (representaciones de 384 dimensiones por token).
- Generación de embeddings globales de imagen mediante `pooler_output` (vector de 384 dimensiones).
- Acceso a las cuatro últimas capas normalizadas de estados ocultos (`hidden_states_normed_last4`) para tareas que requieren características multi-capa.
- Procesamiento por lotes con batch dinámico (el tamaño espacial está fijo en 224×224).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un encoder visual.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Búsqueda y recuperación de imágenes por similitud: usar `pooler_output` como embedding de 384 dimensiones e indexarlo en un motor vectorial (FAISS, Milvus, Qdrant) para búsqueda k-NN sobre catálogos de producto o archivos fotográficos.
- Clasificación de imágenes con pocas etiquetas: congelar el encoder y entrenar un clasificador lineal o una cabeza ligera sobre los embeddings, útil cuando no hay datos suficientes para ajuste completo.
- Segmentación semántica densa: aprovechar `last_hidden_state` (261×384) para alimentar cabezas de segmentación por parche, por ejemplo en inspección industrial o análisis de imágenes médicas.
- Detección de duplicados y near-duplicates: comparar embeddings globales con umbral de similitud coseno para deduplicar bases de imágenes o detectar copias modificadas.
- Control de calidad visual en pipelines de producción: desplegar el ONNX con ONNX Runtime en un servicio que verifique si una imagen capturada se desvía de la distribución esperada comparando su embedding con un centroide de referencia.
- Indexación de vídeo por fotogramas clave: extraer embeddings de fotogramas muestreados y construir un índice temporal para búsqueda dentro de archivos de vídeo.
- Preprocesado para modelos multimodales: usar el encoder como extractor de características visuales congelado en arquitecturas que combinan visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la verificación numérica de la exportación frente a PyTorch: diferencia máxima absoluta de 8,82e-6 y similitud coseno de 1,0 en el embedding agregado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para lotes pequeños (el archivo `model.onnx` pesa 86,7 MB); el consumo real depende del batch y del runtime.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); el modelo es lo bastante pequeño para ejecutarse en GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT, OpenVINO; también puede ejecutarse en PyTorch usando el modelo base `facebook/dinov2-with-registers-small`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `nathanb1/scm-dinov2-small-reg-onnx` | ~22 M (familia small) | Imagen 224×224, 261 tokens | Apache-2.0 | ONNX | Exportación ONNX con batch dinámico y 4 register tokens |
| `facebook/dinov2-with-registers-small` | ~22 M | Imagen 224×224 | Apache-2.0 | PyTorch (safetensors) | Modelo original de Meta AI; requiere PyTorch |
| `facebook/dinov2-small` | ~22 M | Imagen 224×224 | Apache-2.0 | PyTorch (safetensors) | Variante sin register tokens |
| `facebook/dinov2-with-registers-base` | ~86 M | Imagen 224×224 | Apache-2.0 | PyTorch (safetensors) | Mayor capacidad, mayor coste computacional |

## Limitaciones y advertencias

- Es un encoder visual, no un modelo de lenguaje: no genera texto ni responde instrucciones.
- La dimensión espacial de entrada está fija en 224×224; no admite resoluciones arbitrarias sin reexportar el grafo.
- El tag `base_model:quantized` sugiere una cuantización del modelo base, pero la model card no detalla el esquema ni los niveles de precisión aplicados.
- No se han publicado evaluaciones de sesgo ni de robustez específicas para esta exportación.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el archivo `LICENSE` incluido en el repositorio y citar el trabajo original de DINOv2.
- El repositorio tiene muy poca tracción (17 descargas, 0 likes) y fue creado recientemente; conviene validar la exportación en el propio entorno antes de usarla en producción.
- No hay información sobre idiomas ni sobre sesgos demográficos del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-dinov2-small-reg-onnx
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-small
- Paper DINOv2: https://arxiv.org/abs/2304.07193
