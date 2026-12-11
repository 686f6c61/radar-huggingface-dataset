# aai-institute/streuobst-sam2.1-25cm

## Resumen

Streuobst-sam2.1-25cm es un modelo de segmentacion de imagenes especializado en la deteccion de Streuobstwiesen (prados de arboles frutales tradicionales) en ortofotos aereas RGB. Lo desarrolla el appliedAI Institute for Europe en el marco de su proyecto qgis-segment, un plugin de QGIS que localiza estas formaciones en imagenes aereas. Parte del checkpoint Segment Anything Model 2.1 (SAM 2.1) de Meta en su variante hiera-b+ y afina unicamente el codificador de imagenes sobre imagenes del Regionalverband Neckar-Alb (Baden-Wurtemberg).

El modelo resuelve un problema de segmentacion binaria muy especifico: dado un tile aereo de 1024 x 1024 px a 0,25 m/px (256 m x 256 m sobre el terreno), devuelve una puntuacion por pixel de probabilidad de ser prado de frutales. Se le indica mediante una caja delimitadora que cubre todo el tile, tanto en entrenamiento como en inferencia. Con 80,9 millones de parametros y un peso de 324 MB en float32, es un modelo ligero y desplegable en hardware modesto.

Su relevancia actual radica en que demuestra como un modelo fundacional de segmentacion (SAM 2.1) puede adaptarse mediante fine-tuning a un dominio muy alejado del natural (imagen aerea de teledeteccion) manteniendo la licencia Apache-2.0 y un coste computacional reducido. La version publicada mejora a la anterior en el vuelo de 2025 del LGL, que es el que se sirve hoy en dia, con un IoU agrupado de 0,601 frente a 0,552.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (Hiera image encoder con neck de piramide de caracteristicas, prompt encoder y mask decoder); modulos de memoria de video no usados |
| Parametros totales | 80,9 M (69,1 M en el codificador de imagenes, que es lo unico entrenado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 1024 x 1024 px) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes GGUF, int8 ni similares) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | archivo `.pt` (state dict bajo la clave `model`, float32, 324 MB; SHA-256 `ad68336f...d189a`) |

## Arquitectura y entrenamiento

El modelo es SAM 2.1 en su variante hiera-b+ (Ravi et al., 2024). La arquitectura consta de un codificador de imagenes Hiera con neck de piramide de caracteristicas (69,1 M de parametros), un codificador de prompts y un decodificador de mascaras. En el fine-tuning solo se entrenaron los pesos del codificador de imagenes, sin adaptadores; el codificador de prompts y el decodificador de mascaras se mantienen tal y como los publico Meta.

Los datos de entrenamiento son ortofotos digitales de Baden-Wurtemberg (LGL) en RGB, de dos vuelos: 2017 (comercializado como "DOP 2020", 0,20 m) y 2025 (0,20 m, open data del LGL), ambos remuestreados bilinealmente a 0,25 m. Las etiquetas de referencia son el censo Streuobst del RVNA de 2021 (13.083 poligonos) rasterizado sobre cada tile. El area de entrenamiento cubre 1.778 km² con 27.133 tiles de 256 m (6.541 con presencia de frutales). El split se hizo sobre el terreno, no por tile, con buffers de 256 m alrededor de los bloques de calibracion y test para evitar filtraciones.

El entrenamiento se ejecuto en una unica NVIDIA Tesla V100-SXM2 de 32 GB, con 27.936 pasos de optimizador, batch de 4 tiles (112.000 vistas de tile), aproximadamente 5,4 h de tiempo de reloj, precision mixta (float16 autocast), optimizador AdamW con weight decay 0,1 (sin decaimiento en sesgos ni layer norms), learning rate 5,5e-5 con decaimiento coseno hasta 5,5e-6 y decaimiento por capas de 0,87 por bloque del codificador. La funcion de perdida combina entropia cruzada binaria por pixel (peso 29,75) y Dice (peso 1), incluyendo un paso simulado de clic de correccion; en tiles sin frutales se aplica entropia cruzada a 0,3 del paso de un tile con frutales para que el modelo aprenda a devolver vacio.

## Capacidades

- Segmentacion binaria de prados de frutales tradicionales (Streuobstwiesen) en ortofotos aereas RGB.
- Procesamiento de tiles de 1024 x 1024 px a 0,25 m/px (256 m x 256 m sobre el terreno).
- Prompt mediante caja delimitadora que cubre el tile completo, con la misma formulacion en entrenamiento e inferencia.
- Salida de puntuacion logit por pixel (positivo = frutal), con umbral de decision documentado en `metadata.json`.
- Soporte de un paso simulado de clic de correccion durante el entrenamiento (no se documenta como capacidad interactiva en produccion).
- Integracion con el plugin de QGIS del proyecto, el servicio de inferencia y la CLI (`python -m streuobst.inference.inference --model sam2.1-25cm`).
- Carga programatica mediante `streuobst.inference.model_specs.load_model("sam2.1-25cm")`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni procesamiento de audio o video (los modulos de memoria de video de SAM 2.1 no se usan).

## Casos de uso

- Inventario y monitorizacion de prados de frutales tradicionales: el modelo segmenta estas formaciones en ortofotos actuales del LGL, permitiendo a administraciones y organizaciones conservacionistas cuantificar superficie y evolucion temporal sin fotointerpretacion manual.
- Plugin de QGIS para tecnicos forestales y agrarios: integrado en el flujo de trabajo del proyecto, permite a usuarios no expertos en vision por computador obtener capas vectoriales de frutales a partir de ortofotos cargadas en QGIS.
- Deteccion de cambios entre vuelos: al compartir rejilla de tiles los vuelos de 2017 y 2025, se pueden comparar segmentaciones para identificar perdida o ganancia de superficie de frutales, con IoU de 0,616 en el vuelo de 2017 y 0,601 en el de 2025.
- Planificacion de politicas de conservacion: la salida por pixel y el umbral de decision permiten generar mapas de probabilidad que alimentan estudios de fragmentacion del habitat y priorizacion de zonas a proteger.
- Investigacion en teledeteccion: sirve como baseline afinado de SAM 2.1 para segmentacion semantica en imagen aerea, util para comparar estrategias de fine-tuning de modelos fundacionales en dominios no naturales.
- Procesamiento por lotes a escala regional: con 80,9 M de parametros y pesos de 324 MB, se puede desplegar en una GPU de consumo para procesar los 1.728 tiles de un bloque de 6,1 km x 6,1 km en tiempos razonables.
- Validacion cruzada con censos oficiales: la comparacion con el censo Streuobst del RVNA de 2021 permite auditar la calidad del inventario y detectar discrepancias entre el registro y la realidad del terreno.

## Benchmarks y rendimiento

| Region | Vuelo | IoU agrupado (esta version) | IoU agrupado (version anterior) |
|---|---|---|---|
| Calibracion (nunca vista en entrenamiento) | 2025 | 0,601 | 0,552 |
| Test reservado (nunca visto en entrenamiento) | 2025 | 0,582 | 0,514 |
| Test reservado (nunco visto en entrenamiento) | 2017 | 0,616 | 0,622 |

Las metricas se obtuvieron a traves del procesamiento propio del plugin. La version anterior entrenaba solo con el vuelo de 2017. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de segmentacion como COCO o ADE20K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en float32 para los 80,9 M de parametros mas las activaciones de un tile de 1024 x 1024; cabe holgadamente en cualquier GPU de consumo moderna.
- GPU recomendadas: NVIDIA Tesla V100-SXM2 32 GB (la usada en entrenamiento), aunque para inferencia basta con una RTX 3060, RTX 4060, RTX 4090 o similar.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: el servicio de inferencia del proyecto qgis-segment, la CLI `python -m streuobst.inference.inference`, el plugin de QGIS y carga programatica via `streuobst.inference.model_specs.load_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| streuobst-sam2.1-25cm | 80,9 M | 1024 x 1024 px a 0,25 m/px | IoU 0,601 en calibracion (vuelo 2025) | Apache-2.0 | Hugging Face |
| facebook/sam2.1-hiera-base-plus | 80,9 M | 1024 x 1024 px | Segmentacion general zero-shot; sin fine-tuning especifico para ortofotos | Apache-2.0 | Hugging Face |
| Version anterior del modelo (solo vuelo 2017) | 80,9 M | 1024 x 1024 px | IoU 0,552 en calibracion (vuelo 2025) | Apache-2.0 | No referenciada en la informacion disponible |

No se dispone de datos de otros modelos de segmentacion especificos de prados de frutales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con ortofotos de Baden-Wurtemberg (Regionalverband Neckar-Alb); su generalizacion a otras regiones, sensores o condiciones de vuelo no esta validada.
- Solo procesa imagenes RGB a 0,25 m/px en tiles de 1024 x 1024 px con prompt de caja completa; no admite otros formatos de prompt ni resoluciones sin reentrenamiento o adaptacion.
- La salida es binaria (frutal / no frutal) con umbral de decision fijado en `metadata.json`; no distingue especies, edades ni estados de conservacion de los arboles.
- Riesgo de falsos positivos y negativos en bordes de tile y en zonas con arboles dispersos o mezclados con otros cultivos; el IoU de 0,601 en calibracion indica un margen de error considerable en produccion.
- No se documentan sesgos demograficos (no aplica), pero si un sesgo geografico y temporal claro hacia los vuelos de 2017 y 2025 del LGL.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye archivos `LICENSE` y `NOTICE` que deben conservarse con cada copia de los pesos.
- El codigo del proyecto qgis-segment aun no es publico en el momento de la ficha; las rutas `config/...` y `models/...` referenciadas en la model card no son accesibles hasta su publicacion.
- No dispone de capacidades de lenguaje, tool calling ni agentes; no debe evaluarse con benchmarks de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aai-institute/streuobst-sam2.1-25cm
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Paper de SAM 2 (Ravi et al., 2024): no disponible como enlace directo en la informacion proporcionada
- Repositorio del proyecto qgis-segment: no publico en el momento de la ficha
- appliedAI Institute for Europe: no disponible como enlace directo en la informacion proporcionada
