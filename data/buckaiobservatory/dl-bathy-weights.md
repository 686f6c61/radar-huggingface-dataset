# BuckAIObservatory/dl-bathy-weights

## Resumen

DL_bathy es un conjunto de pesos preentrenados para estimación de batimetría (profundidad del agua) a partir de imágenes satelitales Sentinel-2 L2A, publicado por BuckAIObservatory. No es un modelo de lenguaje: se trata de una red de segmentación totalmente convolucional con cabeza de regresión que predice, píxel a píxel, la profundidad en metros. El repositorio agrupa cinco variantes comparadas en el artículo de Hsu y Moortgat (2026), publicado en *Remote Sensing* 18(11): 1768: cuatro modelos DeepLabV3+ con distintos encoders (ResNet-50, ResNet-101, ConvNeXt-Large y EfficientNet-B4) y una línea base de Random Forest en formato joblib.

La relevancia actual radica en que la batimetría satelital (SDB) permite cartografiar fondos someros sin campañas LiDAR o sondeos, algo crítico para arrecifes, zonas costeras y planificación ambiental. El paquete incluye checkpoints por encoder, ficheros de metadatos con configuración y métricas de entrenamiento, y una línea base clásica de scikit-learn; todo bajo licencia MIT. El repositorio ocupa 32,8 GB, lo que refleja el peso de los pesos de los cuatro backbones junto con los checkpoints finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ (segmentation_models_pytorch) con cabeza de regresión de un canal; línea base Random Forest (scikit-learn) |
| Parametros totales | no disponible (varía por encoder: ResNet-50, ResNet-101, ConvNeXt-Large, EfficientNet-B4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); parches de 512 × 512 píxeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada: bandas B01–B12 de Sentinel-2 L2A) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (checkpoints) y `.joblib` (Random Forest) |

## Arquitectura y entrenamiento

Los cuatro modelos de aprendizaje profundo son `smp.DeepLabV3Plus` con entrada de 12 bandas (B01–B12 de Sentinel-2 L2A), salida de regresión de un canal (profundidad en metros) y encoder preentrenado en ImageNet. Los encoders entrenados son ResNet-50 (por defecto desde v0.2.0), ResNet-101, ConvNeXt-Large (encoder por defecto antes de v0.2.0) y EfficientNet-B4. Para cada uno se publican dos checkpoints: el mejor según métrica de validación (`best_model.pth`) y el de la última época (`deeplabv3_bathy_final.pth`), junto con un `metadata.json` que recoge configuración y métricas de la ejecución. Todos se entrenaron con la función de pérdida ponderada por profundidad SWF (*Smooth Weight Function*, `loss_type: "swf"`).

La verdad de referencia proviene de LiDAR aerotransportado; el conjunto completo incluye datos con licencia comercial no redistribuible, aunque el repositorio de GitHub publica un subconjunto abierto en `Ground_Truth.zip` para reproducibilidad. Las escenas Sentinel-2 se descargaron de Google Earth Engine y las etiquetas se corrigieron por marea con el modelo DTU23 (enero de 2026); la versión actual del pipeline (`sdb split`) usa geoai-datacubes y pyTMD/EOT20, por lo que reentrenar no reproducirá exactamente los pesos liberados. Los parches son de 512 × 512 píxeles con partición 70 % entrenamiento, 15 % validación y 15 % prueba, con aumento de datos consistente en rotaciones de 90°, 180° y (según el texto truncado) 270°. Los píxeles de nube y sombra se excluyen mediante la banda SCL.

## Capacidades

- Estimación de profundidad somera (batimetría) por píxel en metros a partir de imágenes Sentinel-2 L2A con las 12 bandas B01–B12.
- Segmentación densa con cabeza de regresión (no clasificación discreta): salida continua de profundidad.
- Transferencia entre regiones: el artículo evalúa la transferibilidad a nuevos arrecifes y zonas costeras.
- Línea base clásica de Random Forest incluida para comparación (no soportada por el código de `DL_bathy`).
- No incluye tool calling, agentes, capacidades multilingües ni modos de razonamiento: es un modelo puramente de visión por satélite.
- Inferencia mediante `dl_bathy.inference.load_model(filename=..., encoder_name=...)` sobre `segmentation_models_pytorch`.

## Casos de uso

- Cartografía de arrecifes someros: aplicar el modelo sobre teselas Sentinel-2 sin nubes para generar mapas de profundidad hasta ~25 m, útil en monitorización de ecosistemas coralinos donde no hay LiDAR reciente.
- Evaluación de transferencia geográfica: usar los checkpoints entrenados en un arrecife para predecir en otro y comparar con verdad de referencia, tal como hace el artículo en Cartier Reef y Ashmore Reef.
- Reproducción de investigación: replicar las tablas 2 y 4 de Hsu y Moortgat (2026) cargando los checkpoints y metadatos incluidos, con el subconjunto abierto de `Ground_Truth.zip`.
- Benchmarking de métodos SDB: comparar enfoques clásicos (Random Forest con `.joblib`) frente a DeepLabV3+ con distintos encoders bajo la misma partición de datos.
- Planificación costera preliminar: generar capas de profundidad de zonas someras para estudios de erosión, dragado preliminar o hábitats bentónicos, siempre con validación independiente.
- Docencia y formación: ilustrar pipelines de teledetección con aprendizaje profundo (descarga de escenas, corrección de marea, aumento de datos, entrenamiento con pérdida ponderada por profundidad).
- Análisis de series temporales: aplicar el modelo a escenas de distintas fechas para detectar cambios de profundidad en fondos someros, enmascarando previamente nubes y sombras con SCL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas 2 y 4 de Hsu y Moortgat (2026) para las métricas de RMSE dentro de región y de transferencia entre regiones, pero no incluye los valores numéricos en el texto proporcionado. Sí se indica cualitativamente que ResNet-50 obtuvo el menor RMSE de prueba dentro de región y un rendimiento cercano al mejor en transferencia, que ConvNeXt-Large fue el mejor en Cartier Reef y ResNet-101 en Ashmore Reef.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, los encoders van de ResNet-50 a ConvNeXt-Large con parches de 512 × 512 y 12 canales de entrada; el consumo dependerá del encoder y del tamaño de lote.
- GPU recomendadas: no disponible. Por el tamaño de los encoders, cabría esperar GPU de gama media o alta (por ejemplo RTX 3090/4090, A100, H100), pero no hay datos confirmados en la model card.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio pesa 32,8 GB en total, aunque cada checkpoint individual es mucho menor.
- Opciones de despliegue: inferencia con `segmentation_models_pytorch` mediante `dl_bathy.inference`; Random Forest con `joblib.load()` y scikit-learn. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos SDB comparables con especificaciones numéricas. La única comparación interna es entre las cuatro variantes DeepLabV3+ (ResNet-50, ResNet-101, ConvNeXt-Large, EfficientNet-B4) y la línea base Random Forest, sin cifras de parámetros ni métricas detalladas en la model card.

## Limitaciones y advertencias

- Aguas profundas: la distribución de entrenamiento cubre entornos someros de arrecife y costa (< ~25 m); las predicciones en océano abierto o aguas continentales turbias son extrapolaciones no fiables sin validación independiente.
- Turbidez, brillo solar y olas rompientes no se gestionan explícitamente; el usuario debe enmascararlos aguas arriba (por ejemplo con la banda SCL o un control de calidad por escena).
- No es un producto en tiempo real ni apto para navegación marítima, planificación de dragados ni usos críticos de seguridad; la salida es de grado investigación.
- El conjunto completo de entrenamiento incluye LiDAR con licencia comercial no redistribuible; solo se publica un subconjunto abierto.
- Reentrenar con el pipeline actual (geoai-datacubes, pyTMD/EOT20) no reproducirá exactamente los pesos liberados, que se generaron con Google Earth Engine y DTU23.
- El Random Forest incluido es solo de referencia y no está soportado por el código de `DL_bathy`.
- Licencia MIT: permite uso comercial, pero no exime de la necesidad de validación independiente en aplicaciones reales.
- La model card está parcialmente sin completar (secciones marcadas como TODO antes de la primera release), por lo que faltan métricas, tiempos de ejecución y huella de memoria definitivos.

## Enlaces

- Hugging Face: https://huggingface.co/BuckAIObservatory/dl-bathy-weights
- Repositorio DL_bathy: https://github.com/buckai-observatory/DL_bathy
- Artículo Hsu y Moortgat (2026), *Remote Sensing* 18(11): 1768: https://doi.org/10.3390/rs18111768
- segmentation_models_pytorch: https://github.com/qubvel/segmentation_models.pytorch
