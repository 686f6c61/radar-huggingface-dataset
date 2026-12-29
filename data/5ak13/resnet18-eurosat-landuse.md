# 5AK13/resnet18-eurosat-landuse

## Resumen
`5AK13/resnet18-eurosat-landuse` es un modelo de clasificacion de imagenes publicado en Hugging Face por el usuario 5AK13, con licencia MIT y fecha de creacion 29 de diciembre de 2026. Por el identificador se infiere que se trata de una ResNet-18 ajustada sobre el conjunto de datos EuroSAT, orientado a la clasificacion de usos del suelo en imagenes de satelite Sentinel-2. Las ResNet-18 son arquitecturas convolucionales residuales de 18 capas, con unos 11,7 millones de parametros, ampliamente utilizadas como baseline en tareas de vision por computador.

El modelo tiene actualmente 0 descargas y 0 likes, y su model card no contiene mas informacion que la linea de licencia: no se publican detalles de entrenamiento, hiperparametros, pie de datos, metricas ni ejemplos de uso. Por tanto, esta ficha recoge lo deducible del identificador y de la arquitectura estandar de ResNet-18, marcando como no disponible todo aquello que el autor no documenta.

Su relevancia practica es acotada pero real: un clasificador ligero de 10 clases de cobertura terrestre (clase tipica de EuroSAT) puede desplegarse en CPU o GPUs de consumo para triajes rapidos de tiles satelitales, y sirve como referencia reproducible al publicarse con licencia MIT.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual), inferida del identificador; no documentada en la model card |
| Parametros totales | Aproximadamente 11,7 millones para una ResNet-18 estandar con cabeza de 10 clases (estimacion; no confirmado por el autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada tipica de 224x224 píxeles en ResNet-18 estandar, no confirmada) |
| Tipos de cuantizacion | No disponible (pesos FP32 por defecto; cuantizacion a INT8/FP16 posible en despliegue de PyTorch, no publicada por el autor) |
| Idiomas soportados | No aplica (modelo de vision); no disponible |
| Licencia | MIT |
| Formato de pesos | No disponible en la informacion proporcionada (posible `pytorch_model.bin` o `model.safetensors`, no confirmado) |

## Arquitectura y entrenamiento
ResNet-18 es una red convolucional residual con cuatro etapas de bloques basicos (dos bloques por etapa, 8 bloques en total), conexiones residuales de identidad y una cabeza de clasificacion por pooling global y capa totalmente conectada. Con entrada de 224x224, el campo receptivo final cubre toda la imagen y el coste computacional es de unos 1,8 GFLOPs, muy inferior al de modelos como ResNet-50 o ViT-Base.

El entrenamiento no esta documentado. Por el nombre, es razonable suponer un ajuste fino supervisado sobre EuroSAT, un dataset de aproximadamente 27.000 parches de 64x64 píxeles de Sentinel-2 etiquetados en 10 clases (AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River y SeaLake). No hay informacion sobre epocas, aumento de datos, semillas, resolucion de entrada efectiva ni si se partio de pesos preentrenados en ImageNet. No se mentionan tecnicas como RLHF, destilacion o decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades
- Clasificacion de imagenes en un numero fijo de clases de cobertura del suelo, presumiblemente las 10 clases de EuroSAT (no confirmado).
- Inferencia sobre parches individuales de imagen; no se documenta procesamiento multiespectral completo de 13 bandas, solo entrada RGB o reducida.
- No incluye generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingues en sentido estricto: las etiquetas de clase son identificadores, no texto generado.
- No dispone de modo de razonamiento ni etiquetas think.
- Extraccion de caracteristicas potencial: la parte convolucional puede usarse como extractor de embeddings para otras tareas de teledeteccion, algo habitual en ResNet-18 preentrenadas, aunque el autor no lo documenta como capacidad soportada.

## Casos de uso
- Clasificacion rapida de tiles Sentinel-2 en un pipeline ETL: cargar cada parche, redimensionarlo a la resolucion de entrada y obtener una etiqueta de cobertura. Adecuado porque el bajo coste computacional permite procesar miles de tiles por hora en una sola GPU.
- Validacion de etiquetas en un catalogo de datos geoespaciales: usar el modelo como filtro para detectar discrepancias entre la etiqueta almacenada y la prediccion antes de publicar un conjunto de datos.
- Triaje de imagenes en entornos con recursos limitados: al ser una CNN de ~11,7 M de parametros, puede ejecutarse en CPU o en dispositivos edge sin acelerador dedicado.
- Baseline academico en teledeteccion: comparar arquitecturas mayores contra esta ResNet-18 sobre EuroSAT con una licencia permisiva y pesos reproducibles.
- Segmentacion indirecta por teselado: clasificar cada tile de una escena mas grande y derivar un mapa de cobertura aproximado por agregacion de etiquetas.
- Extraccion de embeddings para busqueda de similitud o clustering: usar la salida de la capa penultima como vector de caracteristicas y alimentar un indice vectorial; el autor no lo documenta pero la arquitectura lo permite tecnicamente.
- Filtro previo a una revision humana en flujos de control de deforestacion o expansion urbana, marcando solo los tiles candidatos a inspeccion detallada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye accuracy, matriz de confusion ni comparativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 50-100 MB para pesos FP32 (11,7 M parametros x 4 bytes) mas memoria de activaciones; con batch grande puede acercarse a 1 GB. Cifras estimadas por arquitectura, no confirmadas.
- GPU recomendadas: cualquier GPU moderna sirve; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo. Una T4 o incluso un iGPU pueden gestionar inferencia a una sola imagen.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU desde GTX 1050/GTX 1650 en adelante, y tambien en CPU.
- Opciones de despliegue: PyTorch (via Transformers o torchvision si el repositorio expone un `AutoModel`), ONNX Runtime, TorchScript y llama.cpp no aplica. vLLM, TGI y Ollama estan orientados a modelos de lenguaje y no son el mecanismo natural para una CNN de clasificacion. El autor no documenta ninguna opcion de despliegue.
- Latencia y throughput estimados: no disponibles. Para una ResNet-18 a 224x224, unas decenas de imagenes por segundo en GPU de consumo son plausibles, pero no hay mediciones publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto/entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 5AK13/resnet18-eurosat-landuse | ~11,7 M (estimado) | Imagen ~224x224 (no confirmado) | No disponible | MIT | Hugging Face |
| ResNet-50 (torchvision / ImageNet) | ~25,6 M | Imagen 224x224 | Accuracy ImageNet top-1 ~80% en torchvision | BSD-3-Clause en torchvision | Amplia |
| ViT-Base/16 (por ejemplo, google/vit-base-patch16-224) | ~86 M | Imagen 224x224 | Accuracy ImageNet top-1 ~84% | Apache 2.0 en versiones de referencia | Hugging Face |
| Modelos EuroSAT especificos publicados en HF | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de modelos EuroSAT comparables verificados en la informacion proporcionada. Las filas de ResNet-50 y ViT-Base se incluyen como referencia general de arquitectura y licencia; no se ha comparado su rendimiento sobre EuroSAT con este modelo.

## Limitaciones y advertencias
- La model card no contiene informacion de entrenamiento, evaluacion ni uso previsto: cualquier uso en produccion deberia acompañarse de una evaluacion propia sobre el conjunto objetivo.
- El autor tiene 0 descargas y 0 likes, y el modelo se publico el mismo dia de esta ficha: no hay evidencia de validacion por la comunidad.
- Clasificacion de un unico tipo de imagen satelital: fuera de distribucion (otras resoluciones, otras regiones, sensores distintos, imagenes aereas o fotografias terrestres) el comportamiento es incierto.
- Al tratarse presumiblemente de un dataset de 10 clases, no hay clases de rechazo ni confianza calibrada documentada: las predicciones fuera de las clases conocidas se mapearan a la mas cercana.
- Sesgo geografico: EuroSAT se compone de escenas de paises europeos; la distribucion de coberturas puede no trasladarse a otras regiones.
- No hay informacion sobre sesgos demograficos ni de otro tipo, ni sobre mitigaciones.
- La licencia MIT permite uso comercial y modificacion sin restricciones, siempre que se conserve el aviso de copyright y la nota de licencia; no se documentan restricciones adicionales.
- No se han documentado limitaciones de seguridad ni filtros de contenido, algo poco relevante para un clasificador de imagenes de satelite.
- Si se integra en un pipeline de decision (por ejemplo, seguimiento ambiental), conviene tratar la salida como señal de triaje humano y no como hecho definitivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/5AK13/resnet18-eurosat-landuse
- EuroSAT (referencia del dataset, inferida del nombre, no enlazada en la model card): https://arxiv.org/abs/1709.00029
- ResNet original (referencia de arquitectura, no enlazada en la model card): https://arxiv.org/abs/1512.03385
