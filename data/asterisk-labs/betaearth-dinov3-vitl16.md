# asterisk-labs/betaearth-dinov3-vitl16

## Resumen

BetaEarth DINOv3 ViT-L/16 es un modelo de extraccion de caracteristicas geoespaciales desarrollado por asterisk-labs que emula los embeddings de AlphaEarth Foundations (AEF) de Google DeepMind a partir de imagenes publicas de Sentinel-2, Sentinel-1 y COP-DEM. El modelo toma seis primitivas espectrales de tres bandas (dos de Sentinel-2 en niveles L1C y L2A, una de Sentinel-1 y una del modelo digital de elevaciones COP-DEM) junto con el dia del ano (DOY) de la adquisicion, y produce un vector L2-normalizado de 64 dimensiones por pixel.

La arquitectura combina un backbone DINOv3 ViT-L/16 congelado (304M parametros) con una cabeza DPT, modulacion FiLM, fusion por conjuntos (SetFusion) y un decodificador entrenados (2,1M parametros entrenables). Forma parte de la familia BetaEarth, un conjunto de ocho variantes que buscan reproducir las representaciones de AEF sin depender del modelo propietario de Google, lo que permite a investigadores y desarrolladores generar embeddings satelitales con datos abiertos.

Su relevancia radica en que alcanza una similitud coseno media de 0,879 frente a los embeddings reales de AEF y una precision de 0,837 en la sonda lineal de cobertura y uso del suelo (LULC) sobre IO-LULC, la mas alta de las ocho variantes BetaEarth, con solo 2,1M de parametros entrenables sobre un backbone congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L/16 congelado + cabeza DPT, FiLM, SetFusion y decodificador entrenados |
| Parametros totales | 304M (2,1M entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por parche, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision geoespacial, sin capacidades linguisticas) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | pesos del repositorio en formato PyTorch; backbone DINOv3 cargado en tiempo de ejecucion via `torch.hub` o checkpoint local |

## Arquitectura y entrenamiento

El modelo parte de un backbone DINOv3 ViT-L/16 congelado, preentrenado por Meta sobre imagenes satelitales, al que se le anaden componentes entrenables: una cabeza DPT para reconstruccion densa, capas de modulacion FiLM para inyectar informacion condicional, un mecanismo SetFusion para combinar las distintas modalidades de entrada (S2 L1C, S2 L2A, S1 y DEM) y un decodificador que produce el embedding final de 64 dimensiones por pixel. Solo se entrenan 2,1M de parametros de los 304M totales, lo que reduce drasticamente el coste de entrenamiento y el riesgo de sobreajuste.

El entrenamiento se realizo sobre el conjunto de datos Major-TOM (Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings) y la tarea de destilacion consiste en aproximar los embeddings de AlphaEarth Foundations. La evaluacion se llevo a cabo sobre 6.250 celdas de Major TOM con tiles completos predichos con solapamiento de 112 pixeles, excluyendo los pixeles con vectores objetivo AEF todo-ceros (1,2% de los pixeles de test). El modelo tambien incorpora el dia del ano (DOY) como variable temporal, lo que permite capturar estacionalidad en las observaciones.

## Capacidades

- Extraccion de embeddings geoespaciales densos de 64 dimensiones por pixel, L2-normalizados, a partir de imagenes multiespectrales y radar.
- Fusion multimodal de Sentinel-2 (L1C y L2A, 9 bandas cada uno), Sentinel-1 (VV y VH) y COP-DEM (elevacion en metros).
- Condicionamiento temporal mediante el dia del ano (DOY) de la adquisicion de Sentinel-2.
- Emulacion de los embeddings de AlphaEarth Foundations con similitud coseno media de 0,879.
- Soporte para tiles completos con solapamiento de 112 pixeles, lo que permite procesar escenas grandes de forma consistente.
- Capacidad de funcionar con subconjuntos de modalidades: la similitud coseno es de 0,848 con solo S2, 0,617 con solo S1 y 0,488 con solo DEM.
- No dispone de capacidades de generacion de texto, codigo, razonamiento linguistico, tool calling ni agentes.

## Casos de uso

- Clasificacion de cobertura y uso del suelo (LULC): los embeddings generados alcanzan una precision de 0,837 en una sonda lineal entrenada sobre IO-LULC, lo que permite clasificar tiles satelitales en categorias de uso del suelo con un modelo ligero aguas abajo.
- Monitorizacion de cambios en la superficie terrestre: al generar embeddings comparables entre distintas fechas de adquisicion, se pueden detectar cambios mediante la distancia coseno entre embeddings de la misma zona en momentos distintos.
- Segmentacion y deteccion de cultivos: la combinacion de bandas de Sentinel-2 con la informacion temporal (DOY) y el DEM permite distinguir tipos de cultivo y estados fenologicos en parcelas agricolas.
- Analisis de zonas urbanas y expansion urbana: los embeddings capturan informacion espectral y estructural que puede alimentar modelos de deteccion de edificaciones y cambios en el tejido urbano.
- Procesamiento de grandes volumenes de imagenes satelitales en pipelines de teledeteccion: al ser un modelo de extraccion de caracteristicas con backbone congelado, se puede desplegar en pipelines de inferencia por lotes sobre tiles de Major TOM.
- Investigacion en representaciones geoespaciales: sirve como alternativa open source para reproducir experimentos que requieran embeddings similares a los de AEF sin depender del modelo propietario de Google.
- Aplicaciones de gestion forestal y seguimiento de la vegetacion: la combinacion de Sentinel-2, Sentinel-1 y DEM permite estimar variables de estructura forestal y biomasa a partir de los embeddings.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media a AEF | 0,879 (desviacion estandar 0,081) |
| Precision LULC (sonda lineal) | 0,837 |
| Precision X-probe | 0,763 |
| Parametros entrenables / totales | 2,1M / 304M |
| Similitud coseno (todas las modalidades) | 0,874 |
| Similitud coseno (solo S2) | 0,848 |
| Similitud coseno (solo S1) | 0,617 |
| Similitud coseno (solo DEM) | 0,488 |
| Similitud coseno (sin tiempo, DOY=0) | 0,699 |

Las sondas sobre embeddings reales de AEF alcanzan 0,849 en LULC, frente al 0,837 del modelo. El conjunto de test comprende 6.250 celdas de Major TOM con tiles completos predichos con solapamiento de 112 pixeles, excluyendo los pixeles con vectores objetivo AEF todo-ceros (1,2% del total). La sonda LULC se entreno sobre IO-LULC con particion 70/30 por tile completo y media de 5 semillas. La X-probe se entreno sobre embeddings reales de AEF y se aplico a los embeddings predichos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el backbone ViT-L/16 de 304M parametros en precision float32 requiere aproximadamente 1,2 GB solo para pesos, mas memoria para activaciones que depende del tamano del tile.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del backbone (304M parametros) es compatible con GPU de consumo como RTX 4090 o RTX 3090, asi como con A100 o H100 para procesamiento por lotes.
- Cabe en GPU de consumo: si, previsiblemente en GPU con 8 GB o mas de VRAM, aunque no se especifica en la documentacion.
- Opciones de despliegue: la libreria `betaearth` (`pip install betaearth`) con carga del backbone DINOv3 via `torch.hub` o checkpoint local; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros entrenables | Similitud coseno | LULC | Licencia |
|---|---|---|---|---|---|
| betaearth-dinov3-vitl16 | 304M | 2,1M | 0,879 | 0,837 | CC-BY 4.0 |
| betaearth-segformer-film-robust | 104,8M | 104,8M | 0,886 | 0,831 | CC-BY 4.0 |
| betaearth-segformer-film | 104,8M | ~0,3M | 0,897 | 0,833 | CC-BY 4.0 |
| betaearth-dinov3-vits16 | 24M | 1,8M | 0,868 | 0,832 | CC-BY 4.0 |
| betaearth-rgb-only | 26,3M | 26,3M | 0,847 | 0,821 | CC-BY 4.0 |

Frente a las variantes SegFormer de la misma familia, betaearth-dinov3-vitl16 obtiene la mayor precision LULC (0,837) pero una similitud coseno ligeramente inferior (0,879 frente a 0,886-0,897). Frente a betaearth-dinov3-vits16, la variante ViT-L/16 mejora tanto la similitud coseno (0,879 frente a 0,868) como la precision LULC (0,837 frente a 0,832) a costa de un backbone mucho mayor (304M frente a 24M). Frente a betaearth-rgb-only, la variante ViT-L/16 mejora en ambas metricas.

## Limitaciones y advertencias

- El modelo depende de un backbone DINOv3 cargado en tiempo de ejecucion via `torch.hub` o checkpoint local; el repositorio de Hugging Face solo contiene los 2,1M de parametros entrenables, no los pesos completos.
- La similitud coseno con AEF cae notablemente cuando se usan subconjuntos de modalidades: 0,617 con solo Sentinel-1 y 0,488 con solo DEM, frente a 0,874 con todas las modalidades.
- La ausencia de informacion temporal (DOY=0) reduce la similitud coseno a 0,699, lo que indica que el condicionamiento temporal es relevante para el rendimiento.
- La precision LULC (0,837) es ligeramente inferior a la obtenida con embeddings reales de AEF (0,849), por lo que existe una brecha de emulacion.
- No se dispone de informacion sobre sesgos, alucinaciones ni limitaciones idiomaticas, ya que el modelo no procesa texto ni lenguaje natural.
- La licencia CC-BY 4.0 permite uso comercial con atribucion; es necesario citar tanto BetaEarth como AlphaEarth Foundations (arXiv:2507.22291) y atribuir el dataset de embeddings a Google y Google DeepMind.
- No se han publicado datos sobre cuantizacion, latencia ni throughput, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Repositorio GitHub: https://github.com/asterisk-labs/beta-earth
- Preprint: https://github.com/asterisk-labs/beta-earth/blob/main/docs/beta_earth_preprint.pdf
- Formatos de entrada y orden de bandas: https://github.com/asterisk-labs/beta-earth#input-formats
- AlphaEarth Foundations (arXiv): https://arxiv.org/abs/2507.22291
- Variante betaearth-segformer-film-robust: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Variante betaearth-segformer-film: https://huggingface.co/asterisk-labs/betaearth-segformer-film
- Variante betaearth-segformer-film-hilr: https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Variante betaearth-segformer-film-scratch: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- Variante betaearth-segformer: https://huggingface.co/asterisk-labs/betaearth-segformer
- Variante betaearth-dinov3-vits16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Variante betaearth-rgb-only: https://huggingface.co/asterisk-labs/betaearth-rgb-only
- DINOv3 (facebookresearch): https://github.com/facebookresearch/dinov3
