# kikuta/BEN3-MLX

## Resumen

BEN3-MLX es una conversión nativa al framework MLX del modelo BEN3, un sistema de segmentación de imágenes y matting (extracción de primer plano con canal alfa) desarrollado originalmente por PramaLLC. Esta versión, publicada por el usuario kikuta, permite ejecutar el modelo en Apple Silicon sin necesidad de PyTorch ni de la librería Transformers en tiempo de inferencia, lo que reduce la dependencia de frameworks pesados y aprovecha la aceleración nativa de los chips M-series.

El modelo resuelve el problema de la eliminación de fondos y la generación de máscaras alfa de alta calidad, una tarea relevante en edición de imagen, generación de contenido, comercio electrónico y pipelines de posproducción. La entrada por defecto es de 1024 × 1024 píxeles y la máscara alfa resultante se reescala a las dimensiones originales de la imagen.

La relevancia actual del modelo reside en su enfoque nativo para Apple Silicon y en su empaquetado en MLX, que facilita el despliegue local en equipos Mac. El repositorio ocupa 0,7 GB e incluye pesos en FP32 (464 MB) y FP16 (232 MB). Cabe destacar que solo se distribuye el generador público y no la red de fusión propietaria MHFNet, por lo que los resultados pueden diferir del servicio comercial en bordes finos o translúcidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red generadora BEN3 (basada en DINOv3 y componentes DPT/S3OD), convertida a MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1024 × 1024) |
| Tipos de cuantizacion | FP32 y FP16 (no se documentan cuantizaciones de menor precision) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | ben3-mit-and-dinov3 (MIT para el generador BEN3, sujeta a la licencia DINOv3 para los parametros derivados) |
| Formato de pesos | safetensors (model.fp32.safetensors, model.fp16.safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al generador de BEN3, que combina componentes derivados de DINOv3 (Meta AI) con bloques de tipo DPT y S3OD para la predicción de máscaras alfa y la segmentación de primer plano. La conversión a MLX es una exportación directa de los pesos oficiales: no se realizó entrenamiento ni ajuste fino. Los archivos exportados se cargaron de forma estricta y se verificó la igualdad exacta de tensores en el round-trip, y las salidas alfa probadas coincidieron exactamente con el checkpoint MLX de disposición original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo de visión y la model card no detalla el proceso de entrenamiento del modelo original. La innovación técnica principal de esta ficha es el port nativo a MLX, que elimina la dependencia de PyTorch y Transformers en inferencia y permite ejecutar el modelo directamente sobre Apple Silicon con precisión FP32 o FP16.

## Capacidades

- Eliminación de fondos (background removal) sobre imágenes de entrada.
- Matting de imagen con generación de canal alfa de alta resolución.
- Segmentación de primer plano (image segmentation) con pipeline `image-segmentation`.
- Inferencia nativa en Apple Silicon mediante MLX, sin PyTorch ni Transformers.
- Soporte de precisión FP32 y FP16 para equilibrar calidad y uso de memoria.
- Entrada por defecto de 1024 × 1024 con reescalado automático de la máscara alfa a las dimensiones originales.
- No incluye la red de fusión propietaria MHFNet, por lo que no reproduce exactamente el servicio comercial.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Edición fotográfica local en Mac: un usuario puede integrar el modelo en una aplicación de escritorio para recortar sujetos y generar máscaras alfa sin enviar imágenes a la nube, aprovechando la ejecución nativa en Apple Silicon.
- Comercio electrónico: generación automática de imágenes de producto con fondo transparente para catálogos y fichas de producto, usando la máscara alfa de 1024 × 1024 reescalada a la resolución original.
- Posproducción audiovisual: extracción de primer plano en lotes de imágenes fijas o frames para composición, con pesos FP16 que reducen el uso de memoria en equipos Mac.
- Herramientas de diseño gráfico: integración como plugin o servicio local que devuelve el primer plano en PNG con transparencia, sin dependencias de PyTorch.
- Pipelines de generación de contenido: preprocesado de imágenes para modelos generativos que requieren máscaras de sujeto o fondos limpios.
- Prototipado e investigación en visión por computador: uso del port MLX para experimentar con matting en hardware Apple sin reescribir el modelo, comparando FP32 y FP16.
- Automatización de flujos en estudios de fotografía: procesado por lotes de retratos para separar sujeto y fondo antes de retoque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP32 ocupan aproximadamente 464 MB y los FP16 unos 232 MB; el consumo total de memoria depende del runtime MLX y de la resolución de entrada (1024 × 1024 por defecto).
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no se documentan requisitos para GPU NVIDIA o AMD en esta conversión.
- Cabe en hardware de consumo: sí, en equipos Mac con Apple Silicon; el tamaño de pesos es reducido (0,7 GB de repositorio).
- Opciones de despliegue: librería `ben3-mlx` instalable desde GitHub (`pip install git+https://github.com/kikutadev/ben3-mlx.git`), con carga mediante `BEN3.from_pretrained("kikuta/BEN3-MLX", precision="fp16")`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BEN3-MLX (este) | Matting/segmentación en MLX | 1024 × 1024 | ben3-mit-and-dinov3 | Hugging Face, repo 0,7 GB | Solo generador público, sin MHFNet |
| BEN3 original (PramaLLC) | Matting/segmentación | no disponible | MIT sujeta a terceros | Hugging Face (PramaLLC/BEN3) | Incluye pipeline original, posiblemente con MHFNet en servicio comercial |
| BEN3-safetensors-ComfyUI (StudioYebisu) | Conversión safetensors | no disponible | no disponible | Hugging Face | Conversión para ComfyUI, no nativa MLX |
| DINOv3 (Meta AI) | Backbone visual | no disponible | DINOv3 License | GitHub, pesos | Componente base del generador, no es un modelo de matting por sí mismo |

## Limitaciones y advertencias

- Solo se incluye el generador público; la red de fusión propietaria MHFNet no está incluida, por lo que los resultados pueden diferir del servicio comercial en bordes finos o translúcidos.
- La licencia no es únicamente MIT: los pesos incluyen parámetros derivados de DINOv3 y su redistribución está sujeta a la licencia DINOv3, con implicaciones para uso comercial.
- El modelo está pensado para Apple Silicon y MLX; no es directamente portable a otros runtimes sin conversión adicional.
- No se documentan sesgos específicos, pero al ser un modelo de segmentación puede fallar en imágenes con fondos complejos, baja iluminación o sujetos con bordes ambiguos.
- Riesgo de alucinación no aplica en el sentido textual, pero puede generar máscaras incorrectas en escenas ambiguas.
- No hay información sobre idiomas ni sobre capacidades de texto; es un modelo exclusivamente visual.
- La fecha de creación del repositorio (2026-12-02) y las 0 descargas indican que es una publicación reciente y poco validada por la comunidad.
- Para producción, conviene validar la calidad de las máscaras alfa frente al modelo original y revisar los términos completos de `DINOV3_LICENSE.md` y `LICENSE`.

## Enlaces

- Hugging Face: https://huggingface.co/kikuta/BEN3-MLX
- Repositorio del port MLX: https://github.com/kikutadev/ben3-mlx
- Implementación upstream BEN3: https://github.com/PramaLLC/BEN3
- Pesos oficiales BEN3: https://huggingface.co/PramaLLC/BEN3
- Conversión safetensors para ComfyUI: https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI
- DINOv3 (Meta AI): https://github.com/facebookresearch/dinov3
- S3OD: https://github.com/KupynOrest/s3od
- DPT: https://github.com/isl-org/DPT
- Licencia DINOv3: https://huggingface.co/kikuta/BEN3-MLX/blob/main/DINOV3_LICENSE.md
