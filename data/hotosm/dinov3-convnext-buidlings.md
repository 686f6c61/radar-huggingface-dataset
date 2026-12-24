# hotosm/dinov3-convnext-buidlings

## Resumen

`hotosm/dinov3-convnext-buidlings` es un modelo de segmentación de huellas de edificios para imágenes aéreas y de satélite de muy alta resolución (VHR), desarrollado por el equipo de Humanitarian OpenStreetMap Team (HOTOSM). Se construye sobre un backbone DINOv3 ConvNeXt-T congelado al que se añade un decodificador ligero entrenado (2,9 M de parámetros) que predice, por píxel, interior de edificio, perímetro y un vector hacia el centro del edificio. El resultado se post-procesa para obtener un polígono por edificio con una puntuación de confianza, lo que permite separar edificios que se tocan.

El modelo se utiliza en producción dentro de HOTOSM fAIr con el identificador `lundai_convnext_buildings`. Es relevante porque ataca un problema clásico de la cartografía humanitaria: a partir de una imagen RGB de ~30 cm/píxel (reescalada a z19), devuelve instancias individualizadas en lugar de una máscara binaria, con umbrales y reglas de filtrado publicados. El repositorio pesa unos 0,3 GB e incluye un grafo ONNX autocontenido, pesos PyTorch y la configuración completa del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ConvNeXt-T congelado como encoder + decodificador ligero entrenado con predicción de instancias (interior, perímetro y mapa de vectores al centro) |
| Parametros totales | Encoder DINOv3 ConvNeXt-T (tamaño "tiny") + decodificador de 2,9 M de parámetros; total exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; ventana deslizante de 256 px con paso de 192 px) |
| Tipos de cuantizacion | no disponible explícitamente; se publica `model.onnx` y `model.pt` (sin listado de variantes GGUF o int8) |
| Idiomas soportados | no disponibles (tarea de visión por computadora) |
| Licencia | CC-BY-4.0 (pesos del backbone sujetos aparte a la licencia DINOv3) |
| Formato de pesos | ONNX (`model.onnx`), PyTorch state dict (`model.pt`), pesos del decodificador en `training/` |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder–decoder. El encoder es `facebook/dinov3-convnext-tiny-pretrain-lvd1689m`, un DINOv3 ConvNeXt-T preentrenado en LVD-1689M que se congela durante todo el entrenamiento. El decodificador (2,9 M de parámetros) es la única parte entrenada y produce cuatro mapas de probabilidad por píxel: interior, perímetro y el vector que apunta al centro del edificio.

La entrada es un tile RGB reescalado a z19 (aproximadamente 30 cm por píxel) y normalizado con estadísticas de ImageNet. El entrenamiento se realizó sobre el split de entrenamiento de `LundAISociety/hot-dataset` v1.1 (una versión depurada de `hotosm/vhr-building-segmentation`), con el código de `hotosm/fbm` y en una única RTX 4090 durante 2,4 horas. El repositorio publica la configuración, los commits, el historial de pérdida, las métricas, los ajustes de post-procesado y los pesos del decodificador.

El post-procesado es parte esencial del pipeline: inferencia en ventana deslizante continua de 256 px con paso de 192 px, umbral de interior por defecto de 0,68, agrupación de píxeles que apuntan al mismo centro, filtrado de edificios pequeños e inciertos con una regla ajustada durante el entrenamiento y regularización de los contornos para obtener paredes rectangulares.

## Capacidades

- Segmentación de instancias de edificios en imágenes RGB aéreas y de satélite de muy alta resolución.
- Separación de edificios contiguos mediante el mapa de vectores hacia el centro de cada instancia.
- Generación de polígonos vectoriales con puntuación de confianza, listos para importar en un SIG.
- Inferencia en ventana deslizante continua a resolución completa.
- Salida autocontenida vía ONNX, adecuada para despliegue ligero en CPU o GPU.
- Capacidad multilingüe, tool calling, agentes, generación de texto y razonamiento: no aplicable (modelo puramente visual).

## Casos de uso

- Mapeo humanitario rápido tras un desastre: procesar mosaicos de satélite recién adquiridos para obtener el número y la geometría de los edificios afectados, que después se revisa en OpenStreetMap.
- Enriquecimiento de OpenStreetMap: generar huellas candidatas en áreas con cobertura incompleta y pasarlas a revisión humana en el editor de OSM.
- Cálculo de exposición a riesgos: estimar densidad de edificios y superficie construida en zonas de inundación, deslizamiento o sismo para priorizar intervenciones.
- Apoyo a modelos de daño sísmico: las huellas vectoriales sirven como capa base para evaluar daño estructural con imágenes antes/después.
- Integración en HOTOSM fAIr: usar el modelo como `lundai_convnext_buildings` para que voluntarios y organizaciones lancen tareas de entrenamiento y predicción con la misma configuración publicada.
- Producción de cartografía base municipal: obtener huellas en zonas con catastro incompleto a partir de ortofotos con resolución de ~30 cm.
- Investigación en segmentación de edificios: reentrenar o afinar el decodificador sobre nuevos conjuntos usando el backbone congelado y el pipeline de `hotosm/fbm` como punto de partida.
- Despliegue on-premise con ONNX Runtime: ejecutar `model.onnx` en entornos con CPU y sin acceso a GPU en los que se requiera baja latencia de procesado por lotes.

## Benchmarks y rendimiento

Los resultados se reportan en calidad panóptica (PQ, instancias emparejadas a IoU > 0,5) sobre `hot-dataset` v1.1, con intervalos del 80 % entre corchetes. Las métricas proceden de `LundAISociety/hot-metrics`.

| Split | Tiles | PQ | PQ dinov3s-buildings |
|---|---:|---:|---:|
| Validación | 580 | 0,601 (0,594–0,612) | 0,483 |
| Test | 1204 | 0,485 (0,466–0,515) | 0,328 |

No se han publicado resultados adicionales (mIoU, precisión/recall por objeto, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el decodificador tiene 2,9 M de parámetros y el backbone es ConvNeXt-T; el grafo ONNX se ejecuta con ventanas de 256×256 píxeles, por lo que la demanda de memoria es moderada, aunque no se publica una cifra exacta.
- GPU recomendadas: RTX 4090 (la usada para entrenar, 2,4 h); para inferencia no se especifican modelos concretos.
- Cabe en GPU consumer: sí; un backbone ConvNeXt-T con un decodificador de 2,9 M de parámetros puede ejecutarse en GPUs de consumo y, en la práctica, en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (`model.onnx`), PyTorch (`model.pt`) y el pipeline de inferencia y post-procesado de `hotosm/fbm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | PQ en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hotosm/dinov3-convnext-buidlings | ConvNeXt-T + decodificador 2,9 M | Tiles de 256 px a z19 (~30 cm) | 0,485 | CC-BY-4.0 (+ licencia DINOv3) | Hugging Face |
| facebook/dinov3-convnext-tiny-pretrain-lvd1689m | ConvNeXt-T | Tiles de imagen (sin tarea de segmentación) | no aplica | licencia DINOv3 | Hugging Face |
| dinov3s-buildings | no disponible | no disponible | 0,328 | no disponible | no disponible |

No se han publicado en la información disponible otros modelos comparables con métricas PQ en `hot-dataset` v1.1.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado sobre `hot-dataset` v1.1; la caída de PQ entre validación (0,601) y test (0,485) indica variabilidad geográfica considerable.
- Depende de la resolución de entrenamiento: la entrada se reescala a z19 (~30 cm/píxel) y la calidad en imágenes de otra resolución no se documenta.
- La predicción se hace en ventanas de 256 px con paso de 192 px; edificios más grandes que una ventana requieren unir predicciones y pueden introducir artefactos en los bordes.
- Los umbrales (0,68 por defecto) y la regla de filtrado están ajustados al conjunto de entrenamiento y no se han validado en otros dominios.
- No incluye control de calidad por confianza en la salida; en producción conviene revisión humana antes de publicar en OpenStreetMap.
- Sesgos geográficos y de tipología de construcción: los datos proceden de proyectos humanitarios concretos y cubren mayoritariamente entornos urbanos de determinados países.
- La licencia CC-BY-4.0 exige atribución; los pesos del backbone DINOv3 están sujetos a su propia licencia, cuyos términos de uso comercial deben revisarse por separado.
- No se han publicado métricas de mIoU, tamaño mínimo de edificio detectable ni latencia real.

## Enlaces

- Hugging Face: https://huggingface.co/hotosm/dinov3-convnext-buidlings
- Backbone: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
- Dataset de entrenamiento (depurado): https://huggingface.co/datasets/LundAISociety/hot-dataset
- Dataset original: https://huggingface.co/datasets/hotosm/vhr-building-segmentation
- Métricas: https://huggingface.co/datasets/LundAISociety/hot-metrics
- Código de entrenamiento: https://github.com/hotosm/fbm
- Plataforma fAIr (HOTOSM): no disponible en la información proporcionada.
