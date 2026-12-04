# haotruong-hitlab/clip-vit-b-32-onnx

## Resumen

CLIP ViT-B/32 ONNX es una redistribución en formato ONNX del modelo CLIP ViT-B/32 de OpenAI, publicada por el usuario haotruong-hitlab. No se trata de un modelo nuevo ni de un ajuste fino: son copias sin modificar de los ficheros que descarga clip-as-service (Jina AI), exportados como dos codificadores independientes (imagen y texto) en ONNX float32 para su uso con ONNX Runtime. El repositorio ocupa 0,6 GB y no acumula descargas ni likes en el momento de la consulta.

El modelo resuelve tareas de clasificación de imágenes zero-shot y búsqueda multimodal imagen-texto mediante espacio de embeddings compartido. Cada entrada produce un vector de 512 dimensiones; la similitud entre imagen y texto se calcula con producto escalar tras normalizar. Es relevante para despliegues sin PyTorch, entornos de inferencia ligera en CPU o pipelines que ya operan con ONNX Runtime.

La arquitectura subyacente es CLIP ViT-B/32: un Vision Transformer con parches de 32x32 y un codificador de texto transformer, ambos de aproximadamente 151 millones de parámetros en total (unos 88 M en el visual y 63 M en el textual). El contexto de texto está fijado a 77 tokens, propio del tokenizador BPE de CLIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (Vision Transformer patch 32 + text transformer), exportado a ONNX |
| Parametros totales | no disponible (aproximadamente 151 M según arquitectura CLIP ViT-B/32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (texto, fijo por tokenizador CLIP) |
| Tipos de cuantizacion | float32 únicamente (los ficheros publicados son fp32; no se incluyen variantes cuantizadas) |
| Idiomas soportados | no disponible (CLIP se entrenó principalmente con pares imagen-texto en inglés) |
| Licencia | MIT (pesos CLIP de openai/CLIP); export ONNX bajo Apache 2.0 de clip-as-service |
| Formato de pesos | ONNX (visual.onnx 352 MB, textual.onnx 254 MB) |

## Arquitectura y entrenamiento

El modelo es una exportación directa de los pesos oficiales de CLIP ViT-B/32 de OpenAI, sin reentrenamiento ni modificación. CLIP combina un codificador visual ViT-B/32 (imágenes de 224x224, parches de 32x32) y un codificador de texto transformer, entrenados de forma conjunta con un objetivo contrastivo sobre pares imagen-texto a gran escala. La exportación separa ambos codificadores en dos grafos ONNX independientes: `visual.onnx` recibe `pixel_values` (batch x 3 x 224 x 224, float32) y `textual.onnx` recibe `input_ids` y `attention_mask` (int32, hasta 77 tokens). Cada uno devuelve un embedding de 512 valores.

El preprocesado debe replicarse con exactitud: redimensionado y recorte central a 224x224, escalado a rango 0-1 y normalización con media (0.48145466, 0.4578275, 0.40821073) y desviación estándar (0.26862954, 0.26130258, 0.27577711). El texto se tokeniza con el BPE de CLIP y se rellena a 77 tokens. No hay innovaciones técnicas adicionales en esta publicación: el interés está en la portabilidad a ONNX Runtime y en la verificación de integridad mediante `MANIFEST.json` con SHA-256 y coincidencia MD5 con los checksums de clip-as-service.

## Capacidades

- Clasificación de imágenes zero-shot: comparar un embedding de imagen contra embeddings de etiquetas textuales arbitrarias sin entrenamiento adicional.
- Búsqueda y recuperación multimodal imagen-texto: indexar embeddings de imagen y consultar con texto (o viceversa) mediante similitud coseno.
- Generación de embeddings de 512 dimensiones para ambas modalidades, útiles como features en pipelines downstream.
- Filtrado y moderación de contenido visual mediante prompts textuales.
- Ejecución en CPU con ONNX Runtime, sin dependencia de PyTorch ni CUDA.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No soporta visión generativa, audio ni modo thinking.
- Capacidades multilingües limitadas al vocabulario BPE de CLIP, orientado al inglés.

## Casos de uso

- Clasificación zero-shot de imágenes en producción: definir categorías como cadenas de texto y asignar la etiqueta de mayor similitud, sin reentrenar el modelo; adecuado por su tamaño reducido y ejecución en CPU.
- Búsqueda semántica en bibliotecas de imágenes: precalcular embeddings con `visual.onnx` e indexarlos en una base vectorial; las consultas de texto se codifican con `textual.onnx` y se comparan por producto escalar.
- Moderación de contenido visual: puntuar imágenes frente a descripciones de contenido no deseado y aplicar umbrales de similitud en un servicio previo a la publicación.
- Etiquetado automático de datasets: generar descripciones candidatas a partir de un vocabulario controlado y seleccionar la más probable, acelerando la anotación manual.
- Despliegue en entornos sin PyTorch: integrar los dos grafos ONNX en servicios ligeros con ONNX Runtime (CPU o proveedores alternativos) para sistemas embebidos o contenedores mínimos.
- Verificación de integridad en pipelines MLOps: usar `MANIFEST.json` y los SHA-256 para validar artefactos antes de desplegar, dado que los ficheros son copias verificadas de clip-as-service.
- Deduplicación y clustering de imágenes: agrupar por similitud de embeddings visuales en catálogos de producto o archivos fotográficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los dos grafos suman aproximadamente 606 MB en float32 y pueden ejecutarse en CPU.
- GPU recomendadas: cualquiera compatible con ONNX Runtime (CUDA Execution Provider o TensorRT); no se especifican modelos concretos.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el cuello de botella es memoria RAM (del orden de 1 GB para cargar ambos grafos).
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider), integración con clip-as-service, o cualquier servidor compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP ViT-B/32 ONNX (este) | ~151 M (no confirmado) | 77 tokens | ONNX fp32 | MIT / Apache 2.0 (export) | Hugging Face |
| openai/CLIP ViT-B/32 | ~151 M | 77 tokens | PyTorch | MIT | GitHub openai/CLIP |
| CLIP ViT-L/14 | no disponible | 77 tokens | PyTorch | MIT | GitHub openai/CLIP |

La comparativa se limita a variantes de la misma familia CLIP; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una redistribución de pesos existentes, no un modelo nuevo; no aporta mejoras de rendimiento sobre CLIP ViT-B/32 original.
- Licencia MIT para los pesos, pero el export ONNX procede de clip-as-service (Apache 2.0); conviene revisar ambas licencias antes de uso comercial.
- El modelo no genera texto: solo produce embeddings; cualquier tarea generativa requiere otro modelo.
- Ventana de texto fija de 77 tokens, insuficiente para descripciones largas.
- Sesgos heredados de los datos de entrenamiento de CLIP (pares imagen-texto de internet), con posibles sesgos demográficos y culturales.
- Riesgo de clasificaciones erróneas en dominios alejados de la distribución de entrenamiento; los umbrales de similitud deben calibrarse por caso de uso.
- Soporte multilingüe no garantizado; el rendimiento en castellano puede ser inferior al inglés.
- Repositorio sin descargas ni validación comunitaria; conviene verificar los SHA-256 del `MANIFEST.json` antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haotruong-hitlab/clip-vit-b-32-onnx
- Repositorio original de CLIP (OpenAI): https://github.com/openai/CLIP
- clip-as-service (Jina AI): https://github.com/jina-ai/clip-as-service
- Almacén de modelos de clip-as-service: https://clip-as-service.s3.us-east-2.amazonaws.com/models-436c69702d61732d53657276696365/onnx/ViT-B-32/visual.onnx y https://clip-as-service.s3.us-east-2.amazonaws.com/models-436c69702d61732d53657276696365/onnx/ViT-B-32/textual.onnx
