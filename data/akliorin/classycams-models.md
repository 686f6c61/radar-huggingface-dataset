# akliorin/classycams-models

## Resumen

ClassyCams optional models es un repositorio de artefactos ONNX publicado por el usuario akliorin que agrupa los ficheros que el grabador ClassyCams descarga para sus etapas opcionales de "AI funnel". No se trata de un modelo de lenguaje generativo, sino de un paquete de tres redes de visión por computador listas para inferencia: dos detectores de objetos de la familia RF-DETR (variantes Medium y Large, entrenadas sobre COCO) y un extractor de embeddings de reidentificación de personas basado en SigLIP2 con salida de 512 dimensiones.

El repositorio resuelve un problema de reproducibilidad y cadena de suministro: ClassyCams fija cada fichero por tamano y hash SHA-256, de modo que un artefacto nunca se reemplaza en el mismo nombre y cualquier cambio de exportación se publica con un nombre nuevo. Esto permite verificar la integridad de los binarios en pipelines de grabación y análisis de vídeo.

La relevancia es acotada pero clara para quien construya sistemas de videovigilancia o analítica de personas: ofrece pesos ONNX ya exportados, con licencia Apache-2.0 y trazabilidad hacia los proyectos upstream (Roboflow RF-DETR y occurra/person_reid_siglip2_naflex_512d). El tamano total del repositorio es de aproximadamente 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detectores transformer, variantes Medium y Large) y SigLIP2-NaFlex para reidentificación de personas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión; no hay ventana de texto) |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en ONNX, presumiblemente FP32/FP16 sin detallar) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Ficheros incluidos en el repositorio:

| Fichero | Tamano (bytes) | Funcion |
|---|---|---|
| `rfdetr_medium.onnx` | 120.762.527 | Detección de objetos, checkpoint COCO Medium |
| `rfdetr_large.onnx` | 121.750.753 | Detección de objetos, checkpoint COCO Large |
| `person_reid_siglip2_naflex_512d.onnx` | 377.715.480 | Embedding normalizado de 512 dimensiones para reidentificación de personas |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer (DETR) desarrollado por Roboflow; las variantes Medium y Large son checkpoints oficiales entrenados sobre el conjunto COCO y exportados a ONNX en este repositorio. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales más allá del entrenamiento original de Roboflow.

El modelo de reidentificación de personas es un re-export a ONNX (PyTorch 2.11) del modelo Apache-2.0 de occurra `person_reid_siglip2_naflex_512d`, construido sobre Google SigLIP2. Su interfaz de entrada son `pixel_values`, `pixel_attention_mask` y `spatial_shapes`, y produce un embedding normalizado de 512 dimensiones. El autor indica que este fichero difiere byte a byte del ONNX publicado por occurra, por lo que no es un simple espejo. No se especifican en la información disponible los detalles de entrenamiento (número de identidades, dataset de reidentificación, función de pérdida) de esta red.

## Capacidades

- Detección de objetos en imágenes con las variantes RF-DETR Medium y Large, con clases del conjunto COCO.
- Extracción de embeddings de apariencia de personas (512 dimensiones, normalizados) para tareas de reidentificación entre cámaras o fotogramas.
- Ejecución en formato ONNX, lo que permite desplegar con ONNX Runtime, TensorRT u otros runtimes compatibles.
- Verificación de integridad por tamano y SHA-256, pensada para pipelines que descargan artefactos de forma automatizada.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye modo thinking, visión generativa ni audio.

## Casos de uso

- Videovigilancia con detección de personas: usar `rfdetr_medium.onnx` o `rfdetr_large.onnx` para localizar personas en cada fotograma y alimentar un módulo de seguimiento; la variante Large ofrece mayor capacidad a costa de latencia.
- Reidentificación entre cámaras: extraer el embedding de 512 dimensiones con `person_reid_siglip2_naflex_512d.onnx` y comparar por similitud coseno para asociar la misma persona en distintas cámaras de un recinto.
- Analítica de afluencia: combinar detección y reidentificación para contar personas únicas en una zona y evitar dobles conteos cuando alguien vuelve a entrar en el encuadre.
- Automatización de descarga y verificación de artefactos: integrar los ficheros en un pipeline que compruebe el SHA-256 antes de cargarlos, evitando ejecutar binarios corruptos o sustituidos.
- Despliegue en el borde (edge): exportar los ONNX a TensorRT u ONNX Runtime para ejecutar detección y reidentificación en dispositivos con GPU modesta dentro de una instalación de cámaras.
- Búsqueda de personas por apariencia: indexar los embeddings de 512 dimensiones en una base vectorial para recuperar fragmentos de vídeo de una persona concreta a partir de una imagen de referencia.
- Prototipado rápido en Python: cargar los tres ONNX con `onnxruntime` para construir un funnel de detección más reidentificación sin depender de frameworks de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mAP para RF-DETR ni de precisión de reidentificación (por ejemplo, mAP o Rank-1) para el modelo SigLIP2, y tampoco se aportan latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los ficheros ONNX ocupan entre 120 MB y 378 MB, por lo que en FP32 la huella de pesos es de ese orden y en FP16 se reduce aproximadamente a la mitad; el consumo real depende del runtime y del tamano de lote.
- GPU recomendadas: no especificadas por el autor. Para RF-DETR Medium/Large y el extractor SigLIP2 conviene una GPU con al menos 8-16 GB de VRAM si se procesan lotes de imágenes; para producción a gran escala, GPU de datacenter tipo A100 o H100.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4090), aunque no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO y otros runtimes compatibles con ONNX. No se distribuyen pesos GGUF ni versiones para llama.cpp u Ollama, que no aplican a estos modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClassyCams optional models (este repo) | Detección RF-DETR + re-ID SigLIP2, ONNX | no disponible | no aplica | Apache-2.0 | Hugging Face (akliorin/classycams-models) |
| Roboflow RF-DETR (upstream) | Detección de objetos | no disponible | no aplica | Apache-2.0 | GitHub roboflow/rf-detr |
| occurra/person_reid_siglip2_naflex_512d | Reidentificación de personas | no disponible | no aplica | Apache-2.0 | Hugging Face |
| YOLO (Ultralytics) | Detección de objetos | no disponible | no aplica | AGPL-3.0 / licencia comercial | GitHub ultralytics |

La comparación se limita a categoria y licencia porque la información disponible no incluye métricas de rendimiento ni recuentos de parámetros de los modelos alternativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, generación, razonamiento ni tool calling; cualquier uso en esos escenarios es inadecuado.
- Los detectores están entrenados sobre COCO, por lo que su vocabulario de clases y su dominio visual quedan limitados a ese conjunto; el rendimiento en cámaras con condiciones extremas (noche, oclusión, ángulos cenitales) no está documentado.
- El modelo de reidentificación puede verse afectado por sesgos de apariencia (ropa, iluminación, resolución) y no se documentan métricas de equidad ni de robustez entre cámaras.
- Riesgo de falsos positivos en reidentificación: la similitud de embeddings de 512 dimensiones puede confundir personas con apariencia parecida; se recomienda umbral conservador y verificación humana.
- Los artefactos se distribuyen "as-is" y el autor no ofrece garantías; la responsabilidad de validar el comportamiento recae en quien los integra.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de copyright y la atribución a Roboflow y a occurra/Google SigLIP2.
- El uso de videovigilancia y reidentificación de personas puede estar sujeto a normativa de protección de datos (RGPD en la UE); la licencia técnica no cubre el cumplimiento legal.
- El repositorio no incluye información sobre cuantizaciones, latencias ni requisitos de hardware, lo que dificulta planificar despliegues en producción sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akliorin/classycams-models
- Roboflow RF-DETR (upstream): https://github.com/roboflow/rf-detr
- occurra/person_reid_siglip2_naflex_512d (upstream): https://huggingface.co/occurra/person_reid_siglip2_naflex_512d
- Google SigLIP2 (base del modelo de re-ID): no disponible en la información proporcionada
