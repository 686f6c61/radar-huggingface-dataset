# hughbertlongshanks/unet-burn-hls

## Resumen

U-Net burn-hls es un modelo de segmentación binaria de cicatrices de incendio (burn scars) desarrollado por el usuario hughbertlongshanks y publicado en Hugging Face bajo licencia MIT. El modelo toma como entrada un par de escenas HLS (Harmonized Landsat Sentinel-2, resolución de 30 m): una previa al incendio y otra posterior, codificadas en 12 canales (6 bandas por escena), y produce un logit por píxel que, tras aplicar sigmoid y un umbral de 0,5, indica si ese píxel corresponde a superficie quemada.

Se trata de una U-Net con backbone ResNet-34 implementada con la librería segmentation-models-pytorch, con 24.483.601 parámetros totales y pesos en formato safetensors. No es un modelo de lenguaje ni un transformer generativo: es un modelo de visión por satélite orientado a teledetección operativa, pensado para cartografiar áreas quemadas a partir de datos multiespectrales de Landsat y Sentinel-2 armonizados.

Su relevancia radica en la combinación de un enfoque clásico y bien entendido (U-Net) con un diseño de entrada específico para detección de cambios (pre/post) y un entrenamiento sobre un volumen considerable de incendios reales de EE. UU. (unas 6.000 parejas de imágenes de unos 1.400 incendios). El modelo reporta un IoU de validación de 0,893 en recortes de 512x512, lo que lo sitúa como una herramienta práctica para evaluación rápida de daños por fuego, aunque con limitaciones geográficas y de etiquetado claras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone ResNet-34 (segmentation-models-pytorch) |
| Parametros totales | 24.483.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 512x512 píxeles por tesela) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net encoder-decoder con backbone ResNet-34, configurada para recibir 12 canales de entrada (6 bandas HLS de la escena pre y 6 de la post: blue, green, red, nir, swir1 y swir2) y emitir un único logit por píxel. La elección de 12 canales permite al modelo aprender directamente la diferencia espectral entre ambas fechas, lo que es especialmente útil para detectar cambios abruptos como los producidos por el fuego. Las bandas se normalizan con las estadísticas HLS del modelo Prithvi-EO-1.0-100M y los píxeles con valor -9999 (nodata) se enmascaran.

El entrenamiento se realizó sobre aproximadamente 6.000 parejas de imágenes correspondientes a unos 1.400 incendios de más de 250 acres en el territorio continental de EE. UU. (CONUS), usando datos WFIGS desde 2020. Para cada incendio se seleccionaron hasta 3 parejas pre/post HLS con menos del 20 % de nubes o nodata por escena. Las etiquetas se construyeron combinando los perímetros oficiales WFIGS con un umbral de dNBR > 0. El proceso fue de 50 épocas, batch de 128, optimizador AdamW con one-cycle a learning rate 0,001, función de pérdida BCE + Dice, y aumentación de datos con rotaciones aleatorias de 0 a 360 grados, volteos y ligero color jitter. La validación se hizo separando por ID de incendio (20 % de los incendios), alcanzando un IoU de validación de 0,893 en recortes centrales de 512x512.

## Capacidades

- Segmentación binaria de cicatrices de incendio a partir de pares de imágenes satelitales pre y post incendio.
- Entrada multiespectral de 12 canales (6 bandas HLS por escena), con normalización específica y manejo de nodata.
- Inferencia sobre teselas de 512x512 píxeles, con posibilidad de procesar escenas mayores mediante mosaico con solapamiento y mezcla (blending).
- Salida de un logit por píxel, con umbral configurable (por defecto sigmoid >= 0,5) para obtener la máscara binaria de área quemada.
- Capacidad de integrarse en pipelines de teledetección que trabajen con datos HLS L30/S30.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo thinking: es un modelo puramente de visión y segmentación.

## Casos de uso

- Evaluación rápida de daños tras un incendio: dado un par de escenas HLS pre y post, el modelo genera una máscara de área quemada que puede usarse para estimar hectáreas afectadas en cuestión de minutos, sin necesidad de umbrales manuales de dNBR.
- Monitorización operativa de incendios forestales: integrado en un pipeline que descargue automáticamente escenas HLS y ejecute el modelo por teselas, permite generar cartografía de cicatrices de forma periódica para agencias de gestión del territorio.
- Validación cruzada de perímetros oficiales: las máscaras generadas pueden compararse con los perímetros WFIGS u otros productos oficiales para detectar discrepancias o áreas no reportadas.
- Análisis de severidad y regresión: combinando la máscara binaria con índices espectrales (dNBR, dNDVI) se puede estudiar la evolución de la vegetación en zonas quemadas y priorizar tareas de restauración.
- Investigación en teledetección: sirve como baseline reproducible (licencia MIT, pesos abiertos) para comparar nuevas arquitecturas de segmentación de cicatrices de incendio sobre el mismo tipo de datos HLS.
- Planificación de seguros y evaluación de riesgo: las aseguradoras y reaseguradoras pueden usar las máscaras para verificar reclamaciones o estimar exposición en zonas afectadas por incendios en EE. UU.
- Docencia y prototipado: al ser un modelo pequeño (24,5 M de parámetros) y con licencia permisiva, es adecuado para cursos y proyectos que quieran demostrar un flujo completo de segmentación semántica con datos satelitales reales.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| IoU de validación (recortes 512x512) | 0,893 | Mejor IoU en validación, separación por ID de incendio |
| IoU en escenas completas (incendios totalmente no vistos) | ~0,88 | Según la model card |

No se han publicado resultados de benchmarks adicionales (comparativas con otros modelos, métricas por clase, F1, precisión/recall) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una U-Net ResNet-34 con 24,5 M de parámetros, la inferencia en fp32 requiere aproximadamente 100 MB de pesos, más memoria para activaciones. Con teselas de 512x512 y batch pequeño, cabe holgadamente en GPUs de 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090). Para procesar grandes volúmenes de teselas en producción, se recomienda una A100 o H100 por su mayor throughput, aunque no es imprescindible.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños (aunque más lenta).
- Opciones de despliegue: al ser un modelo de segmentation-models-pytorch, se puede cargar directamente con PyTorch/TorchScript, exportar a ONNX para servir con ONNX Runtime o TensorRT, o integrar en pipelines de inferencia por lotes con Python. No aplican vLLM, llama.cpp ni Ollama, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido del modelo, se espera un throughput alto en GPU (cientos de teselas por segundo en una GPU moderna), pero no se han publicado cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unet-burn-hls (este modelo) | 24,5 M | 12 canales, 512x512 px | IoU validación 0,893 | MIT | Hugging Face |
| Prithvi-EO-1.0-100M | ~100 M | 6 canales HLS, 224x224 px | No comparable directamente (modelo base, requiere fine-tuning) | Apache 2.0 (según información pública de IBM/NASA) | Hugging Face |
| U-Net estándar (segmentation-models-pytorch) | variable (~24 M con ResNet-34) | 3 canales RGB | Depende del dataset | MIT/BSD | Amplia disponibilidad |

No se dispone de comparativas directas publicadas con otros modelos de segmentación de cicatrices de incendio en la información proporcionada. La comparación con Prithvi-EO-1.0-100M es orientativa: este último es un modelo fundacional de teledetección que requeriría fine-tuning para la tarea, mientras que unet-burn-hls ya está especializado.

## Limitaciones y advertencias

- Sesgos geográficos: el modelo se entrenó exclusivamente con incendios de EE. UU. (WFIGS), por lo que su rendimiento en otras regiones (Europa, Australia, Sudamérica) no está validado y podría degradarse.
- Solapamiento en validación: aunque la validación separa por ID de incendio, entre el 11 % y el 13 % de los incendios de validación se solapan con parejas de entrenamiento del mismo periodo (incendios cercanos), lo que puede inflar ligeramente las métricas reportadas.
- Etiquetado incompleto: los incendios que ya estaban activos antes de la escena pre no se etiquetan, y aproximadamente el 8 % de las parejas contienen alguna zona quemada sin etiquetar, lo que introduce ruido en el entrenamiento.
- Umbral de dNBR bajo: el uso de dNBR > 0 como criterio de etiqueta hace que quemas tenues de pasto y ruido por rebrote difuminen los bordes de la máscara, pudiendo generar falsos positivos en zonas de cambio espectral leve.
- Píxeles no válidos: los píxeles sin dNBR válido (nubes, sombras, nieve, nodata o agua pre-incendio según Fmask) no se entrenaron y deben enmascararse explícitamente en inferencia; de lo contrario, las predicciones en esas zonas no son fiables.
- Restricciones de licencia: la licencia MIT permite uso comercial y modificación sin restricciones significativas, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede predecir quemaduras en zonas con cambios espectrales no relacionados con fuego (por ejemplo, cambios de uso del suelo o sequías) si el patrón es similar.
- Dependencia de datos HLS: requiere que las escenas pre y post estén en la misma rejilla y con la misma normalización; un preprocesamiento incorrecto (por ejemplo, no aplicar la corrección de reflectancia o no usar las estadísticas de Prithvi) degradará gravemente los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hughbertlongshanks/unet-burn-hls
- Librería segmentation-models-pytorch: https://github.com/qubvel/segmentation_models.pytorch
- Estadísticas HLS de Prithvi-EO-1.0-100M (referencia de normalización): no disponible como enlace directo en la información proporcionada
- Documentación de HLS (Harmonized Landsat Sentinel-2): no disponible como enlace directo en la información proporcionada
- WFIGS (Wildland Fire Interagency Geospatial Services): no disponible como enlace directo en la información proporcionada
