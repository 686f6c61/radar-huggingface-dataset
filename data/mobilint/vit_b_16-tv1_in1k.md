# mobilint/ViT_B_16.tv1_in1k

## Resumen

ViT_B_16.tv1_in1k es la versión cuantizada y compilada para el runtime ARIES-RB de Mobilint del conocido Vision Transformer ViT-B/16 entrenado sobre ImageNet-1K (torchvision `vit_b_16` con pesos `IMAGENET1K_V1`). Lo publica la empresa surcoreana Mobilint dentro de su librería `mobilint`, con el objetivo de ofrecer un clasificador de imágenes listo para ejecutarse en sus aceleradores NPU (familia ARIES-RB) sin necesidad de recompilar el modelo.

El artefacto principal es un fichero MXQv7 de 93.771.233 bytes (unos 93,8 MB) que alcanza un top-1 de 0,81018 sobre las 50.000 imágenes de validación de ImageNet, lo que supone una retención del 99,93 % respecto al modelo original en precisión FP32. La relevancia es acotada pero clara: es un ejemplo de despliegue de visión por computador con cuantización agresiva y verificación reproducible (hash de toolchain, run_id y SHA-256 publicados).

No es un modelo generativo ni multimodal: es un backbone de clasificación de imágenes de propósito general, con 86,6 millones de parámetros en su versión original y entrada fija de 224x224 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, 12 capas, 12 cabezas de atención |
| Parametros totales | 86,6 M (modelo base ViT-B/16; el artefacto MXQ está cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224x224, 196 tokens de parche + token CLS) |
| Tipos de cuantizacion | Cuantización asimétrica (variante `c0923-asym`), esquema de inferencia `all`; modos de núcleo `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (formato propietario de Mobilint para ARIES-RB); el repo también incluye ficheros ONNX según los tags |

## Arquitectura y entrenamiento

La arquitectura subyacente es el Vision Transformer ViT-B/16 de dos referencias de la literatura (Dosovitskiy et al., "An Image is Worth 16x16 Words"), en su implementación de torchvision. Divide la imagen de entrada en parches de 16x16 píxeles, los proyecta linealmente a 768 dimensiones y los procesa con 12 bloques de self-attention multi-cabeza (12 cabezas) más un token CLS que alimenta la cabeza de clasificación lineal de 1.000 clases.

No se han publicado en la información disponible detalles sobre el proceso de entrenamiento específico de esta versión: se trata de una conversión/cuantización del checkpoint `IMAGENET1K_V1` de torchvision, entrenado en ImageNet-1K. La innovación técnica relevante no está en el modelo sino en el pipeline de despliegue: la cuantización asimétrica `c0923-asym` compilada con el toolchain `2ce0bc8a4676` y la verificación de release 1.5.1, que documenta el run_id, el hash del toolchain y el SHA-256 del artefacto para garantizar reproducibilidad.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1 de 0,81018 en validación).
- Extracción de características visuales mediante los embeddings del token CLS o de los parches (útil para fine-tuning o retrieval, aunque el artefacto MXQ está orientado a inferencia de clasificación).
- Ejecución en aceleradores NPU ARIES-RB de Mobilint en cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el reparto de cómputo entre núcleos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión generativa (no describe imágenes, solo las clasifica).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderación de contenido en pipelines de subida: clasificar imágenes entrantes en las 1.000 categorías de ImageNet para filtrar contenido no permitido antes de almacenarlo, con una latencia baja al ejecutarse en NPU.
- Etiquetado automático de catálogos de e-commerce: asignar categorías gruesas (prendas, electrodomésticos, alimentos) a fotografías de producto para prellenar metadatos y reducir el trabajo manual.
- Control de calidad en líneas de producción: inspección visual de piezas o productos en fábrica, usando el modelo como clasificador de defectos tras un fine-tuning ligero sobre la cabeza de clasificación.
- Búsqueda visual y organización de archivos: extraer el embedding del token CLS para indexar una fototeca y permitir búsquedas por similitud o agrupación por categoría.
- Filtrado previo en sistemas de visión más complejos: actuar como primera etapa (clasificador rápido) que descarta imágenes irrelevantes antes de pasar a un detector o a un modelo multimodal más costoso.
- Investigación en eficiencia de inferencia: servir como referencia reproducible para comparar precisión y throughput entre los modos `single`, `multi`, `global4` y `global8` en ARIES-RB, gracias a los hashes y métricas publicados.
- Clasificación en dispositivos de borde: al ocupar unos 93,8 MB en MXQ y admitir cuantización, es adecuado para cámaras inteligentes o equipos embebidos con NPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,81018 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T091501Z-c0ef4e0c` |
| Retención top-1 | 99,933 % | ImageNet val | Respecto al modelo original |
| Protocolo | imagenet/imagenet-top1@1 | — | evaluation_set `imagenet/val/all-50000` |

No se han publicado resultados de throughput, latencia ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 93,8 MB de pesos en MXQ; con buffers de activación para batch pequeño, el consumo total cabe holgadamente en menos de 1 GB.
- GPU recomendadas: el artefacto MXQ está pensado para NPU ARIES-RB de Mobilint; para ejecución en GPU convencional habría que usar la variante ONNX incluida en el repo o el checkpoint original de torchvision.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 1-2 GB de memoria (GTX 1050, RTX 3050, RTX 4090, etc.) puede ejecutar la variante ONNX o el modelo original.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB (formato MXQv7); ONNX Runtime para la variante ONNX; PyTorch/torchvision para el checkpoint base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| ViT_B_16.tv1_in1k (este) | 86,6 M | 224x224 | 0,81018 | BSD-3-Clause | MXQv7, ONNX |
| ViT-B/16 torchvision (`IMAGENET1K_V1`) | 86,6 M | 224x224 | ~0,8107 (referencia) | BSD-3-Clause | PyTorch |
| ResNet-50 (torchvision) | 25,6 M | 224x224 | ~0,761 | BSD-3-Clause | PyTorch, ONNX |
| DeiT-B/16 | 86,6 M | 224x224 | ~0,818 | Apache-2.0 | PyTorch |

La comparativa se basa en datos públicos de los modelos de referencia; no se han publicado en la información disponible cifras de rendimiento de este artefacto frente a alternativas en el mismo hardware.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet: no describe escenas ni detecta objetos con cajas, y cualquier categoría fuera de ese vocabulario se mapea a la clase más parecida.
- Riesgo de sesgos heredados de ImageNet (desequilibrios de clase, sesgos geográficos y culturales en las anotaciones).
- Riesgo de alucinación en el sentido de falsos positivos de clasificación: el modelo siempre asigna una de las 1.000 etiquetas, incluso ante imágenes ambiguas o fuera de dominio.
- La cuantización asimétrica puede degradar ligeramente la precisión en dominios distintos de ImageNet; la retención del 99,93 % solo está verificada en el conjunto de validación estándar.
- El formato MXQv7 es propietario de Mobilint: el uso en producción queda atado al runtime y a los aceleradores ARIES-RB, salvo que se use la variante ONNX.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; conviene revisar las condiciones del checkpoint base de torchvision.
- No hay información publicada sobre latencia, throughput ni consumo energético, por lo que no se puede garantizar un SLA sin medirlo en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ViT_B_16.tv1_in1k
- Repositorio de modelos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ViT_B_16_IMAGENET1K_V1
- Código fuente del modelo base (torchvision): https://github.com/pytorch/vision
