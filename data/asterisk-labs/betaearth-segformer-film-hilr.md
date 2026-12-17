# asterisk-labs/betaearth-segformer-film-hilr

## Resumen

betaearth-segformer-film-hilr es un modelo de extraccion de caracteristicas geoespaciales desarrollado por asterisk-labs que emula los embeddings de AlphaEarth Foundations (AEF) de Google DeepMind a partir de imagenes publicas de Sentinel-2, Sentinel-1 y COP-DEM. El modelo toma cuatro modalidades de entrada (S2 L1C de 9 canales, S2 L2A de 9 canales, S1 RTC de 2 canales y COP-DEM de 1 canal) junto con el dia del ano (DOY) y produce un embedding de 64 dimensiones por pixel, normalizado L2.

La arquitectura es un SegFormer-B2 de 104,8 millones de parametros con encoders congelados y adaptadores FiLM (Feature-wise Linear Modulation) entrenables, de los cuales solo unos 0,3 millones son ajustables. La variante "hilr" se inicializa desde el checkpoint sin FiLM y entrena FiLM, fusion y decoder con una tasa de aprendizaje alta. Alcanza una similitud coseno media de 0,896 frente a los embeddings reales de AEF en un conjunto de test de 6.250 celdas Major TOM.

Es relevante porque ofrece una alternativa abierta (CC-BY 4.0) para generar embeddings de observacion de la Tierra sin depender del modelo propietario de Google, con un coste computacional reducido al mantener congelado el encoder. El repo ocupa 0,4 GB y la libreria `betaearth` facilita la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 con encoders congelados y adaptadores FiLM |
| Parametros totales | 104,8 M |
| Parametros activos | No aplica (no es MoE); ~0,3 M entrenables |
| Longitud de contexto | No disponible (modelo de vision por pixel, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision geoespacial, sin texto) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | No disponible en la informacion proporcionada (libreria `betaearth`, repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo se basa en SegFormer-B2, un transformer jerarquico para segmentacion, adaptado aqui a extraccion de features por pixel. Los encoders estan congelados y se anaden capas FiLM para modular las features con informacion auxiliar (como el DOY). La fusion de las cuatro modalidades y el decoder se inicializan desde el checkpoint sin FiLM y se entrenan con una tasa de aprendizaje alta (variante "hilr"). Requiere las cuatro modalidades de entrada de forma obligatoria.

El entrenamiento se realiza sobre los datasets Major-TOM (Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings), destilando los embeddings de AEF. No se especifica el numero de tokens ni si hubo RLHF/DPO (no aplica a un modelo de vision). La innovacion principal es la destilacion de un modelo cerrado (AEF) usando solo sus embeddings publicos, con un ajuste muy ligero (~0,3 M parametros entrenables) que mantiene el rendimiento cerca del modelo completo.

## Capacidades

- Extraccion de embeddings geoespaciales de 64 dimensiones por pixel, normalizados L2, a partir de imagenes multiespectrales y SAR.
- Fusion de cuatro modalidades: Sentinel-2 L1C (9 bandas), Sentinel-2 L2A (9 bandas), Sentinel-1 RTC (2 bandas, VV/VH) y COP-DEM (1 banda de elevacion).
- Incorporacion de informacion temporal mediante el dia del ano (DOY).
- Emulacion de embeddings de AlphaEarth Foundations para tareas downstream (clasificacion de cobertura del suelo, probes lineales).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo de vision geoespacial).
- No dispone de modo "thinking", vision general ni audio.

## Casos de uso

- Clasificacion de cobertura del suelo (LULC): usar los embeddings como features para entrenar un probe lineal sobre IO-LULC; el modelo alcanza 0,835 de precision en linear-probe, adecuado para mapas de uso del suelo a escala regional.
- Monitorizacion de cambios: comparar embeddings de la misma zona en distintas fechas (via DOY) para detectar deforestacion, urbanizacion o cambios en cultivos.
- Segmentacion semantica downstream: alimentar los embeddings a un decoder ligero para tareas de segmentacion de edificios, carreteras o masas de agua.
- Analisis de riesgo de inundaciones: combinar DEM y SAR (Sentinel-1) para generar representaciones que capturen topografia y humedad del terreno.
- Agricultura de precision: usar embeddings multiespectrales y temporales para clasificar tipos de cultivo y estado fenologico a partir del DOY.
- Busqueda por similitud geoespacial: indexar embeddings de tiles para recuperar zonas con caracteristicas similares (por ejemplo, localizar areas con firma espectral de regadio).
- Deteccion de anomalias: comparar embeddings de un pixel con su distribucion historica para identificar perturbaciones (mineria ilegal, vertidos).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media a AEF | 0,896 (std 0,073) |
| Precision LULC linear-probe | 0,835 |
| Precision X-probe | 0,787 |
| Parametros entrenables / totales | ~0,3 M / 104,8 M |

Similitud coseno por subconjunto de entrada (crop central 224x224, n = 6.197 tiles):

| Todas | Solo S2 | Solo S1 | Solo DEM | Sin tiempo (DOY=0) |
|---|---|---|---|---|
| 0,892 | 0,589 | 0,362 | 0,355 | 0,846 |

Los mismos probes sobre embeddings reales de AEF alcanzan 0,849 en LULC. El conjunto de test son 6.250 celdas Major TOM, con tiles completos predichos con solapamiento de 112 pixeles y vectores objetivo AEF todo-cero (1,2% de pixeles) excluidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 104,8 M de parametros en float32 (~0,4 GB de pesos) mas activaciones de tiles grandes, se estima un consumo moderado, pero no hay dato oficial.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer (RTX 3060/4090) y en A100/H100 para procesamiento por lotes.
- Cabe en GPU consumer: si, por el tamano del modelo (104,8 M parametros), aunque el procesamiento de tiles completos con solapamiento de 112 pixeles incrementa el uso de memoria.
- Opciones de despliegue: libreria `betaearth` (`pip install betaearth`), con `BetaEarth.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cos sim | LULC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| betaearth-segformer-film-hilr | 104,8 M (~0,3 M entrenables) | No aplica | 0,896 | 0,835 | CC-BY 4.0 | Hugging Face |
| betaearth-segformer-film-robust (flagship) | 104,8 M | No aplica | 0,886 | 0,831 | CC-BY 4.0 | Hugging Face |
| betaearth-segformer-film | 104,8 M (~0,3 M entrenables) | No aplica | 0,897 | 0,833 | CC-BY 4.0 | Hugging Face |
| betaearth-dinov3-vitl16 | 304 M (2,1 M entrenables) | No aplica | 0,879 | 0,837 | CC-BY 4.0 | Hugging Face |
| betaearth-rgb-only | 26,3 M | No aplica | 0,847 | 0,821 | CC-BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere las cuatro modalidades de entrada de forma obligatoria; no funciona con subconjuntos (solo S2 cae a 0,589 de similitud coseno, solo S1 a 0,362, solo DEM a 0,355).
- La similitud coseno depende fuertemente de la informacion temporal: sin DOY (DOY=0) baja a 0,846.
- Es un modelo de destilacion: emula los embeddings de AEF, no los reproduce exactamente (similitud 0,896, no 1,0); puede heredar sesgos del modelo profesor.
- No es un modelo generativo ni de texto; no soporta tool calling, agentes ni capacidades multilingues.
- Licencia CC-BY 4.0: permite uso comercial con atribucion; debe citarse tambien AlphaEarth Foundations (arXiv:2507.22291) y la atribucion de datos de Google/Google DeepMind.
- El modelo esta disenado para tiles con solapamiento de 112 pixeles; el uso sin ese solapamiento puede degradar la calidad de los embeddings.
- No hay informacion sobre cuantizacion, latencia ni requisitos de hardware oficiales; en produccion habra que validar el consumo de memoria con tiles grandes.
- El numero de descargas (9) y likes (0) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Repositorio GitHub: https://github.com/asterisk-labs/beta-earth
- Preprint: https://github.com/asterisk-labs/beta-earth/blob/main/docs/beta_earth_preprint.pdf
- Formatos de entrada: https://github.com/asterisk-labs/beta-earth#input-formats
- AlphaEarth Foundations (arXiv): https://arxiv.org/abs/2507.22291
- Variante flagship: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Variante reinit: https://huggingface.co/asterisk-labs/betaearth-segformer-film
- Variante from-scratch: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- Variante baseline: https://huggingface.co/asterisk-labs/betaearth-segformer
- Variante DINOv3 ViT-L/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Variante DINOv3 ViT-S/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Variante RGB-only: https://huggingface.co/asterisk-labs/betaearth-rgb-only
