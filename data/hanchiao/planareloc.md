# Hanchiao/PlanaReLoc

## Resumen

PlanaReLoc es un modelo de vision por computador para relocalizacion de camara (camera relocalization) en mapas 3D no texturizados compuestos por primitivas planares. Desarrollado por Hanqiao Ye, Yuzhou Liu, Yangdong Liu y Shuhan Shen (grupo 3DV-CASIA), estima la pose de seis grados de libertad (6-DoF) de una consulta RGB recuperando primitivas planares de la imagen, emparejandolas con las del mapa mediante matching estructural basado en regiones y resolviendo la pose a partir de las correspondencias resultantes. Incluye un paso opcional de refinamiento que alinea la geometria de la consulta con la profundidad renderizada desde el mapa.

El modelo cuenta con 15.982.492 parametros propios (denominado 16M) y requiere descargar por separado el backbone MoGe (`moge-2-vitl-normal.pt`) para la inferencia. Se publica junto al dataset `Hanchiao/PlanaReLoc` y al articulo arXiv 2603.20818, con aceptacion en CVPR 2026 segun la cita del autor. Es relevante porque aborda la relocalizacion en escenas con poca textura, donde los enfoques basados en descriptores visuales clasicos tienen dificultades, y lo hace sin necesidad de mapas texturizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de vision para relocalizacion; usa backbone MoGe-2 ViT-L normal como dependencia externa) |
| Parametros totales | 15.982.492 (16M, solo parametros propios de PlanaReLoc) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | No disponible |
| Formato de pesos | `.pth` (PyTorch); checkpoint principal `PlanaReLoc_16M.pth` y backbone `moge-2-vitl-normal.pt` |

## Arquitectura y entrenamiento

PlanaReLoc opera en dos fases principales: recuperacion de primitivas planares a partir de la consulta RGB y matching estructural basado en regiones contra las primitivas del mapa 3D, seguido de la estimacion de la pose 6-DoF a partir de las correspondencias. El backbone de extraccion geometrica es MoGe-2 ViT-L en su variante normal, descargado de forma independiente desde `Ruicheng/moge-2-vitl-normal`. Existe un paso opcional de refinamiento de pose que alinea la geometria de la consulta con la profundidad renderizada desde el mapa.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset de entrenamiento ni el uso de tecnicas de ajuste fino especificas. El dataset asociado se publica en `Hanchiao/PlanaReLoc`. La innovacion destacable es el uso de primitivas planares como representacion del mapa, lo que permite relocalizar en entornos sin textura donde los metodos basados en keypoints o descriptores densos fallan.

## Capacidades

- Estimacion de pose de camara 6-DoF (traslacion y rotacion) a partir de una imagen RGB de consulta.
- Relocalizacion en mapas 3D no texturizados representados como primitivas planares.
- Recuperacion de primitivas planares de la imagen de consulta.
- Matching estructural basado en regiones entre primitivas de la consulta y del mapa.
- Refinamiento opcional de la pose mediante alineacion con profundidad renderizada desde el mapa.
- Evaluacion sobre los conjuntos ScanNetV2 y 12-Scenes.
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes ni procesamiento de lenguaje natural.

## Casos de uso

- Realidad aumentada en interiores: el modelo permite anclar contenido virtual a una escena conocida estimando la pose 6-DoF de la camara a partir de una unica imagen RGB, lo que es util en habitaciones con paredes lisas y poca textura donde los metodos basados en descriptores visuales tienen problemas.
- Navegacion y localizacion de robots en interiores: un robot equipado con camara RGB puede relocalizarse frente a un mapa 3D de primitivas planares preconstruido, usando la pose estimada como correccion del sistema de odometria.
- Reconstruccion 3D incremental: al relocalizar nuevas vistas contra un mapa planar existente, el modelo permite registrar nuevas imagenes en el sistema de coordenadas del mapa y ampliar la reconstruccion.
- Inspeccion y mantenimiento de instalaciones: en entornos industriales con superficies planas y escasa textura (pasillos, salas tecnicas), el modelo permite localizar la camara respecto a un modelo 3D del edificio para superponer informacion de inspeccion.
- Escaneo movil y fotogrametria: integrado en un pipeline de captura con movil o camara portatil, permite estimar la pose de cada captura frente a un mapa planar previo y validar la cobertura del escaneo.
- Evaluacion y benchmarking de relocalizacion: el modelo y sus resultados publicados en ScanNetV2 y 12-Scenes sirven como linea base para comparar metodos de relocalizacion en mapas no texturizados.

## Benchmarks y rendimiento

Resultados publicados por el autor con la estimacion inicial de pose y el refinamiento desactivado. El exito requiere cumplir simultaneamente los umbrales de traslacion y rotacion.

| Split de test | Consultas | Error mediano de traslacion | Error mediano de rotacion | Exito a 0,2 m / 10° | Exito a 0,5 m / 15° |
|---|---:|---:|---:|---:|---:|
| ScanNetV2 (`scannetv2_test`) | 7.735 | 0,2431 m | 3,5669° | 40,47 % | 74,25 % |
| 12-Scenes (`s12scenes_test`) | 1.023 | 0,2422 m | 4,4439° | 39,69 % | 72,43 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos de relocalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint principal ocupa parte de un repositorio de 0,2 GB, pero la inferencia requiere ademas el backbone MoGe-2 ViT-L (`moge-2-vitl-normal.pt`), cuyo peso no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. Al emplear un backbone ViT-L, se espera que requiera una GPU con memoria suficiente para un transformer de vision de gran tamano, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante los scripts de evaluacion del repositorio de codigo en GitHub (`3dv-casia/PlanaReLoc`), con pesos en formato PyTorch `.pth`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Los modelos alternativos de relocalizacion de camara (basados en keypoints, descriptores densos o regresion directa de pose) no se detallan en la model card, por lo que no es posible establecer una comparativa con parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido.
- El modelo depende de una descarga separada del backbone MoGe-2 ViT-L, lo que anade una dependencia externa y requisitos de almacenamiento y computo no incluidos en el checkpoint principal.
- Los resultados publicados corresponden a la estimacion inicial sin refinamiento; el rendimiento con refinamiento no se detalla.
- El exito a umbrales estrictos (0,2 m / 10°) se situa en torno al 40 %, lo que limita su uso en aplicaciones que exijan precision subdecimetrica sin pasos adicionales.
- El modelo esta disenado para mapas de primitivas planares; su comportamiento en escenas con geometria no planar o muy dinamica no esta documentado.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion (no aplica a un modelo de vision) ni limitaciones de idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanchiao/PlanaReLoc
- Dataset en Hugging Face: https://huggingface.co/datasets/Hanchiao/PlanaReLoc
- Codigo en GitHub: https://github.com/3dv-casia/PlanaReLoc
- Articulo en arXiv: https://arxiv.org/abs/2603.20818
- Backbone MoGe-2 ViT-L normal: https://huggingface.co/Ruicheng/moge-2-vitl-normal
- Resultados ScanNetV2: https://huggingface.co/Hanchiao/PlanaReLoc/tree/main/eval-scannetv2_test
- Resultados 12-Scenes: https://huggingface.co/Hanchiao/PlanaReLoc/tree/main/eval-s12scenes_test
