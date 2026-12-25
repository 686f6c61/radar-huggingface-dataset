# 0xflicker/dst-mcp-models

## Resumen

`dst-mcp-models` es un repositorio de checkpoints de PyTorch publicados por el usuario 0xflicker para el proyecto [dst-mcp](https://github.com/0xFlicker/dst-mcp), un conjunto de herramientas locales de automatizacion y exploracion basadas en el protocolo MCP (Model Context Protocol) para el videojuego *Don't Starve Together*. No es un modelo de lenguaje: contiene dos redes neuronales de segmentacion semantica tipo UNet residual, una para el mapa de superficie (`surface_unet.pt`) y otra para las cuevas (`caves_unet.pt`), que predicen mapas de probabilidad de niebla de guerra y localizan puntos de interes (POI) sobre mapas nativos del juego.

Cada checkpoint tiene 9,76 millones de parametros y opera sobre mapas de 512x512 tiles rellenados con padding central a partir de mapas nativos de aproximadamente 425x425 a 477x477 tiles. La arquitectura combina un embedding aprendido de tiles, un codificador-decodificador residual de 5 etapas con GroupNorm y SiLU, y dos capas de self-attention tipo Transformer en el cuello de botella de 16x16 (256 tokens). El entrenamiento se realizo exclusivamente sobre observaciones reveladas de niebla de guerra, sin fuga de informacion no revelada.

Su relevancia practica reside en que mejora de forma medible la exploracion guiada por agentes en *Don't Starve Together*: en mapas de test no vistos, la tasa de exito al localizar POIs pasa de 14% a 64% en `poi_pigking` o de 0% a 46% en `poi_ancient_altar`, con ahorros de distancia de viaje de entre el 30% y el 92% en varios objetivos. El repositorio ocupa 0,1 GB e incluye un `manifest.json` con checksums SHA-256, tamanos en bytes, `taxonomy_hash` y metadatos de los modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet residual 1:1 con embedding de tiles, 5 etapas de codificador/decodificador (canales 32, 64, 128, 192, 256; GroupNorm + SiLU) y 2 capas de self-attention Transformer en el cuello de botella de 16x16 (256 tokens) |
| Parametros totales | 9,76 millones por shard (`surface` y `caves`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision/segmentacion, no de lenguaje; entrada fija de 512x512 tiles) |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints PyTorch en precision de entrenamiento, `bf16` en MPS) |
| Idiomas soportados | No aplica (modelo de segmentacion de mapas, sin capacidades linguisticas) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (`weights_only=True`), 37,3 MiB por shard, mas `manifest.json` con checksums SHA-256 |
| Tamano del repositorio | 0,1 GB |
| Libreria | PyTorch |
| Resolucion de entrada | 512x512 tiles (mapas nativos de ~425x425 a ~477x477 tiles con padding central, `PAD_SIZE = 16 x 32`) |
| Salida | Segmentacion semantica: 17 biomas + 26 POIs (surface) y 18 biomas + 20 POIs (caves) |

## Arquitectura y entrenamiento

Cada shard es una UNet residual nativa tile a tile de 9,76 millones de parametros, definida en `map_model/unet.py`. La entrada combina un embedding aprendido de tiles (con `padding_idx=0` para los tiles de niebla) con un codificador residual de 5 etapas de canales `[32, 64, 128, 192, 256]` usando GroupNorm y activaciones SiLU, seguido de un decodificador simetrico. En el cuello de botella de 16x16 se aplican dos capas de self-attention Transformer sobre 256 tokens. Los mapas nativos del juego (aproximadamente 425x425 a 477x477 tiles a 4 unidades de mundo por tile) se rellenan centralmente hasta 512x512; los mapas generados por el mundo superiores a 512 se filtran del dataset.

El dataset consta de 4.490 mapas de Overworld y 4.470 de Caves para entrenamiento (5.000 generados por shard offline, con 44 atipicos sobredimensionados filtrados), con particiones 90/5/5 independientes por shard y `taxonomy_hash = 3ad1b680272899b5`. El entrenamiento se realizo durante 30 epocas por shard en Apple Silicon MPS en `bf16`, con un `PoiTargetSmoother` en GPU. Una restriccion clave del diseno es que el modelo se entrena estrictamente sobre observaciones reveladas de niebla de guerra, sin fuga de informacion no revelada, lo que permite usarlo en linea durante la exploracion real.

## Capacidades

- Prediccion de mapas de probabilidad de niebla de guerra sobre mapas de *Don't Starve Together* (superficie y cuevas) a partir de tiles revelados.
- Segmentacion semantica de biomas: 17 biomas y 26 POIs en Overworld; 18 biomas y 20 POIs en Caves.
- Localizacion de puntos de interes concretos como `poi_pigking`, `poi_oasis`, `poi_pighouse`, `poi_gold_rock`, `poi_ancient_altar`, `poi_glowberry`, `poi_lightbulb` y `poi_ancient_guardian`.
- Guiado de exploracion basado en puntuacion de viaje: el heatmap de probabilidad de niebla alimenta una busqueda guiada por coste de desplazamiento en lugar de una busqueda ciega al frente mas cercano.
- Integracion con el servidor MCP de `dst-mcp` mediante herramientas como `dst_predict_map`, `dst_watch_pois` y `find_poi`.
- Inferencia local en PyTorch, sin dependencia de servicios en la nube.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo ni vision general fuera del dominio de mapas del juego.

## Casos de uso

- Exploracion automatizada de mapas en *Don't Starve Together*: el agente usa el heatmap de probabilidad de niebla para decidir hacia donde caminar, reduciendo la busqueda ciega al frente mas cercano. En mapas de test no vistos, la tasa de exito al encontrar `poi_pigking` sube de 7/50 (14%) a 32/50 (64%).
- Localizacion temprana de recursos estrategicos: en `poi_lightbulb` la tasa de exito es del 100% en ambos enfoques, pero la distancia de viaje media cae de 220 tiles a 17 tiles (ahorro del 92,3%) en episodios emparejados, lo que acelera la recoleccion en partidas largas.
- Planificacion de rutas en cuevas: el shard de cuevas localiza `poi_ancient_altar` en 23/50 mapas (46%) frente a 0/50 del baseline, y `poi_glowberry` en 35/50 (70%) frente a 29/50, con un ahorro de viaje del 72,3% (668 tiles a 185 tiles).
- Agentes MCP para investigacion en IA de juegos: el servidor `dst-mcp` expone `dst_predict_map`, `dst_watch_pois` y `find_poi`, de modo que un agente LLM externo puede consultar predicciones del mapa y coordinar acciones de exploracion en un bucle multi-paso.
- Evaluacion de politicas de exploracion: el repositorio incluye protocolos de benchmark sobre 100 mapas para localizacion de picos de niebla y 50 mapas por shard para exploracion estricta de 120 pasos solo con tiles revelados, util como banco de pruebas reproducible.
- Automatizacion de servidores dedicados y bots de asistencia: un bot puede mantener un mapa actualizado de la partida y avisar cuando un POI relevante entra en el area revelada, sin enviar datos del juego a terceros.
- Investigacion en segmentacion semantica con restricciones de visibilidad parcial: la formulacion de prediccion de niebla con cero fuga de informacion no revelada sirve como caso de estudio de aprendizaje bajo observabilidad parcial.

## Benchmarks y rendimiento

Evaluacion estricta sobre mapas de test no vistos: 100 mapas para localizacion de picos de niebla y 50 mapas por shard para exploracion de 120 pasos solo con tiles revelados. El ahorro de viaje se mide como distancia media ajustada por carreteras en episodios emparejados donde ambas politicas tuvieron exito.

| Shard | POI objetivo | Distancia al pico de test (top-1 / top-3) | Tasa de exito en 50 mapas (baseline a UNet) | Ahorro de viaje emparejado |
|---|---|---|---|---|
| Overworld | `poi_pigking` | 101,8 tiles / 79,0 tiles | 7/50 (14%) a 32/50 (64%, 4,6x) | No disponible (el baseline solo encontro 7 apariciones cercanas) |
| Overworld | `poi_oasis` | 126,3 tiles / 98,3 tiles | 8/50 (16%) a 28/50 (56%, 3,5x) | +50,7% (832 tiles a 410 tiles) |
| Overworld | `poi_pighouse` | 26,5 tiles / 14,6 tiles | 40/50 (80%) a 50/50 (100%) | +47,0% (303 tiles a 160 tiles) |
| Overworld | `poi_gold_rock` | 15,5 tiles / 6,0 tiles | 48/50 (96%) a 50/50 (100%) | +30,1% (292 tiles a 204 tiles) |
| Caves | `poi_ancient_altar` | 59,7 tiles / 42,9 tiles | 0/50 (0%) a 23/50 (46%) | No disponible (baseline 0/50) |
| Caves | `poi_glowberry` | 16,5 tiles / 7,3 tiles | 29/50 (58%) a 35/50 (70%) | +72,3% (668 tiles a 185 tiles) |
| Caves | `poi_lightbulb` | 5,1 tiles / 2,0 tiles | 50/50 (100%) a 50/50 (100%) | +92,3% (220 tiles a 17 tiles) |
| Caves | `poi_ancient_guardian` | 122,6 tiles / 100,6 tiles | 0/50 (0%) a 2/50 (4%) | No disponible (presupuesto de 120 pasos en las ruinas mas profundas) |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares, al no tratarse de un modelo de lenguaje. No se han publicado mediciones de latencia o throughput por inferencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Cada checkpoint pesa 37,3 MiB en disco y tiene 9,76 millones de parametros, por lo que la huella en memoria es del orden de decenas de megas en `bf16`/`fp32`, mas las activaciones de la UNet a 512x512; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el entrenamiento se realizo en Apple Silicon MPS en `bf16`; la inferencia es viable en CPU, en Apple Silicon y en GPUs NVIDIA/AMD de gama media y alta (la model card no detalla modelos concretos).
- Cabe en GPU consumer: si, por el tamano del modelo (9,76 M de parametros y 37,3 MiB por shard), es compatible con GPUs de consumo y con aceleracion integrada.
- Opciones de despliegue: servidor local de `dst-mcp` (`npm run map:serve`) con los checkpoints descargados via CLI de Hugging Face (`hf download 0xflicker/dst-mcp-models --include "map_unet/*.pt"`) o mediante `npm run map:download`; inferencia directa con PyTorch (`weights_only=True`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Requisitos del entorno del proyecto: Node >= 22 para el servidor MCP de `dst-mcp`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dst-mcp-models` (`surface_unet.pt`, `caves_unet.pt`) | UNet residual + Transformer en el cuello de botella | 9,76 M por shard | 512x512 tiles | 64% en `poi_pigking`, 100% en `poi_pighouse`, 46% en `poi_ancient_altar` (50 mapas) | No disponible | Hugging Face y GitHub |
| Baseline de busqueda al frente mas cercano | Heuristica sin aprendizaje | No aplica | Mapa revelado | 14% en `poi_pigking`, 80% en `poi_pighouse`, 0% en `poi_ancient_altar` | No aplica | Integrado en `dst-mcp` |

No se han identificado otros modelos comparables de segmentacion de mapas de *Don't Starve Together* en la informacion disponible.

## Limitaciones y advertencias

- Licencia no especificada en Hugging Face: no se puede asumir uso comercial sin consultar al autor del repositorio.
- El modelo esta restringido al dominio de *Don't Starve Together* (mapas de Overworld y Caves) y no sirve para tareas generales de vision, lenguaje o segmentacion.
- Rendimiento limitado en POIs de las zonas mas profundas: `poi_ancient_guardian` solo se encuentra en 2/50 mapas (4%) con un presupuesto de 120 pasos, lo que indica que objetivos muy lejanos al origen requieren mas pasos o politicas complementarias.
- Los mapas generados por el mundo de tamano superior a 512x512 tiles se filtran del dataset y quedan fuera de la distribucion de entrada del modelo.
- Riesgo de generalizacion fuera del generador de mundos de *Don't Starve Together*: el modelo se entrena con 4.490 mapas de Overworld y 4.470 de Caves generados con una taxonomia concreta (`taxonomy_hash = 3ad1b680272899b5`); cambios en el generador o en la taxonomia de biomas y POIs pueden degradar las predicciones.
- Las predicciones son probabilisticas (heatmaps de probabilidad de niebla) y deben usarse como guia, no como verdad absoluta, en agentes que tomen decisiones automatizadas.
- El repositorio no documenta cuantizaciones, latencias ni requisitos hardware medidos, por lo que las estimaciones de rendimiento en produccion deben validarse de forma empírica.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y actualizado en la misma fecha de creacion: es un artefacto reciente y sin validacion comunitaria amplia.
- El manifiesto `manifest.json` incluye checksums SHA-256; se recomienda verificarlos antes de cargar los pesos en un servidor MCP local.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0xflicker/dst-mcp-models
- Repositorio de codigo `dst-mcp`: https://github.com/0xFlicker/dst-mcp
- Documentacion del modelo MapUNet: https://github.com/0xFlicker/dst-mcp/blob/main/docs/MAP_UNET.md
- Demostracion Overworld Pig King (GIF): `media/map-unet-pigking.gif` (relativa al repositorio de Hugging Face)
- Demostracion Caves Ancient Pseudoscience Station (GIF): `media/map-unet-ancient-altar.gif` (relativa al repositorio de Hugging Face)
