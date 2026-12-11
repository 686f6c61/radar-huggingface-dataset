# keystats/hotosm-african-highway-upernet-convnext-l-v4

## Resumen

El modelo `keystats/hotosm-african-highway-upernet-convnext-l-v4` es un modelo de segmentación semántica de imágenes aéreas orientado a la extracción de carreteras en el continente africano. Lo desarrolla el usuario keystats en el contexto del proyecto HOT OSM (Humanitarian OpenStreetMap Team), y se distribuye a través de Hugging Face con la librería `segmentation-models-pytorch`. La tarea concreta es la segmentación de viales a partir de ortoimágenes de OpenAerialMap, con el objetivo de generar geometrías compatibles con OpenStreetMap.

La arquitectura combina un backbone ConvNeXt-Large con un decodificador UPerNet, lo que da un total de 208.189.505 parámetros. El modelo es un fine-tune de la versión v3 del mismo autor, e introduce una modificación clave: una ventana de contexto de borde que refleja la imagen 32 píxeles alrededor del tile de 256 px, de modo que la red vea etiquetas que continúan más allá del borde del recorte. Esta decisión busca corregir las métricas topológicas (APLS y TOPO F1), que la v3 penalizaba pese a obtener una F1 de línea central razonable.

El modelo es relevante para quien trabaje en cartografía asistida, humanitaria o de infraestructuras en regiones con cobertura OSM incompleta, donde la extracción automática de viales puede acelerar el mapeo. No es un modelo de lenguaje: no procesa texto ni admite tool calling, y sus idiomas no aplican en el sentido habitual. La licencia es doble, CC BY 4.0 y ODbL 1.0, lo que condiciona su uso comercial y la obligación de compartir bases de datos derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Large (backbone) + UPerNet (decodificador), segmentación semántica |
| Parametros totales | 208.189.505 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 3x320x320 (tile de 256 px con padding reflectante de 32 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades lingüísticas) |
| Licencia | cc-by-4.0-odbl-1.0 (doble licencia, ver limitaciones) |
| Formato de pesos | safetensors |
| Libreria | segmentation-models-pytorch |
| Pipeline | image-segmentation |
| Modelo base | keystats/hotosm-african-highway-upernet-convnext-l-v3 |
| Tamano del repo | 0,8 GB |
| Region | US (region:us) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido convolucional: ConvNeXt-Large actúa como extractor de características y UPerNet como cabecera de segmentación piramidal. La entrada es un tile de 3x320x320 obtenido al reflejar 32 píxeles alrededor del tile original de 256x256; la supervisión se aplica solo a la región central de 256 px, de modo que el modelo aprende a predecir viales que continúan fuera del recorte. La banda objetivo se reduce de 5 px en v3 a 3 px en v4.

El entrenamiento se realizó durante 10 épocas (mejor época: la 10), con optimizador y schedule heredados de v3: learning rate de 5e-05 en el encoder y 0,0005 en el decoder, 1 época de warmup y decaimiento coseno. La función de pérdida combina BCE y Dice por tile con una Tversky de pesos 0,3/0,7 ponderada hacia el recall, y el muestreo aplica reponderación de ejemplos difíciles cada época con un tope de x4,0. Las augmentaciones (d4 y fotométricas) se mantienen sin cambios. El split de validación es el 5 % de `Train.csv` con semilla 42. No se especifica el número total de tokens ni el volumen exacto del dataset de entrenamiento.

## Capacidades

- Segmentación semántica de carreteras en imágenes aéreas, con salida de máscara binaria de viales.
- Extracción de líneas centrales: el pipeline posterior aplica histéresis 0,45/0,30, esqueletonización y trazado a `MULTILINESTRING` en WKT.
- Predicción de nodos de grafo (extremos de vía y cruces) gracias al objetivo de contexto de borde, orientado a métricas topológicas APLS y TOPO F1.
- Generalización a imágenes de OpenAerialMap en el ámbito africano, según el dominio declarado en los tags.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- No incluye detección de otros elementos viarios (aceras, carriles, señalización) según la información disponible.

## Casos de uso

- Mapeo asistido de carreteras en OpenStreetMap: el modelo genera líneas centrales en WKT que pueden revisarse y subirse como viales, acelerando la digitalización en zonas con cobertura OSM escasa.
- Respuesta humanitaria: en crisis donde la red viaria no está cartografiada, el modelo permite derivar rutas de acceso a partir de ortoimágenes recientes y apoyar la planificación logística.
- Actualización de cartografía de infraestructuras: comparar las predicciones con los datos OSM existentes para detectar viales nuevos o desaparecidos.
- Control de calidad topológico: usar las métricas APLS y TOPO F1 del pipeline para auditar la conectividad de redes viarias ya mapeadas.
- Análisis de accesibilidad rural: extraer la red de caminos en regiones sin datos y calcular distancias a servicios (hospitales, mercados) sobre el grafo resultante.
- Generación de datasets de entrenamiento: las predicciones pueden servir como preetiquetado para anotadores humanos en proyectos de remote sensing.
- Integración en pipelines de validación de imágenes aéreas: el modelo actúa como filtro para detectar tiles con viales no registrados en la base de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Val centreline F1 @ 1 m (mejor época) | 0,6952 |
| Val centreline F1 @ 1 m (última época) | 0,6952 |
| GT recall cerca del borde del tile @ 0,45 | 0,347 |
| GT recall en el interior @ 0,45 | 0,579 |
| Split de validación | 5 % de Train.csv, semilla 42 |

El autor indica que la puntuación de leaderboard (0,5 x centreline F1 + 0,3 x APLS + 0,2 x TOPO F1) aún no se ha medido con un envío construido a partir de este checkpoint. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,8 GB en safetensors; con activaciones para un tile de 3x320x320 se estima un consumo moderado, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar la inferencia en fp32; una RTX 3060 o superior es suficiente para procesar tiles en lote.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 y superiores, dado el tamaño del modelo.
- Opciones de despliegue: `segmentation-models-pytorch` con PyTorch; no se han publicado versiones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keystats/...-convnext-l-v4 (este) | 208,2 M | 3x320x320 (tile 256 + padding 32) | Segmentación de viales en África | CC BY 4.0 + ODbL 1.0 | Hugging Face |
| keystats/...-convnext-l-v3 | no disponible | 3x256x256 | Segmentación de viales en África | no disponible | Hugging Face |
| Otros modelos de segmentación de viales | no disponible | no disponible | Segmentación de viales | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos geográficos: el modelo está entrenado específicamente para imágenes aéreas de África; su rendimiento fuera de ese dominio no está caracterizado.
- Sesgo de borde: el recall en el borde del tile (0,347) sigue siendo notablemente inferior al del interior (0,579), lo que puede producir discontinuidades en la red viaria entre tiles adyacentes.
- Riesgo de falsos positivos y negativos en viales con oclusión, sombras o vegetación densa; no se han publicado métricas de precisión por clase.
- Licencia doble CC BY 4.0 y ODbL 1.0: el uso comercial está permitido con atribución, pero las bases de datos derivadas de las predicciones pueden quedar sujetas a la obligación de compartir bajo ODbL.
- No es un modelo de lenguaje: no admite instrucciones en texto, tool calling ni razonamiento; cualquier uso conversacional es inválido.
- El pipeline posterior (histéresis, esqueletonización, trazado a WKT) es imprescindible para obtener geometrías utilizables; la máscara cruda no equivale a una red viaria.
- La puntuación de leaderboard no está verificada con este checkpoint, por lo que la mejora frente a v3 en APLS y TOPO F1 es una hipótesis del autor, no un resultado medido.
- No se han publicado curvas de entrenamiento, ablaciones ni análisis de errores más allá de las métricas de la tabla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v4
- Modelo base v3: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v3
- Librería segmentation-models-pytorch: https://github.com/qubvel/segmentation_models.pytorch
- Proyecto HOT OSM: https://www.hotosm.org/
- OpenAerialMap: https://openaerialmap.org/
- OpenStreetMap: https://www.openstreetmap.org/
