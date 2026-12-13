# earthmapps/dl-workflow-cs2-crop-task

## Resumen

Crop-Task es un conjunto de dos modelos de segmentación semántica orientados a la clasificación de cultivos y coberturas del suelo a partir de series temporales de imágenes Sentinel-2. Lo publica el autor `earthmapps` como material reproducible del caso de estudio de cultivos de un preprint sobre flujos de decisión para deep learning en teledetección. Incluye un TSViT (Time-Series Vision Transformer) que consume una serie de 24 fechas por año y un U-Net 2D que sirve como línea base de fecha única sobre una adquisición de agosto.

Ambos modelos se entrenan desde cero sobre el dataset SwissCrop25 y predicen 22 identificadores de clase por píxel (20 clases efectivas de `Crop_Label_lv2`, más fondo y arroz excluido). Trabajan sobre cubos de 10 bandas Sentinel-2 a 10 m de resolución y ventanas de 128 × 128 píxeles, en una única región de Suiza de 52,48 × 52,48 km. La relevancia es doble: por un lado ofrece checkpoints pequeños (1,60 M y 1,86 M de parámetros) con validación cruzada leave-one-year-out y tres semillas por fold; por otro, sirve como referencia metodológica para comparar modelos específicos de tarea frente a embeddings fundacionales como AlphaEarth.

No es un modelo de lenguaje ni un modelo multimodal general: es un par de segmentadores geoespaciales de propósito muy concreto, con licencia CC BY 4.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TSViT (`AlignedTSViT`) y U-Net 2D (`UNet2D`) |
| Parametros totales | 1,60 M (TSViT); 1,86 M (U-Net 2D) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada TSViT de 24 fechas × ventanas de 16 × 16 px; entrada U-Net de una fecha de agosto |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión nativa) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo principal, Crop-Task, es un TSViT con dimensión 128, 4 capas temporales y 4 espaciales, 4 cabezas de atención y parche de 2 px. La variante `AlignedTSViT` es el TSViT original de Tarasiou et al. (2023) modificado para reescribir la salida de cada token sobre sus propios píxeles, de modo que la predicción densa queda alineada espacialmente. La entrada es un cubo de 10 bandas Sentinel-2 con 24 fechas por año: las adquisiciones anuales se agrupan en 24 bloques de fechas consecutivas y se retiene la de mayor fracción libre de nubes de cada bloque, sin componer. Cada fecha incorpora además su día del año como canal extra. La normalización es por banda con media y desviación típica calculadas sobre todos los píxeles de los años de entrenamiento del fold, nubes incluidas (`norm_stats.json`).

La línea base U-Net 2D usa 16 características base y una única adquisición de agosto, mes elegido sobre el año de validación 2024. Ambos modelos se entrenan con el código de SwissCrop25 (MIT) mediante AdamW con warm-up y schedule coseno: pico de 0,003 y weight decay 0,01 para el TSViT, y pico de 0,001 y weight decay 0,05 para el U-Net. La pérdida es entropía cruzada balanceada por clase (β = 0,99999), con batch de 2 teselas × 32 pasos de acumulación en el TSViT y 16 teselas × 4 en el U-Net, hasta 50 épocas con parada temprana a las 10 sin mejora. Se conserva el checkpoint de mejor mIoU de validación. La validación es leave-one-year-out sobre 2021-2025, con tres semillas (7777-7779) por fold, lo que da 15 checkpoints por modelo. No se documenta RLHF, DPO ni ajuste por preferencias, algo esperable en segmentación supervisada.

## Capacidades

- Segmentación semántica densa por píxel con 22 identificadores de clase (20 clases efectivas de cultivo y cobertura).
- Clasificación de tipos de cultivo a 10 m de resolución espacial en una región concreta de Suiza.
- Modelado de series temporales multiespectrales: el TSViT integra 24 fechas por año con información fenológica vía día del año.
- Clasificación de fecha única mediante el U-Net 2D como referencia rápida y de menor coste.
- Entrada multibanda Sentinel-2 (10 bandas) con normalización por banda reproducible.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües, de visión general, audio ni modo de razonamiento extendido.
- No es un modelo fundacional: no generaliza a otras regiones, sensores ni años fuera del rango entrenado.

## Casos de uso

- Cartografía anual de cultivos en la región suiza de estudio: el TSViT genera mapas de 20 clases a 10 m para un año completo usando 24 fechas Sentinel-2, adecuado para inventarios agrícolas con resolución de parcela.
- Monitorización fenológica de cultivos: al incorporar el día del año por fecha, el modelo captura diferencias de ciclo de crecimiento entre clases, útil para detectar cambios de cultivo entre campañas.
- Línea base rápida con una sola imagen: el U-Net 2D permite obtener un mapa aproximado con una adquisición de agosto, útil cuando no hay serie temporal completa disponible o se necesita un resultado de bajo coste.
- Evaluación comparativa de modelos fundacionales: los checkpoints sirven como referencia específica de tarea frente a cabezas sobre embeddings como AlphaEarth (`dl-workflow-cs2-crop-fm`), en experimentos de transferencia y benchmarking.
- Reproducibilidad metodológica: la estructura de folds, semillas y métricas por checkpoint facilita replicar experimentos de validación leave-one-year-out en teledetección agrícola.
- Prototipado de pipelines de segmentación geoespacial: con 1,60 M de parámetros, el TSViT es ligero y se puede integrar en flujos de preprocesado de teselas de 128 × 128 px y despliegue en CPU o GPU modesta.
- Docencia y formación en deep learning aplicado a observación de la Tierra: el par TSViT/U-Net con código MIT y datos CC BY permite ilustrar el impacto de la dimensión temporal en segmentación.

## Benchmarks y rendimiento

Resultados de `metrics.json` en el año de test, media ± desviación típica sobre tres semillas. Unidades en porcentaje.

| Modelo | Año test | Macro F1 | Exactitud global | Semilla del mapa |
|---|---|---|---|---|
| tsvit | 2021 | 74,3 ± 0,4 | 85,7 ± 0,2 | 7779 |
| tsvit | 2022 | 75,5 ± 0,1 | 85,5 ± 0,2 | 7778 |
| tsvit | 2023 | 75,2 ± 0,4 | 85,9 ± 0,0 | 7779 |
| tsvit | 2024 | 71,8 ± 0,1 | 83,2 ± 0,3 | 7779 |
| tsvit | 2025 | 76,5 ± 0,7 | 86,0 ± 0,4 | 7778 |
| tsvit | todos | 74,7 | 85,3 | - |
| unet2d | 2021 | 59,0 ± 0,2 | 78,8 ± 0,2 | - |
| unet2d | 2022 | 57,0 ± 0,3 | 77,4 ± 0,3 | - |
| unet2d | 2023 | 55,4 ± 1,0 | 78,5 ± 0,7 | - |
| unet2d | 2024 | 58,4 ± 0,5 | 77,5 ± 0,2 | - |
| unet2d | 2025 | 58,0 ± 0,3 | 78,6 ± 0,3 | - |
| unet2d | todos | 57,6 | 78,2 | - |

La evaluación de 2025 excluye 8 teselas cuya serie Sentinel-2 termina en julio. La comparación con Crop-FM del preprint reevalúa las mismas predicciones del TSViT sobre todas las teselas, lo que altera ligeramente las cifras; los intervalos de confianza por fold están en el preprint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 1,60 M (TSViT) y 1,86 M (U-Net) de parámetros, los pesos ocupan del orden de pocos MB en fp32 y la carga dominante es el cubo de entrada (24 fechas × 10 bandas × 128 × 128 px).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB es suficiente; A100, H100 o RTX 4090 no son necesarias y aportan poco por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX con memoria suficiente; también es viable en CPU para inferencia por teselas.
- Opciones de despliegue: PyTorch nativo con los scripts del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el cuello de botella esperado es la lectura y normalización de las 24 fechas por tesela, no el cómputo del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Macro F1 (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crop-Task TSViT | 1,60 M | 24 fechas × 10 bandas, 128×128 px | 74,7 % | CC BY 4.0 | Hugging Face |
| Crop-Task U-Net 2D | 1,86 M | 1 fecha × 10 bandas, 128×128 px | 57,6 % | CC BY 4.0 | Hugging Face |
| Crop-FM (cabeza sobre AlphaEarth) | no disponible | embeddings AlphaEarth | no disponible en esta ficha | no disponible | Hugging Face (`earthmapps/dl-workflow-cs2-crop-fm`) |

La comparación directa con Crop-FM requiere consultar el preprint, que aporta intervalos de confianza por fold. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenados y evaluados únicamente en una región de Suiza de 52,48 × 52,48 km (1.681 teselas) y en años 2021-2025; no hay evidencia de generalización a otras regiones, países o sensores.
- El test se realizó sobre años nuevos dentro de la misma región, no sobre áreas geográficas distintas.
- La clase 0 es fondo sin etiqueta y nunca es una predicción correcta; la clase 4 (arroz) se excluyó y no se entrenó, de modo que el modelo no puede predecirla.
- La normalización depende de `norm_stats.json` de cada fold; usar estadísticas de otro fold o de otra región degrada las predicciones.
- El TSViT asume 24 fechas por año con criterio de selección por fracción libre de nubes; series incompletas (como las 8 teselas de 2025 que terminan en julio) quedan fuera de la evaluación.
- Riesgo de confusión entre clases fenológicamente próximas y de alucinación en píxeles con nubes o sombras, ya que la normalización incluye nubes.
- Licencia CC BY 4.0: permite uso comercial con atribución; los datos SwissCrop25 no se redistribuyen y deben descargarse por separado bajo su propia licencia.
- El preprint, el enlace de GitHub y la URL del código figuran como TODO en la model card, por lo que la trazabilidad completa de la publicación aún no está cerrada.
- No apto para usos fuera de teledetección agrícola ni como modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmapps/dl-workflow-cs2-crop-task
- Modelo comparativo Crop-FM: https://huggingface.co/earthmapps/dl-workflow-cs2-crop-fm
- Dataset SwissCrop25: https://huggingface.co/datasets/EOA-team/SwissCrop25
- Código de entrenamiento SwissCrop25: https://github.com/thomaslauber/SwissCrop25
- Preprint: no disponible (TODO en la model card)
- Repositorio de código del caso de estudio: no disponible (TODO en la model card)
