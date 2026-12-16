# MVRL/Terrifi

## Resumen

TerriFi es un codificador de localizacion geoespacial desarrollado por MVRL (Territory Fields of the Earth) que particiona la superficie terrestre en territorios semanticamente coherentes de aproximadamente 3 km de lado, agrupando celdas vecinas con apariencia satelital similar. Cada territorio almacena un codigo corto que se decodifica mediante una red pequena compartida, lo que permite obtener embeddings de ubicacion de alta dimension (1.580 dimensiones) a partir de coordenadas, discos o poligonos arbitrarios.

El modelo resuelve el problema de representar ubicaciones de la Tierra de forma compacta y reutilizable para tareas de observacion terrestre: prediccion de variables climaticas, socioeconomicas o de cobertura del suelo a partir de coordenadas. A diferencia de enfoques como GeoCLIP o SatCLIP, TerriFi combina imagenes Sentinel-2, fotos terrestres MP-16 y datos climaticos CHELSA en capas modulares independientes, y permite actualizaciones locales de una region sin alterar el resto del mapa.

La relevancia actual reside en que ofrece inferencia exacta sobre areas (medias sobre discos y poligonos sin muestreo de puntos) ejecutable en CPU, con dos variantes publicadas: TerriFi (145 MB, 336.742 territorios) y TerriFi-Plus (407 MB, 985.730 territorios ponderados hacia zonas urbanas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de localizacion modular basado en territorios (mapa de territorios + codigos por territorio + decodificadores por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo geoespacial, no linguistico) |
| Licencia | terrifi-weights (licencia personalizada, etiquetada como "other") |
| Formato de pesos | safetensors (`terrifi-v1.safetensors`, `terrifi-plus-v1.safetensors`) |

## Arquitectura y entrenamiento

TerriFi no es un transformer de lenguaje sino un codificador geoespacial. Particiona la Tierra en territorios semanticamente coherentes (336.742 en la variante base, 985.730 en TerriFi-Plus con ponderacion urbana) combinando imagenes de satelite Sentinel-2, fotos terrestres MP-16 (y OpenStreetView-5M en la variante Plus) y clima CHELSA. Cada territorio almacena un codigo corto decodificado por una red pequena compartida por capa.

El embedding resultante tiene 1.580 dimensiones en la variante base, compuestas por Sentinel-2 (768), fotos MP-16 (768) y clima CHELSA (44). Cada fichero safetensors contiene el mapa de territorios, los codigos por territorio, los decodificadores de cada capa, 48 tipos de suelo y componentes PCA de pooling almacenados. La arquitectura es modular: permite anadir capas (satelite, fotos, clima) sin modificar las anteriores, y realizar actualizaciones locales de una region cuando llegan imagenes nuevas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, al no tratarse de un modelo de lenguaje. La model card menciona que los resultados superan a MIND+CP, GeoCLIP y SatCLIP en CoordBench y US-PolyBench.

## Capacidades

- Consultas por punto, disco y poligono: calcula embeddings en coordenadas exactas o medias de area sobre discos y poligonos arbitrarios (Shapely o GeoJSON), rapido en CPU y sin muestreo de puntos.
- Pooling adaptativo a la tarea: `AdaptiveScaleRidge` elige la escala espacial optima por objetivo (punto, 20 km, 80 km, 320 km o su media) mediante validacion cruzada.
- Integracion adaptativa para poligonos: `AdaptiveIntegration` aprende pesos por cada uno de los 48 tipos de suelo para reweightar promedios de poligono segun la tarea (por ejemplo, priorizar ciudades en tareas de renta).
- Capas modulares: combina satelite, fotos terrestres y clima en capas separadas; permite seleccionar una sola modalidad (`model.layout.columns("climate")`).
- Actualizaciones locales: refresca una region concreta (por ejemplo, tras un incendio) sin modificar el resto del mapa.
- Extraccion de caracteristicas tabulares: `region_features` devuelve media, desviacion tipica, cuantiles y log-area (3.241 dimensiones) para modelos lineales o tabulares.

## Casos de uso

- Prediccion de variables climaticas a partir de coordenadas: usar `model.multiscale(lat, lon)` con `AdaptiveScaleRidge` en modo regresion para estimar temperatura o precipitacion, aprovechando la capa CHELSA y la seleccion automatica de escala.
- Estimacion socioeconomica por region: aplicar `AdaptiveIntegration` sobre poligonos administrativos para predecir renta o poblacion, ponderando los territorios por tipo de suelo (urbano frente a rural).
- Analisis de cobertura del suelo: consultar embeddings de punto con la capa Sentinel-2 para clasificar tipos de cobertura, con `AdaptiveScaleRidge` en modo clasificacion.
- Monitorizacion post-incendio: ejecutar una actualizacion local de la region afectada para reflejar la nueva imagen satelital sin reconstruir el mapa global.
- Modelos downstream con caracteristicas geoespaciales: usar `region_features` como entrada de modelos tabulares o lineales en pipelines de ciencia de datos geoespacial.
- Segmentacion y consulta de areas arbitrarias: calcular medias exactas de embedding sobre poligonos Shapely/GeoJSON para estudios de area sin muestreo de puntos, con ejecucion en CPU.

## Benchmarks y rendimiento

La model card indica que TerriFi supera a MIND+CP, GeoCLIP y SatCLIP en CoordBench y US-PolyBench, y que TerriFi-Plus obtiene +0,05 R² sobre TerriFi en tareas socioeconomicas de CoordBench (0,387 frente a 0,336). No se han publicado resultados numericos detallados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: con `cache=True` (por defecto) TerriFi consume ~2,1 GB de RAM y TerriFi-Plus ~6,2 GB; con `cache=False` la decodificacion es bajo demanda con menor uso de memoria.
- GPU recomendadas: la model card indica que las consultas son rapidas en CPU; se admite `device="cuda"` de forma opcional. No se especifican GPU concretas recomendadas.
- Cabe en GPU consumer: si, aunque el modelo esta disenado para ejecutarse en CPU; no se documentan requisitos de VRAM especificos.
- Opciones de despliegue: libreria `terrifi` (instalacion via `pip install git+https://github.com/mvrl/Terrifi.git`), con API `terrifi.load()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/area | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TerriFi | Codificador de localizacion por territorios | 336.742 territorios (~3 km) | Supera a MIND+CP, GeoCLIP y SatCLIP en CoordBench y US-PolyBench | terrifi-weights | Hugging Face (MVRL/Terrifi) |
| TerriFi-Plus | Codificador de localizacion por territorios | 985.730 territorios (~3x mas fino, ponderado urbano) | +0,05 R² sobre TerriFi en CoordBench socioeconomico (0,387 vs 0,336) | terrifi-weights | Hugging Face (MVRL/Terrifi) |
| GeoCLIP | Codificador de localizacion | no disponible | Referencia comparativa en la model card | no disponible | no disponible |
| SatCLIP | Codificador de localizacion | no disponible | Referencia comparativa en la model card | no disponible | no disponible |
| MIND+CP | Codificador de localizacion | no disponible | Referencia comparativa en la model card | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: TerriFi-Plus esta ponderado hacia zonas urbanas, lo que puede infrarepresentar areas rurales o remotas en comparativa con la variante base.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el riesgo es de error de prediccion en tareas downstream segun la calidad del probe o integracion entrenada.
- Limitaciones de contexto o idioma: no es un modelo linguistico; no se documentan limitaciones de idioma.
- Restricciones de licencia: la licencia es "terrifi-weights" (etiquetada como "other"); no se detallan los terminos de uso comercial en la informacion disponible, por lo que debe revisarse antes de uso en produccion.
- Caveats para produccion: el uso de `cache=True` incrementa el consumo de memoria (~2,1 GB en TerriFi, ~6,2 GB en TerriFi-Plus); las actualizaciones locales requieren gestionar la coherencia del mapa de territorios; no se documentan benchmarks numericos completos.

## Enlaces

- Hugging Face: https://huggingface.co/MVRL/Terrifi
- GitHub: https://github.com/mvrl/Terrifi
- Demo interactiva: https://terrifi.vercel.app
- Dataset US-PolyBench: https://huggingface.co/datasets/MVRL/US-PolyBench
- Paper (arXiv): enlace no disponible en la informacion proporcionada
