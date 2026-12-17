# asterisk-labs/betaearth-segformer-film

## Resumen

betaearth-segformer-film es un modelo de extraccion de caracteristicas geoespaciales desarrollado por asterisk-labs que emula los embeddings de AlphaEarth Foundations (AEF) de Google DeepMind a partir de imagenes publicas de Sentinel-2, Sentinel-1 y COP-DEM. Forma parte del proyecto BetaEarth, cuyo objetivo es ofrecer una alternativa abierta a los embeddings cerrados de AEF para teledeteccion y observacion de la Tierra.

El modelo se basa en SegFormer-B2 (104,8 millones de parametros totales) con encoders por modalidad congelados procedentes del checkpoint sin FiLM; las capas FiLM, la fusion y el decoder se reinicializaron y entrenaron, dejando solo unos 0,3 millones de parametros entrenables. Produce embeddings de 64 dimensiones por pixel, normalizados en L2, a partir de cuatro modalidades de entrada (S2 L1C, S2 L2A, S1 RTC y COP-DEM) mas el dia del ano (DOY).

Su relevancia radica en que alcanza una similitud coseno media de 0,897 frente a los embeddings reales de AEF en un conjunto de test de 6.250 celdas Major TOM, el valor mas alto de la familia BetaEarth cuando las cuatro modalidades estan disponibles, con una licencia permisiva CC-BY 4.0 y un tamano de repositorio de solo 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 con encoders por modalidad congelados y capas FiLM |
| Parametros totales | 104,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo geoespacial, sin capacidades linguisticas) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | no disponible (libreria `betaearth`, repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un SegFormer-B2 adaptado a fusion multimodal. Los encoders por modalidad se heredan congelados del checkpoint sin FiLM, mientras que las capas FiLM (Feature-wise Linear Modulation), el modulo de fusion y el decoder se reinicializaron y se entrenaron desde cero. El resultado es un modelo con aproximadamente 0,3 M de parametros entrenables sobre 104,8 M totales, lo que reduce drasticamente el coste de entrenamiento y el riesgo de sobreajuste en la adaptacion.

Las entradas son S2 L1C (9 canales), S2 L2A (9 canales), S1 RTC (2 canales), COP-DEM (1 canal) y el dia del ano (DOY). La salida es un tensor (H, W, 64) en float32 normalizado en L2 por pixel. El entrenamiento se realizo sobre los datasets Major-TOM Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings, con destilacion hacia los embeddings de AEF como objetivo. En el conjunto de test se excluyeron los vectores objetivo de AEF todo-ceros (1,2 % de los pixeles). No se dispone de informacion sobre el numero exacto de tokens o muestras de entrenamiento ni sobre el uso de tecnicas de RLHF/DPO (no aplicables en un modelo de vision).

## Capacidades

- Extraccion de embeddings geoespaciales de 64 dimensiones por pixel, normalizados en L2.
- Fusion multimodal de cuatro fuentes: Sentinel-2 L1C, Sentinel-2 L2A, Sentinel-1 RTC y COP-DEM.
- Incorporacion de informacion temporal mediante el dia del ano (DOY).
- Emulacion de los embeddings de AlphaEarth Foundations (similitud coseno media de 0,897 en el conjunto de test).
- Soporte de inferencia sobre teselas completas con solapamiento de 112 pixeles.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No dispone de capacidades multilingues ni de vision general (solo imagenes satelitales en los formatos especificados).

## Casos de uso

- Cartografia de cobertura y uso del suelo (LULC): los embeddings generados alcanzan una precision de 0,833 en una sonda lineal entrenada sobre IO-LULC, lo que permite clasificar coberturas terrestres sin necesidad de acceder a los embeddings cerrados de AEF.
- Monitorizacion ambiental y agricola: al combinar Sentinel-2 optico con Sentinel-1 radar y DEM, el modelo genera representaciones robustas frente a nubosidad, utiles para seguimiento de cultivos y cambios de vegetacion a lo largo del ano gracias al parametro DOY.
- Deteccion de cambios y analisis multitemporal: la inclusion del dia del ano permite comparar embeddings de la misma zona en distintas fechas, facilitando la identificacion de deforestacion, urbanizacion o cambios en masas de agua.
- Investigacion academica en teledeteccion: el modelo sirve como sustituto abierto de AEF para reproducir experimentos y publicar resultados sin depender de un servicio propietario.
- Construccion de indices y busquedas por similitud: los embeddings L2-normalizados permiten recuperacion por similitud coseno entre pixeles o teselas, util para buscar zonas con caracteristicas similares en grandes archivos de imagenes.
- Alimentacion de modelos aguas abajo: los embeddings de 64 dimensiones pueden usarse como entrada de clasificadores, segmentadores o modelos de regresion entrenados con menos datos que si se usaran las bandas crudas.
- Analisis de zonas con nubosidad persistente: la combinacion de S1 (radar) con S2 y DEM permite obtener representaciones utiles incluso cuando la componente optica es deficiente, aunque con menor similitud frente a AEF (0,404 con S1 solo).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media frente a AEF | 0,897 (desviacion estandar 0,072) |
| Precision LULC (sonda lineal) | 0,833 |
| Precision X-probe | 0,767 |
| Parametros entrenables / totales | ~0,3 M / 104,8 M |

Similitud coseno por subconjunto de entrada (recorte central 224x224, n = 6.197 teselas):

| Todas | Solo S2 | Solo S1 | Solo DEM | Sin tiempo (DOY=0) |
|---|---|---|---|---|
| 0,893 | 0,649 | 0,404 | 0,356 | 0,841 |

Como referencia, las mismas sondas aplicadas a los embeddings reales de AEF alcanzan 0,849 en LULC.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,4 GB y el modelo tiene 104,8 M de parametros, por lo que la inferencia en float32 requiere aproximadamente 0,4-0,5 GB de VRAM, mas el espacio para las teselas de entrada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4060 o superiores, asi como en A100, H100 o T4 para procesamiento por lotes.
- Cabe en GPU de consumo sin problemas gracias a su tamano reducido.
- Opciones de despliegue: la libreria oficial `betaearth` (`pip install betaearth`) con `BetaEarth.from_pretrained`. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (entrenables / totales) | Similitud coseno | LULC | Licencia |
|---|---|---|---|---|
| betaearth-segformer-film (este) | ~0,3 M / 104,8 M | 0,897 | 0,833 | CC-BY 4.0 |
| betaearth-segformer-film-robust | 104,8 M / 104,8 M | 0,886 | 0,831 | CC-BY 4.0 |
| betaearth-segformer-film-hilr | ~0,3 M / 104,8 M | 0,896 | 0,835 | CC-BY 4.0 |
| betaearth-segformer | 104,8 M / 104,8 M | 0,889 | 0,836 | CC-BY 4.0 |
| betaearth-dinov3-vitl16 | 2,1 M / 304 M | 0,879 | 0,837 | CC-BY 4.0 |
| betaearth-dinov3-vits16 | 1,8 M / 24 M | 0,868 | 0,832 | CC-BY 4.0 |
| betaearth-rgb-only | 26,3 M / 26,3 M | 0,847 | 0,821 | CC-BY 4.0 |

El modelo destaca por obtener la mayor similitud coseno de la familia (0,897) con solo ~0,3 M de parametros entrenables, aunque su precision LULC (0,833) es ligeramente inferior a la de variantes como betaearth-segformer (0,836) o betaearth-dinov3-vitl16 (0,837). Frente a AEF, el modelo original de Google DeepMind es cerrado y no ofrece pesos publicos, por lo que no se puede comparar directamente en parametros ni licencia.

## Limitaciones y advertencias

- El modelo emula los embeddings de AEF, no los reproduce: la similitud coseno media es 0,897, con una desviacion estandar de 0,072, lo que implica variabilidad entre teselas.
- El rendimiento cae notablemente cuando faltan modalidades: con solo S2 la similitud baja a 0,649, con solo S1 a 0,404 y con solo DEM a 0,356.
- Sin informacion temporal (DOY=0) la similitud se reduce a 0,841, por lo que se recomienda proporcionar siempre el dia del ano.
- Se excluyeron del conjunto de test los vectores objetivo de AEF todo-ceros (1,2 % de los pixeles), por lo que el comportamiento en esas regiones no esta caracterizado.
- La licencia CC-BY 4.0 exige atribucion; si se usan los embeddings, debe citarse tambien AlphaEarth Foundations (arXiv:2507.22291) y la atribucion de datos de entrenamiento de Google y Google DeepMind.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion (no aplicables a un modelo de extraccion de caracteristicas) ni sobre el comportamiento en regiones geograficas no representadas en Major-TOM.
- El modelo no es un generador de texto ni un asistente conversacional; no debe esperarse soporte de instrucciones en lenguaje natural.
- La libreria `betaearth` es especifica del proyecto; la integracion con frameworks estandar de vision no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-segformer-film
- Repositorio GitHub: https://github.com/asterisk-labs/beta-earth
- Preprint (PDF): https://github.com/asterisk-labs/beta-earth/blob/main/docs/beta_earth_preprint.pdf
- Formatos de entrada y orden de bandas: https://github.com/asterisk-labs/beta-earth#input-formats
- Paper AlphaEarth Foundations: https://arxiv.org/abs/2507.22291
- Variante robust: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Variante hilr: https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Variante scratch: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- Variante sin FiLM: https://huggingface.co/asterisk-labs/betaearth-segformer
- Variante DINOv3 ViT-L/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Variante DINOv3 ViT-S/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Variante RGB-only: https://huggingface.co/asterisk-labs/betaearth-rgb-only
