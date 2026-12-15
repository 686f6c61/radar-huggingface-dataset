# mobilint/resnet152c_gluon_in1k

## Resumen

`resnet152c_gluon_in1k` es una conversión del checkpoint ResNet152C de Gluon entrenado sobre ImageNet-1k, publicada por Mobilint dentro de su colección `mblt-model-arxiv`. No es un modelo nuevo: es el mismo clasificador de imágenes ResNet152C de la librería `timm` (procedente del modelo original de GluonCV), reempaquetado en el formato propietario MXQv7 para su despliegue en el runtime de Mobilint (NPU Aries-RB). El pipeline declarado es `image-classification` y el repositorio ocupa 0,1 GB.

La relevancia de esta ficha es acotada: sirve como referencia de un clasificador convolucional clásico (CNN) con 152 capas y conexiones de tipo bottleneck, cuantizado y verificado con una precisión top-1 de 0,799 sobre las 50.000 imágenes de validación de ImageNet. Es útil para quien necesite un clasificador de imágenes de baja latencia en hardware de Mobilint, o como punto de comparación frente a modelos de visión más modernos (ViT, ConvNeXt).

No dispone de model card descriptiva en lenguaje natural: el README es un volcado estructurado de metadatos de compilación y evaluación, sin información sobre datos de entrenamiento más allá de `imagenet-1k`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet (ResNet152C, variante de 152 capas con bottleneck de GluonCV) |
| Parametros totales | no disponible (el checkpoint MXQ ocupa 62.681.262 bytes, es decir, unos 62,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; no disponible el tamaño de entrada) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el origen es el checkpoint de `timm` |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional ResNet de 152 capas en su variante "C" de GluonCV, con bloques residuales de tipo bottleneck. El checkpoint original proviene de `timm/resnet152c.gluon_in1k`, entrenado sobre ImageNet-1k (1.000 clases). No se documenta en la información disponible el número de épocas, el esquema de aumento de datos, la resolución de entrenamiento ni si hubo fases de destilación o fine-tuning posteriores.

La aportación de Mobilint no es arquitectónica sino de empaquetado: el modelo se compila al formato MXQv7 con el toolchain `2ce0bc8a4676` (release check 1.5.1, run `20261205T111608Z-42f6ac28`) y se valida con un esquema de inferencia `all`. El artefacto resultante tiene SHA-256 `f65b6b9315ed47afcff30ebafc7e33e5ca14939ba4b47d6fb9ba2caa5dae2957` y un tamaño de 62.681.262 bytes. La retención de precisión respecto al modelo de referencia es del 99,977 % en top-1, lo que indica una pérdida mínima por la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (protocolo `imagenet/imagenet-top1@1`).
- Extracción de características visuales intermedias (útil si se accede a las capas convolucionales del artefacto, aunque no se documenta la API de acceso).
- Ejecución en cuatro modos de compilación declarados: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o agrupación en el runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de razonamiento explícito.
- No hay capacidades de visión-lenguaje ni de detección/segmentación: es exclusivamente un clasificador de imagen completa.

## Casos de uso

- Clasificación de imágenes en el borde con NPU Aries-RB: el modelo está compilado específicamente para el runtime de Mobilint, de modo que se usaría como clasificador de baja latencia en dispositivos con esa aceleración, sin necesidad de portar el grafo.
- Filtrado previo en pipelines de visión: actuar como primera etapa para descartar o etiquetar imágenes antes de enviarlas a un modelo más costoso (por ejemplo, un VLM), aprovechando su tamaño reducido (62,7 MB) y su precisión top-1 de 0,799.
- Moderación y triaje de contenido visual: clasificar imágenes entrantes en categorías de ImageNet para enrutar revisiones humanas o automáticas según la clase detectada.
- Control de calidad industrial: usar las clases de ImageNet como proxy para detectar categorías de producto o defectos gruesos en líneas de inspección, siempre que las clases relevantes estén representadas en ImageNet-1k.
- Benchmark de cuantización y portabilidad: servir como caso de prueba para medir la retención de precisión (99,977 % en top-1) al compilar un ResNet152C al formato MXQv7, útil para validar toolchains de despliegue.
- Baseline en investigación de visión: comparar arquitecturas modernas (ViT, ConvNeXt, EfficientNet) frente a un ResNet152C clásico con una métrica top-1 conocida y reproducible sobre las 50.000 imágenes de validación.
- Indexación y etiquetado automático de archivos fotográficos: generar etiquetas de clase ImageNet para organizar colecciones de imágenes sin intervención manual.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,799 | ImageNet val | 50.000 |
| Retencion top-1 respecto al modelo de referencia | 99,977 % | ImageNet val | 50.000 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible. Los datos proceden del release check 1.5.1 con toolchain `2ce0bc8a4676`; el conjunto de evaluación está identificado por `annotation_sha256` `f80f13d594e35ebdd744f5102c447f8d01099c8ef7ae802be868935c3fb80673` y `sample_list_sha256` `3d4b3ee17da81102ed92f797cefcba6379ac9507419ca8048dab3c0dd8c990c6`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto pesa 62,7 MB, por lo que la huella de pesos en memoria es del orden de decenas de megabytes, a la que hay que sumar activaciones y buffers del runtime.
- GPU recomendadas: no disponible. El modelo está compilado para el runtime de Mobilint y la NPU Aries-RB, no para GPU de propósito general.
- Cabe en GPU de consumo: no disponible; al ser un formato MXQv7 propietario, la ejecución en GPU convencional requeriría reconvertir al checkpoint original de `timm`.
- Opciones de despliegue: runtime de Mobilint con soporte de MXQv7 (modos `single`, `multi`, `global4`, `global8`). Para GPU o CPU convencionales habría que usar el checkpoint original `timm/resnet152c.gluon_in1k` con PyTorch, vLLM no aplica (no es un modelo de lenguaje) y llama.cpp/Ollama no aplican.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet152c_gluon_in1k (esta ficha) | no disponible (artefacto de 62,7 MB) | no disponible | 0,799 | Apache-2.0 | Hugging Face (Mobilint, MXQv7) |
| timm/resnet152c.gluon_in1k | no disponible en la informacion | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face (timm, PyTorch) |
| Otras variantes ResNet152 de timm (p. ej. resnet152.a1_in1k) | no disponible en la informacion | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al ecosistema `timm` porque no se han proporcionado datos de modelos alternativos (ViT, ConvNeXt, EfficientNet) en la información disponible. La diferencia clave frente al checkpoint original es el formato: MXQv7 para el runtime de Mobilint frente a los pesos PyTorch de `timm`.

## Limitaciones y advertencias

- Modelo de visión sin componente lingüístico: no admite prompts, instrucciones ni conversación; solo devuelve etiquetas de las 1.000 clases de ImageNet.
- Riesgo de alucinación en el sentido de clasificación errónea: como todo clasificador cerrado, asignará una de las 1.000 clases aunque la imagen no pertenezca a ninguna de ellas, sin puntuación de "desconocido" documentada.
- Sesgos heredados de ImageNet-1k: la distribución de clases, la sobrerrepresentación de ciertas categorías y los sesgos de etiquetado del dataset original se trasladan al modelo.
- Dominio limitado: no se documenta rendimiento fuera de ImageNet; en dominios especializados (médico, industrial, satelital) la precisión puede degradarse de forma significativa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` sigue siendo aplicable y la publicación no concede derechos adicionales; no se registró una comprobación de términos del dataset de entrenamiento (ImageNet-1k).
- Dependencia de hardware propietario: el artefacto MXQv7 solo es ejecutable en el runtime de Mobilint; fuera de ese entorno hay que recurrir al checkpoint original.
- Ausencia de documentación: no hay información sobre resolución de entrada, normalización, preprocesado esperado ni API de inferencia, lo que complica la integración en producción sin consultar el repositorio de Mobilint.
- Fecha de creación declarada en 2026-12-15 y 0 descargas / 0 likes: el modelo no tiene validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/resnet152c_gluon_in1k
- Checkpoint original en timm: https://huggingface.co/timm/resnet152c.gluon_in1k/blob/99791a8607186845da4beb8e5efcec5060489f0a/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet152c_gluon_in1k
