# hotosm/dinov3-convnext-buidlings

## Resumen

hotosm/dinov3-convnext-buidlings es un modelo de segmentación de huellas de edificios (building footprint segmentation) para imágenes aéreas y satelitales de muy alta resolución (VHR). Lo desarrolla HOTOSM (Humanitarian OpenStreetMap Team) a partir de un backbone DINOv3 ConvNeXt-T congelado de Meta (facebook/dinov3-convnext-tiny-pretrain-lvd1689m) al que se le acopla un decodificador ligero entrenado de 2,9 millones de parámetros. El modelo resuelve un problema clásico en cartografía humanitaria: extraer automáticamente un polígono por edificio a partir de teselas RGB, separando edificios que se tocan.

El modelo se integra en la plataforma fAIr de HOTOSM bajo el identificador `lundai_convnext_buildings` y se distribuye como grafo ONNX autocontenido y como state dict de PyTorch. La entrada es una tesela RGB remuestreada a z19 (unos 30 cm por píxel) y normalizada con estadísticas ImageNet; la salida son cuatro mapas de probabilidad (interior, perímetro y vector hacia el centro del edificio) que se convierten en polígonos con una puntuación de confianza.

Es relevante porque combina un backbone de representación visual de última generación (DINOv3) con un decodificador muy pequeño y un pipeline de post-proceso diseñado para instancias, no solo para segmentación semántica. El resultado se mide con panoptic quality (PQ) sobre el dataset hot-dataset v1.1, con 0,601 en validación y 0,485 en test, lo que lo sitúa como referencia interna frente a la variante dinov3s-buildings (0,483 y 0,328 respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ConvNeXt-T congelado + decodificador convolucional ligero (2,9 M parámetros) |
| Parametros totales | No disponible (el decodificador entrenado suma 2,9 M; el backbone es ConvNeXt-T) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; ventana de inferencia de 256 px con stride de 192 px) |
| Tipos de cuantizacion | No disponible (se distribuye ONNX y PyTorch en precisión original) |
| Idiomas soportados | No aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 (los pesos del backbone DINOv3 están sujetos a la licencia DINOv3 original) |
| Formato de pesos | ONNX (model.onnx) y PyTorch state dict (model.pt) |

## Arquitectura y entrenamiento

La arquitectura es un esquema encoder-decoder asimétrico: el encoder es un ConvNeXt-T de DINOv3 preentrenado en LVD-1689M y permanece completamente congelado durante el entrenamiento; solo se entrena el decodificador, una cabeza convolucional de 2,9 M de parámetros que produce cuatro mapas de probabilidad por píxel (interior del edificio, perímetro y vector hacia el centro). Esta separación permite reutilizar las representaciones densas de DINOv3 sin coste de ajuste fino del backbone y mantiene el modelo compacto (repositorio de 0,3 GB).

El entrenamiento se realizó sobre el split de train de LundAISociety/hot-dataset v1.1, una versión depurada de hotosm/vhr-building-segmentation (licencias CC-BY-4.0 / ODbL). La model card indica que el run completo se ejecutó en una única RTX 4090 durante 2,4 horas, con la configuración, commits, historial de pérdida y métricas guardados en el directorio `training/`. El post-proceso es parte del diseño: los píxeles que apuntan al mismo centro se agrupan en una instancia, se aplica una regla de conservación (keep rule) ajustada durante el entrenamiento para filtrar edificios pequeños e inciertos y los contornos se regularizan a paredes rectangulares.

## Capacidades

- Segmentación de instancias de edificios en imágenes RGB aéreas y satelitales de muy alta resolución (z19, ~30 cm/píxel).
- Separación de edificios que se tocan, mediante el mapa de vectores hacia el centro de cada instancia.
- Producción de un polígono por edificio con puntuación de confianza asociada.
- Inferencia por ventana deslizante continua a resolución completa (ventana de 256 px, stride de 192 px).
- Umbral de interior configurable (por defecto 0,68) y regla de filtrado de edificios pequeños.
- Exportación ONNX autocontenida para despliegue sin dependencias de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Cartografía humanitaria en OpenStreetMap: HOTOSM puede generar huellas de edificios preliminares sobre imágenes satelitales de zonas de crisis y pasarlas a revisión humana en el editor, reduciendo el tiempo de digitalización manual.
- Actualización de mapas de exposición ante desastres: tras un terremoto o inundación, el modelo extrae polígonos de edificios de imágenes post-evento para estimar viviendas afectadas y priorizar la respuesta.
- Planificación urbana y catastral: generación de capas de edificios a partir de ortofotos para municipios sin catastro digital actualizado, con la confianza por polígono como criterio de control de calidad.
- Monitorización de crecimiento urbano: comparación de extracciones sobre imágenes de distintas fechas para detectar nuevas construcciones y medir expansión informal.
- Integración en pipelines de fAIr: uso del grafo ONNX como paso de inferencia dentro de flujos de mapeo asistido, con revisión humana posterior de los polígonos de baja confianza.
- Investigación en segmentación de instancias remotas: el state dict de PyTorch y la configuración de entrenamiento permiten reentrenar el decodificador sobre nuevos dominios (otras resoluciones, sensores o regiones) manteniendo el backbone congelado.
- Estimación de densidad de población: agregación de polígonos de edificios por celda para modelos de población dasimétrica en zonas sin censo reciente.

## Benchmarks y rendimiento

Panoptic quality (PQ, instancias emparejadas con IoU > 0,5) sobre hot-dataset v1.1, con intervalos del 80 % entre corchetes. Puntuaciones de LundAISociety/hot-metrics.

| Split | Tiles | PQ | PQ dinov3s-buildings |
|---|---:|---|---:|
| Validación | 580 | 0,601 (0,594-0,612) | 0,483 |
| Test | 1204 | 0,485 (0,466-0,515) | 0,328 |

No se han publicado en la información disponible resultados de benchmarks estándar de visión (mIoU, AP, etc.) ni comparaciones con otros modelos de segmentación de edificios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,3 GB y el decodificador entrenado solo 2,9 M de parámetros, por lo que la huella es muy reducida.
- GPU recomendadas: el entrenamiento se validó en una RTX 4090 (2,4 h); para inferencia es suficiente cualquier GPU consumer con unos pocos GB de VRAM, e incluso CPU con el grafo ONNX.
- Cabe en GPU consumer: sí, con margen amplio; el backbone ConvNeXt-T es el componente dominante.
- Opciones de despliegue: ONNX Runtime (model.onnx), PyTorch (model.pt) y el pipeline de fAIr; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles; la inferencia se hace por ventana deslizante de 256 px con stride de 192 px.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros entrenados | Tarea | Licencia | PQ test |
|---|---|---|---|---|---|
| hotosm/dinov3-convnext-buidlings | DINOv3 ConvNeXt-T congelado | 2,9 M (decodificador) | Segmentación de instancias de edificios | CC-BY-4.0 | 0,485 |
| dinov3s-buildings (variante citada en la model card) | DINOv3 (variante small) | No disponible | Segmentación de instancias de edificios | No disponible | 0,328 |

No se dispone en la información proporcionada de comparaciones con otros modelos de segmentación de edificios (por ejemplo, arquitecturas U-Net o Mask R-CNN específicas del dominio), por lo que la comparativa se limita a la variante dinov3s-buildings reportada por el propio autor.

## Limitaciones y advertencias

- El modelo está entrenado para imágenes VHR a z19 (~30 cm/píxel); a resoluciones muy distintas el rendimiento puede degradarse y requiere remuestreo previo.
- Solo acepta entrada RGB; no aprovecha bandas multiespectrales ni información de elevación.
- El umbral de interior (0,68) y la regla de filtrado están ajustados al dominio de entrenamiento; en regiones o sensores distintos puede ser necesario recalibrarlos.
- Riesgo de falsos negativos en edificios pequeños o parcialmente ocluidos, mitigado por la keep rule pero no eliminado.
- La separación de edificios que se tocan depende del mapa de vectores al centro; en estructuras muy densas o irregulares pueden fusionarse instancias.
- Sesgos geográficos y de estilo constructivo: el dataset de entrenamiento (hot-dataset v1.1) condiciona el rendimiento; no se documenta la distribución geográfica exacta.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero los pesos del backbone DINOv3 quedan sujetos a la licencia DINOv3 original, que debe revisarse por separado.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- Sin métricas publicadas de latencia, throughput ni consumo de VRAM; conviene medirlas en el hardware objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hotosm/dinov3-convnext-buidlings
- Modelo base: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
- Dataset de entrenamiento: https://huggingface.co/datasets/LundAISociety/hot-dataset
- Dataset original: https://huggingface.co/datasets/hotosm/vhr-building-segmentation
- Métricas: https://huggingface.co/datasets/LundAISociety/hot-metrics
- Código de entrenamiento: https://github.com/hotosm/fbm
