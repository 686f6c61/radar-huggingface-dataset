# hf-index-slots/annual-report-layout-dfine

## Resumen

El modelo `hf-index-slots/annual-report-layout-dfine` es un detector de objetos especializado en análisis de maquetación de documentos, concretamente en páginas de informes anuales. Se trata de un fine-tuning de D-FINE Nano sobre el checkpoint `avbiswas/dfine-nano-doclaynet`, entrenado por el usuario `hf-index-slots` con 40 páginas de informes anuales alemanes etiquetadas manualmente.

Detecta tres clases de elementos: tablas, imágenes (figuras) y notas al pie. El modelo está pensado para su uso directo con la librería `transformers` mediante `AutoModelForObjectDetection`, con preprocesado y postprocesado gestionados por el `AutoImageProcessor` asociado, que redimensiona las páginas a 1024 x 1024 píxeles sin normalización y devuelve las cajas delimitadoras en coordenadas de la imagen original.

Con aproximadamente 3,75 millones de parámetros, es un modelo muy ligero orientado a pipelines de extracción documental en los que la velocidad y el coste de cómputo importan más que la precisión absoluta. El modelo es relevante para quienes necesitan una base sencilla y de bajo coste sobre la que construir extracción de tablas, figuras y notas al pie en informes financieros o memorias anuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | D-FINE (detector de objetos basado en transformer, variante Nano) |
| Parámetros totales | 3.749.405 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible explícitamente; compatible con cuantización estándar de `transformers` (fp32, fp16, int8/int4 vía herramientas como bitsandbytes u ONNX) |
| Idiomas soportados | No disponible (no procesa texto; las etiquetas están en inglés: Table, Picture, Footnote) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura D-FINE, un detector de objetos que combina una representación de cajas delimitadoras mediante distribuciones de probabilidad refinadas iterativamente y una arquitectura eficiente de extracción de características. La variante Nano es el miembro más pequeño de la familia D-FINE, diseñada para ser desplegada en entornos con recursos limitados.

El entrenamiento consiste en un fine-tuning del checkpoint `avbiswas/dfine-nano-doclaynet`, que ya había sido entrenado sobre DocLayNet (un dataset de maquetación documental). En esta iteración se han utilizado 40 páginas de informes anuales alemanes etiquetadas manualmente, con tres clases: Table, Picture y Footnote. El procesador redimensiona la imagen a 1024 x 1024 sin normalización y post-procesa las cajas delimitadoras a la dimensión original de la página. No se ha publicado información sobre el número de épocas, el tipo de data augmentation, la función de pérdida o si se aplicó algún proceso de RL/ajuste fino adicional más allá del fine-tuning supervisado.

## Capacidades

- Detección de cajas delimitadoras en tres clases: Table, Picture y Footnote.
- Procesamiento de páginas de informes anuales con resolución de entrada de 1024 x 1024 píxeles.
- Internamente, las etiquetas del modelo están en inglés (`Table`, `Picture`, `Footnote`), aunque el contenido real de las páginas sea alemán.
- Inferencia compatible con el pipeline `object-detection` de `transformers`.
- Integración directa con `AutoModelForObjectDetection` y `AutoImageProcessor`.
- No dispone de capacidad de generación de texto, visión general, tool calling ni razonamiento multilingüe.

## Casos de uso

- Extracción de tablas en informes financieros: el modelo puede localizar regiones que contienen tablas para que un OCR o un modelo de reconocimiento de tablas posterior extraiga los datos numéricos. Su tamaño reducido permite ejecutarlo por página a alto rendimiento.
- Detección de figuras en memorias anuales: identifica imágenes y figuras para separar contenido gráfico de contenido textual antes de procesos de OCR o indexación.
- Segmentación de notas al pie: localiza las notas al pie, que suelen ser las regiones más problemáticas para el OCR si se mezclan con el cuerpo del texto, mejorando la calidad de extracción.
- Preprocesado de pipelines de ingestion documental: como primera etapa en un pipeline que divide la página en bloques semánticos (texto, tabla, figura, nota) antes de pasar cada bloque a modelos específicos.
- Indexación y búsqueda semántica de informes: al etiquetar las regiones, se puede enriquecer los chunks de texto con metadatos de tipo de contenido, lo que mejora la calidad de las consultas posteriores.
- Análisis de estructura documental en auditoría: detectar tablas y figuras para validar que un informe cumple ciertas convenciones de maquetación (por ejemplo, que las tablas estén presentes en las secciones esperadas).
- Prototipado rápido en entornos con recursos limitados: su tamaño (3,7 M de parámetros) permite ejecutarlo en CPU o en GPU de gama baja, lo cual es útil para prototipos o despliegues edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 3,7 M de parámetros; en fp32 ocupa aproximadamente 15 MB y en fp16 aproximadamente 8 MB. La mayor parte del consumo viene del procesador de imagen y de los activaciones a 1024 x 1024.
- GPU recomendadas: funciona en cualquier GPU moderna; no requiere GPUs de gran formato como A100 o H100. Una RTX 4090 es sobredimensionada para este modelo; incluso una GPU de gama baja (GTX 1650, RTX 3050) es suficiente.
- Cabe en GPU consumer y en CPU: sí, tanto en GPU consumer como en CPU (aunque en CPU la latencia será mayor).
- Opciones de despliegue: compatible con `transformers` (pipeline `object-detection`), exportable a ONNX, TorchScript o TensorRT; puede servirse mediante TorchServe, Triton o cualquier servidor de modelos que soporte el formato. llama.cpp y Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño y la resolución de 1024 x 1024, se espera una latencia baja por página en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/annual-report-layout-dfine` | 3,75 M | Detección de layout en informes anuales (Table, Picture, Footnote) | Apache-2.0 | 1024 x 1024 píxeles | Hugging Face |
| `avbiswas/dfine-nano-doclaynet` | No disponible en la información | Detección de layout documental general (DocLayNet) | No disponible | No disponible | Hugging Face |
| D-FINE Nano (variante original) | No disponible en la información | Detección de objetos general | Apache-2.0 (según el repositorio original de D-FINE) | Resolución variable | GitHub / Hugging Face |

La comparativa se limita a estos tres porque no se han encontrado más datos en la información disponible. El modelo se diferencia de `dfine-nano-doclaynet` por estar especializado en informes anuales con tres clases concretas en lugar de las clases generales de DocLayNet.

## Limitaciones y advertencias

- El entrenamiento se ha realizado con solo 40 páginas etiquetadas, lo que implica un riesgo alto de sobreajuste y de baja generalización a otros formatos de informe anual, otras nacionalidades o estilos de maquetación distintos.
- El modelo detecta únicamente tres clases; no reconoce títulos, párrafos, encabezados, listas ni otros elementos habituales en DocLayNet.
- Aunque las páginas de entrenamiento sean alemanas, las etiquetas de salida están en inglés (`Table`, `Picture`, `Footnote`), lo que obliga a mapearlas en el pipeline.
- La resolución fija de 1024 x 1024 puede perder detalle en páginas de gran tamaño o con notas al pie muy pequeñas.
- No se ha publicado información sobre sesgos, evaluación cuantitativa, ni métricas como mAP o IoU.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `avbiswas/dfine-nano-doclaynet` tiene una licencia no especificada en la información disponible, por lo que conviene verificarla antes de un uso comercial.
- Al ser un fine-tuning sobre un modelo ya entrenado en DocLayNet, no se dispone de datos sobre si se ha congelado alguna capa o se ha hecho full fine-tuning, ni sobre la composición exacta del dataset de 40 páginas.
- No dispone de capacidade de razonamiento ni de generación de texto; cualquier extracción semántica requiere un modelo posterior.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/annual-report-layout-dfine
- Modelo base: https://huggingface.co/avbiswas/dfine-nano-doclaynet
- Repositorio D-FINE (referencia general de la arquitectura, no verificada en la información proporcionada): no disponible
- Paper de D-FINE: no disponible en la información proporcionada
- Demo: no disponible
