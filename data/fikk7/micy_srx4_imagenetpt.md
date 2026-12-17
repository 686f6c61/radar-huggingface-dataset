# fikk7/micy_SRx4_ImageNetPT

## Resumen

`micy_SRx4_ImageNetPT` es una redistribución sin modificar del checkpoint `HAT-L_SRx4_ImageNet-pretrain.pth` (HAT-L), publicado originalmente por el grupo XPixelGroup, renombrado y acompañado de una conversión a `safetensors` de los mismos pesos. El modelo resuelve una tarea de superresolución de imagen con factor de escala 4x: recibe una imagen RGB y devuelve una versión ampliada cuatro veces en cada dimensión. No es un modelo de lenguaje, sino un modelo de visión por computador de tipo transformer jerárquico con atención por ventanas.

La relevancia de esta ficha radica en que el modelo subyacente, HAT (Hybrid Attention Transformer), es una referencia consolidada en superresolución de imagen desde su publicación en CVPR 2023, y este repositorio ofrece los pesos en un formato moderno (`safetensors`) cargable directamente con la librería `spandrel`. El modelo tiene 40.846.575 parámetros en precisión `float32`, un tamaño de repositorio de 0,3 GB y una licencia Apache-2.0. No incluye datos de idiomas porque no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HAT (Hybrid Attention Transformer) |
| Parametros totales | 40.846.575 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | `float32` nativo; `bfloat16` soportado; `fp16` no recomendado |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` y `.pth` (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HAT-L descrita en el paper *Activating More Pixels in Image Super-Resolution Transformer* (Chen et al., CVPR 2023). Se trata de un transformer jerárquico con atención por ventanas de tamaño 16 (`window_size=16`), dimensión de embedding de 180 (`embed_dim=180`), doce etapas con profundidad 6 cada una (`depths=[6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6]`), seis cabezas de atención por etapa (`num_heads=[6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6]`), `mlp_ratio=2.0`, `compress_ratio=3`, `squeeze_factor=30`, `overlap_ratio=0.5` y `num_feat=64`. La innovación principal de HAT es la activación de más píxeles mediante atención con ventanas solapadas y un módulo de atención de canal que combina información local y global, lo que mejora la reconstrucción de detalles finos frente a transformers de superresolución anteriores.

Según la model card, el entrenamiento consistió en preentrenamiento sobre ImageNet seguido de ajuste fino. Los resultados de benchmarks se reportan en el paper original, no en este repositorio. Este repositorio no ha sido entrenado por el uploader: es una redistribución de los pesos oficiales de XPixelGroup, con una conversión adicional a `safetensors`. El SHA-256 del `.pth` original es `5992bd38522f2b8faf11ea4bd8ee08de92465bb66892166576999afc36d60043` y su tamaño es de 158,1 MiB.

## Capacidades

- Superresolución de imagen 4x sobre entradas RGB de tres canales.
- Reconstrucción de detalle fino y texturas en imágenes de alta resolución.
- Procesamiento por mosaicos (tiling) con solapamiento para imágenes de gran tamaño, tal como se muestra en el ejemplo de uso de la model card.
- Carga directa mediante `spandrel` y ejecución en PyTorch en CPU o GPU.
- Soporte de precisión `bfloat16`; `fp16` no recomendado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo amplía imágenes 4x y reconstruye detalle plausible, adecuado para digitalización de archivos fotográficos donde se busca una mejora visual.
- Escalado de miniaturas y assets web: permite generar versiones de mayor resolución de imágenes pequeñas para interfaces y catálogos, procesando por mosaicos para evitar límites de memoria.
- Mejora de capturas de pantalla y documentos escaneados: la superresolución 4x mejora la legibilidad de texto en imágenes de baja resolución antes de aplicar OCR.
- Preparación de datasets de visión por computador: ampliar imágenes de baja resolución para equilibrar resoluciones en pipelines de entrenamiento, con la advertencia de que el detalle reconstruido es plausible, no evidencial.
- Postprocesado en pipelines de generación de imagen: aplicar superresolución 4x a salidas de modelos generativos de baja resolución para obtener versiones finales de mayor tamaño.
- Restauración de frames de vídeo de baja resolución: procesar fotograma a fotograma con tiling para mejorar la calidad percibida en material de archivo.
- Investigación en superresolución: servir como checkpoint de referencia HAT-L para comparativas y reproducción de resultados del paper original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones de benchmark se reportan en el paper original (Chen et al., CVPR 2023), pero no se incluyen en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 40,8 millones de parámetros en `float32` los pesos ocupan aproximadamente 163 MB, y el consumo real depende del tamaño de los mosaicos procesados.
- GPU recomendadas: no disponible; la model card indica que se recomienda encarecidamente una GPU por tratarse de un transformer grande.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con varios GB de VRAM al procesar por mosaicos de 256 px, aunque no se especifican modelos concretos.
- Opciones de despliegue: PyTorch con `spandrel` (según el ejemplo oficial), y carga de pesos `.pth` o `safetensors` mediante `huggingface_hub`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas como SwinIR, Real-ESRGAN o HAT-S. La comparación cualitativa posible es que HAT-L es la variante grande de la familia HAT, con 40,8 millones de parámetros, frente a variantes más pequeñas de la misma familia; no se dispone de cifras de rendimiento de esas alternativas en este repositorio.

| Modelo | Parametros | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| HAT-L (este repo) | 40.846.575 | 4x | Apache-2.0 | Hugging Face, `safetensors` y `.pth` |
| HAT-S / HAT (variantes) | no disponible | no disponible | no disponible | repositorio XPixelGroup |
| SwinIR | no disponible | no disponible | no disponible | no disponible |
| Real-ESRGAN | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo grande para ser un transformer de visión: la model card recomienda encarecidamente GPU.
- Resultados más débiles en fotos con ruido, desenfoque o compresión intensa que con modelos entrenados para daño del mundo real.
- Reconstruye detalle plausible, no evidencial: no debe usarse la salida como prueba de lo que había en la imagen original.
- `fp16` no recomendado; usar `float32` o `bfloat16`.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia; el crédito corresponde a los autores originales.
- Repositorio privado según la model card: es necesario iniciar sesión para descargar los pesos.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/fikk7/micy_SRx4_ImageNetPT
- Paper: https://arxiv.org/abs/2205.04437
- Repositorio original XPixelGroup/HAT: https://github.com/XPixelGroup/HAT
- Ficha en OpenModelDB: https://openmodeldb.info/models/4x-HAT-L-SRx4-ImageNet-pretrain
