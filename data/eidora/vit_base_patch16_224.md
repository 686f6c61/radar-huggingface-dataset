# EIDORA/ViT_Base_Patch16_224

## Resumen

ViT Base Patch16-224 es una exportación a ONNX del checkpoint `google/vit-base-patch16-224`, publicada por EIDORA dentro de su catálogo de modelos (`eidora-model-zoo`). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del Vision Transformer Base original de Google, en la que se elimina la cabeza de clasificación y se expone la representación CLS de la última capa como vector de embeddings de imagen de 768 dimensiones, normalizado con L2.

El modelo resuelve el problema de obtener representaciones vectoriales de imágenes para tareas de comparación visual, búsqueda por similitud o agrupamiento. Frente a la versión original de Hugging Face, que devuelve logits de clasificación sobre las 1000 clases de ImageNet-1K, esta variante devuelve directamente un embedding listo para calcular similitud coseno, lo que simplifica su integración en pipelines de recuperación o deduplicación de imágenes.

Es relevante por su formato: un grafo ONNX de opset 17 con proveedores de ejecución declarados para CUDA, CPU y CoreML, pensado para ejecutarse con ONNX Runtime dentro de la aplicación EIDORA. El paquete pesa aproximadamente 353 MB y el grafo unos 343 MB, con una única entrada `pixel_values` de forma `[1, 3, 224, 224]` en float32 y una única salida `embedding` de forma `[1, 768]`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Base (ViT-B/16): 12 capas, 12 cabezas de atención, parches de 16 píxeles |
| Parametros totales | no disponible (el modelo base ViT-B tiene aproximadamente 86 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), runtime ONNX Runtime |

## Arquitectura y entrenamiento

La arquitectura es un transformer de visión estándar: la imagen de entrada se divide en parches de 16 × 16 píxeles, cada parche se proyecta linealmente a un embedding y se procesa mediante 12 bloques de atención multi-cabeza con 12 cabezas cada uno. La representación final se obtiene del token CLS de la última capa, que en esta exportación se extrae y se normaliza con L2 para permitir comparaciones mediante similitud coseno.

El entrenamiento corresponde íntegramente al checkpoint upstream `google/vit-base-patch16-224` (revisión fijada `3f49326eb077187dfe1c2a2bb15fbd74e6ab91e3`): preentrenamiento supervisado en ImageNet-21K y ajuste fino en ImageNet-1K a 224 × 224 píxeles, según la model card upstream citada. EIDORA no declara entrenamiento adicional: su aportación es la eliminación de la cabeza de clasificación, la extracción del CLS de 768 dimensiones y su normalización L2. El preprocesado aplicado es redimensionado por estiramiento a 224 × 224 con interpolación bilineal, conversión a RGB, fondo negro para píxeles transparentes, reescalado por 1/255 y normalización con media y desviación estándar de `[0.5, 0.5, 0.5]`, en formato NCHW.

## Capacidades

- Extracción de embeddings de imagen: genera un vector float32 de 768 dimensiones por imagen.
- Comparación visual mediante similitud coseno tras normalización L2.
- Búsqueda por similitud y agrupamiento (clustering) de imágenes en espacios vectoriales.
- Detección de duplicados y near-duplicates en colecciones de imágenes.
- Exploración de similitudes visuales entre fotografías de colección, imágenes de objetos e ilustraciones digitalizadas.
- Comparación de características de un transformer supervisado frente a modelos DINO o CNN.
- Soporte de múltiples formatos de entrada a nivel de aplicación: JPEG, PNG, BMP, GIF, TIFF y WebP (la conversión la realiza EIDORA antes de invocar el grafo ONNX).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de texto o audio: es exclusivamente un extractor de características visuales.

## Casos de uso

- Búsqueda visual por similitud en catálogos: indexar los embeddings de 768 dimensiones de un fondo de imágenes y recuperar las más parecidas a una consulta mediante similitud coseno, aprovechando la normalización L2 incluida en el modelo.
- Deduplicación de archivos de imagen: calcular el embedding de cada fichero y agrupar los que superen un umbral de similitud, útil en procesos de limpieza de repositorios fotográficos o archivos digitales.
- Organización de colecciones culturales: agrupar fotografías, objetos e ilustraciones digitalizadas por similitud visual para tareas de exploración, teniendo en cuenta que las categorías de ImageNet pueden no capturar distinciones culturales o históricas específicas.
- Comparación de arquitecturas de representación visual: usar el mismo conjunto de imágenes para contrastar las características del ViT supervisado con las de modelos DINO o CNN en tareas de recuperación.
- Preprocesado para pipelines de clasificación posteriores: emplear el embedding como entrada de un clasificador ligero entrenado con datos propios, evitando reentrenar un backbone completo.
- Despliegue en aplicaciones de escritorio o móviles: al declarar proveedores de ejecución CoreML y CPU, el grafo ONNX puede integrarse en aplicaciones locales que necesiten comparación de imágenes sin depender de servicios en la nube.
- Análisis de similitud en flujos de trabajo con EIDORA: usar la Media Source de la aplicación para procesar carpetas o archivos ZIP de imágenes y obtener representaciones comparables de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación, precisión de clasificación ni latencia, y al haberse eliminado la cabeza de clasificación no se reportan resultados sobre ImageNet-1K para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el grafo ocupa aproximadamente 343 MB en float32, por lo que la inferencia cabe holgadamente en GPUs con 2 GB o más de memoria.
- GPU recomendadas: no se especifican en la información proporcionada. Los proveedores declarados son CUDA, CPU y CoreML, aunque la model card advierte que la lista no garantiza que cada proveedor haya sido probado.
- GPU de consumo: por tamaño del grafo, es previsible que quepa en cualquier GPU de consumo moderna (por ejemplo, series RTX 30/40), aunque este dato no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime con los proveedores CUDA, CPU o CoreML; la integración nativa se realiza a través de la aplicación EIDORA (versión mínima 0.3.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/ViT_Base_Patch16_224 | no disponible (base ViT-B) | 224 × 224 píxeles | Embedding CLS 768 dim, L2 | Apache-2.0 | ONNX en Hugging Face |
| google/vit-base-patch16-224 | no disponible (base ViT-B) | 224 × 224 píxeles | Logits de 1000 clases | Apache-2.0 | PyTorch en Hugging Face |
| Modelos DINO (familia) | no disponible | no disponible | Embeddings visuales auto-supervisados | no disponible | no disponible |

La comparación directa con DINO o con modelos CNN no puede completarse con datos de rendimiento porque la información proporcionada no incluye métricas. La diferencia principal frente al checkpoint original de Google es la salida: logits de clasificación frente a embedding normalizado.

## Limitaciones y advertencias

- El modelo no localiza objetos ni produce predicciones de clase: solo devuelve un vector de embedding.
- Las categorías de ImageNet pueden no capturar distinciones culturales o históricas específicas, lo que limita su utilidad en dominios especializados.
- El redimensionado por estiramiento a 224 × 224 altera las proporciones de imágenes no cuadradas; debe tenerse en cuenta al interpretar similitudes.
- Solo se lee el primer fotograma de imágenes animadas y la primera página de imágenes multipágina (GIF, TIFF); el resto debe exportarse como archivos independientes.
- Los grupos obtenidos en una proyección no establecen por sí mismos un sujeto, autoría, fecha o procedencia compartidos; es necesario inspeccionar las imágenes originales.
- La calidad de imagen (bordes, fondos, daños, calidad de reproducción) puede afectar a las similitudes calculadas.
- Riesgo de sesgos heredados del entrenamiento en ImageNet-21K e ImageNet-1K, no documentados en detalle en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en agrupaciones por similitud.
- La licencia Apache-2.0 permite uso comercial, pero exige mantener la atribución y los avisos aplicables.
- El modelo no procesa texto ni audio, y no dispone de capacidades de tool calling ni de razonamiento multi-paso.
- Los proveedores de ejecución declarados dependen del runtime, sistema operativo y hardware instalados, y no se garantiza que todos hayan sido probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/ViT_Base_Patch16_224
- Checkpoint upstream: https://huggingface.co/google/vit-base-patch16-224
- Revisión fijada del upstream: https://huggingface.co/google/vit-base-patch16-224/blob/3f49326eb077187dfe1c2a2bb15fbd74e6ab91e3/README.md
- Paper original (ViT): https://arxiv.org/abs/2010.11929
- Sitio web de EIDORA: https://www.eidora.org/
