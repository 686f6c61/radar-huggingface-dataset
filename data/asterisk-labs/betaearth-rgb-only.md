# asterisk-labs/betaearth-rgb-only

## Resumen

betaearth-rgb-only es un modelo de extraccion de caracteristicas geoespaciales desarrollado por asterisk-labs que emula los embeddings de AlphaEarth Foundations (AEF) de Google DeepMind utilizando unicamente las tres bandas RGB de Sentinel-2 (B02, B03 y B04). Forma parte de la familia BetaEarth, un conjunto de modelos de destilacion que aproximan los embeddings de AEF a partir de imagenes publicas de Sentinel-2, Sentinel-1 y COP-DEM, evitando la dependencia del modelo propietario de Google.

El modelo emplea un unico codificador MiT-B2 de 3 canales con modulacion FiLM (Feature-wise Linear Modulation) condicionada por el dia del ano (DOY). Con 26,3 millones de parametros totales y entrenables, produce embeddings L2-normalizados de dimension 64 por pixel. Se posiciona como la cota inferior de la familia BetaEarth: mide cuanto de la informacion semantica de AEF puede recuperarse solo con informacion visual RGB, sin bandas adicionales como infrarrojo cercano o radar.

Es relevante porque demuestra que un modelo pequeno (26,3 M de parametros, repo de 0,1 GB) puede alcanzar una similitud coseno media de 0,847 frente a los embeddings de AEF y una precision de 0,821 en una sonda lineal de cobertura del suelo (LULC), lo que lo hace viable para despliegues con recursos limitados en teledeteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiT-B2 (SegFormer) de 3 canales con FiLM |
| Parametros totales | 26,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por pixel) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo geoespacial, sin texto) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | libreria `betaearth` (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un codificador MiT-B2 (la columna vertebral de SegFormer) que procesa tres bandas de Sentinel-2 (B02, B03, B04) junto con el dia del ano (DOY) de la adquisicion. La condicion temporal se inyecta mediante modulacion FiLM, lo que permite al modelo adaptar sus representaciones a la estacionalidad de la escena. La salida es un tensor de forma (H, W, 64) en float32, normalizado en norma L2 por pixel.

El entrenamiento es de destilacion de modelos: el objetivo es aproximar los embeddings de AlphaEarth Foundations a partir de datos publicos. Los conjuntos de datos citados son Major-TOM/Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings. Todos los parametros (26,3 M) son entrenables, a diferencia de otras variantes de la familia que congelan el codificador y solo ajustan capas FiLM. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni el uso de RLHF/DPO, que no aplican a un modelo de extraccion de caracteristicas.

## Capacidades

- Extraccion de embeddings geoespaciales de 64 dimensiones por pixel a partir de imagenes RGB de Sentinel-2.
- Emulacion de los embeddings de AlphaEarth Foundations con una similitud coseno media de 0,847.
- Condicionamiento temporal mediante el dia del ano (DOY), que captura variaciones estacionales.
- Soporte de inferencia sobre teselas completas con solapamiento de 112 pixeles.
- Entrada flexible: acepta Sentinel-2 L1C (9 bandas uint16 DN, extrayendo B04/B03/B02) o L2A si no hay L1C.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision geoespacial.

## Casos de uso

- Clasificacion de cobertura del suelo: los embeddings alimentan una sonda lineal (LULC) que alcanza 0,821 de precision, util para mapas de uso del suelo a escala regional con solo imagenes RGB.
- Monitorizacion de cambios estacionales: el condicionamiento por DOY permite comparar embeddings de la misma zona en distintas epocas del ano para detectar cambios fenologicos o de cultivo.
- Sistemas de recuperacion de imagenes por similitud: los embeddings L2-normalizados permiten busqueda por similitud coseno entre teselas Sentinel-2, util en catalogos geoespaciales.
- Deteccion de cambios y alertas tempranas: comparando embeddings de una misma zona en fechas distintas se pueden identificar anomalias (deforestacion, inundaciones) sin entrenar un modelo especifico.
- Segmentacion y clasificacion aguas abajo: al ser un extractor de caracteristicas, se puede congelar y entrenar cabezas ligeras para tareas como deteccion de cultivos o superficies impermeables.
- Despliegue en entornos con recursos limitados: con 26,3 M de parametros y un repo de 0,1 GB, es adecuado para inferencia en GPU de consumo o incluso CPU para teselas pequenas.
- Generacion de features para modelos tabulares geoespaciales: los embeddings por pixel pueden agregarse por parcela o region y usarse como variables en modelos predictivos (rendimiento agricola, riesgo de incendio).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media con AEF | 0,847 (desviacion estandar 0,105) |
| Precision LULC (sonda lineal) | 0,821 |
| Precision X-probe | 0,787 |
| Parametros entrenables / totales | 26,3 M / 26,3 M |

Los resultados se evaluaron sobre un conjunto de test de 6.250 celdas Major TOM, con teselas completas predichas con solapamiento de 112 pixeles y excluyendo vectores objetivo AEF todo-ceros (1,2 % de los pixeles de test). La sonda LULC se ajusto sobre IO-LULC con particion 70/30 por tesela completa y media de 5 semillas. La X-probe se ajusto sobre embeddings AEF reales y se aplico a los predichos. Las mismas sondas sobre embeddings AEF reales alcanzan 0,849.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el modelo (26,3 M de parametros, unos 105 MB de pesos), mas memoria para las teselas de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para teselas pequenas.
- Opciones de despliegue: la libreria oficial `betaearth` (`pip install betaearth`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Similitud coseno | LULC | Licencia |
|---|---|---|---|---|
| betaearth-segformer-film-robust | 104,8 M | 0,886 | 0,831 | CC-BY 4.0 |
| betaearth-segformer-film | ~0,3 M entrenables / 104,8 M | 0,897 | 0,833 | CC-BY 4.0 |
| betaearth-dinov3-vits16 | 1,8 M entrenables / 24 M | 0,868 | 0,832 | CC-BY 4.0 |
| betaearth-rgb-only | 26,3 M | 0,847 | 0,821 | CC-BY 4.0 |

betaearth-rgb-only es la variante con menor rendimiento de la familia BetaEarth, coherente con su diseno como cota inferior usando solo informacion RGB. Frente a betaearth-dinov3-vits16 (24 M de parametros, 0,868 de similitud), el rgb-only obtiene 0,847 con un tamano similar, lo que refleja la perdida de informacion al prescindir de bandas adicionales y del codificador DINOv3. Las variantes SegFormer con FiLM completo alcanzan 0,886-0,897, pero con 104,8 M de parametros.

## Limitaciones y advertencias

- Al usar solo las bandas RGB de Sentinel-2, el modelo no aprovecha informacion del infrarrojo cercano ni de Sentinel-1 (radar), lo que limita su capacidad en tareas que dependen de esas bandas (vegetacion, humedad, nubes).
- La similitud coseno con AEF (0,847) es la mas baja de la familia BetaEarth, con una desviacion estandar de 0,105 que indica variabilidad apreciable entre teselas.
- Riesgo de alucinacion no aplica directamente al ser un extractor de caracteristicas, pero los embeddings pueden reflejar sesgos de los datos de entrenamiento (Major-TOM) y de la distribucion geografica de las teselas.
- Licencia CC-BY 4.0: permite uso comercial con atribucion. Es obligatorio citar AlphaEarth Foundations (arXiv:2507.22291) y atribuir el dataset de embeddings a Google y Google DeepMind.
- No se dispone de informacion sobre cuantizacion, latencia ni throughput, lo que dificulta estimar costes de produccion sin pruebas propias.
- El modelo depende de la libreria `betaearth` y de formatos de entrada especificos (bandas y orden de Sentinel-2), lo que anade una capa de integracion frente a modelos estandar de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-rgb-only
- Repositorio GitHub: https://github.com/asterisk-labs/beta-earth
- Preprint (PDF): https://github.com/asterisk-labs/beta-earth/blob/main/docs/beta_earth_preprint.pdf
- Formatos de entrada: https://github.com/asterisk-labs/beta-earth#input-formats
- AlphaEarth Foundations (arXiv): https://arxiv.org/abs/2507.22291
- Variante flagship: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Variante DINOv3 ViT-S/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
