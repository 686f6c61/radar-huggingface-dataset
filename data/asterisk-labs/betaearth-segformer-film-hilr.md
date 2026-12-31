# asterisk-labs/betaearth-segformer-film-hilr

## Resumen

BetaEarth SegFormer FiLM HiLR es un modelo de extracción de características geoespaciales desarrollado por Asterisk Labs (autor: Mikolaj Czerkawski). Su objetivo es emular los embeddings de AlphaEarth Foundations (AEF, de Google DeepMind) a partir de imágenes públicas de Sentinel-2 (L1C y L2A), Sentinel-1 (RTC) y el modelo digital de elevaciones COP-DEM. Se trata de un SegFormer-B2 de 104,8 millones de parámetros con codificadores congelados, del que solo unos 0,3 millones de parámetros son entrenables mediante bloques FiLM, una fusión multimodal y un decodificador. Es relevante porque permite obtener representaciones geoespaciales densas (64 dimensiones por píxel) sin depender del modelo cerrado de Google, con una similitud coseno media de 0,896 frente a los embeddings reales de AEF. La variante "hilr" se inicializa desde el checkpoint sin FiLM y entrena esos módulos con una tasa de aprendizaje alta. Requiere las cuatro modalidades de entrada simultáneamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 con codificadores congelados, FiLM, fusión multimodal y decodificador |
| Parámetros totales | 104,8 M |
| Parámetros activos | No aplica (no es MoE); entrenables ~0,3 M |
| Longitud de contexto | No disponible (modelo de visión; procesa teselas con solapamiento de 112 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión geoespacial, no textual) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | Repositorio de 0,4 GB en la librería `betaearth` (formato de pesos no especificado) |

## Arquitectura y entrenamiento

El modelo parte de un SegFormer-B2 cuyos codificadores permanecen congelados; sobre ellos se aplican bloques FiLM (Feature-wise Linear Modulation) para adaptar las características a las cuatro modalidades de entrada: Sentinel-2 L1C (9 canales), Sentinel-2 L2A (9 canales), Sentinel-1 RTC (2 canales) y COP-DEM (1 canal), además del día del año (DOY) como entrada temporal. La fusión, el decodificador y los módulos FiLM se inicializan desde el checkpoint sin FiLM y se entrenan con una tasa de aprendizaje alta (variante "hilr"), lo que concentra el aprendizaje en ~0,3 M de parámetros sobre un total de 104,8 M. La salida es un tensor de forma (H, W, 64) en float32 normalizado L2 por píxel.

El entrenamiento se apoya en los conjuntos de Major-TOM (Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings), supervisado contra los embeddings publicados por AEF. La evaluación se realiza sobre 6.250 celdas de Major TOM predichas con solapamiento de 112 píxeles, excluyendo el 1,2 % de píxeles con vector objetivo AEF todo ceros. La dependencia del tiempo (DOY) es notable: con DOY=0 la similitud baja de 0,892 a 0,846.

## Capacidades

- Extracción de embeddings geoespaciales densos (64 dimensiones por píxel) a partir de datos satelitales multiespectrales y de radar.
- Fusión multimodal de Sentinel-2 L1C/L2A, Sentinel-1 RTC, DEM y día del año.
- Predicción de representaciones alineadas con los embeddings de AlphaEarth Foundations (similitud coseno media de 0,896).
- Soporte indirecto de tareas aguas abajo mediante sondas lineales (linear probing) sobre los embeddings generados, como clasificación de cobertura y uso del suelo (LULC, precisión 0,835).
- Requiere las cuatro modalidades desde cero: la similitud cae drásticamente al usar solo un subconjunto (S2 solo: 0,589; S1 solo: 0,362; DEM solo: 0,355).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización de cobertura y uso del suelo: los embeddings generados pueden alimentar una sonda lineal entrenada sobre IO-LULC (precisión 0,835), útil para mapas de clasificación a escala regional sin acceso a AEF.
- Detección de cambios entre adquisiciones: comparando embeddings por píxel entre dos fechas se detectan cambios en superficie, dado que el modelo codifica información temporal a través de DOY.
- Entrega de características a modelos descendentes: los tensores (H, W, 64) normalizados sirven como entrada a clasificadores, segmentadores o modelos de regresión sin reentrenar el backbone.
- Investigación de reemplazo de modelos cerrados: emular AEF permite reproducir flujos que dependían del modelo de Google y auditar su comportamiento sobre datos públicos.
- Análisis con datos de radar: la incorporación de Sentinel-1 RTC (VV, VH) permite trabajar en condiciones de nubosidad que bloquean la óptica, aunque el modelo espera también S2 y DEM.
- Prototipado de cadenas de teledetección: con un repositorio de 0,4 GB y 0,3 M de parámetros entrenables, es ligero para experimentar con FiLM y fusión multimodal en pipelines de investigación.
- Integración en flujos de clasificación agrícola o forestal mediante sondas entrenadas y despliegue sobre teselas Major TOM con el solapamiento de 112 píxeles documentado.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Similitud coseno media frente a AEF | 0,896 (desviación típica 0,073) |
| Precisión LULC (sonda lineal sobre embeddings predichos) | 0,835 |
| Precisión X-probe (sonda entrenada en AEF reales aplicada a predichos) | 0,787 |
| Parámetros entrenables / totales | ~0,3 M / 104,8 M |

Similitud coseno por subconjunto de entrada (recorte central 224×224, n = 6.197 teselas):

| Todas | Solo S2 | Solo S1 | Solo DEM | Sin tiempo (DOY=0) |
|---|---|---|---|---|
| 0,892 | 0,589 | 0,362 | 0,355 | 0,846 |

Comparativa dentro de la familia BetaEarth (según la model card):

| Repositorio | Variante | Cos sim | LULC | Entrenables / totales |
|---|---|---|---|---|
| betaearth-segformer-film-robust | SF curriculum (flagship) | 0,886 | 0,831 | 104,8 M / 104,8 M |
| betaearth-segformer-film | SF frozen+FiLM (reinit) | 0,897 | 0,833 | ~0,3 M / 104,8 M |
| **betaearth-segformer-film-hilr** | SF frozen+FiLM (hilr) | 0,896 | 0,835 | ~0,3 M / 104,8 M |
| betaearth-segformer-film-scratch | SF from-scratch+FiLM | 0,896 | 0,834 | 104,8 M / 104,8 M |
| betaearth-segformer | SF no FiLM (baseline) | 0,889 | 0,836 | 104,8 M / 104,8 M |
| betaearth-dinov3-vitl16 | DINOv3 ViT-L/16 | 0,879 | 0,837 | 2,1 M / 304 M |
| betaearth-dinov3-vits16 | DINOv3 ViT-S/16 | 0,868 | 0,832 | 1,8 M / 24 M |
| betaearth-rgb-only | SF RGB-only+FiLM | 0,847 | 0,821 | 26,3 M / 26,3 M |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,4 GB y el modelo tiene 104,8 M de parámetros, lo que sugiere requisitos moderados, aunque las teselas de entrada de 4 modalidades elevan el consumo de memoria.
- GPU recomendadas: no disponible; ningún modelo de la ficha especifica GPU objetivo.
- Cabe en consumer GPU: no disponible de forma explícita.
- Opciones de despliegue: librería `betaearth` (instalable con `pip install betaearth`, carga con `BetaEarth.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (cos sim / LULC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| betaearth-segformer-film-hilr | 104,8 M (~0,3 M entrenables) | No disponible | 0,896 / 0,835 | CC-BY 4.0 | Hugging Face |
| betaearth-segformer-film-robust | 104,8 M (todos entrenables) | No disponible | 0,886 / 0,831 | CC-BY 4.0 | Hugging Face |
| betaearth-dinov3-vitl16 | 304 M (2,1 M entrenables) | No disponible | 0,879 / 0,837 | CC-BY 4.0 | Hugging Face |
| AlphaEarth Foundations (AEF) | No disponible (modelo cerrado) | No disponible | Referencia objetivo | No disponible | No público |

## Limitaciones y advertencias

- Requiere las cuatro modalidades (S2 L1C, S2 L2A, S1 RTC y DEM): con solo un subconjunto la similitud coseno cae a 0,355-0,589.
- Dependencia del día del año: con DOY=0 la similitud baja de 0,892 a 0,846.
- Sesgo y cobertura limitados al conjunto Major TOM; no se documenta evaluación fuera de ese dominio ni de razas, regiones o sesgos no representados.
- Riesgo de alucinación y de errores no cuantificado; la sonda X-probe baja de 0,849 (AEF real) a 0,787 (embeddings predichos).
- Licencia CC-BY 4.0: permite uso comercial con atribución obligatoria. Debe citarse la dataset attribution de AlphaEarth Foundations: "The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind."
- Solo ~0,3 M parámetros son entrenables; no se puede afinar el backbone sin cambiar la arquitectura.
- Idiomas no aplicables; formato de pesos y requisitos de hardware no documentados.
- Número de descargas bajo (33) y 0 likes en el momento de la consulta, lo que reduce el contraste de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Paper (EarthArXiv, doi:10.31223/X5GN8B): https://doi.org/10.31223/X5GN8B
- Código (GitHub): https://github.com/asterisk-labs/beta-earth
- README de formatos de entrada: https://github.com/asterisk-labs/beta-earth#input-formats
- AlphaEarth Foundations (arXiv:2507.22291): https://arxiv.org/abs/2507.22291
- BetaEarth flagship: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- BetaEarth SF frozen+FiLM reinit: https://huggingface.co/asterisk-labs/betaearth-segformer-film
- BetaEarth SF from-scratch: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- BetaEarth SF baseline: https://huggingface.co/asterisk-labs/betaearth-segformer
- BetaEarth DINOv3 ViT-L/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- BetaEarth DINOv3 ViT-S/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- BetaEarth RGB-only: https://huggingface.co/asterisk-labs/betaearth-rgb-only
