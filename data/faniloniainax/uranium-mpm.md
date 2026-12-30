# faniloniainax/uranium-mpm

## Resumen

`faniloniainax/uranium-mpm` no es un modelo de lenguaje neuronal, sino un paquete geoespacial publicado como repositorio de tipo Model en Hugging Face. Contiene un pipeline de deteccion de anomalias entrenado de forma no supervisada (escalado de variables, analisis de componentes principales e Isolation Forest) junto con cuatro capas GeoTIFF ya calculadas para la cartografia del potencial uranifero en Madagascar.

El paquete esta pensado para alimentar una API del proyecto: cuando se define la variable de entorno `HF_MODEL_REPO`, la API carga las capas GeoTIFF desde este repositorio. Su funcion es senalar combinaciones poco frecuentes de indicadores geoespaciales, no estimar probabilidades ni confirmar la presencia de uranio.

Es relevante como ejemplo de publicacion ligera (0,0 GB de pesos, sin checkpoint neuronal) orientada a servir datos derivados de un pipeline ya ajustado. El autor advierte que no existen medidas radiometricas, analisis geoquimicos directos ni inventario de yacimientos para un entrenamiento supervisado, y que las cartas solo cubren la zona de estudio configurada en Madagascar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline no supervisado de deteccion de anomalias (escalado, ACP e Isolation Forest); no es una red neuronal |
| Parametros totales | no disponible (el artefacto es `models/anomaly_pipeline.joblib`; no se publica recuento de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (documentacion en frances; salida en formato GeoTIFF) |
| Licencia | no disponible |
| Formato de pesos | `joblib` (`models/anomaly_pipeline.joblib`); capas de salida en GeoTIFF, sistema de referencia WGS84; configuracion en YAML (`configs/default.yaml`), estadisticas en JSON (`models/mask_stats.json`) y `manifest.json` |

## Arquitectura y entrenamiento

El componente central es un pipeline de anomalias no supervisado serializado con `joblib` que aplica escalado de variables, analisis de componentes principales (ACP) e Isolation Forest. El score resultante indica combinaciones poco frecuentes de indicadores geoespaciales. No se describe una red neuronal, un transformer ni un esquema de aprendizaje profundo.

No hay entrenamiento supervisado: el autor indica explicitamente que el proyecto no dispone de medidas radiometricas, analisis geoquimicos directos ni inventario de yacimientos. Tampoco se informa del numero de tokens, de la composicion del dataset ni de fases de RLHF o DPO. Las cartas de conocimiento y de consenso son resultados precalculados por el pipeline del proyecto, y el paquete incluye `models/mask_stats.json` con estadisticas de los indicadores y del masque terrestre.

## Capacidades

- Deteccion de anomalias sobre capas de indicadores geoespaciales mediante Isolation Forest.
- Reduccion de dimensionalidad con ACP como etapa previa al score de anomalia.
- Generacion de cuatro capas GeoTIFF precalculadas: score de conocimiento, score de anomalia, score de consenso y cobertura de datos, en WGS84.
- Definicion de pesos de los scores y reglajes del modelo mediante `configs/default.yaml`.
- Versionado y listado de capas mediante `manifest.json`.
- Integracion con una API externa que carga las capas GeoTIFF cuando `HF_MODEL_REPO` esta definido.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Priorizacion de zonas de exploracion: utilizar la capa de score de anomalia para ordenar areas donde los indicadores combinados son poco frecuentes y orientar campanas de reconocimiento geologico, teniendo presente que el score no implica presencia de uranio.
- Analisis de cobertura de datos antes de interpretar resultados: la capa de cobertura y la figura `assets/feature_stack_audit.png` permiten identificar indicadores que cubren una fraccion pequena de la zona de estudio y descartar interpretaciones sobre areas sin datos.
- Construccion de cuadros de mando geoespaciales: las tarjetas GeoTIFF en WGS84 son directamente consumibles por SIG (QGIS, ArcGIS) o por librerias de lectura raster para superponerlas a cartografia base.
- Comparacion entre enfoques: combinar las capas de conocimiento, anomalia y consenso permite contrastar tres criterios distintos sobre la misma zona y detectar discrepancias en la priorizacion.
- Integracion en una API de servicio: al definir `HF_MODEL_REPO`, el servicio carga las capas desde el paquete y expone los scores sin reentrenar el pipeline.
- Reproducibilidad del pipeline: el artefacto `joblib` acompanado de `mask_stats.json` y `default.yaml` permite replicar los calculos y auditar los pesos aplicados.
- Reutilizacion metodologica en otros proyectos: para nuevos estudios se requeriria reajustar el pipeline y regenerar las capas, ya que el paquete no calcula scores para zonas nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision, validacion cruzada ni comparaciones cuantitativas frente a otros metodos.

## Requisitos de hardware

- No requiere GPU: al no existir checkpoint neuronal, la inferencia del modelo no aplica a este paquete.
- Consumo de VRAM estimado: no disponible; el procesamiento es de lectura raster y el paquete ocupa 0,0 GB.
- Almacenamiento: depende de las cuatro capas GeoTIFF y del artefacto `joblib`, no cuantificado en la informacion disponible.
- CPU: suficiente para leer GeoTIFF, aplicar el pipeline `joblib` y ejecutar las rutinas de ACP e Isolation Forest.
- Memoria RAM: no disponible; dependera del tamano de las capas y de la resolucion de la zona de estudio.
- Opciones de despliegue: lectura como repositorio de tipo Model en Hugging Face mediante la variable `HF_MODEL_REPO`; consumo de los GeoTIFF con herramientas SIG (QGIS, GDAL); empaquetado con `python scripts/package_hf_model.py` para regenerar `README.md`, `uranium-mpm-bundle.zip` y el directorio `assets`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | faniloniainax/uranium-mpm | Modelos de prospectividad geologica supervisada | Modelos de vision por satelite de proposito general |
|---|---|---|---|
| Naturaleza | Pipeline no supervisado (ACP + Isolation Forest) y capas GeoTIFF | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Parametros | No aplica (no es red neuronal) | no disponible | no disponible |
| Contexto | No aplica | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Paquete descargable, 0 descargas y 0 likes en el momento de la consulta | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos.

## Limitaciones y advertencias

- Los scores son indicadores de rareza derivados de anomalias y no probabilidades; no prueban la presencia de uranio.
- Ausencia de datos de entrenamiento supervisado: no hay medidas radiometricas, analisis geoquimicos directos ni inventario de yacimientos.
- Cobertura geografica restringida a la zona de estudio configurada en Madagascar; el paquete no calcula scores para areas nuevas.
- Riesgo de misinterpretacion: los scores pueden leerse como predicciones de yacimientos si no se acompanan de la advertencia del autor.
- Licencia no especificada: no puede confirmarse ni restringirse el uso comercial a partir de la informacion disponible.
- Idiomas soportados no especificados; la documentacion esta en frances.
- Repositorio con 0 descargas y 0 likes, creado el 30 de diciembre de 2026: adopcion y mantenimiento no verificables.
- Sin resultados de benchmarks ni validacion cuantitativa publicada.
- Riesgo de sesgo asociado a la cobertura parcial de indicadores: las capas con menor cobertura espacial pueden dominar el score de anomalia en ciertas zonas, como sugiere la figura de auditoria de cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/faniloniainax/uranium-mpm
- Paper: no disponible
- Blog o documentacion adicional: no disponible
- Repositorio de codigo: no disponible (el script `scripts/package_hf_model.py` se menciona en la model card, sin URL)
- Demos: no disponible
- Recursos incluidos en el paquete (segun la model card): `models/anomaly_pipeline.joblib`, `models/mask_stats.json`, `predictions/` (capas GeoTIFF), `configs/default.yaml`, `manifest.json`, `assets/feature_stack_audit.png`, `assets/feature_diagnostics.png`, `assets/madagascar_uranium_mpm.png`
