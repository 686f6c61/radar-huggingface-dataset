# larsbackup/MUST_depth_cache_vggt

## Resumen

MUST_depth_cache_vggt no es un modelo generativo al uso, sino un artefacto de datos publicado por el usuario larsbackup: un cache de pseudo-etiquetas de profundidad (depth targets) generado para el proyecto MUST (cuyo articulo se denomina GEAR). Contiene, por cada una de las 37.645 secuencias de entrenamiento de la etapa 2 del world model de profundidad, un fichero `.npz` con mapas de profundidad y confianza calculados por VGGT-1B sobre las 10 imagenes de la secuencia (4 de contexto y 6 objetivo), de modo que todas las imagenes comparten una unica escala de profundidad relativa.

El paquete ocupa 109,7 GB y se distribuye empaquetado en 23 ficheros tar de aproximadamente 4,5 GiB, con los ficheros `.npz` organizados en subcarpetas por hash (`00` a `ff`). El codigo de MUST (`src/must/depth_world_model/`) localiza cada fichero mediante un hash de la lista de frames de la secuencia. La relevancia de este repositorio es de infraestructura: sirve como cache precalculado para reproducir o reentrenar el world model de profundidad del proyecto sin tener que volver a ejecutar VGGT-1B sobre el dataset original.

Es importante subrayar que no incluye imagenes de origen: solo mapas de profundidad de un canal y confianza, por lo que no es posible reconstruir las escenas originales a partir de este repositorio. La licencia es "other" y las condiciones de origen limitan el uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: cache de pseudo-etiquetas de profundidad generado con VGGT-1B (transformer de estimacion de profundidad multi-vista) |
| Parametros totales | No aplica al artefacto; el modelo generador (VGGT-1B) tiene 1.000 millones de parametros segun su nombre |
| Parametros activos | No aplica |
| Longitud de contexto | 10 frames por secuencia (4 de contexto + 6 objetivo) |
| Tipos de cuantizacion | No disponible (los arrays se almacenan en float16) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | other (uso solo para investigacion no comercial, por herencia de VGGT-1B, CC BY-NC 4.0) |
| Formato de pesos | `.npz` (NumPy) empaquetados en 23 ficheros `.tar`; arrays `depth` float16 (10, 294, 518), `conf` float16 (10, 294, 518), `paths` string JSON, `proc_hw` int64 (2,) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es la salida de una pasada de inferencia de VGGT-1B sobre 37.645 secuencias de video de conduccion del dataset interno ScenePilot. Para cada secuencia se ejecuto VGGT-1B una sola vez sobre las 10 imagenes completas, de forma que la profundidad resultante comparte una unica escala relativa por secuencia. La resolucion de procesamiento es 294 x 518 píxeles y cada fichero incluye, ademas del mapa de profundidad, un mapa de confianza (`conf`, con valores >= 1) y la lista de nombres de frame de origen relativos a la raiz de imagenes de ScenePilot.

La innovacion tecnica relevante es la generacion de pseudo-etiquetas coherentes en escala a nivel de secuencia, algo necesario para entrenar un world model de profundidad que predice frames futuros. El cache se organiza por hash SHA-1 de la lista de frames (dos primeros caracteres hexadecimales como subcarpeta) y se acompana de `manifest.tsv.gz` (ruta, bytes y tar de cada fichero), `SHA256SUMS.txt` con el hash de cada tar y `manifest_shard*.json` con la procedencia de las ejecuciones de cacheado. Los registros de ejecucion no se incluyen.

## Capacidades

- Almacenamiento de pseudo-profundidad relativa coherente por secuencia para 37.645 secuencias de conduccion.
- Mapas de confianza asociados a cada prediccion de profundidad.
- Trazabilidad de frames de origen mediante el array `paths` (nombres relativos, sin imagenes).
- Distribucion empaquetada con manifiestos y sumas de verificacion para integridad de descarga.
- Integracion directa con el codigo de MUST (`src/must/depth_world_model/`) mediante busqueda por hash.
- Vistas previas en escala de grises (`_previews/preview_*.png`) generadas solo a partir de `depth`.
- No incluye capacidades de generacion de texto, codigo, vision a color, tool calling ni agentes.

## Casos de uso

- Reentrenamiento del world model de profundidad de MUST: permite reconstruir el pipeline de la etapa 2 sin volver a ejecutar VGGT-1B sobre 37.645 secuencias, ahorrando el coste computacional de miles de inferencias.
- Reproduccion de resultados del articulo GEAR: el cache actua como entrada determinista para validar experimentos del world model de profundidad.
- Investigacion en world models para conduccion autonoma: sirve como conjunto de objetivos de profundidad relativa para entrenar modelos predictivos de escenas de trafico.
- Estudio de calibracion de profundidad multi-vista: los mapas de confianza permiten analizar la fiabilidad de VGGT-1B en secuencias de conduccion con movimiento ego-vehiculo.
- Desarrollo de funciones de perdida sensibles a la confianza: el par `depth`/`conf` facilita ponderar el error de profundidad por la certeza del profesor.
- Benchmarking de estimadores de profundidad alternativos: se puede comparar un nuevo estimador contra estas pseudo-etiquetas usando el mismo protocolo de 10 frames y escala compartida.
- Auditoria de integridad de datasets: los manifiestos y `SHA256SUMS.txt` permiten verificar descargas y mapear ficheros a sus tars de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 109,7 GB para el repositorio completo; se recomienda espacio adicional para descomprimir los 23 tars (hasta el doble durante la extraccion).
- Memoria RAM: no disponible; el procesamiento de ficheros `.npz` individuales es ligero (arrays float16 de 10 x 294 x 518), pero el entrenamiento del world model consumira la memoria del modelo correspondiente.
- GPU: no aplica para el uso del cache; para regenerar las pseudo-etiquetas haria falta ejecutar VGGT-1B (1.000 millones de parametros), lo que requiere GPU con VRAM suficiente, aunque el valor exacto no esta disponible.
- Cabe en GPU de consumo: no aplica al artefacto; depende del modelo que consuma el cache.
- Despliegue: descarga con `hf download larsbackup/MUST_depth_cache_vggt --local-dir MUST_depth_cache_vggt` y extraccion con `tar -xf` de cada `part_*.tar` en la carpeta que contiene `MUST/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Tamano | Contenido | Licencia |
|---|---|---|---|---|
| larsbackup/MUST_depth_cache_vggt | Cache de pseudo-etiquetas | 109,7 GB | 37.645 `.npz` de profundidad y confianza a 294 x 518 | other (solo investigacion no comercial) |
| facebook/VGGT-1B | Modelo de profundidad multi-vista | 1.000 millones de parametros | Pesos del estimador que genero el cache | CC BY-NC 4.0 |
| larsbackup/MUST_weights_* | Pesos del world model | no disponible | Pesos del modelo de profundidad de MUST | no disponible |

No se conocen otros caches de pseudo-profundidad publicos equivalentes en la informacion disponible.

## Limitaciones y advertencias

- No contiene imagenes de origen: solo profundidad y confianza de un canal; las escenas no se pueden reconstruir.
- La profundidad es relativa y con escala compartida por secuencia, no metrica absoluta.
- Las pseudo-etiquetas heredan los sesgos y errores de VGGT-1B, incluida su baja fiabilidad en regiones con poca textura o movimiento.
- El dataset de origen (ScenePilot) no se distribuye, lo que limita la reproducibilidad completa.
- Licencia "other" con uso restringido a investigacion no comercial por herencia de VGGT-1B (CC BY-NC 4.0); no apta para produccion comercial.
- Los manifiestos contienen rutas absolutas de un servidor antiguo, solo como procedencia; no deben usarse como rutas operativas.
- Los registros de ejecucion de cacheado no estan incluidos, lo que dificulta auditar el proceso de generacion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- El nombre del proyecto (MUST) difiere del nombre del articulo (GEAR), lo que puede generar confusion al buscar documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/MUST_depth_cache_vggt
- Modelo generador de las pseudo-etiquetas: https://huggingface.co/facebook/VGGT-1B
- Pesos del world model de MUST (referenciados en la model card): `larsbackup/MUST_weights_*` (no se proporciona URL directa)
