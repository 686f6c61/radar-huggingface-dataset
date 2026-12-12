# Lingway/glimpse-siglip2-b32

## Resumen

Glimpse SigLIP2 B/32-256 es una redistribución en formato ONNX del modelo multimodal SigLIP 2 ViT-B/32 a 256 píxeles desarrollado originalmente por Google. La publica el proyecto Lingway como parte de Glimpse, un complemento de búsqueda local de fotos para Lightroom Classic que ejecuta toda la inferencia en el ordenador del usuario sin enviar imágenes a servidores externos. El modelo cubre la tarea de recuperación imagen-texto (image-text retrieval): dado un texto, devuelve las imágenes más afines, y viceversa.

La arquitectura subyacente es un par de codificadores (visión y texto) tipo transformer con atención estándar, en la variante base de SigLIP 2 con parches de 32x32 y resolución de entrada de 256x256. El repositorio no incluye pesos en safetensors sino exportaciones ONNX optimizadas por plataforma, con cuantizaciones específicas para Windows (DirectML), macOS (Core ML) y CPU.

Su relevancia práctica es doble: por un lado, demuestra cómo adaptar un modelo de Google a despliegue local en hardware de consumo mediante cuantización agresiva (fp16 e int8/int4) sin renunciar a una calidad de recuperación razonable; por otro, ofrece una alternativa ligera y con licencia Apache-2.0 para aplicaciones de búsqueda semántica de imágenes que necesitan funcionar offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble codificador (visión + texto), SigLIP 2 ViT-B/32 |
| Parametros totales | no disponible (variante base de SigLIP 2, orden de magnitud ~100 M por codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de recuperación, no generativo; ventana de texto limitada por el tokenizador de SigLIP 2) |
| Tipos de cuantizacion | fp16 (pesos), int8 (tabla de vocabulario), 4-bit (matrices restantes del codificador de texto), fp32 (fallback CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.u8.fp16.onnx, model.u8.b32.fp16.onnx, model.u8.onnx, model.g8m4b32.onnx) |

## Arquitectura y entrenamiento

El modelo deriva de SigLIP 2, la segunda generación de la familia SigLIP de Google, que sustituye la pérdida sigmoidea por pares frente al contraste softmax de CLIP y entrena con un objetivo de imagen-texto a gran escala. La variante ViT-B/32-256 usa un Vision Transformer base con parches de 32 píxeles y entrada de 256x256, emparejado con un codificador de texto; ambos producen embeddings en un espacio compartido para búsqueda por similitud.

No se dispone de información sobre el volumen exacto de tokens de entrenamiento ni de la composición del dataset en la información proporcionada. El export ONNX procede del repositorio immich-app/ViT-B-32-SigLIP2-256__webli, y las modificaciones de Lingway consisten en: entrada de píxeles en uint8 con la normalización integrada en el grafo, batch dinámico (o fijo de 32 en la variante Core ML), pesos fp16 en visión y cuantización mixta g8m4b32 en el codificador de texto (vocabulario int8, resto de matrices a 4 bits). El paquete incluye tokenizador, config.json, preprocess_cfg.json y un manifest.json con tamaños y SHA-256 de cada archivo.

## Capacidades

- Recuperación imagen-texto bidireccional: búsqueda de fotos por descripción textual y búsqueda de texto afín a partir de una imagen.
- Generación de embeddings visuales y textuales en un espacio latente compartido, aptos para indexación y búsqueda por similitud coseno.
- Procesamiento por lotes con batch dinámico (o fijo de 32 en la variante Core ML de macOS).
- Ejecución totalmente local y offline, sin llamadas a servicios externos.
- Compatibilidad multiplataforma mediante ONNX Runtime: DirectML en Windows, Core ML en macOS y CPU como fallback.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de representación, no un LLM.
- Capacidades multilingües: no disponible (no se especifican idiomas del codificador de texto).

## Casos de uso

- Búsqueda semántica de fotos en Lightroom Classic: es el caso de uso original; el usuario escribe una descripción y el modelo recupera las imágenes más afines de la biblioteca local, todo en el equipo del usuario.
- Organización automática de archivos fotográficos: indexar un catálogo con embeddings visuales y agrupar o etiquetar por similitud semántica sin subir imágenes a la nube.
- Aplicaciones de escritorio con requisitos de privacidad: cualquier herramienta que deba funcionar sin conexión y con datos sensibles (fotografía médica, documentación personal) se beneficia del despliegue ONNX local.
- Filtrado y moderación de contenido en pipelines internos: comparar imágenes contra descripciones textuales para clasificar o descartar contenido antes de su publicación.
- Prototipado rápido de sistemas de recuperación multimodal: el paquete ONNX con manifest y preprocesado incluido reduce el trabajo de integración para experimentar con búsqueda imagen-texto en hardware modesto.
- Búsqueda dentro de aplicaciones de gestión documental o DAM (digital asset management): indexar miniaturas y permitir consultas en lenguaje natural sobre grandes volúmenes de imágenes.
- Evaluación comparativa de cuantizaciones: sirve como referencia práctica para medir la pérdida de calidad de fp16, int8 y 4-bit frente al modelo original en tareas de recuperación.

## Benchmarks y rendimiento

Resultados de recuperación texto a imagen sobre COCO val2017 (5.000 fotos) reportados por el autor tras las modificaciones de cuantización:

| Metrica | Valor |
|---|---|
| R@1 | 48,9 |
| R@5 | 75,5 |
| R@10 | 83,5 |

No se han publicado en la información disponible resultados comparativos con el modelo original sin cuantizar ni con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,0 GB en total, pero cada variante se carga por separado; la variante fp16 con batch dinámico ocupa del orden de cientos de MB en memoria, y la de texto cuantizada a 4 bits es aún más ligera. No se dispone de cifras exactas de VRAM por archivo.
- GPU recomendadas: cualquier GPU compatible con DirectML (Windows) o Core ML (macOS); en CPU funciona el fallback fp32.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los archivos y la cuantización aplicada; se espera que funcione en GPUs integradas y en equipos Apple Silicon mediante Core ML.
- Opciones de despliegue: ONNX Runtime (con execution providers DirectML, Core ML o CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Glimpse SigLIP2 B/32-256 (este) | no disponible (base SigLIP 2) | no disponible | Recuperación imagen-texto | Apache-2.0 | ONNX |
| google/siglip2-base-patch32-256 | no disponible (base SigLIP 2) | no disponible | Recuperación imagen-texto | Apache-2.0 | safetensors |
| immich-app/ViT-B-32-SigLIP2-256__webli | no disponible | no disponible | Recuperación imagen-texto | no disponible | ONNX |
| CLIP ViT-B/32 (OpenAI) | ~150 M | 77 tokens de texto | Recuperación imagen-texto | MIT | safetensors, ONNX |

La comparación con CLIP ViT-B/32 es orientativa por categoría y tamaño; no se dispone de benchmarks cruzados en la información proporcionada. Frente al modelo original de Google, la diferencia principal es la cuantización y el empaquetado ONNX orientado a despliegue local.

## Limitaciones y advertencias

- La cuantización a 4 bits del codificador de texto y a fp16 del visual puede degradar la calidad de recuperación frente al modelo original; el autor solo reporta métricas del modelo modificado, sin comparación directa.
- Es un modelo de recuperación, no generativo: no produce texto, no razona y no admite instrucciones conversacionales.
- Riesgo de sesgo heredado de los datos de entrenamiento de SigLIP 2 (no documentados en esta ficha); pueden aparecer sesgos culturales, de género o de representación en los resultados de búsqueda.
- No se especifican los idiomas soportados por el codificador de texto; el rendimiento multilingüe es incierto.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del export original de Immich y del modelo base de Google.
- El paquete está pensado para el complemento Glimpse; su uso fuera de ese contexto requiere gestionar manualmente el manifest, el preprocesado y la selección de archivos por plataforma.
- No hay garantías de mantenimiento ni soporte: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Lingway/glimpse-siglip2-b32
- Modelo base: https://huggingface.co/google/siglip2-base-patch32-256
- Export ONNX de origen: https://huggingface.co/immich-app/ViT-B-32-SigLIP2-256__webli
- Proyecto Glimpse (complemento de Lightroom Classic): no disponible en la información proporcionada
- Paper de SigLIP 2: no disponible en la información proporcionada
