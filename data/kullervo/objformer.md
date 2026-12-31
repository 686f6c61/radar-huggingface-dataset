# Kullervo/ObjFormer

## Resumen

ObjFormer es un conjunto de redes neuronales para deteccion de cambios de cobertura del suelo que compara un mapa de OpenStreetMap (OSM) con una imagen optica de alta resolucion de la misma zona y determina donde ha cambiado la cobertura y de que clase a que clase. Lo desarrollan Hongruixuan Chen, Cuiling Lan, Jian Song, Clifford Broni-Bediako, Junshi Xia y Naoto Yokoya, y se publico en IEEE Transactions on Geoscience and Remote Sensing en 2024 (arXiv:2310.02674).

La aportacion tecnica es un transformer guiado por objetos: los tokens de atencion son las instancias vectoriales del mapa OSM y los objetos segmentados de la imagen, en lugar de una rejilla de parches. El repositorio incluye dos variantes entrenadas sobre el conjunto OpenMapCD: `objformer-bcd.pt` (deteccion binaria de cambios, 26,63 M de parametros) y `objformer-scd.pt` (deteccion semantica de cambios, 27,72 M de parametros), junto con varias lineas base de comparacion (FC-EF, FC-Siam-conc, FC-Siam-diff, SiamCRNN, HRSCD-S1/S3/S4).

Es relevante porque aborda un problema de teledeteccion con datos abiertos: actualizar cartografia de cobertura del suelo a partir de OSM y de imagenes opticas de 0,25 a 0,5 m de resolucion, sin necesidad de etiquetas manuales nuevas. El modelo es pequeno (menos de 30 M de parametros), se distribuye con licencia Apache-2.0 y se puede ejecutar en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer guiado por objetos (object-guided transformer) con encoder inicializado con pesos ImageNet de PVTv2 |
| Parametros totales | 26,63 M (variante BCD); 27,72 M (variante SCD) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `.pt` de PyTorch) |
| Idiomas soportados | no aplica (modelo de imagen-segmentacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

ObjFormer es un transformer que opera sobre dos modalidades emparejadas: un mapa vectorial de OpenStreetMap renderizado en estilo estandar y una imagen optica RGB de la misma zona, con el mismo tamano en pixeles y una resolucion de aproximadamente 0,25 a 0,5 m. En lugar de tokenizar la imagen en una rejilla fija de parches, el modelo construye tokens a partir de las instancias del mapa OSM y de los objetos detectados en la imagen, de modo que la atencion se realiza entre entidades semanticas. Esta es la innovacion principal descrita en el articulo.

Todas las redes del repositorio se entrenaron sobre el conjunto de entrenamiento de OpenMapCD con `seed=0`. Los encoders se inicializaron con pesos de ImageNet: ObjFormer usa los de PVTv2 (Apache-2.0) y SiamCRNN usa un ResNet-34 de torchvision (BSD-3-Clause), ambos obtenidos de timm. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de segmentacion).

## Capacidades

- Deteccion binaria de cambios (BCD): indica donde ha cambiado la cobertura del suelo entre el mapa OSM y la imagen optica.
- Deteccion semantica de cambios (SCD): indica de que clase a que clase se ha producido el cambio.
- Segmentacion de imagen (pipeline `image-segmentation`) con clases de cobertura del suelo.
- Procesamiento de pares mapa-imagen alineados espacialmente (mismo encuadre y resolucion).
- Inferencia mediante CLI (`python -m objformer run objformer-scd map.png image.png`) y API de Python (`objformer.load`, `objformer.detect`).
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Actualizacion de cartografia de cobertura del suelo: comparar un extracto de OSM con una imagen satelital reciente para localizar zonas donde la cobertura ha cambiado y generar alertas de actualizacion cartografica.
- Monitorizacion de expansion urbana: usar `objformer-scd` sobre pares OSM-imagen de zonas periurbanas para identificar transiciones de suelo agricola o vegetacion a suelo construido.
- Control de cambios en infraestructuras: detectar nuevas edificaciones, carreteras o zonas industriales comparando el mapa OSM con imagenes de 0,25-0,5 m de resolucion.
- Validacion de calidad de datos OSM: localizar discrepancias entre el mapa y la realidad observada para priorizar ediciones en la comunidad de OpenStreetMap.
- Seguimiento medioambiental: identificar perdida de masa forestal o cambios en cuerpos de agua con la variante semantica de cambios.
- Analisis de series temporales con actualizacion periodica: ejecutar el modelo sobre pares consecutivos mapa-imagen para construir historicos de cambios de cobertura en una region.
- Integracion en pipelines de teledeteccion: el modelo es pequeno (menos de 30 M de parametros) y se puede invocar desde Python en flujos automatizados de procesamiento de imagenes.

## Benchmarks y rendimiento

Resultados de los ficheros publicados evaluados sobre el conjunto de test de OpenMapCD.

Deteccion binaria de cambios:

| Red | Parametros (M) | Recall | Precision | OA | F1 | KC |
|---|---:|---:|---:|---:|---:|---:|
| ObjFormer (`objformer-bcd.pt`) | 26,63 | 0,8733 | 0,8626 | 0,8902 | 0,8679 | 0,7739 |
| FC-EF | 1,35 | 0,7755 | 0,6852 | 0,7601 | 0,7276 | 0,5147 |
| FC-Siam-conc | 2,03 | 0,7179 | 0,7712 | 0,7955 | 0,7436 | 0,5739 |
| FC-Siam-diff | 1,83 | 0,7636 | 0,7805 | 0,8136 | 0,7719 | 0,6144 |
| SiamCRNN | 49,80 | 0,8577 | 0,8504 | 0,8789 | 0,8541 | 0,7506 |

Deteccion semantica de cambios:

| Red | Parametros (M) | clfOA | clfKC | cdKC | trOA | trKC |
|---|---:|---:|---:|---:|---:|---:|
| ObjFormer (`objformer-scd.pt`) | 27,72 | 0,8347 | 0,7822 | 0,7905 | 0,8340 | 0,7747 |
| HRSCD-S1 | 4,99 | 0,7560 | 0,6800 | 0,7203 | 0,7560 | 0,6792 |
| HRSCD-S3 | 9,98 | 0,7560 | 0,6800 | 0,6862 | 0,7650 | 0,6716 |
| HRSCD-S4 | 15,18 | 0,7604 | 0,6851 | 0,7396 | 0,7823 | 0,6998 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano (menos de 30 M de parametros y repo de 0,9 GB) es previsible que quepa con holgura en GPU de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el bajo numero de parametros, pero sin datos oficiales de VRAM.
- Opciones de despliegue: inferencia mediante el paquete Python del repositorio oficial (`pip install -e .` y `python -m objformer`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Tarea | F1 BCD | clfOA SCD | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| ObjFormer | 26,63 / 27,72 | BCD y SCD | 0,8679 | 0,8347 | Apache-2.0 | Hugging Face + GitHub |
| SiamCRNN | 49,80 | BCD | 0,8541 | no aplica | no disponible | incluido en el repo ObjFormer |
| FC-Siam-diff | 1,83 | BCD | 0,7719 | no aplica | no disponible | incluido en el repo ObjFormer |
| HRSCD-S4 | 15,18 | SCD | no aplica | 0,7604 | no disponible | incluido en el repo ObjFormer |

ObjFormer supera a las lineas base en ambas tareas con un numero de parametros intermedio: es mas grande que FC-EF, FC-Siam-conc y FC-Siam-diff, pero aproximadamente la mitad que SiamCRNN, y obtiene mejores metricas que todas ellas.

## Limitaciones y advertencias

- Requiere que el mapa sea de OpenStreetMap en estilo estandar y que la imagen sea RGB de la misma zona, mismo tamano en pixeles y resolucion de aproximadamente 0,25 a 0,5 m; fuera de esas condiciones el rendimiento no esta garantizado.
- No se han publicado datos sobre sesgos, robustez frente a condiciones atmosfericas, estaciones del ano o calidad de la imagen.
- Riesgo de alucinacion o falsos positivos/negativos en la deteccion de cambios: los valores de precision y recall publicados (0,8626 y 0,8733 en BCD) implican errores residuales que deben tenerse en cuenta en produccion.
- La licencia Apache-2.0 permite uso comercial, pero los mapas de OpenStreetMap estan sujetos a su propia licencia (© OpenStreetMap contributors) y los pesos iniciales de PVTv2 son Apache-2.0 y los de ResNet-34 de torchvision BSD-3-Clause.
- Los resultados publicados corresponden a una unica semilla (`seed=0`); la pagina de benchmarks del repositorio indica que existen medias de varias ejecuciones, pero no se incluyen en la informacion disponible.
- No hay informacion sobre idiomas, cuantizacion ni despliegue en servidores de inferencia de texto, dado que es un modelo de vision.

## Enlaces

- Hugging Face: https://huggingface.co/Kullervo/ObjFormer
- Codigo: https://github.com/ChenHongruixuan/ObjFormer
- Articulo (DOI): https://doi.org/10.1109/TGRS.2024.3410389
- arXiv: https://arxiv.org/abs/2310.02674
- Dataset OpenMapCD: https://zenodo.org/records/14028095
- Pagina de benchmarks: https://github.com/ChenHongruixuan/ObjFormer/blob/master/docs/benchmark.md
- PVTv2 (encoder): https://github.com/whai362/PVT
- torchvision (encoder de SiamCRNN): https://github.com/pytorch/vision
- timm: https://github.com/huggingface/pytorch-image-models
- OpenStreetMap copyright: https://www.openstreetmap.org/copyright
