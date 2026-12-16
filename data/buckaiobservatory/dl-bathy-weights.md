# BuckAIObservatory/dl-bathy-weights

## Resumen

`dl-bathy-weights` es un conjunto de pesos preentrenados para estimación de batimetría somera (profundidad del agua en metros) a partir de imágenes Sentinel-2 L2A, publicado por BuckAI Observatory. No es un modelo de lenguaje, sino una colección de cinco modelos de visión por computador (cuatro redes de segmentación DeepLabV3+ con distintas columnas vertebrales y un baseline de Random Forest) entrenados y evaluados en el marco del artículo de Hsu y Moortgat (2026) en *Remote Sensing*.

El modelo principal es una red totalmente convolucional DeepLabV3+ con cabeza de regresión de un solo canal y entrada de 12 bandas espectrales (B01–B12), usando codificadores preentrenados en ImageNet: ResNet-50 (por defecto desde la versión 0.2.0), ConvNeXt-Large, ResNet-101 y EfficientNet-B4. Todos los checkpoints de segmentación se entrenaron con una función de pérdida ponderada por profundidad (SWF, *Smooth Weight Function*), lo que prioriza la precisión en aguas someras.

Su relevancia reside en que ofrece pesos reproducibles y una línea de base comparativa para *satellite-derived bathymetry* (SDB), un campo donde la mayoría de los trabajos publican resultados pero no los modelos entrenados. El repositorio ocupa 32,8 GB e incluye, por cada columna vertebral, un checkpoint de mejor validación, un checkpoint de última época y un `metadata.json` con configuración y métricas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ (`smp.DeepLabV3Plus`) con cabeza de regresión de 1 canal y entrada de 12 bandas; baseline adicional de Random Forest (scikit-learn) |
| Parametros totales | no disponible (depende de la columna vertebral; no se publican recuentos en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de parches de 512 × 512 píxeles con 12 bandas |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pth` en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión geoespacial; sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) para los cuatro modelos DeepLabV3+; joblib (`.joblib`) para el Random Forest |
| Columnas vertebrales disponibles | ResNet-50 (por defecto), ResNet-101, ConvNeXt-Large, EfficientNet-B4 y Random Forest |
| Tarea | Regresión por píxel de profundidad en metros a partir de Sentinel-2 L2A |
| Tamano del repositorio | 32,8 GB |
| Fecha de creacion | 2026-10-15 |
| Ultima actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

Los cuatro modelos de segmentación usan la implementación `smp.DeepLabV3Plus` de `segmentation_models_pytorch`, con un codificador preentrenado en ImageNet adaptado a una entrada de 12 bandas (B01–B12 de Sentinel-2 L2A) y una salida de regresión de un solo canal que predice profundidad en metros. La arquitectura DeepLabV3+ combina un módulo de convolución dilatada en pirámide (ASPP) con un decodificador que fusiona características de bajo y alto nivel, lo que permite resolver bordes finos en arrecifes y zonas costeras donde la profundidad cambia rápidamente.

El entrenamiento emplea la pérdida SWF (*Smooth Weight Function*), una función ponderada por profundidad que da más peso a las zonas someras, donde la señal es más informativa y los errores tienen mayor impacto relativo. Los datos de verdad terreno provienen de LiDAR aerotransportado; una parte es de licencia comercial y no redistribuible, pero el repositorio `DL_bathy` publica un subconjunto abierto en `Ground_Truth.zip`. Las escenas Sentinel-2 se descargaron de Google Earth Engine y las etiquetas se corrigieron por marea con el modelo DTU23 (enero de 2026). La línea de procesamiento actual (`sdb split`) usa `geoai-datacubes` desde agosto de 2026 y `pyTMD/EOT20` desde octubre de 2026, por lo que un reentrenamiento con ella no reproducirá exactamente los pesos publicados.

Los parches son de 512 × 512 píxeles, con partición 70 % entrenamiento, 15 % validación y 15 % test. Como aumento de datos, cada parche de entrenamiento y validación se guardó también rotado a 90°, 180° y 270°. Los píxeles de nube y sombra se excluyeron mediante la banda SCL. No se documentan en la información disponible técnicas como RLHF, DPO ni decodificación especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Estimación de profundidad por píxel (en metros) sobre cualquier escena cubierta por Sentinel-2 L2A con bandas B01–B12.
- Funciona con parches de 512 × 512 píxeles, lo que permite procesar teselas completas de Sentinel-2 por ventanas deslizantes.
- Cuatro columnas vertebrales intercambiables que cubren distintos compromisos de precisión y coste computacional: ResNet-50 (por defecto), ResNet-101, ConvNeXt-Large y EfficientNet-B4.
- Baseline de Random Forest en scikit-learn para comparación con métodos clásicos de aprendizaje automático.
- Checkpoints dobles por columna vertebral: mejor métrica de validación (`best_model.pth`) y última época (`deeplabv3_bathy_final.pth`).
- Metadatos de entrenamiento (`metadata.json`) con configuración y métricas por ejecución.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión geoespacial de un solo propósito.

## Casos de uso

- Cartografía de arrecifes y zonas costeras someras: el modelo predice profundidad por píxel directamente sobre teselas Sentinel-2 L2A, lo que permite generar mapas batimétricos de zonas sin levantamiento LiDAR reciente a un coste marginal muy bajo.
- Monitorización de cambios en el fondo marino: al aplicar el modelo a series temporales de Sentinel-2 sobre la misma zona, se pueden detectar variaciones de profundidad asociadas a sedimentación, erosión o dinámica de arrecifes, siempre con validación independiente.
- Selección de columna vertebral según el compromiso precisión/coste: ResNet-50 es la opción por defecto por su menor RMSE dentro de región; ConvNeXt-Large rinde mejor en Cartier Reef y ResNet-101 en Ashmore Reef, lo que permite elegir el codificador según la geografía objetivo.
- Reproducción de resultados de investigación: los checkpoints y los `metadata.json` permiten reproducir las tablas 2 y 4 de Hsu y Moortgat (2026) y comparar nuevas aproximaciones SDB contra una línea de base publicada.
- Estudio de transferencia entre regiones: el conjunto incluye modelos entrenados en distintas localizaciones, útil para evaluar cuánto degrada un modelo SDB al aplicarse a una geografía nueva sin reentrenamiento.
- Benchmarking de métodos clásicos frente a aprendizaje profundo: el baseline de Random Forest en `.joblib` permite comparar un enfoque de características espectrales con las redes DeepLabV3+ en el mismo conjunto de datos.
- Docencia y formación en teledetección: el repositorio `DL_bathy` y el subconjunto abierto de verdad terreno en `Ground_Truth.zip` sirven como material práctico para cursos de teledetección y aprendizaje profundo aplicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas 2 y 4 de Hsu y Moortgat (2026) para las métricas de RMSE dentro de región y de transferencia entre regiones, pero no incluye los valores numéricos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un DeepLabV3+ con ResNet-50 a 512 × 512 y 12 bandas suele requerir del orden de 2–4 GB de VRAM en FP32; ConvNeXt-Large y ResNet-101 elevan el consumo, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Cualquier GPU con al menos 8 GB de VRAM debería poder ejecutar la inferencia por parches; para entrenamiento se recomiendan GPU de clase A100 o H100, aunque el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente sí para inferencia con ResNet-50 o EfficientNet-B4 en tarjetas tipo RTX 3060/4070; no confirmado en la documentación.
- Opciones de despliegue: el autor indica cargar los `.pth` con `segmentation_models_pytorch` mediante `inference.py` del repositorio `DL_bathy`; el `.joblib` se carga con `joblib.load()` en scikit-learn. No se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DL_bathy (ResNet-50) | DeepLabV3+ regresión | no disponible | 512 × 512 × 12 bandas | Menor RMSE dentro de región según Hsu y Moortgat (2026) | MIT | Pesos en HF, código en GitHub |
| DL_bathy (ConvNeXt-Large) | DeepLabV3+ regresión | no disponible | 512 × 512 × 12 bandas | Mejor en Cartier Reef | MIT | Pesos en HF |
| DL_bathy (ResNet-101) | DeepLabV3+ regresión | no disponible | 512 × 512 × 12 bandas | Mejor en Ashmore Reef | MIT | Pesos en HF |
| DL_bathy (Random Forest) | Baseline scikit-learn | no disponible | Características espectrales | Baseline de referencia | MIT | Pesos en HF, sin soporte en `DL_bathy` |
| Otros modelos SDB públicos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos SDB comparables con pesos públicos en la documentación proporcionada.

## Limitaciones y advertencias

- Aguas profundas: la distribución de entrenamiento se limita a entornos costeros y arrecifes someros (menos de aproximadamente 25 m). Las predicciones en océano abierto o en masas de agua interiores turbias son extrapolaciones y no deben usarse sin validación independiente.
- Turbidez, brillo solar y olas rompientes: el modelo no los gestiona explícitamente; el enmascarado previo (por ejemplo con la banda SCL o un control de calidad a nivel de escena) es responsabilidad del usuario.
- No es un producto de navegación ni de tiempo real: las salidas son de calidad de investigación y no están certificadas para navegación marítima, planificación de dragados ni usos críticos para la seguridad.
- Reproducibilidad parcial: las escenas se descargaron con Google Earth Engine y las mareas se corrigieron con DTU23; la línea de procesamiento actual usa `geoai-datacubes` y `pyTMD/EOT20`, por lo que reentrenar no reproducirá exactamente los pesos publicados.
- Datos de verdad terreno no completamente redistribuibles: parte del LiDAR es de licencia comercial; solo un subconjunto abierto está disponible en `Ground_Truth.zip`.
- El baseline de Random Forest se ofrece solo como referencia y no está soportado por el repositorio `DL_bathy`, que carece de código para entrenarlo o ejecutarlo.
- Sesgos geográficos: los modelos se entrenaron en localizaciones concretas (Cartier Reef, Ashmore Reef y otras del artículo); su transferencia a otras regiones puede degradarse y debe evaluarse caso por caso.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad de las predicciones para aplicaciones productivas.

## Enlaces

- Hugging Face: https://huggingface.co/BuckAIObservatory/dl-bathy-weights
- Repositorio DL_bathy: https://github.com/buckai-observatory/DL_bathy
- Artículo Hsu y Moortgat (2026), *Remote Sensing* 18(11): 1768: https://doi.org/10.3390/rs18111768
- segmentation_models.pytorch: https://github.com/qubvel/segmentation_models.pytorch
