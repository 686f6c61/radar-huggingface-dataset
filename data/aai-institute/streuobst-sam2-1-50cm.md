# aai-institute/streuobst-sam2.1-50cm

## Resumen

streuobst-sam2.1-50cm es un modelo de segmentacion de imagenes especializado en la deteccion de Streuobstwiesen (prados de arboles frutales tradicionales) en imagenes aereas. Lo desarrolla el appliedAI Institute for Europe en el marco de su proyecto qgis-segment, un plugin de QGIS que localiza estas formaciones agrarias en ortofotografias. El modelo parte del checkpoint SAM 2.1 hiera-b+ de Meta Platforms y afina su codificador de imagenes sobre teselas de 0,5 m/pixel de vuelos de 2017 y 2025 de la region de Neckar-Alb (Baden-Wurttemberg).

La relevancia del modelo es practica: es la variante rapida de una pareja de modelos gemelos (junto a sam2.1-25cm). Al operar a 0,5 m/pixel, cada tesela de 1024 px cubre 512 m x 512 m, cuatro veces la superficie de la variante de 0,25 m/pixel, de modo que una region requiere una cuarta parte de las teselas y el modelo corre aproximadamente cuatro veces mas rapido (0,37 frente a 1,52 s por km^2 en una V100). A cambio, pierde algo de sensibilidad en parcelas pequenas.

El modelo tiene 80,9 M de parametros en float32 (324 MB), se distribuye bajo licencia Apache-2.0 y esta pensado para integrarse en el plugin de QGIS, el servicio de inferencia y la linea de comandos del proyecto, no como modelo de segmentacion generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con codificador de imagenes hiera-b+ afinado (segmentacion promptable) |
| Parametros totales | 80,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada por teselas de 1024 px) |
| Tipos de cuantizacion | no disponible; pesos publicados en float32 |
| Idiomas soportados | no aplica (modelo de vision); etiquetas y documentacion en aleman e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`.pt`, 324 MB, SHA-256 `056cc736...0a8b`) |
| Resolucion de entrada | 0,5 m/pixel, teselas de 1024 px (512 m x 512 m) |
| Modelo base | facebook/sam2.1-hiera-base-plus |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un SAM 2.1 (Segment Anything Model 2.1) cuyo codificador de imagenes ha sido afinado; el resto de la arquitectura corresponde al checkpoint original de Meta. La entrada son teselas de 1024 px a 0,5 m/pixel, obtenidas por remuestreo bilineal desde imagenes aereas de 0,20 m de los vuelos de 2017 y 2025. El conjunto de entrenamiento contiene 6.545 teselas por vuelo (2.530 con presencia de huerto), frente a las 27.133 de la variante de 0,25 m/pixel; el entrenamiento se prolongo durante 27.968 pasos de optimizador (4,5 h con validacion periodica), lo que implica mas pasadas sobre cada tesela. Se libera la semilla 456, la mejor de tres sobre la region de calibracion.

La particion de datos es `data/splits/benchmark_v2/0.5` y el checkpoint final es `checkpoint_32.pt` del run `sam2_logs/retrain_2025/E4r05s456`, con el codigo en el commit 6347fc2 (tag `retrain-2025-130`). La salida tiene polaridad positiva para huerto y se aplica un umbral de decision especifico del modelo. El postprocesado se define en unidades metricas: eliminacion de componentes menores de 20 m^2, relleno de huecos menores de 20 m^2 (80 px), cierre morfologico de 3,5 m (7 px), descarte de poligonos menores de 25 m^2 y simplificacion de contornos a 1 m. Un barrido de 7.776 configuraciones de postprocesado sobre la region de calibracion no encontro ninguna que superase estos valores por defecto.

## Capacidades

- Segmentacion binaria de Streuobstwiesen en imagenes aereas, con salida de mascara y poligonos.
- Deteccion robusta de parcelas grandes: 100 % de acierto en parcelas de mas de 2 ha y 94,1 % en el rango de 0,5 a 2 ha sobre la region de calibracion.
- Funcionamiento sobre vuelos de distintos anos (2017, 2022, 2025) sin reentrenamiento especifico por vuelo.
- Integracion con el ecosistema del proyecto: plugin de QGIS, servicio de inferencia y linea de comandos (`python -m streuobst.processing.tiling --resolution 0.5`).
- Carga programatica mediante `streuobst.inference.model_specs.load_model("sam2.1-50cm")`.
- Postprocesado configurable en unidades metricas a traves de `ModelSpec.postprocessing`.
- No soporta tool calling, agentes, texto ni razonamiento: es exclusivamente un modelo de vision para segmentacion.

## Casos de uso

- Inventario regional de Streuobstwiesen a gran escala: al cubrir cada tesela 512 m x 512 m, permite procesar comarcas enteras con una cuarta parte de las teselas que la variante de 0,25 m/pixel y a unas cuatro veces la velocidad (0,37 s por km^2 en V100), lo que lo hace adecuado para barridos de decenas o cientos de km^2.
- Planificacion y seguimiento de politicas agrarias: la deteccion de parcelas de mas de 2 ha con un 100 % de acierto en calibracion lo hace util para monitorizar la evolucion de las formaciones de mayor valor paisajistico entre vuelos de distintos anos.
- Analisis de cambio multitemporal: el modelo funciona sobre vuelos de 2017, 2022 y 2025, de modo que puede aplicarse a la misma zona en fechas distintas para detectar perdida o recuperacion de superficie de huerto.
- Integracion en flujos de trabajo SIG: mediante el plugin de QGIS, un usuario sin conocimientos de programacion puede lanzar la segmentacion sobre una capa raster y obtener poligonos vectoriales listos para su analisis.
- Procesamiento por lotes en servidor: a traves de la linea de comandos y el servicio de inferencia, se puede encadenar teselado a 0,5 m/pixel, inferencia y postprocesado metrico en pipelines automatizados.
- Triaje rapido previo a analisis fino: para regiones donde solo interesan las parcelas grandes, este modelo ofrece un IoU agrupado de 0,595 en calibracion (frente a 0,601 de la variante de 0,25 m/pixel) con una fraccion del coste computacional, reservando el modelo de 0,25 m/pixel para las zonas donde las parcelas pequenas son criticas.
- Investigacion en teledeteccion agraria: sirve como referencia afinada de SAM 2.1 para segmentacion de clases de cobertura especificas sobre imagenes aereas de resolucion media.

## Benchmarks y rendimiento

Region de calibracion (113 km^2, nunca usada en entrenamiento), ruta de produccion, vuelo de 2025:

| Modelo | IoU | Precision | Recall | Parcelas < 0,5 ha | 0,5 a 2 ha | > 2 ha |
|---|---|---|---|---|---|---|
| streuobst-sam2.1-50cm | 0,595 | 0,703 | 0,795 | 68,8 % (524/762) | 94,1 % (96/102) | 100 % (31/31) |
| Release anterior (solo 2017) | 0,555 | 0,794 | 0,649 | 55,1 % (420/762) | 85,3 % (87/102) | 93,5 % (29/31) |
| streuobst-sam2.1-25cm | 0,601 | 0,686 | 0,830 | 74,7 % (569/762) | 98,0 % (100/102) | 100 % (31/31) |

Region de test reservada (113 km^2), puntuada una sola vez tras fijar el modelo (puntuacion de investigacion):

| Modelo | 2025 | Servicio de mapas | 2022 | 2017 |
|---|---|---|---|---|
| streuobst-sam2.1-50cm | 0,580 | 0,582 | 0,588 | 0,617 |
| Release anterior | 0,522 | 0,519 | 0,575 | 0,613 |
| streuobst-sam2.1-25cm | 0,582 | 0,581 | 0,593 | 0,616 |

En el test reservado de 2025, la precision es 0,736 y el recall 0,732 (frente a 0,767 y 0,620 del release anterior). Sobre la region de calibracion, la puntuacion de investigacion con tres semillas es 0,599 (desviacion tipica 0,003) en 2025 y 0,654 en 2017; a traves del servicio de mapas en vivo, 0,593 frente a 0,551 del release anterior. En velocidad: 0,37 s por km^2 frente a 1,52 s por km^2 de la variante de 0,25 m/pixel en una V100.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 80,9 M de parametros en float32 (324 MB de pesos), el modelo cabe holgadamente en cualquier GPU con 4 GB o mas, incluyendo el proceso de inferencia por teselas de 1024 px.
- GPU recomendadas: el autor reporta tiempos en una V100; cualquier GPU moderna (A100, H100, L4, RTX 3090, RTX 4090) es sobrada para este tamano de modelo.
- GPU de consumo: si, cabe en practicamente cualquier GPU de consumo reciente; el cuello de botella sera el teselado y el postprocesado, no el modelo.
- Opciones de despliegue: el proyecto proporciona un servicio de inferencia propio, plugin de QGIS y linea de comandos; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje y no aplican).
- Latencia y throughput: 0,37 s por km^2 en V100 (frente a 1,52 s/km^2 de la variante de 0,25 m/pixel), medido en la ruta de procesamiento del plugin.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de entrada | IoU (calibracion 2025) | Parcelas < 0,5 ha | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| streuobst-sam2.1-50cm | 80,9 M | 0,5 m/px, tesela 512 m x 512 m | 0,595 | 68,8 % | Apache-2.0 | Hugging Face (aai-institute) |
| streuobst-sam2.1-25cm | no disponible (mismo base) | 0,25 m/px, tesela 256 m x 256 m | 0,601 | 74,7 % | Apache-2.0 | Hugging Face (aai-institute) |
| Release anterior (solo 2017) | no disponible | no disponible | 0,555 | 55,1 % | no disponible | no disponible |
| SAM 2.1 hiera-b+ (base, sin afinar) | 80,9 M (aprox.) | promptable, resolucion nativa | no disponible para esta tarea | no disponible | Apache-2.0 | Meta / Hugging Face |

La comparativa directa mas relevante es con su gemelo de 0,25 m/pixel: mismo modelo base, mismos datos, mismo reparto y misma receta, con diferencias de rendimiento pequenas en IoU global (0,595 frente a 0,601) pero notables en parcelas pequenas (68,8 % frente a 74,7 %) y en coste computacional (cuatro veces mas rapido).

## Limitaciones y advertencias

- Menor sensibilidad en parcelas pequenas: detecta el 68,8 % de las parcelas menores de 0,5 ha, frente al 74,7 % de la variante de 0,25 m/pixel; el propio autor recomienda esta ultima para ese caso.
- Contornos mas anchos y cierta extension hacia bordes boscosos, con el mismo comportamiento descrito para el modelo de 0,25 m/pixel.
- Entrenado exclusivamente con imagenes de la region de Neckar-Alb (Baden-Wurttemberg); su generalizacion a otras regiones, tipos de ortofoto o condiciones de vuelo no esta documentada.
- Dependencia de la resolucion: requiere remuestrear la imagen de entrada a 0,5 m/pixel; usarlo con otra resolucion sin el teselado adecuado degradara los resultados.
- Dependencia del postprocesado: los resultados publicados asumen los valores por defecto del proyecto (componentes y huecos de 20 m^2, cierre de 3,5 m, poligonos de 25 m^2, simplificacion a 1 m); cambiarlos altera las metricas.
- Uso comercial permitido por Apache-2.0, pero deben conservarse `LICENSE` y `NOTICE` en toda copia de los pesos; el `NOTICE` incluye los creditos de Meta (SAM 2.1), LGL Baden-Wurttemberg (imagenes, dl-de/by-2-0) y Regionalverband Neckar-Alb (etiquetas de referencia).
- Los pesos no contienen imagenes ni poligonos de etiquetas; la licencia de los datos de origen es independiente de la de los pesos.
- Al ser un modelo de segmentacion, no genera texto ni razona: no debe evaluarse con benchmarks de lenguaje (MMLU, GSM8K, HumanEval), que no aplican.
- Riesgo de alucinacion en el sentido de falsos positivos en zonas con vegetacion arbolada no considerada huerto; la precision de 0,703 en calibracion (0,736 en test) acota ese riesgo pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aai-institute/streuobst-sam2.1-50cm
- Modelo gemelo de 0,25 m/pixel: https://huggingface.co/aai-institute/streuobst-sam2.1-25cm
- Modelo base SAM 2.1 hiera-b+: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Repositorio de codigo del proyecto qgis-segment: no disponible publicamente en el momento de redactar esta ficha (el autor indica que se enlazara cuando sea publico)
- Fuente de imagenes (LGL Baden-Wurttemberg): https://www.lgl-bw.de y licencia https://www.govdata.de/dl-de/by-2-0
- Etiquetas de referencia: Regionalverband Neckar-Alb (sin URL publica en la informacion disponible)
