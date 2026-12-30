# asterisk-labs/betaearth-segformer-film-robust

## Resumen

betaearth-segformer-film-robust es un modelo de extraccion de caracteristicas geoespaciales desarrollado por asterisk-labs que emula los embeddings de AlphaEarth Foundations (AEF) de Google DeepMind a partir de imagenes publicas de Sentinel-2, Sentinel-1 y COP-DEM. El objetivo es ofrecer una alternativa abierta a un modelo cerrado: en lugar de necesitar acceso al modelo propietario, se predice directamente el vector de embedding por pixel (64 dimensiones, normalizado en L2) que AEF generaria para la misma zona.

Arquitectura SegFormer-B2 de 104,8 millones de parametros, con condicionamiento FiLM sobre el dia del ano (DOY) y entrenamiento con dropout estructurado de modalidades. Acepta cualquier subconjunto de las cuatro fuentes de entrada (S2 L1C, S2 L2A, S1 RTC, COP-DEM), lo que permite generar embeddings en zonas con cobertura parcial o imagenes ausentes. Es la variante "flagship" de la familia BetaEarth y el modelo por defecto del paquete `betaearth`.

Su relevancia ahora radica en que alcanza una similitud coseno media de 0,886 respecto a AEF real y 0,831 de precision en linear probing sobre IO-LULC, con todos los pesos entrenables (104,8M) y tolerancia superior a la ausencia de S2-L1C y a entradas con una sola modalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 con condicionamiento FiLM (day-of-year) |
| Parametros totales | 104,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por pixel; salida por tile) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo no documenta cuantizacion) |
| Idiomas soportados | no disponible (modelo de imagenes, no de texto) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | safetensors (tamano de repo 0,4 GB) |

Entradas admitidas: S2 L1C (9 canales, uint16 DN), S2 L2A (9 canales, uint16 DN), S1 RTC (2 canales, float32, VV/VH), COP-DEM (1 canal, float32, metros) y DOY. Salida: tensor (H, W, 64) float32, L2-normalizado por pixel.

## Arquitectura y entrenamiento

El modelo parte de un SegFormer-B2 con un codificador de cuatro entradas multimodales y un modulo FiLM que condiciona la representacion con la variable escalar dia del ano, permitiendo capturar estacionalidad fenologica en la vegetacion y cambios en la reflectancia. La salida es un vector de 64 dimensiones por pixel, alineado con el espacio de embeddings de AEF.

El entrenamiento se realizo en dos fases: una inicializacion desde la variante `betaearth-segformer-film` (frozen+FiLM, reinit) seguida de un ajuste corto con dropout estructurado de modalidades para ganar robustez a la ausencia de S2-L1C (30% con las cuatro modalidades, 30% con pareja aleatoria, 40% solo con S2-L2A). Despues se entrenaron 20 epocas con todos los codificadores descongelados y dropout simetrico estructurado (60% modalidad unica, 20% pareja, 20% las cuatro). Los datos de entrenamiento son los conjuntos Major-TOM/Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings. No se documenta RLHF ni DPO al no tratarse de un modelo generativo de texto.

## Capacidades

- Extraccion de embeddings densos de 64 dimensiones por pixel a partir de imagenes de teledeteccion.
- Tolerancia a entradas parciales: funciona con cualquier subconjunto de S2-L1C, S2-L2A, S1-RTC y COP-DEM.
- Condicionamiento temporal mediante DOY (dia del ano) para representar estacionalidad.
- Salida L2-normalizada, directamente utilizable con similitud coseno y tecnicas de retrieval geoespacial.
- Prediccion sobre tiles completos con solapamiento de 112 pixeles.
- Integracion con Python mediante el paquete `betaearth` y `BetaEarth.from_pretrained(...)`.
- No incluye tool calling, soporte de agentes ni capacidades multimodales de texto.

## Casos de uso

- Clasificacion de cobertura y uso del suelo (LULC): los embeddings sirven de entrada a un linear probe, alcanzando 0,831 de precision en IO-LULC segun la model card; permite clasificar zonas sin entrenar una red profunda propia.
- Deteccion de cambios y monitorizacion temporal: al comparar embeddings de la misma zona en fechas distintas (con DOY diferente) se pueden localizar cambios en cultivos, deforestacion o expansion urbana mediante similitud coseno.
- Retrieval y busqueda geoespacial: indexar rejillas de 64 dimensiones y recuperar zonas con vegetacion, agua o asentamiento similar a partir de un tile de ejemplo.
- Reduccion de coste frente a AEF: para flujos donde no es viable usar el embedding propietario de Google (licencia, acceso, cuota), este modelo aproxima el mismo vector con similitud coseno de 0,886.
- Relleno de huecos por cobertura parcial: escenas con nubosidad o ausencia de S2-L1C se procesan igualmente (solo S2-L2A o incluso solo S1 o DEM) manteniendo similitud de 0,826 / 0,718 / 0,548 respectivamente.
- Analisis con radar solo (S1): en zonas permanentemente nubladas, la variante robusta obtiene similitud de 0,718 usando unica y exclusivamente datos SAR.
- Integracion en pipelines de ML geospatial: los embeddings se pueden usar como features preentrenadas en modelos aguas abajo de deteccion, segmentacion o prediccion de variables ambientales.

## Benchmarks y rendimiento

| Metrica | Valor del modelo | Referencia AEF real |
|---|---|---|
| Similitud coseno media con AEF | 0,886 (desv. 0,077) | 1,000 (por definicion) |
| Precision linear probe LULC | 0,831 | 0,849 |
| X-probe (probe real sobre predicciones) | 0,686 | no disponible |
| Parametros entrenables / totales | 104,8M / 104,8M | no disponible |

Similitud coseno por subconjunto de entrada (crop central 224x224, n = 6.197 tiles):

| Todas | Solo S2 | Solo S1 | Solo DEM | Sin tiempo (DOY=0) |
|---|---|---|---|---|
| 0,882 | 0,826 | 0,718 | 0,548 | 0,782 |

Conjunto de test: 6.250 celdas de Major TOM, tiles completos con solapamiento de 112 pixeles, excluyendo el 1,2% de pixeles con vector AEF todo a ceros. LULC: linear probe sobre IO-LULC con split 70/30 por tile completo y media de 5 semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: 104,8 millones de parametros; en FP16 caben en aproximadamente 0,4-0,6 GB de pesos, mas memoria para los mapas de activacion del tile (depende de la HxW de entrada). Con tiles de 224x224, un equipo con 4-8 GB suele ser suficiente; tiles mas grandes incrementan proporcionalmente las activaciones.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, L4, A10, A100 o H100. Por su tamano, incluso GPUs consumer de gama media-baja pueden ejecutar inferencia.
- Cabe en GPU consumer: si, con margen amplio (RTX 3050, RTX 3060, RTX 4060 y superiores).
- Opciones de despliegue: paquete `betaearth` (cargando pesos safetensors). No se documentan exportaciones a GGUF, ONNX ni scripts para vLLM/TGI/Ollama (no tienen sentido para un modelo de vision no generativo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Cos sim con AEF | LULC | Entrenables | Licencia |
|---|---|---|---|---|---|---|
| **betaearth-segformer-film-robust** | SegFormer-B2 | 104,8M | 0,886 | 0,831 | 104,8M | CC-BY 4.0 |
| betaearth-segformer-film | SegFormer-B2 | 104,8M | 0,897 | 0,833 | ~0,3M | CC-BY 4.0 |
| betaearth-segformer-film-scratch | SegFormer-B2 | 104,8M | 0,896 | 0,834 | 104,8M | CC-BY 4.0 |
| betaearth-dinov3-vitl16 | ViT-L/16 | 304M | 0,879 | 0,837 | 2,1M | CC-BY 4.0 |
| betaearth-dinov3-vits16 | ViT-S/16 | 24M | 0,868 | 0,832 | 1,8M | CC-BY 4.0 |
| betaearth-rgb-only | SegFormer | 26,3M | 0,847 | 0,821 | 26,3M | CC-BY 4.0 |

La variante robusta sacrifica alrededor de un punto de similitud coseno frente a `betaearth-segformer-film` (0,886 frente a 0,897) a cambio de una tolerancia estructuralmente mejor a la ausencia de modalidades: obtiene los valores mas altos de todas las variantes en S1-solo (0,718) y DEM-solo (0,548), frente a 0,62 y 0,48-0,49 de las variantes DINOv3.

## Limitaciones y advertencias

- Sesgo de aproximacion: los embeddings se aproximan a los de AEF; la similitud coseno media de 0,886 implica errores direccionales no despreciables en tareas que dependan de la direccion exacta.
- Rendimiento reducido con datos de muy baja cobertura: solo DEM baja a 0,548; sin DOY baja a 0,782.
- La model card excluye del test el 1,2% de pixeles con vector AEF todo a ceros (zonas sin cobertura valida); conviene filtrar estas zonas en produccion.
- Concordancia con LULC inferior a la del AEF real en el X-probe (0,686 frente a 0,849); para tareas sensibles conviene usar un probe entrenado directamente sobre los embeddings predichos (0,831).
- Licencia CC-BY 4.0: uso comercial permitido con atribucion obligatoria a asterisk-labs y a "The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind."
- Modelo geoespacial: no es un modelo de lenguaje ni de texto; no admite prompts, tool calling ni generacion.
- No se documentan cuantizaciones ligeras para inferencia en CPU ni tiempos medidos de latencia.
- Disponibilidad: 62 descargas y 1 like en Hugging Face; no tiene todavia comunidad amplia, por lo que la estabilidad futura del paquete `betaearth` no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Paper (EarthArXiv): https://doi.org/10.31223/X5GN8B
- Codigo GitHub: https://github.com/asterisk-labs/beta-earth
- Formatos de entrada: https://github.com/asterisk-labs/beta-earth#input-formats
- Paper AlphaEarth Foundations: https://arxiv.org/abs/2507.22291
- Variante emparentada: https://huggingface.co/asterisk-labs/betaearth-segformer-film
- Variante emparentada: https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Variante emparentada: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- Variante emparentada: https://huggingface.co/asterisk-labs/betaearth-segformer
- Variante emparentada: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Variante emparentada: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Variante emparentada: https://huggingface.co/asterisk-labs/betaearth-rgb-only
