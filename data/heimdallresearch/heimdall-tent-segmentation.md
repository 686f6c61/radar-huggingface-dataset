# HeimdallResearch/heimdall-tent-segmentation

## Resumen

Heimdall tent segmentation es un modelo de segmentación semántica de imágenes RGB aéreas desarrollado por Heimdall Research para detectar tejido de tienda visible en ortoimágenes cenitales. El objetivo no es contar tiendas ni estimar población, sino generar polígonos candidatos que un cartógrafo pueda revisar manualmente contra la imagen original. El paquete se publica como un ONNX de 138,7 MB para inferencia en CPU y un checkpoint PyTorch para ajuste fino mediante la integración fAIr de Heimdall.

Arquitecturalmente combina dos ramas: una U-Net con encoder ResNet18 entrenada desde cero y una cabeza de segmentación sobre un encoder DINOv2 Small congelado. Cada rama predice una probabilidad de tienda por píxel y el modelo base promedia ambas. El entrenamiento supervisado se realizó con solo 44 chips de seis escenas en Haití, Indonesia y Malaui, más cuatro chips de Hatay (Turquía) para desarrollo.

Su relevancia es metodológica más que de rendimiento bruto: demuestra un flujo completo de segmentación geoespacial con salida GeoJSON en WGS84, filtrado de componentes y umbralización, pensado para mapeo humanitario. Los resultados publicados son modestos y proceden de evaluaciones locales pequeñas (Nimega y Biddinghuizen), con muchos polígonos excluidos por tocar bordes o zonas desconocidas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos ramas: U-Net (encoder ResNet18, entrenada desde cero) + cabeza de segmentación sobre DINOv2 Small congelado (ViT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada de imagen fija 256 × 256 px) |
| Tipos de cuantizacion | no disponible; el artefacto distribuido es ONNX en float32 |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 138.674.322 bytes) y PyTorch (`checkpoint.pt`, 138.649.541 bytes) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| ID de Hugging Face | HeimdallResearch/heimdall-tent-segmentation |
| Pipeline | image-segmentation |
| Modelo base | facebook/dinov2-small |
| Tamano del repo | 0,3 GB |
| Entrada ONNX | float32, `[1, 3, 256, 256]`, RGB normalizado con medias `[0.485, 0.456, 0.406]` y desviaciones `[0.229, 0.224, 0.225]` |
| Salida ONNX | `[1, 2, 256, 256]` con log-probabilidades (fondo, tienda); softmax por canal |
| Padding | 5 px de reflection en cada lado en la rama DINOv2, recorte posterior |
| Postprocesado fAIr por defecto | umbral 0,50 inclusivo, conectividad de cuatro vecinos, mínimo 50 px por polígono, salida WGS84 GeoJSON con `class` 1 y `confidence` media |
| Hash SHA-256 (`model.onnx`) | `f20a848a130bb8bb2a00e4fc79b728eef36fc4af7eb3350a32db1e72447afd37` |
| Hash SHA-256 (`checkpoint.pt`) | `818860cb48affd2d31ab4340c7d4d41f492d40689f28372f9bd846517a34c35a` |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos segmentadores binarios que operan sobre chips RGB de 256 × 256 píxeles. La primera rama es una U-Net con encoder ResNet18 entrenada desde cero; la segunda es una cabeza de segmentación montada sobre el encoder DINOv2 Small de Meta, que se mantiene congelado y añade 5 píxeles de padding por reflexión en cada borde, recortando la salida restaurada al tamaño original. El modelo base promedia las probabilidades por píxel de ambas ramas antes de aplicar el umbral.

El preentrenamiento del encoder procede de DINOv2 Small, entrenado por Meta sobre LVD-142M. El ajuste supervisado del ensemble usó 44 chips de seis escenas en Haití, Indonesia y Malaui, con cuatro chips adicionales de Hatay (Turquía) para desarrollo. Las imágenes provienen de contribuyentes de OpenAerialMap bajo CC BY 4.0; los pares de entrenamiento y las máscaras de desarrollo no se distribuyen. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de segmentación.

La variante "adapted" que aparece en la evaluación se entrenó por separado con 24 actualizaciones correctivas sobre imágenes de Nimega y no está incluida en este repositorio, que solo distribuye los pesos base. La evaluación local de Nimega usó 14 tiendas de entrenamiento y un control de vehículo en cuatro teselas orientales, con dos teselas ignoradas como separación y cinco tiendas occidentales mantenidas fuera del ajuste para seleccionar el checkpoint.

## Capacidades

- Segmentación semántica binaria por píxel (fondo frente a tejido de tienda) sobre chips RGB cenitales de 256 × 256.
- Detección de tiendas individuales y de techos conectados que cubren varias tiendas, devolviendo un único polígono cuando las estructuras son contiguas.
- Generación de polígonos georreferenciados en WGS84 GeoJSON a través del servicio fAIr, con atributo `class` = 1 y `confidence` igual a la probabilidad media de tienda del componente.
- Filtrado configurable de componentes por umbral de probabilidad y tamaño mínimo en píxeles (50 px por defecto).
- Inferencia en CPU mediante ONNX Runtime, sin requisito de GPU.
- Ajuste fino opcional a partir de `checkpoint.pt` mediante la integración fAIr.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de "thinking"; es un modelo puramente visual de segmentación.
- No realiza clasificación de ocupación, conteo de personas ni estimación de necesidades de refugio.

## Casos de uso

- Mapeo humanitario rápido: el modelo produce polígonos candidatos de tiendas sobre ortoimágenes aéreas que un cartógrafo revisa contra la imagen original, acelerando el etiquetado manual en zonas de desplazamiento.
- Integración en el servicio fAIr: al ejecutarse con ONNX Runtime en CPU y devolver GeoJSON en WGS84, encaja directamente en el flujo de edición cartográfica de Heimdall sin infraestructura GPU.
- Preetiquetado para entrenamiento activo: los polígonos generados sirven como punto de partida para anotadores humanos, reduciendo el tiempo por chip en nuevos sitios geográficos.
- Control de calidad de inventarios de asentamientos: comparar los polígonos detectados con un inventario previo permite señalar zonas donde el tejido de tienda ha cambiado entre dos vuelos.
- Detección de falsos positivos en entornos con vehículos o toldos: el modelo está documentado como capaz de activarse sobre vehículos, awning y techos rígidos, por lo que puede usarse como filtro de candidatos a descartar en revisión manual.
- Investigación en segmentación con poco dato: el repositorio documenta un flujo de ajuste con 44 chips y una corrección de 24 actualizaciones, útil como referencia metodológica para modelos de segmentación geoespacial con presupuesto de anotación mínimo.
- Análisis de resoluciones y tipos de refugio: el umbral de 50 píxeles por polígono implica que tiendas pequeñas pueden desaparecer a resoluciones más gruesas, lo que permite estudiar la sensibilidad del pipeline a la resolución de la ortoimagen.

## Benchmarks y rendimiento

La model card publica métricas locales de segmentación por polígono y por píxel para el modelo base y para una variante adaptada que no se distribuye en este repositorio.

Desarrollo local en Nimega:

| Metrica | Base | Adapted |
|---|---:|---:|
| Polygon F1 | 44,44 % | 66,67 % |
| Polygon precision | 50,00 % | 75,00 % |
| Polygon recall | 40,00 % | 60,00 % |
| TP / FP / misses | 2 / 2 / 3 | 3 / 1 / 2 |
| Predicciones excluidas / totales | 11 / 15 | 18 / 22 |
| Pixel IoU | 76,00 % | 84,82 % |
| Pixel Dice | 86,36 % | 91,78 % |
| Pixel recall | 82,18 % | 89,58 % |
| Pixel TP / FP / FN / TN | 7.614 / 754 / 1.651 / 16.153 | 8.300 / 521 / 965 / 16.386 |

Evaluación independiente en Biddinghuizen:

| Metrica | Base | Adapted |
|---|---:|---:|
| Polygon F1 | 57,14 % | 75,00 % |
| Polygon precision | 66,67 % | 75,00 % |
| Polygon recall | 50,00 % | 75,00 % |
| TP / FP / misses | 6 / 3 / 6 | 9 / 3 / 3 |
| Predicciones excluidas / totales | 40 / 49 | 59 / 71 |
| Mean IoU de polígonos emparejados | 69,01 % | 66,61 % |
| Pixel IoU | 59,64 % | 61,67 % |
| Pixel Dice | 74,72 % | 76,29 % |
| Pixel recall | 69,97 % | 73,36 % |
| Pixel TP / FP / FN / TN | 13.490 / 3.337 / 5.791 / 69.377 | 14.145 / 3.655 / 5.136 / 69.059 |

Detalles metodológicos de la evaluación: F1 de polígono agrupado como medida primaria, umbral de probabilidad 0,50 inclusivo, conectividad de cuatro vecinos, mínimo de 50 píxeles por polígono, emparejamiento uno a uno con Polymetrics 0.2.2 a IoU ≥ 0,50 en EPSG:3857. Se excluyeron predicciones que tocaban un borde de chip o zona desconocida. En Nimega se cubrieron 26.172 píxeles conocidos y se excluyeron 104.900 desconocidos; en Biddinghuizen, 91.995 conocidos y 235.685 desconocidos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime: el artefacto principal es `model.onnx` de 138,7 MB en float32, diseñado explícitamente para ejecución en CPU.
- VRAM estimada: no disponible como cifra publicada; por tamaño de los pesos y entrada de 256 × 256, el modelo está pensado para ejecutarse sin GPU.
- GPU recomendadas: no disponibles; el autor no publica recomendaciones de GPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque no hay cifras oficiales de memoria ni de latencia.
- Opciones de despliegue: ONNX Runtime (CPU), servicio fAIr de Heimdall con postprocesado y exportación a GeoJSON; para ajuste fino, PyTorch con `checkpoint.pt`.
- Latencia y throughput: no disponibles.
- Se recomienda al menos espacio en disco de 0,3 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Heimdall tent segmentation | Ensemble U-Net ResNet18 + DINOv2 Small congelado | no disponible | 256 × 256 px | Apache-2.0 | ONNX y checkpoint PyTorch en Hugging Face |
| facebook/dinov2-small | ViT auto-supervisado (encoder) | no disponible en la información | imagen variable | Apache-2.0 (según la model card) | Hugging Face |
| Otros segmentadores geoespaciales de tiendas | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el encoder base DINOv2 Small, que es el componente preentrenado de una de las dos ramas. No se han identificado en la información proporcionada otros modelos comparables de segmentación de tiendas en ortoimágenes.

## Limitaciones y advertencias

- Los polígonos no deben usarse para inferir ocupación, población ni necesidades de refugio; la propia model card lo advierte.
- Un techo conectado puede cubrir varias tiendas y devolverse como un solo polígono.
- Vehículos, awning y techos rígidos pueden generar detecciones falsas; en Biddinghuizen ambos modelos detectaron una tienda en un chip que solo contenía un vehículo.
- El filtro de 50 píxeles por polígono puede eliminar tiendas pequeñas en resoluciones más gruesas.
- En ambos sitios evaluados se excluyó la mayoría de las predicciones (11 de 15 y 40 de 49 en el modelo base); la precisión publicada aplica solo a las predicciones restantes y las excluidas pueden contener errores.
- La evaluación independiente se basa en un único sitio con 12 tiendas, lo que ofrece evidencia limitada sobre otras localizaciones, resoluciones o tipos de refugio.
- Los resultados de la columna "adapted" corresponden a pesos que no están en este repositorio; no deben atribuirse al modelo base distribuido.
- El entrenamiento supervisado usó solo 44 chips de seis escenas en tres países, con posible sesgo hacia esas condiciones de imagen.
- La licencia Apache-2.0 cubre los pesos del encoder DINOv2 Small, pero el proyecto no ha establecido una licencia única para el corpus subyacente ni ha descartado solapamiento geográfico con el preentrenamiento de LVD-142M.
- No se han publicado métricas de latencia, throughput ni consumo de memoria.
- La información de idiomas no está disponible porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeimdallResearch/heimdall-tent-segmentation
- Modelo base DINOv2 Small: https://huggingface.co/facebook/dinov2-small/tree/ed25f3a31f01632728cabb09d1542f84ab7b0056
- Paper de DINOv2 referenciado en los tags (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Licencia CC BY 4.0 de OpenAerialMap: https://creativecommons.org/licenses/by/4.0/
- Ortoimágenes 2024_orthoHR de PDOK: https://www.pdok.nl/
