# mobilint/EfficientViT_L1

## Resumen

EfficientViT_L1 es un modelo de clasificación de imágenes derivado de `timm/efficientvit_l1.r224_in1k` y redistribuido por Mobilint en formato MXQ (MXQv7), un formato de pesos cuantizados orientado a los aceleradores Aries-RB de la compañía. No es un modelo entrenado desde cero por Mobilint: se trata de una conversión y cuantización del EfficientViT-L1 original de la librería `pytorch-image-models` (timm), preparada para su despliegue en el hardware de inferencia de Mobilint.

El modelo resuelve la tarea de clasificación de imágenes de propósito general sobre ImageNet (entrada 224x224, 1.000 clases) con un coste computacional reducido, gracias a la arquitectura EfficientViT, que sustituye la atención cuadrática estándar por atención lineal con agregación de tokens y convoluciones locales. La relevancia de esta publicación es de despliegue: ofrece un artefacto cuantizado y verificado (release check 1.5.1) con precisión top-1 de 0,84094 sobre las 50.000 muestras de validación de ImageNet, y una retención del 99,58 % respecto al modelo base.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a un clasificador de imagen) ni los idiomas soportados; el repositorio ocupa 0,2 GB y el artefacto MXQ pesa 73.629.032 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer con atención lineal), variante L1, entrada 224x224 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos de núcleo soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQ (MXQv7); tag `onnx` en los metadatos del repo |
| Modelo base | timm/efficientvit_l1.r224_in1k |
| Tarea | image-classification (ImageNet, 1.000 clases) |
| Tamano del artefacto | 73.629.032 bytes (repo: 0,2 GB) |
| SHA-256 | 64d0261fdc8fb5a07e3a755291d3c19d70c6b862bd22ac011480e6a881e7ea1e |
| Libreria | mobilint |
| Hardware objetivo | Aries-RB (acelerador de Mobilint) |

## Arquitectura y entrenamiento

El modelo base es EfficientViT-L1 en su configuración `r224_in1k`: un vision transformer con atención lineal (Linear Attention) que reduce la complejidad de O(n²) a O(n) mediante la agregación de tokens en una dimensión reducida, combinada con bloques convolucionales locales que aportan sesgo inductivo espacial. La entrada es de 224x224 píxeles y la salida es una distribución sobre las 1.000 clases de ImageNet. No se dispone de datos sobre el número de parámetros ni sobre el detalle de los bloques de la variante L1 en la información proporcionada.

Mobilint no ha entrenado el modelo: ha tomado los pesos de `timm/efficientvit_l1.r224_in1k` y los ha convertido y cuantizado a MXQv7 para ejecutarse en Aries-RB, con cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`) que permiten distintos esquemas de compilación. La evaluación de release check 1.5.1 (run `20261205T091501Z-b6534aca`, toolchain `2ce0bc8a4676`) sobre las 50.000 imágenes de validación de ImageNet reporta una top-1 accuracy de 0,84094, con una retención del 99,578 % frente al modelo base, lo que indica una pérdida de precisión por cuantización inferior al 0,5 %. No se documenta en la información disponible si el modelo base se entrenó con datos adicionales, aumentación específica o destilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet con entrada de 224x224 píxeles.
- Inferencia cuantizada en formato MXQv7 con cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`) para adaptar el equilibrio entre latencia y precisión en Aries-RB.
- Ejecución en el acelerador Aries-RB de Mobilint mediante la librería `mobilint`.
- Extracción de características de imagen (representaciones intermedias) si se accede a las capas internas, aunque no está documentado en la model card.
- No soporta generación de texto, razonamiento, código, tool calling, agentes, capacidades multilingües, visión generativa, audio ni modo de pensamiento: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación de imágenes en producción sobre Aries-RB: el modelo se carga como artefacto MXQ y se ejecuta con la librería `mobilint` en el acelerador, ofreciendo 0,84094 de top-1 en ImageNet con un peso de 73,6 MB, adecuado para dispositivos con memoria limitada.
- Filtrado y moderación de contenido visual: al clasificar en las 1.000 categorías de ImageNet, puede usarse como primera etapa para descartar o etiquetar imágenes antes de un modelo más costoso.
- Etiquetado automático de catálogos de producto: la precisión top-1 superior al 84 % permite asignar categorías gruesas (animales, vehículos, objetos domésticos, alimentos) en pipelines de inventario o comercio electrónico.
- Búsqueda visual por similitud: usando las representaciones intermedias del backbone EfficientViT como embeddings para indexar y recuperar imágenes similares en una base de datos vectorial.
- Clasificación en el borde (edge) para cámaras o sensores: el bajo coste de EfficientViT y la cuantización MXQ lo hacen viable en dispositivos con presupuesto energético reducido para tareas como vigilancia o conteo de objetos por categoría.
- Validación de pipelines de cuantización: sirve como referencia reproducible (SHA-256 y run_id documentados) para verificar que una nueva versión del toolchain de Mobilint mantiene la retención de precisión por encima del 99 %.
- Componente de un sistema de visión en dos etapas: primera etapa de clasificación rápida para enrutar la imagen a un detector o a un modelo de segmentación especializado según la categoría predicha.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,84094 | Release check 1.5.1, run `20261205T091501Z-b6534aca` |
| ImageNet (val, 50.000 muestras) | Retención top-1 vs. base | 99,578 % | Respecto a `timm/efficientvit_l1.r224_in1k` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ ocupa 73.629.032 bytes (aproximadamente 70 MiB), por lo que la huella de pesos es muy reducida; la memoria de activaciones no está documentada.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es específico de Aries-RB, por lo que no se puede asumir ejecución directa en GPU convencional.
- Opciones de despliegue: librería `mobilint` sobre Aries-RB. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables a este clasificador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| EfficientViT_L1 (Mobilint) | no disponible | 224x224 | 0,84094 (cuantizado MXQ) | Apache-2.0 | MXQv7 para Aries-RB, Hugging Face |
| timm/efficientvit_l1.r224_in1k | no disponible | 224x224 | no disponible en esta ficha (base del anterior) | Apache-2.0 | PyTorch/safetensors en timm |
| EfficientViT-L2 / L3 (timm) | no disponible | 224x224 | no disponible | Apache-2.0 | PyTorch/safetensors en timm |
| Otros clasificadores EfficientNet o ViT de tamano similar | no disponible | 224x224 | no disponible | variable | PyTorch/ONNX |

La comparativa numérica con alternativas no está disponible en la información proporcionada; solo se conoce la retención del 99,578 % respecto al modelo base de timm.

## Limitaciones y advertencias

- El modelo está restringido al dominio de ImageNet (1.000 clases); cualquier imagen fuera de esas categorías se forzará a una de las clases conocidas, con riesgo de predicciones incorrectas confiadas.
- Riesgo de sesgo heredado del dataset ImageNet y del modelo base: desequilibrios de clase, sesgos geográficos y culturales en las categorías.
- La cuantización MXQ introduce una pérdida de precisión de aproximadamente el 0,42 % en top-1 respecto al modelo base; en dominios distintos de ImageNet la degradación podría ser mayor y no está medida.
- El formato MXQv7 y la librería `mobilint` atan el artefacto al hardware Aries-RB; no es portable a GPU NVIDIA ni a CPUs estándar sin reconvertir desde el modelo base de timm.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base `timm/efficientvit_l1.r224_in1k` (también Apache-2.0 según los metadatos).
- No hay información sobre latencia, throughput ni comportamiento en producción; las cifras de precisión provienen de un único release check y no de una validación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso ni reportes de fallos.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EfficientViT_L1
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientViT_L1
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face (referencia de metadatos): https://huggingface.co/timm/efficientvit_l1.r224_in1k
