# fastforks/flexglue

## Resumen

FlexGlue es un modelo de emparejamiento de características (feature matching) desarrollado por Lindenberger, Sarlin, Miksik y Pollefeys (publicado en 2026), que combina detección de keypoints dispersos con descripción densa para estimar correspondencias entre dos imágenes de una misma escena. El modelo usa ALIKED para detectar hasta 2048 keypoints por imagen a un lado largo de 1024 píxeles, un backbone DINOv3 ConvNeXt-B para describir cada imagen a 512 x 512, y nueve capas transformer (self-attention rotatoria y cross-attention) que relacionan ambos mapas de características antes de predecir dónde aterriza cada keypoint en la otra imagen.

La relevancia de FlexGlue reside en su enfoque híbrido: aprovecha la riqueza semántica de descriptores densos (DINOv3) sin renunciar a la eficiencia y precisión de los matchers dispersos tipo LightGlue, devolviendo keypoints, pares de índices emparejados y puntuaciones de confianza. Esto lo hace útil para tareas de estructura desde movimiento (SfM), reconstrucción 3D y registro de imágenes.

El repositorio `fastforks/flexglue` es únicamente una model card: no aloja pesos. El paquete `fastforks` descarga los pesos originales de los autores y los verifica contra hashes SHA-256. Se trata de un tier experimental con dos backends (`portable` y `kernels`), y su licencia combina MIT, BSD-3-Clause y la DINOv3 License de Meta, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: ALIKED (keypoints) + DINOv3 ConvNeXt-B (descriptor denso) + 9 capas transformer (self-attention rotatoria y cross-attention) + cabeza de predicción |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16, fp32, bfloat16 (evaluación); TensorRT fp16/fp32; no se documentan GGUF ni INT8 |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT AND LicenseRef-DINOv3-License AND BSD-3-Clause (uso comercial permitido según la card, sujeto a la DINOv3 License) |
| Formato de pesos | `.pth` (PyTorch); pesos alojados por los autores, no en este repo |
| Pipeline | image-to-image (matching) |
| Entrada | Dos imágenes RGB de una misma escena, H x W >= 32, padding a múltiplo de 32 |
| Salidas | `keypoints1`, `keypoints2`, `pairs`, `scores` |
| Backends | `portable`, `kernels` |
| Tier | experimental |

## Arquitectura y entrenamiento

FlexGlue sigue un diseño en dos etapas. Primero, ALIKED detecta hasta 2048 keypoints por imagen sobre un lado largo de 1024 píxeles (variante `aliked-n16`). En paralelo, un backbone DINOv3 ConvNeXt-B describe cada imagen a 512 x 512 generando mapas de características densos. A continuación, nueve capas transformer con self-attention rotatoria y cross-attention relacionan ambos mapas de características, y una cabeza de predicción estima la posición (x, y en píxeles) donde cada keypoint de una imagen aparece en la otra. Los emparejamientos finales se obtienen por vecinos mutuos más cercanos entre keypoints y predicciones, devolviendo además una puntuación de confianza por par.

En cuanto al entrenamiento, la model card indica que el README original no declara datos de entrenamiento y que el código de entrenamiento no se ha publicado (remite al paper). El backbone DINOv3 ConvNeXt-B fue preentrenado por Meta sobre LVD-1689M (dataset no liberado), y ALIKED se entrenó sobre MegaDepth. La innovación técnica destacable es la combinación de descriptores densos de alta semántica con un matcher disperso eficiente, más la disponibilidad de kernels optimizados y soporte de `torch.compile` y TensorRT.

## Capacidades

- Emparejamiento disperso de características entre dos imágenes de una misma escena (sparse feature matching a partir de descriptores densos).
- Detección de hasta 2048 keypoints por imagen con ALIKED a lado largo de 1024 píxeles.
- Descripción densa de imágenes con DINOv3 ConvNeXt-B a 512 x 512.
- Predicción de la posición de cada keypoint en la imagen contraria y puntuación de certeza de visibilidad.
- Salida de keypoints de ambas imágenes, pares de índices emparejados y confianzas.
- Soporte de entradas de tamaño variable (H x W >= 32, con padding a múltiplo de 32); probado hasta 3000x4000.
- Dos backends de ejecución: `portable` y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportación a TensorRT/ONNX.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni multilingüismo.

## Casos de uso

- Reconstrucción 3D y estructura desde movimiento (SfM): el modelo proporciona correspondencias fiables entre pares de imágenes de una carpeta, que se usan para estimar poses de cámara y reconstruir la escena; encaja por su salida de keypoints, pares y confianzas.
- Registro de imágenes (image registration): alinear imágenes de una misma escena tomadas desde puntos de vista distintos, usando los pares emparejados para calcular una homografía o transformación geométrica.
- Fotogrametría y modelado 3D: emparejar vistas múltiples de un objeto o edificio para generar nubes de puntos y mallas, aprovechando la detección de hasta 2048 keypoints por imagen.
- Visión por computador en robótica: estimar el movimiento relativo entre fotogramas consecutivos de una cámara para odometría visual, beneficiándose de la confianza por par para filtrar correspondencias.
- Localización visual: emparejar una imagen de consulta con un mapa o base de imágenes de referencia para determinar la posición de la cámara en un entorno conocido.
- Aumento de datos y evaluación de pipelines de matching: usar el modelo como referencia experimental (tier experimental) para comparar matchers dispersos y densos en un conjunto de pares controlado.
- Procesamiento por lotes en GPU: integrar el backend `kernels` en un pipeline de PyTorch para emparejar grandes volúmenes de pares de imágenes con latencias en el orden de centenas de milisegundos por par a 768x1024.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad y memoria, pero no resultados de exactitud numéricos completos (la tabla de accuracy aparece truncada). No se han publicado resultados de benchmarks de precisión en la información disponible.

Velocidad y memoria (matching sintético 768x1024, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB, alloc/reserved) |
|---|---|---|---|---|---|---|
| `aliked-flexglue` | – | 348 | 129 | 129 | 2.7x | 1775 / 1886 |

Arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `aliked-flexglue` | 4.50 | 0.92 | 0.97 | 1.66 | 1.20 | 1.06 |

`torch.compile` y TensorRT (768x1024):

| Modelo | Portable (ms) | Compile (ms) | TensorRT (ms) | Kernels (ms) | Preparación compile (s) | Preparación ONNX+engine (s) | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|---|
| `aliked-flexglue` | 129 | 96.1 | 328 (fp32) | 129 | 78.8 | 22.3 | 1775 / 1886 |

Entrada probada hasta 3000x4000 (portable, fp16, RTX 5060 Ti 16 GB): 2.0 GiB de memoria pico asignada, 2.5 GiB reservada.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,8 GiB de memoria pico asignada a 768x1024 en fp16 (portable); hasta 2,0 GiB asignados y 2,5 GiB reservados en entradas de 3000x4000.
- GPU recomendadas: cualquier GPU CUDA con al menos unos pocos GiB de VRAM; probado en RTX 5060 Ti 16 GB (sm_120). Para TensorRT se requiere GPU NVIDIA compatible.
- Cabe en GPU de consumo: sí, en GPUs consumer con 4-8 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.), dado el reducido consumo de memoria.
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), PyTorch con `torch.compile`, exportación a ONNX y TensorRT.
- Latencia y throughput: 129 ms por par a 768x1024 con backend portable o kernels; 96,1 ms con `torch.compile`; 348 ms con el código original. La carga del modelo es de 0,92-0,97 s con los backends de fastforks frente a 4,50 s del original.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlexGlue (`aliked-flexglue`) | Matcher disperso sobre descriptores densos | Hasta 2048 por imagen (ALIKED) | ALIKED + DINOv3 ConvNeXt-B + 9 capas transformer | MIT AND DINOv3-License AND BSD-3-Clause | Pesos en releases de los autores; card en fastforks |
| LightGlue | Matcher disperso | Depende del extractor (SuperPoint, DISK, etc.) | Attention sobre descriptores dispersos | no disponible en la información | Ampliamente disponible |
| LoFTR | Matcher denso | no aplica (denso) | Transformer denso con attention | no disponible en la información | Disponible |
| DeDoDe | Matcher denso/disperso | no disponible | Descriptor denso | no disponible en la información | Disponible |

Los datos de rendimiento comparativo entre estos modelos no están completos en la información disponible (la tabla de accuracy de la card aparece truncada).

## Limitaciones y advertencias

- Modelo de tier experimental: la propia card lo etiqueta como experimental; no debe asumirse estabilidad de API ni de resultados en producción.
- El repositorio no aloja pesos: depende de la descarga desde enlaces de los autores y de la verificación SHA-256; si esos enlaces cambian o desaparecen, el modelo deja de ser reproducible.
- Licencia compleja: el checkpoint incluye los pesos del backbone DINOv3 ConvNeXt-B, cubiertos por la DINOv3 License de Meta (con condiciones de atribución y restricciones); hay que leerla antes de cualquier uso comercial, aunque la card indique "commercial use: yes".
- Sin datos de entrenamiento publicados y sin código de entrenamiento liberado, lo que dificulta la reproducibilidad y el análisis de sesgos.
- Riesgo de fallo en escenas con poca textura, cambios extremos de iluminación, oclusiones severas o movimientos no rígidos; el emparejamiento se basa en visibilidad mutua y vecinos más cercanos.
- Sin capacidades lingüísticas ni de texto: no es adecuado para tareas de NLP, generación ni razonamiento.
- El rendimiento de exactitud no está documentado de forma completa en la información disponible; no se deben extrapolar cifras.
- La entrada debe ser de al menos 32x32 y se rellena a múltiplo de 32, lo que puede introducir artefactos en imágenes pequeñas.

## Enlaces

- Hugging Face (model card): https://huggingface.co/fastforks/flexglue
- Código del paquete fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de FlexGlue: https://github.com/cvg/FlexGlue (commit `99920296d082`)
- Pesos `flexglue.pth`: https://github.com/cvg/FlexGlue/releases/download/v0.1/flexglue.pth
- Pesos `aliked-n16.pth`: https://raw.githubusercontent.com/Shiaoming/ALIKED/683d7c65197395c0b3f01ebe76e1084a27e73a65/models/aliked-n16.pth
- Licencia FlexGlue: https://github.com/cvg/FlexGlue/blob/99920296d082c9405ebfd612d674efe288e74881/README.md#license
- Licencia ALIKED: https://github.com/Shiaoming/ALIKED/blob/683d7c65197395c0b3f01ebe76e1084a27e73a65/LICENSE
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Estructura desde movimiento (SfM): https://github.com/kleinicke/fastforks/blob/main/docs/sfm.md
