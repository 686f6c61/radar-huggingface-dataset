# asterisk-labs/betaearth-segformer-film-scratch

## Resumen

betaearth-segformer-film-scratch es un modelo de extraccion de caracteristicas geoespaciales desarrollado por asterisk-labs dentro del proyecto BetaEarth. Su objetivo es emular los embeddings de AlphaEarth Foundations (AEF) de Google DeepMind a partir de imagenes publicas de Sentinel-2, Sentinel-1 y COP-DEM, ofreciendo una alternativa abierta a un sistema propietario. El modelo produce un vector L2-normalizado de 64 dimensiones por pixel.

Se trata de un SegFormer-B2 de 104,8 millones de parametros, entrenado de extremo a extremo desde una inicializacion en ImageNet con modulacion FiLM aplicada desde el inicio del entrenamiento. La variante "scratch" se distingue de las versiones con backbone congelado en que todos los parametros son entrenables. Requiere las cuatro modalidades de entrada de forma obligatoria: S2 L1C, S2 L2A, S1 RTC y COP-DEM, ademas del dia del ano (DOY) de la adquisicion.

El modelo alcanza una similitud coseno media de 0,896 frente a los embeddings reales de AEF en un conjunto de prueba de 6.250 celdas Major TOM, y una precision de 0,834 en una sonda lineal de cobertura del suelo (LULC). Su relevancia radica en que permite reproducir localmente caracteristicas geoespaciales de alta calidad sin depender de un servicio cerrado, con licencia CC-BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 con modulacion FiLM |
| Parametros totales | 104,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por pixel, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo geoespacial, sin capacidades linguisticas) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | no disponible (libreria `betaearth`, tamano de repo 0,4 GB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone SegFormer-B2 (transformer jerarquico con atencion lineal) inicializado con pesos de ImageNet y entrenado de extremo a extremo. Sobre el backbone se aplica modulacion FiLM (Feature-wise Linear Modulation) desde el comienzo del entrenamiento, lo que permite condicionar las caracteristicas por modalidad de entrada. La cabeza de salida proyecta a un embedding de 64 dimensiones por pixel, normalizado en norma L2.

Las entradas son cuatro modalidades obligatorias: Sentinel-2 L1C (9 canales), Sentinel-2 L2A (9 canales), Sentinel-1 RTC (2 canales) y COP-DEM (1 canal), junto con el dia del ano. El entrenamiento utiliza los conjuntos Major-TOM (Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings) como datos y objetivos de destilacion. No se especifica en la informacion disponible el numero exacto de tokens o muestras de entrenamiento, ni si se empleo RLHF o DPO (no aplica en un modelo de vision).

## Capacidades

- Extraccion de embeddings geoespaciales de 64 dimensiones por pixel a partir de imagenes satelitales multimodales.
- Fusion de cuatro modalidades: optica S2 L1C y L2A, radar S1 RTC y elevacion DEM.
- Condicionamiento temporal mediante el dia del ano (DOY).
- Emulacion de los embeddings de AlphaEarth Foundations de Google DeepMind.
- Soporte para tareas posteriores mediante sondas lineales (clasificacion de cobertura del suelo, X-probe).
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades linguisticas.

## Casos de uso

- Clasificacion de cobertura del suelo: los embeddings generados pueden alimentar una sonda lineal entrenada para mapas de uso del suelo, con precision reportada de 0,834 en LULC.
- Monitorizacion medioambiental: al combinar optica y radar, el modelo permite detectar cambios en vegetacion o agua independientemente de la nubosidad, usando S1 como complemento de S2.
- Analisis de series temporales: el condicionamiento por DOY facilita comparar embeddings de una misma zona en distintas epocas del ano para estudios fenologicos.
- Reproduccion local de AEF: organizaciones que necesitan caracteristicas similares a las de AlphaEarth sin depender de un servicio cerrado pueden ejecutar este modelo sobre sus propios datos Sentinel.
- Deteccion de cambios urbanos: la comparacion de embeddings entre dos fechas sobre la misma tile permite identificar zonas de expansion construida.
- Investigacion en teledeteccion: como punto de partida para experimentos de destilacion o para validar tecnicas de fusion multimodal en datos abiertos.
- Generacion de features para pipelines de ML geoespacial: los vectores L2-normalizados sirven como entrada a modelos posteriores de segmentacion o regresion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media frente a AEF | 0,896 (desviacion 0,071) |
| Precision LULC (sonda lineal) | 0,834 |
| Precision X-probe | 0,790 |
| Parametros entrenables / totales | 104,8 M / 104,8 M |

Similitud coseno por subconjunto de entrada (recorte central 224x224, n = 6.197 tiles):

| Todas | Solo S2 | Solo S1 | Solo DEM | Sin tiempo (DOY=0) |
|---|---|---|---|---|
| 0,894 | 0,584 | 0,272 | 0,274 | 0,754 |

Las mismas sondas aplicadas sobre embeddings AEF reales alcanzan 0,849 en LULC, lo que sitúa la brecha respecto al objetivo en unos 0,015 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 104,8 M de parametros y un repo de 0,4 GB, la inferencia en precision completa requiere del orden de 1 a 2 GB de VRAM, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se especifica.
- Opciones de despliegue: libreria `betaearth` (`pip install betaearth`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Variante | Cos sim | LULC | Entrenables / totales |
|---|---|---|---|---|
| betaearth-segformer-film-robust | SF curriculum (flagship) | 0,886 | 0,831 | 104,8 M / 104,8 M |
| betaearth-segformer-film | SF frozen+FiLM (reinit) | 0,897 | 0,833 | ~0,3 M / 104,8 M |
| betaearth-segformer-film-hilr | SF frozen+FiLM (hilr) | 0,896 | 0,835 | ~0,3 M / 104,8 M |
| betaearth-segformer-film-scratch | SF from-scratch+FiLM | 0,896 | 0,834 | 104,8 M / 104,8 M |
| betaearth-segformer | SF no FiLM (baseline) | 0,889 | 0,836 | 104,8 M / 104,8 M |
| betaearth-dinov3-vitl16 | DINOv3 ViT-L/16 | 0,879 | 0,837 | 2,1 M / 304 M |
| betaearth-dinov3-vits16 | DINOv3 ViT-S/16 | 0,868 | 0,832 | 1,8 M / 24 M |
| betaearth-rgb-only | SF RGB-only+FiLM | 0,847 | 0,821 | 26,3 M / 26,3 M |

La variante scratch obtiene una similitud coseno (0,896) practicamente identica a las variantes con backbone congelado, pero requiere entrenar los 104,8 M de parametros frente a los ~0,3 M de estas. Frente a las alternativas DINOv3, el modelo SegFormer scratch ofrece mejor similitud coseno pero mayor coste de entrenamiento.

## Limitaciones y advertencias

- Requiere obligatoriamente las cuatro modalidades de entrada; el rendimiento cae drasticamente con subconjuntos (0,584 con solo S2, 0,272 con solo S1, 0,274 con solo DEM).
- La ausencia de informacion temporal (DOY=0) reduce la similitud coseno a 0,754, lo que indica dependencia del condicionamiento estacional.
- El modelo emula un sistema cerrado (AEF) y su calidad esta acotada por la fidelidad de esa emulacion; no sustituye a los embeddings originales.
- Riesgo de sesgos derivados de los datos Major-TOM y de la distribucion geografica de Sentinel; no se documentan sesgos especificos en la informacion disponible.
- Licencia CC-BY 4.0: permite uso comercial con atribucion, pero exige citar tambien AlphaEarth Foundations (arXiv:2507.22291) y atribuir el dataset de embeddings a Google y Google DeepMind.
- Modelo de vision geoespacial: no tiene capacidades linguisticas ni de generacion de texto.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- Repositorio GitHub: https://github.com/asterisk-labs/beta-earth
- Preprint (PDF): https://github.com/asterisk-labs/beta-earth/blob/main/docs/beta_earth_preprint.pdf
- Formatos de entrada y orden de bandas: https://github.com/asterisk-labs/beta-earth#input-formats
- Paper AlphaEarth Foundations: https://arxiv.org/abs/2507.22291
- Variante flagship: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Variante frozen+FiLM (reinit): https://huggingface.co/asterisk-labs/betaearth-segformer-film
- Variante frozen+FiLM (hilr): https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Variante baseline sin FiLM: https://huggingface.co/asterisk-labs/betaearth-segformer
- Variante DINOv3 ViT-L/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Variante DINOv3 ViT-S/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Variante RGB-only: https://huggingface.co/asterisk-labs/betaearth-rgb-only
