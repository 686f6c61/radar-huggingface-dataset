# lizzary/fg-clip2-large-ONNX

## Resumen

FG-CLIP 2 Large ONNX es una exportación independiente a formato ONNX del modelo de visión-lenguaje qihoo360/fg-clip2-large, realizada por el usuario lizzary. El modelo original, desarrollado por Qihoo 360, está diseñado para tareas de recuperación imagen-texto y emparejamiento de grano fino (fine-grained matching), con soporte bilingüe inglés-chino. La exportación mantiene todos los parámetros de inferencia en precisión FP32 y ofrece seis grafos ONNX que cubren codificación conjunta, codificación separada de texto e imagen, coincidencia local por cajas y extracción de características densas y regionales.

La relevancia de esta conversión radica en que permite ejecutar el modelo con ONNX Runtime sin necesidad del checkpoint original ni del código de PyTorch, lo que facilita el despliegue en entornos de producción con dependencias mínimas (ONNX Runtime, NumPy, Pillow y Tokenizers). El modelo emplea una dimensión de embedding de 1024 y grafos con operadores estándar de ONNX (opset 20, IR versión 9). El repositorio ocupa 3,6 GB e incluye los pesos compartidos en archivos `.onnx_data` que deben mantenerse juntos por sus referencias por ruta relativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base FG-CLIP 2; la model card menciona tokenizador Gemma y procesador SigLIP 2, sin detallar la arquitectura completa) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Texto: 64 tokens (texto corto) o 196 tokens (texto largo); imagen: entre 128 y 1024 parches según presupuesto |
| Tipos de cuantizacion | FP32 (todos los parámetros de inferencia en FP32; no se ofrecen otras precisiones en este repo) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 20, IR versión 9) con pesos en archivos `.onnx_data` externos |
| Dimension de embedding | 1024 |
| Tamano del repositorio | 3,6 GB |
| Libreria | ONNX / ONNX Runtime |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

La model card de esta exportación no describe en detalle la arquitectura interna del modelo original FG-CLIP 2 Large. Sí indica que el modelo base es qihoo360/fg-clip2-large, que el tokenizador embebido corresponde al de Gemma y que el preprocesado de imagen sigue el procesador SigLIP 2 fast. Los grafos ONNX implementan redimensionado posicional dinámico y batching mediante operadores estándar, y la exportación omite las instrucciones de carga automática de PyTorch de la configuración.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el modelo original se distribuye bajo Apache 2.0 y que el código original lleva el aviso "Copyright 2025 The HuggingFace Inc. team.", pero no detalla el proceso de entrenamiento. La validación de la conversión se realizó comparando los seis grafos ONNX con la referencia en PyTorch 2.8.0 y Transformers 4.57.3, con una diferencia máxima absoluta de logits de 3,8147e-05 en las pruebas de muestra.

## Capacidades

- Recuperación imagen-texto bilingüe (inglés y chino) con embeddings de dimensión 1024.
- Clasificación zero-shot de imágenes mediante comparación de logits entre imagen y textos candidatos.
- Emparejamiento de grano fino (fine-grained matching) gracias a los grafos de características densas (`vision_model_dense.onnx`) y regionales (`vision_model_region.onnx`), que permiten evaluar regiones específicas de la imagen frente a descripciones textuales.
- Coincidencia local por cajas delimitadoras: el grafo de región acepta cajas en coordenadas de píxel originales y devuelve características por región.
- Codificación separada de texto e imagen (grafos `text_model.onnx` y `vision_model.onnx`) para precalcular embeddings y reutilizarlos.
- Dos cabezales de texto: texto corto (64 tokens) y texto largo (196 tokens), seleccionables por modo.
- Presupuesto de parches configurable (128, 256, 576, 784 o 1024) para ajustar el coste computacional de la codificación de imagen.
- Calibración aprendida en el grafo conjunto: `logits = cosine * exp(4.6875) + (-16.375)`.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso, visión generativa ni audio.

## Casos de uso

- Búsqueda y recuperación de imágenes en catálogos bilingües: el modelo permite indexar imágenes mediante `vision_model.onnx` y consultas en inglés o chino mediante `text_model.onnx`, comparando embeddings normalizados con producto escalar. Es adecuado para motores de búsqueda visual en comercio electrónico con audiencia anglófona y sinófona.
- Clasificación zero-shot de imágenes sin entrenamiento adicional: usando el grafo conjunto `model.onnx`, se pueden puntuar listas de etiquetas textuales contra una imagen y seleccionar la de mayor logit, útil para etiquetado automático de contenido en pipelines de moderación o catalogación.
- Emparejamiento de grano fino en control de calidad visual: los grafos denso y regional permiten verificar si una región concreta de la imagen (por ejemplo, un producto en una estantería) coincide con una descripción textual, lo que resulta útil en inspección automatizada de inventario.
- Verificación de coherencia imagen-texto en plataformas de contenido generado: el modelo puede puntuar si una descripción o titular se corresponde con la imagen asociada, como filtro previo a la publicación.
- Análisis de documentos con regiones: combinando `vision_model_region.onnx` con cajas delimitadoras y el cabezal de texto para cajas (`text_model_box.onnx`), se pueden asociar fragmentos textuales a regiones específicas de una imagen, útil en extracción de información de capturas o infografías.
- Despliegue en entornos con dependencias mínimas: al ser ONNX con ONNX Runtime, el modelo puede integrarse en servicios donde no se desea instalar PyTorch ni el código original, ejecutándose en CPU según la validación del autor (ONNX Runtime 1.32.0 CPU).
- Procesamiento por lotes con tamaños de batch independientes para imagen y texto: el grafo conjunto permite calcular una matriz de similitudes [I, T] entre I imágenes y T textos en una sola pasada, adecuado para ranking masivo de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la validación numérica de la conversión: todos los grafos pasaron las comprobaciones de ONNX y la ejecución en ONNX Runtime 1.32.0 CPU, con una diferencia máxima absoluta de logits de 3,8147e-05 frente a la referencia en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 3,6 GB en FP32, por lo que la carga completa de pesos requiere al menos ese orden de magnitud de memoria, más el espacio de activaciones según el presupuesto de parches (hasta 1024 parches).
- GPU recomendadas: no disponible. La validación del autor se realizó en CPU con ONNX Runtime 1.32.0.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos de VRAM ni pruebas en GPU consumer.
- Opciones de despliegue: ONNX Runtime (validado en CPU por el autor); el formato ONNX es compatible con otros runtimes de ONNX, aunque no se mencionan pruebas con ellos.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: es imprescindible mantener el directorio `onnx/` completo con los archivos `text_model.onnx_data` y `vision_model.onnx_data`, ya que los grafos leen los pesos por ruta relativa. El grafo conjunto necesita ambos archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FG-CLIP 2 Large ONNX (este) | No disponible | Texto 64/196 tokens; imagen 128-1024 parches | Apache 2.0 | ONNX FP32 | Hugging Face (lizzary/fg-clip2-large-ONNX) |
| qihoo360/fg-clip2-large (original) | No disponible | No disponible en esta ficha | Apache 2.0 | PyTorch (checkpoint original) | Hugging Face (qihoo360/fg-clip2-large) |
| Otros modelos CLIP/SigLIP | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser un modelo entrenado con datos web bilingüe inglés-chino, es previsible que herede sesgos de esos corpus, aunque no se cuantifican.
- Riesgo de alucinación: el modelo es de recuperación y clasificación, no generativo; el riesgo se limita a puntuaciones de similitud incorrectas en casos ambiguos o fuera de dominio.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino como idiomas soportados; el texto se trunca a 64 tokens (modo corto) o 196 tokens (modo largo), y no se admite mezclar modos en un mismo batch. La imagen se limita a un máximo de 1024 parches.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets y checkpoints originales conservan sus propios términos, según indica la model card.
- Caveats de producción: los grafos dependen de rutas relativas a los archivos `.onnx_data`; mover o renombrar archivos rompe la carga. Las salidas de los codificadores individuales y de región no están normalizadas: para similitud coseno hay que normalizar L2 antes del producto escalar. El grafo conjunto aplica una calibración aprendida concreta (`cosine * exp(4.6875) - 16.375`) que no debe replicarse manualmente sin verificar.
- La exportación es independiente y no está avalada por el autor original; la validación se limita a comprobaciones numéricas en entradas de muestra, no a evaluaciones exhaustivas de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lizzary/fg-clip2-large-ONNX
- Modelo base: https://huggingface.co/qihoo360/fg-clip2-large
- Revisión del modelo base: https://huggingface.co/qihoo360/fg-clip2-large/tree/4d1d5dc35c716902f07c172dbfc23b82a7bc6bf3
- Paper FG-CLIP 2: https://arxiv.org/abs/2510.10921
- Checksums de archivos: ./SHA256SUMS (incluido en el repositorio)
- Licencia: ./LICENSE (incluida en el repositorio)
