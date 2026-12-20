# azizulabedinazmi/wildfire-scar-mapper

## Resumen

Wildfire Scar Mapper es un modelo de segmentación semántica basado en U-Net con encoder ResNet-34 preentrenado en ImageNet, desarrollado por Azizul Abedin Azmi. Su tarea es delimitar cicatrices de incendios forestales (burn scars) en escenas satelitales de seis bandas del producto Harmonized Landsat and Sentinel-2 (HLS). El modelo forma parte de un estudio sobre cuánto aporta un modelo fundacional satelital frente a una arquitectura clásica en esta tarea, y concluye que el U-Net supera a Prithvi 1.0 ajustado en todos los presupuestos de etiquetas evaluados.

El modelo ocupa unos 49 MB en disco, procesa una escena de 224x224 píxeles en aproximadamente un segundo en CPU y se distribuye como un único archivo `model.pt` de PyTorch. Se entrenó sobre el dataset HLS Burn Scars de IBM y NASA, con 524 escenas etiquetadas, y se evaluó sobre 120 escenas de test sin solapamiento con el entrenamiento. Su relevancia radica en que ofrece un rendimiento competitivo (81,7 % de Burn IoU) con un coste computacional muy bajo, lo que lo hace útil como línea base reproducible y como componente ligero en pipelines de teledetección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (preentrenado en ImageNet) |
| Parámetros totales | no disponible (peso del checkpoint: 49 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; ventana de inferencia 224x224 píxeles, stride 144) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo es una U-Net estándar implementada con `segmentation_models_pytorch`, con encoder ResNet-34 inicializado con pesos de ImageNet, 6 canales de entrada (azul, verde, rojo, NIR estrecho, SWIR 1 y SWIR 2) y 2 clases de salida (fondo y cicatriz de incendio). La inferencia se realiza sobre ventanas de 224x224 píxeles con un stride de 144, promediando las predicciones solapadas. Las entradas se normalizan con media y desviación típica específicas por banda, publicadas en la model card.

El entrenamiento se realizó sobre el dataset `ibm-nasa-geospatial/hls_burn_scars` (IBM y NASA, CC BY 4.0), con 524 escenas etiquetadas de incendios en el territorio continental de Estados Unidos entre 2018 y 2021. Se entrenaron tres semillas y el checkpoint publicado (`model.pt`) corresponde a la semilla con mejor puntuación de validación. No se detalla en la información disponible el número de tokens, épocas, función de pérdida ni si hubo técnicas de aumento de datos o regularización más allá de lo descrito.

## Capacidades

- Segmentación semántica binaria de cicatrices de incendio en escenas HLS de seis bandas.
- Procesamiento de imágenes multiespectrales (azul, verde, rojo, NIR estrecho, SWIR 1 y SWIR 2).
- Inferencia sobre ventanas de 224x224 píxeles con agregación por solapamiento (stride 144).
- Ejecución en CPU en aproximadamente un segundo por escena.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o vídeo.

## Casos de uso

- Cartografía rápida de incendios: el modelo genera máscaras binarias de cicatriz a partir de escenas HLS, lo que permite delimitar el área quemada en cuestión de segundos por escena y en CPU, útil para estudios retrospectivos o líneas base en investigación.
- Línea base reproducible en teledetección: al ser un U-Net ligero con receta pública, sirve como referencia para comparar modelos fundacionales como Prithvi 1.0 o Prithvi 2.0 en tareas de burn scar mapping con distintos presupuestos de etiquetas.
- Integración en pipelines de investigación: el checkpoint de 49 MB y la API de `segmentation_models_pytorch` permiten incorporarlo a notebooks y scripts de análisis sin infraestructura GPU.
- Evaluación de impacto de incendios en estudios académicos: su inferencia rápida en CPU facilita el procesamiento por lotes de series temporales de escenas para analizar la evolución de cicatrices entre 2018 y 2021 en EE. UU.
- Prototipado de aplicaciones de visualización: el modelo alimenta la demo pública en Hugging Face Spaces, que convierte una escena satelital en una vista infrarroja con la cicatriz delineada.
- Docencia y formación en segmentación semántica: su arquitectura U-Net con encoder ResNet-34 y su código de uso mínimo lo convierten en un ejemplo didáctico de segmentación multiespectral con PyTorch.
- Comparación de métodos clásicos frente a aprendizaje profundo: permite contrastar el rendimiento del U-Net con índices espectrales como el NBR (47,6 % de Burn IoU) en el mismo conjunto de test.

## Benchmarks y rendimiento

Burn IoU (%) sobre 120 escenas de test sin solapamiento con entrenamiento, media de tres semillas e intervalo del 95 % sobre teselas del mapa. Presupuesto de 524 escenas etiquetadas.

| Modelo | Burn IoU (%) |
|---|---|
| U-Net (esta receta) | 81,7 [73,5; 86,9] |
| Prithvi 1.0, preentrenado | 78,1 [69,9; 83,8] |
| Prithvi 1.0, pesos aleatorios | 76,4 [67,6; 82,4] |
| Índice de burn (NBR) | 47,6 [38,6; 58,5] |
| Prithvi 2.0 burn scar (referencia) | 84,9 [78,0; 89,3] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el checkpoint ocupa 49 MB y la inferencia se ejecuta en CPU en aproximadamente un segundo por escena, por lo que el consumo de memoria es muy bajo.
- GPU recomendadas: cualquier GPU con soporte PyTorch es suficiente; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo (49 MB) y la ventana de 224x224.
- Opciones de despliegue: PyTorch con `segmentation_models_pytorch` y `huggingface_hub` para descarga del checkpoint; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: aproximadamente un segundo por escena en CPU; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Burn IoU (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wildfire Scar Mapper (U-Net ResNet-34) | no disponible (49 MB) | 224x224, 6 bandas | 81,7 | MIT | Hugging Face |
| Prithvi 1.0 (preentrenado, ajustado) | no disponible | no disponible | 78,1 | no disponible | Hugging Face (IBM-NASA) |
| Prithvi 2.0 burn scar (300M) | 300M | no disponible | 84,9 | no disponible | Hugging Face (IBM-NASA) |
| Índice NBR (método clásico) | no aplica | no aplica | 47,6 | no aplica | no aplica |

## Limitaciones y advertencias

- Entrenado y evaluado solo con incendios en el territorio continental de Estados Unidos entre 2018 y 2021; la generalización a otras regiones o años no está verificada.
- Todas las escenas del conjunto contienen un incendio, por lo que la tasa de falsos positivos en escenas sin incendio es desconocida.
- Bajo rendimiento en cicatrices pequeñas: 47,6 % de IoU por debajo de 500 hectáreas.
- Las etiquetas son perímetros de incendio, por lo que islas no quemadas dentro del perímetro pueden etiquetarse como quemadas.
- Es un modelo de investigación: no debe usarse para decisiones de emergencia.
- No se dispone de información sobre sesgos específicos más allá de las limitaciones geográficas y temporales indicadas.
- Licencia MIT: permite uso comercial, pero las limitaciones anteriores siguen aplicando en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azizulabedinazmi/wildfire-scar-mapper
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/azizulabedinazmi/wildfire-scar-mapper
- Repositorio y preprint: https://github.com/azizulabedinazmi/Wildfire-Scar-Mapper
- Notebook en Kaggle: https://www.kaggle.com/code/azizulabedinazmi/wildfire-scar-mapper
- Dataset HLS Burn Scars (IBM y NASA): https://huggingface.co/datasets/ibm-nasa-geospatial/hls_burn_scars
- Modelo de referencia Prithvi 2.0 burn scar: https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-BurnScars
- ORCID del autor: https://orcid.org/0009-0003-5269-6900
