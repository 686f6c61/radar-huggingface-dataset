# fastforks/siglip2-l16-512-fp16

## Resumen

SigLIP 2 L/16-512 en fp16 es una conversión de precisión del checkpoint `timm/vit_large_patch16_siglip_512.v2_webli`, un codificador de visión-lenguaje de la familia SigLIP 2 (Sigmoid Loss for Language-Image Pre-training) en su variante Large con parches de 16x16 y resolución de entrada de 512x512 píxeles. Lo publica el usuario `fastforks`, que se limita a convertir los pesos originales de float32 a float16 sin reentrenar ni modificar la arquitectura, reduciendo el tamaño del repositorio de 1267 MB a 636 MB.

El modelo base es un Vision Transformer (ViT-L) con 24 capas y anchura de 1024, entrenado por Google con la función de pérdida sigmoidea característica de SigLIP 2, que sustituye el softmax contrastivo de CLIP por una pérdida sigmoide por pares. Esto permite entrenar con lotes más grandes y produce representaciones imagen-texto de alta calidad para tareas de recuperación, clasificación zero-shot y como torre visual en pipelines multimodales.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un ajuste fino, sino un artefacto de cuantización pensado para el ecosistema `fastforks`, una herramienta de inferencia que carga los pesos en fp16 sobre CUDA. Para quien no use esa herramienta, el fichero es un safetensors estándar que puede cargarse con `load_state_dict` y castearse al dtype del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), familia SigLIP 2, pérdida sigmoidea imagen-texto |
| Parametros totales | no disponible (el repo pesa 636 MB en fp16; el original fp32 pesa 1267 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (codificador de visión; entrada de imagen 512x512, sin contexto textual) |
| Tipos de cuantizacion | float16 (103 de 306 tensores flotantes convertidos; el resto permanece en float32) |
| Idiomas soportados | no disponible (modelo multimodal imagen-texto; el texto depende del tokenizador del pipeline) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto con tensores float32 preservados) |

## Arquitectura y entrenamiento

El modelo base es un ViT-L de timm con parches de 16x16 y resolución 512x512, entrenado por el equipo de SigLIP 2 de Google con la pérdida sigmoidea de pares imagen-texto. SigLIP 2 incorpora mejoras sobre el SigLIP original: entrenamiento con objetivos de localización (captioning y grounding), destilación de un modelo mayor y datos multilingües. El checkpoint concreto `vit_large_patch16_siglip_512.v2_webli` corresponde a la variante preentrenada sobre el corpus WebLI, sin cabezas de tarea específicas, orientada a extracción de características.

La conversión de `fastforks` es puramente numérica y determinista: cada valor float32 se redondea a float16, salvo 203 tensores que se mantienen en float32 por ser estadísticas de normalización, embeddings de posición o matrices donde el error relativo superaría 1e-3 o el rango excedería 65504. Los nombres de claves, formas y tensores enteros no cambian. La verificación del autor sobre una RTX 5060 Ti con torch 2.14.1+cu130 reporta salidas byte-idénticas entre el fichero fp16 y el original casteado, con un error medio/máximo de 0.01082/0.06633 en `last_hidden_state` en modo portable.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen de alta dimensionalidad adecuados para recuperación y similitud.
- Recuperación imagen-texto: emparejamiento zero-shot entre imágenes y descripciones textuales mediante similitud coseno.
- Clasificación zero-shot: uso de prompts textuales para clasificar imágenes sin ajuste fino.
- Base para pipelines multimodales: torre visual para modelos tipo LLaVA o similar.
- Detección y segmentación (con cabezas adicionales): el preentrenamiento SigLIP 2 incluye objetivos de localización, aunque este checkpoint no incluye cabezas de tarea.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un codificador, no un modelo generativo.

## Casos de uso

- Búsqueda visual en catálogos: indexar millones de imágenes de producto con embeddings de 512x512 y recuperar por similitud textual, aprovechando la calidad de representación del preentrenamiento WebLI.
- Moderación de contenido visual: clasificación zero-shot de imágenes en categorías definidas por prompts, sin necesidad de reentrenar, útil cuando cambian las políticas.
- Etiquetado automático de datasets: generar descripciones o etiquetas candidatas para imágenes no anotadas antes de un ajuste fino supervisado.
- Torre visual en asistentes multimodales: integrar el codificador en un pipeline VLM para tareas de descripción de imágenes o respuesta a preguntas visuales.
- Recuperación aumentada multimodal (RAG visual): construir un índice vectorial de capturas de pantalla o documentos escaneados y recuperar por consulta textual.
- Control de calidad en pipelines de visión: detectar imágenes fuera de distribución comparando embeddings contra una referencia, gracias a la estabilidad numérica verificada del fichero fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificación numérica de la conversión (error medio/máximo en `last_hidden_state` de 0.01082/0.06633 en modo portable y 0.03071/0.2176 en modo kernels), no métricas de tarea como ImageNet o COCO.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0.7 GB para los pesos en fp16; con activaciones y lotes pequeños, entre 1 y 2 GB en total.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; el autor verificó en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en tarjetas desde una GTX 1650 o RTX 3050 en adelante.
- Opciones de despliegue: `fastforks` (herramienta del autor), o carga directa con `safetensors` y `load_state_dict` en PyTorch con casteo a float16.
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/siglip2-l16-512-fp16 | no disponible (ViT-L) | 512x512 | no aplica | Apache-2.0 | Hugging Face |
| timm/vit_large_patch16_siglip_512.v2_webli | ViT-L | 512x512 | no aplica | Apache-2.0 | Hugging Face (original fp32) |
| google/siglip2-large-patch16-512 | ViT-L | 512x512 | no aplica | Apache-2.0 | Hugging Face |

La diferencia principal frente al original de timm y al de Google es el dtype: este fichero ocupa la mitad y está verificado para inferencia en fp16, mientras que los otros se distribuyen en float32. No se dispone de comparación de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo embeddings.
- La conversión a fp16 puede introducir pequeñas desviaciones numéricas frente al original en fp32, aunque el autor reporta salidas idénticas en su verificación.
- El fichero depende de `fastforks` para aprovechar la ruta fp16 nativa; fuera de esa herramienta requiere casteo manual.
- Sesgos: hereda los sesgos del corpus WebLI, no documentados en esta ficha.
- Riesgo de alucinación: no aplica a generación, pero la recuperación imagen-texto puede devolver coincidencias espurias en dominios alejados del entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión es de los mantenedores de fastforks.
- Sin datos de benchmarks ni de idiomas, la evaluación en producción debe hacerse empíricamente.

## Enlaces

- https://huggingface.co/fastforks/siglip2-l16-512-fp16
- https://huggingface.co/timm/vit_large_patch16_siglip_512.v2_webli/tree/b851638144511ac7277f2dd771ad65a029415b89
- https://github.com/kleinicke/fastforks
- https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli
