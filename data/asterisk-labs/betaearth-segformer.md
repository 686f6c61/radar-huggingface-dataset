# asterisk-labs/betaearth-segformer

## Resumen

betaearth-segformer es un modelo de extraccion de caracteristicas para teledeteccion desarrollado por asterisk-labs. Forma parte de la familia BetaEarth, cuyo objetivo es emular los embeddings de AlphaEarth Foundations (AEF) de Google DeepMind a partir de imagenes publicas de Sentinel-2, Sentinel-1 y COP-DEM. El modelo resuelve el problema de dependencia de un servicio cerrado: permite generar embeddings geoespaciales por pixel localmente y sin coste, replicando la representacion de AEF con alta fidelidad.

Tecnicamente es un SegFormer-B2 con cuatro codificadores entrenables, uno por modalidad de entrada (S2 L1C, S2 L2A, S1 RTC y DEM), sin acondicionamiento temporal (no consume dia del ano). Cuenta con 104,8 millones de parametros, todos entrenables, y produce un embedding L2-normalizado de 64 dimensiones por pixel. En el conjunto de prueba de 6.250 celdas Major TOM alcanza una similitud coseno media de 0,889 frente a los embeddings reales de AEF y una precision de 0,836 en la sonda lineal de cobertura del suelo (LULC).

Su relevancia actual radica en que ofrece una alternativa abierta (CC-BY 4.0) a un modelo propietario, con un formato de salida compatible con las aplicaciones que ya consumen embeddings de AEF: clasificacion de cobertura, deteccion de cambios, segmentacion y analisis multitemporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 con cuatro codificadores por modalidad (sin FiLM ni condicionamiento temporal) |
| Parametros totales | 104,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; entrada por teselas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision geoespacial, sin salida de texto) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | no disponible (libreria `betaearth`, repositorio de 0,4 GB) |

Entradas y salidas declaradas:

| Elemento | Detalle |
|---|---|
| S2 L1C | 9 canales, uint16 DN, bandas [B02, B03, B04, B08, B05, B06, B07, B11, B12] |
| S2 L2A | 9 canales, uint16 DN, mismo orden de bandas |
| S1 RTC | 2 canales, float32 potencia lineal, [VV, VH] |
| COP-DEM | 1 canal, float32 en metros |
| Salida | (H, W, 64) float32, normalizado L2 por pixel |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SegFormer-B2 adaptada a un esquema de cuatro codificadores independientes y entrenables, uno por cada modalidad de entrada (Sentinel-2 L1C, Sentinel-2 L2A, Sentinel-1 RTC y COP-DEM). Esta variante concreta es la linea base "SF no FiLM": no incorpora modulacion FiLM ni recibe el dia del ano como variable de condicionamiento temporal, por lo que su comportamiento es invariante al instante de adquisicion.

El entrenamiento se realiza por destilacion de modelo: se supervisa la salida del modelo contra los embeddings publicos de AlphaEarth Foundations, de modo que el modelo aprende a reproducir la representacion de AEF sin acceso a sus pesos. Los datos de entrenamiento proceden de los conjuntos Major-TOM: Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings. La evaluacion se hizo sobre 6.250 celdas Major TOM, prediciendo teselas completas con solapamiento de 112 pixeles y excluyendo los vectores objetivo AEF todo-ceros (1,2 % de los pixeles de prueba). No se detalla en la informacion disponible el numero exacto de tokens o muestras de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de extraccion de caracteristicas).

## Capacidades

- Extraccion de embeddings geoespaciales por pixel de 64 dimensiones, normalizados L2, a partir de imagenes multiespectrales y radar.
- Fusion multimodal de Sentinel-2 (L1C y L2A), Sentinel-1 (VV/VH) y elevacion COP-DEM en una unica representacion.
- Emulacion de los embeddings de AlphaEarth Foundations, con similitud coseno media de 0,889 en el conjunto de prueba.
- Soporte de aplicaciones aguas abajo mediante sondas lineales: clasificacion de cobertura del suelo (LULC) con precision de 0,836 y sonda X-probe con 0,794.
- Procesamiento de teselas completas con solapamiento de 112 pixeles para evitar artefactos en los bordes.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo de feature extraction puro.
- No incorpora condicionamiento temporal (dia del ano), por lo que no modela explicitamente la estacionalidad.

## Casos de uso

- Clasificacion de cobertura del suelo a escala regional: los embeddings de 64 dimensiones sirven como entrada a una sonda lineal entrenada con etiquetas IO-LULC, alcanzando 0,836 de precision; el pipeline se ejecuta localmente sin depender de la API de AEF.
- Deteccion de cambios multitemporales: al generar embeddings por fecha y compararlos con similitud coseno, se pueden identificar cambios en vegetacion, urbanizacion o agua entre dos adquisiciones, siempre que se asuma la ausencia de condicionamiento temporal del modelo.
- Segmentacion semantica de imagenes de satelite: los mapas de caracteristicas por pixel se alimentan a cabezales de segmentacion para delimitar cultivos, masas forestales o superficies impermeables.
- Monitorizacion de cultivos y agricultura de precision: la combinacion de S2, S1 y DEM permite estimar estado vegetativo y humedad del suelo en parcelas, con la ventaja de usar datos publicos y gratuitos.
- Analisis de zonas afectadas por desastres: la fusion de radar Sentinel-1 (insensible a nubes) con optico Sentinel-2 y DEM facilita la deteccion de inundaciones o danos estructurales en escenarios de emergencia.
- Investigacion en teledeteccion y reproducibilidad: al ser un modelo abierto con licencia CC-BY 4.0, permite reproducir experimentos que antes dependian de embeddings propietarios de AEF, y comparar variantes de la familia BetaEarth.
- Generacion de features para modelos tabulares o de series temporales: los embeddings por pixel pueden agregarse por region o parcela para alimentar modelos predictivos de rendimiento agricola o riesgo de incendio.

## Benchmarks y rendimiento

Resultados de prueba declarados por el autor (6.250 celdas Major TOM):

| Metrica | Valor |
|---|---|
| Similitud coseno media a AEF | 0,889 (desviacion estandar 0,078) |
| Precision LULC (sonda lineal) | 0,836 |
| Precision X-probe | 0,794 |
| Parametros entrenables / totales | 104,8 M / 104,8 M |

Similitud coseno por subconjunto de entrada (recorte central 224x224, n = 6.197 teselas):

| Todas | Solo S2 | Solo S1 | Solo DEM | Sin tiempo (DOY=0) |
|---|---|---|---|---|
| 0,885 | 0,588 | 0,366 | 0,333 | 0,885 |

Como referencia, las mismas sondas aplicadas a embeddings reales de AEF alcanzan 0,849 de precision LULC.

Comparativa interna de la familia BetaEarth (datos del autor):

| Repositorio | Variante | Cos sim | LULC | Entrenables / totales |
|---|---|---|---|---|
| betaearth-segformer-film-robust | SF curriculum (flagship) | 0,886 | 0,831 | 104,8 M / 104,8 M |
| betaearth-segformer-film | SF frozen+FiLM (reinit) | 0,897 | 0,833 | ~0,3 M / 104,8 M |
| betaearth-segformer-film-hilr | SF frozen+FiLM (hilr) | 0,896 | 0,835 | ~0,3 M / 104,8 M |
| betaearth-segformer-film-scratch | SF from-scratch+FiLM | 0,896 | 0,834 | 104,8 M / 104,8 M |
| **betaearth-segformer** | SF no FiLM (baseline) | 0,889 | 0,836 | 104,8 M / 104,8 M |
| betaearth-dinov3-vitl16 | DINOv3 ViT-L/16 | 0,879 | 0,837 | 2,1 M / 304 M |
| betaearth-dinov3-vits16 | DINOv3 ViT-S/16 | 0,868 | 0,832 | 1,8 M / 24 M |
| betaearth-rgb-only | SF RGB-only+FiLM | 0,847 | 0,821 | 26,3 M / 26,3 M |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 104,8 M de parametros y pesos en precision de 32 bits, el modelo ocupa aproximadamente 0,4 GB en disco (tamano del repositorio), lo que sugiere requisitos de VRAM moderados, pero no se confirma el pico de memoria durante la inferencia por teselas.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo, pero el autor no publica recomendaciones concretas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,4 GB del repositorio, aunque no se especifica el modelo de GPU minimo.
- Opciones de despliegue: la libreria oficial `betaearth` (`pip install betaearth`) con `BetaEarth.from_pretrained("asterisk-labs/betaearth-segformer")`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (cos sim / LULC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| betaearth-segformer | 104,8 M | Teselas multiespectrales S2+S1+DEM | 0,889 / 0,836 | CC-BY 4.0 | Hugging Face |
| betaearth-segformer-film-robust | 104,8 M | Igual, con FiLM y curriculum | 0,886 / 0,831 | CC-BY 4.0 | Hugging Face |
| betaearth-dinov3-vitl16 | 304 M (2,1 M entrenables) | Igual, backbone DINOv3 ViT-L/16 | 0,879 / 0,837 | CC-BY 4.0 | Hugging Face |
| betaearth-dinov3-vits16 | 24 M (1,8 M entrenables) | Igual, backbone DINOv3 ViT-S/16 | 0,868 / 0,832 | CC-BY 4.0 | Hugging Face |
| betaearth-rgb-only | 26,3 M | Solo RGB (S2) con FiLM | 0,847 / 0,821 | CC-BY 4.0 | Hugging Face |
| AlphaEarth Foundations (AEF) | no disponible | no disponible | Referencia (LULC 0,849 con sondas) | Propietario | Servicio cerrado de Google DeepMind |

## Limitaciones y advertencias

- El modelo es una emulacion de AEF, no AEF: la similitud coseno media es 0,889, con una desviacion estandar de 0,078, por lo que existen pixeles con desviaciones apreciables.
- Dependencia fuerte de Sentinel-2: con solo S2 la similitud baja a 0,588; con solo S1 a 0,366 y con solo DEM a 0,333. El rendimiento se degrada notablemente si falta alguna modalidad.
- No incorpora condicionamiento temporal (dia del ano): la variante "no FiLM" no modela estacionalidad, lo que limita aplicaciones que requieran distinguir epocas del ano.
- Es un modelo de extraccion de caracteristicas: no genera texto, no razona y no soporta tool calling ni agentes; su uso requiere cabezales o sondas aguas abajo.
- Riesgo de alucinacion en el sentido de embeddings poco fieles en zonas o condiciones no representadas en el conjunto de entrenamiento (Major-TOM); no se documentan sesgos geograficos concretos.
- Licencia CC-BY 4.0: permite uso comercial con atribucion. Debe citarse tambien AlphaEarth Foundations (arXiv:2507.22291) y la atribucion de datos: "The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind."
- El modelo se evalua excluyendo los vectores objetivo AEF todo-ceros (1,2 % de los pixeles de prueba), por lo que el rendimiento en esas regiones no esta caracterizado.
- Repositorio con muy pocas descargas (7) y un solo "like" en el momento de la consulta: ecosistema y soporte comunitario limitados.
- No se publican datos de cuantizacion, latencia ni requisitos de hardware detallados, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterisk-labs/betaearth-segformer
- Repositorio GitHub de BetaEarth: https://github.com/asterisk-labs/beta-earth
- Formatos de entrada y orden de bandas: https://github.com/asterisk-labs/beta-earth#input-formats
- Preprint BetaEarth: https://github.com/asterisk-labs/beta-earth/blob/main/docs/beta_earth_preprint.pdf
- AlphaEarth Foundations (arXiv): https://arxiv.org/abs/2507.22291
- Variante flagship: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Variante frozen+FiLM (reinit): https://huggingface.co/asterisk-labs/betaearth-segformer-film
- Variante frozen+FiLM (hilr): https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Variante from-scratch+FiLM: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- Variante DINOv3 ViT-L/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Variante DINOv3 ViT-S/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Variante RGB-only: https://huggingface.co/asterisk-labs/betaearth-rgb-only
