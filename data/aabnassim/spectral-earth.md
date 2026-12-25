# aabnassim/spectral-earth

## Resumen

SpectralEarth es un conjunto de modelos de vision por computador preentrenados especificamente para imagen hiperespectral de observacion de la Tierra. Lo desarrolla el autor aabnassim (Nassim Ait Ali Braham, con coautoria de Conrad M. Albrecht, Julien Mairal, Jocelyn Chanussot, Yi Wang y Xiao Xiang Zhu) en el contexto de un articulo publicado en IEEE JSTARS en 2025. El problema que resuelve es la falta de backbones preentrenados a escala para datos hiperespectrales de satelite: los modelos de vision convencionales se entrenan con imagenes RGB de tres canales, mientras que las escenas EnMAP tienen 202 bandas espectrales por pixel.

La propuesta separa el problema en dos piezas: un adaptador espectral que proyecta las 202 bandas de cada pixel a 128 caracteristicas y un backbone estandar (ResNet-50 o Vision Transformer en tamanos Tiny, S, B, L y H) entrenado con aprendizaje autosupervisado sobre 538 974 parches hiperespectrales de EnMAP. El resultado es una familia de extractores de caracteristicas de entre 6,0 M y 633,7 M de parametros, con pesos publicados bajo licencia Apache 2.0.

Es relevante ahora porque cubre un hueco poco atendido: modelos fundacionales de teledeteccion hiperespectral listos para usar como extractor congelado en tareas descendentes (clasificacion de cultivos, deteccion de cambios, segmentacion). La arquitectura es una CNN o un transformer con adaptador espectral, sin decodificador generativo ni ventana de contexto en el sentido de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador espectral (202 bandas a 128 caracteristicas) + backbone ResNet-50 o Vision Transformer (Tiny, S, B, L, H) |
| Parametros totales | 6,0 M (ViT-Tiny) / 22,5 M (ViT-S) / 24,2 M (RN50) / 87,5 M (ViT-B) / 305,5 M (ViT-L) / 633,7 M (ViT-H) segun variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); las entradas de ejemplo son parches de 202 x 128 x 128 |
| Tipos de cuantizacion | No disponible (pesos publicados en precision completa .pth) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth); repositorio de 5,2 GB en total |

## Arquitectura y entrenamiento

El pipeline parte de parches EnMAP de 202 bandas espectrales. Un adaptador espectral reduce cada pixel de 202 dimensiones a 128 caracteristicas, y ese tensor alimenta un backbone estandar de vision. Los backbones disponibles son ResNet-50 (Spec. RN50, 24,2 M parametros) y Vision Transformers en cinco escalas: Tiny (6,0 M), S (22,5 M), B (87,5 M), L (305,5 M) y H (633,7 M). El preentrenamiento es autosupervisado y combina tres metodos segun variante: MoCo-v2 y DINO para RN50 y ViT-S, y MAE (masked autoencoder) para ViT-Tiny, S, B, L y H.

El corpus de preentrenamiento es SpectralEarth, un dataset de 538 974 parches hiperespectrales extraidos de EnMAP, publicado en el servicio de datos del DLR. La innovacion principal es el adaptador espectral, que hace posible reutilizar arquitecturas y recetas de aprendizaje autosupervisado pensadas para imagenes de tres canales sin redisenar el backbone. En la variante ViT-S MAE, una entrada de 128 x 128 genera caracteristicas de forma `[1, 384, 32, 32]` y un token de clase de forma `[1, 384]`. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste supervisado.

## Capacidades

- Extraccion de caracteristicas de imagen hiperespectral: genera mapas de caracteristicas espaciales y un vector global (token de clase) util para tareas descendentes.
- Entrada de 202 bandas espectrales por pixel, correspondientes a la configuracion de EnMAP, mediante adaptador espectral.
- Aprendizaje autosupervisado con tres objetivos alternativos: contrastivo (MoCo-v2), auto-destilacion (DINO) y enmascaramiento reconstructivo (MAE).
- Interfaz de extraccion de capas intermedias (`get_intermediate_layers` con `reshape`, `norm` y `return_prefix_tokens`) en los ViT.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni razonamiento multi-paso.
- No dispone de ventana de contexto conversacional ni capacidades multilingues.
- No hay modo thinking, vision generativa, audio ni salida de texto.

## Casos de uso

- Clasificacion de cultivos y coberturas: se congela el backbone y se entrena una cabeza lineal o un MLP sobre los vectores de clase extraidos de parches EnMAP, aprovechando que las 202 bandas permiten separar firmas espectrales de vegetacion que el RGB no distingue.
- Deteccion de cambios multitemporales: comparar los mapas de caracteristicas de dos fechas sobre la misma zona para localizar zonas deforestadas, inundaciones o crecimiento urbano.
- Segmentacion semantica de escenas: usar los mapas `[1, 384, 32, 32]` de ViT-S como entrada a un decodificador ligero tipo U-Net para etiquetado por pixel.
- Analisis de calidad de agua y vegetacion: extraer indices derivados de bandas (clorofila, humedad, turbidez) sobre los descriptores aprendidos para monitorizacion ambiental.
- Preprocesamiento para busqueda y agrupamiento de imagenes: indexar grandes archivos de escenas EnMAP mediante embeddings y recuperar escenas visualmente o espectralmente similares.
- Deteccion de anomalias y cambio de uso del suelo: entrenar un clasificador binario o un detector de anomalias con muestras escasas, aprovechando la representacion generica preentrenada en 538 974 parches.
- Benchmarking academico de teledeteccion: servir de baseline reproducible (RN50, ViT-S con MoCo-v2, DINO y MAE) para comparar tecnicas descendentes en EnMAP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tamanos de backbone, parametros y tamanos de fichero de los pesos; no incluye cifras de MMLU, HumanEval, GSM8K ni de tareas de teledeteccion (por ejemplo, mIoU o exactitud de clasificacion).

## Requisitos de hardware

- VRAM estimada para inferencia: ViT-Tiny (6,0 M, 25 MB de pesos) cabe en cualquier GPU consumer; ViT-S (22,5 M, 90 MB) y RN50 (24,2 M, 97 MB) tambien; ViT-B (87,5 M, 350 MB) opera sin problemas en 8-12 GB; ViT-L (305,5 M, 1,22 GB) y ViT-H (633,7 M, 2,53 GB) requieren del orden de 4-8 GB para lotes pequenos de parches de 128 x 128.
- GPU recomendadas: RTX 4090 o RTX 3090 para ViT-L y ViT-H en inferencia interactiva; A100/H100 solo relevantes para entrenamiento o procesamiento masivo por lotes.
- Cabe en GPU consumer: si, todas las variantes caben en GPUs consumer de gama media-alta (8-24 GB); las variantes Tiny, S y RN50 incluso en GPUs de 6 GB.
- Opciones de despliegue: el modelo se carga con PyTorch puro y el repositorio de codigo, descargando los `.pth` con `huggingface_hub`. Dependencias: torch, torchvision, timm 1.0.14, numpy, rasterio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a vision).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectralEarth ViT-S (este) | 22,5 M | 202 bandas, 128x128 | MoCo-v2, DINO, MAE sobre 538 974 parches EnMAP | Apache 2.0 | Hugging Face y GitHub |
| SpectralEarth ViT-H (este) | 633,7 M | 202 bandas, 128x128 | MAE sobre 538 974 parches EnMAP | Apache 2.0 | Hugging Face y GitHub |
| Backbones RGB estandar (timm, ImageNet-1k) | 6-632 M | 3 canales RGB | Aprendizaje supervisado ImageNet-1k | Apache 2.0 o MIT segun variante | Hugging Face y timm |
| Alternativas hiperespectrales fundacionales para EnMAP | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros modelos fundacionales hiperespectrales no se puede completar con la informacion disponible; no se citan en la model card ni en la metadata.

## Limitaciones y advertencias

- Alucinacion: no aplica en el sentido de generacion de texto, pero un clasificador o segmentador entrenado sobre sus caracteristicas puede producir etiquetas erroneas con alta confianza; conviene validar con datos etiquetados de la zona objetivo.
- Dominio extremadamente especifico: las entradas deben ser parches de 202 bandas compatibles con EnMAP y normalizadas con `mu.npy` y `sigma.npy` del repositorio; sin esa normalizacion las caracteristicas pierden validez.
- Sesgos de dominio: el preentrenamiento se limita a 538 974 parches EnMAP; su rendimiento fuera de esa distribucion (otro sensor, otra resolucion, otras bandas) no esta documentado.
- No es un modelo generativo ni conversacional: no debe integrarse en pipelines de texto, agentes o tool calling.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, que permite uso comercial con atribucion y con las condiciones de la licencia; no hay restriccion adicional documentada.
- Limitaciones de idioma: no aplica, ya que no procesa texto.
- Repositorio con 0 descargas y 0 likes: el modelo tiene muy poca validacion de la comunidad en el momento de la consulta; conviene personalizar y validar las variantes por cuenta propia.
- La metadata no documenta el numero de tokens/parches por epoca, el regimen de entrenamiento ni metricas de calidad, lo que dificulta auditar el rendimiento esperado.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/aabnassim/spectral-earth)
- [Articulo en IEEE JSTARS 2025](https://doi.org/10.1109/JSTARS.2025.3581451)
- [Articulo en arXiv (2408.08447)](https://arxiv.org/abs/2408.08447)
- [Codigo en GitHub](https://github.com/AABNassim/spectral_earth)
- [Dataset EnMAP SpectralEarth en DLR](https://geoservice.dlr.de/web/datasets/enmap_spectralearth)
- [Pesos Spec. RN50 MoCo-v2](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_rn50/moco.pth)
- [Pesos Spec. RN50 DINO](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_rn50/dino.pth)
- [Pesos Spec. ViT-Tiny MAE](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_vit_tiny/mae.pth)
- [Pesos Spec. ViT-S MoCo-v2](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_vit_s/moco.pth)
- [Pesos Spec. ViT-S DINO](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_vit_s/dino.pth)
- [Pesos Spec. ViT-S MAE](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_vit_s/mae.pth)
- [Pesos Spec. ViT-B MAE](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_vit_b/mae.pth)
- [Pesos Spec. ViT-L MAE](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_vit_l/mae.pth)
- [Pesos Spec. ViT-H MAE](https://huggingface.co/aabnassim/spectral-earth/resolve/main/spec_vit_h/mae.pth)
