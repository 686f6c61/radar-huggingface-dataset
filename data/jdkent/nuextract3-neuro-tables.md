# jdkent/nuextract3-neuro-tables

## Resumen

table-peak-plucker (NuExtract3) es un ajuste fino del modelo numind/NuExtract3, desarrollado por el autor jdkent y mantenido bajo la organizacion neurostuff, orientado a la extraccion de coordenadas cerebrales desde tablas de resultados en articulos de neuroimagen. El modelo no solo localiza cada coordenada numerica impresa, sino que decide a que analisis estadistico pertenece cada una, informa del espacio de coordenadas y etiqueta cada estadistico. Resuelve un problema muy especifico del pipeline de neuroimagen: la conversion manual de tablas de picos en datos estructurados listos para metaanalisis (por ejemplo, en el ecosistema Neurosynth/NiMARE).

Tecnicamente es un modelo multimodal image-text-to-text de la familia Qwen3.5, con 4.539.265.536 parametros totales y pesos en safetensors, distribuido bajo licencia Apache 2.0. Su relevancia actual radica en que forma parte de la etapa `analyses` del flujo de ingestion ns-pond, donde se sirve con vLLM y se somete a reintentos con salida estructurada cuando la respuesta entra en bucle o no se puede parsear.

La version v24, la mas reciente, se centra en la agrupacion: decidir que coordenadas impresas forman un mismo analisis, corrigiendo errores de etiquetado de la v23 y anadiendo ejemplos generados que ensenan decisiones de agrupacion (filas "Cluster N", bloques de columnas, columnas de etiquetas frente a columnas de lobulo o hemisferio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5, con capas Mamba (tensores `A_log`, `dt_bias`, convoluciones y normas) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usa `--max-tokens 24000`; la fila mas larga observada tiene 15.876 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados, no adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de numind/NuExtract3 (revision `c99dc8f5641b866aa0192b6ea78f84bf9f3535f1`), un modelo multimodal de la familia Qwen3.5 que combina atencion con capas de tipo Mamba. Los pesos publicados son pesos fusionados: el ajuste LoRA tambien actualiza 177 tensores sobre los que LoRA no actua (`A_log`, `dt_bias`, convoluciones y normas de las capas Mamba), por lo que cargar solo el adaptador produciria resultados silenciosamente incorrectos.

El entrenamiento se realizo sobre el dataset privado `neurostuff/table-peak-plucker-nuextract3`, con commits concretos registrados en `provenance.json` por release. La v24 se entreno sobre el commit `4c18e9132f24363b9df33b58f6c3c6ef24153bd1` con 6.612 ejemplos que ensenan decisiones de agrupacion (unas 4.000 son "gemelos" generados: la misma tabla cambiando solo el banner o la columna decisiva). Se auditaron las etiquetas de la v23 que ensenaban errores de agrupacion: 148 ejemplos se reagruparon y 3 se descartaron. El entrenamiento uso 3 A100 con la misma receta que la v23, salvo `--max-tokens 24000`. Los pesos publicados corresponden al paso 1.800 de 2.398, elegido sobre la mitad de tuning de neurometabench antes de puntuar la mitad de test.

## Capacidades

- Extraccion de coordenadas cerebrales impresas en tablas de resultados de articulos de neuroimagen.
- Agrupacion de coordenadas por analisis estadistico (filas "Cluster N", bloques de columnas, columnas de etiquetas).
- Deteccion e informe del espacio de coordenadas (por ejemplo, MNI u otros).
- Etiquetado de cada estadistico asociado a las coordenadas.
- Procesamiento de entradas image-text-to-text (tablas como imagen mas texto).
- Salida estructurada compatible con `structured_outputs` de vLLM (plantilla como gramatica).
- Manejo de tablas largas: hasta 15.876 tokens en la fila mas larga del conjunto de entrenamiento.
- Integracion en pipelines de ingestion mediante la etapa `analyses` de ns-pond.

## Casos de uso

- Metaanalisis de neuroimagen: extraer automaticamente las coordenadas de picos de cientos de articulos y convertirlas en tablas estructuradas para NiMARE o Neurosynth, sustituyendo la transcripcion manual.
- Construccion de bases de datos de coordenadas: alimentar un repositorio (por ejemplo, NeuroStore) con picos etiquetados por analisis, espacio y estadistico, manteniendo la trazabilidad al paper original.
- Verificacion de tablas en revision sistematica: comprobar que las coordenadas reportadas en un manuscrito coinciden con las de las tablas de resultados citadas.
- Pipeline de ingestion ns-pond: usar el modelo en la etapa `analyses` con una peticion por tabla, servido con vLLM bajo un nombre versionado (`nu-v24`) y con reintento bajo gramatica y `repetition_penalty` 1.1 cuando la respuesta entra en bucle.
- Extraccion de coordenadas de estimulacion o ROI: al tratar cada fila de tres numeros como un punto, permite recuperar centros de ROI, objetivos de estimulacion o indices de voxel para un paso posterior de asignacion de roles.
- Curacion de datasets de entrenamiento: generar anotaciones iniciales de tablas que luego se auditan manualmente, como se hizo con las etiquetas de la v23.
- Analisis de tablas con estructura compleja: tablas con bloques de columnas encabezados por grupos o sesiones, o con columnas de contraste que inician un nuevo analisis en cada valor.

## Benchmarks y rendimiento

Resultados held-out, cada modelo con el prompt de produccion, decodificacion greedy y tolerancia de 2 mm:

| Modelo | neurometabench test (204 papers, 451 tablas): recall | grouping | loops | tablas fresh seed: exact | tablas fresh anatomy: exact |
|---|---|---|---|---|---|
| v23 | 74,0% | 94,8% | 1 | 86,7% | 100% |
| v24 | 73,8% | 96,1% | 1 | 88,0% | 100% |
| v23 con reintento restringido | 74,5% | 94,8% | 0 | | |
| v24 con reintento restringido | 73,8% | 96,1% | 0 | | |

En las 179 papers de test sin tabla en los datos de entrenamiento de ninguno de los dos modelos, la v24 obtiene 75,6% de recall y 95,9% de agrupacion, frente al 75,2% y 94,4% de la v23.

Evaluacion adicional sobre 200 tablas de produccion elegidas por errores de agrupacion (40 por forma de tabla, respuesta juzgada a ciegas):

| Forma de tabla | v23 agrupa bien | v24 agrupa bien |
|---|---|---|
| Filas "Cluster N" | 34 | 37 |
| Columna de etiquetas | 33 | 36 |
| Bloques de columnas encabezados por grupos | 28 | 31 |
| Bloques bajo sub-encabezados identicos | 28 | 29 |
| Columnas o bloques izquierda/derecha | 28 | 34 |
| Total | 151 | 167 |

El recall en esas tablas es similar: 94,8% para la v24 y 94,7% para la v23; la v24 corrige 19 y rompe 3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 4.539 millones de parametros, en FP16 rondaria los 9 GB solo de pesos, mas el coste de cache KV y del procesamiento de imagenes.
- GPU recomendadas: el autor entreno con 3 A100; para servicio en produccion se usa vLLM, lo que sugiere GPUs de datacenter (A100, H100) o equivalentes.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en cuantizaciones de 8 bits o menores, aunque no hay datos publicados al respecto.
- Opciones de despliegue: vLLM (usado en produccion por ns-pond, con `structured_outputs` y `repetition_penalty`); otros motores no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| table-peak-plucker (NuExtract3) v24 | 4.539 millones | no disponible | Extraccion de coordenadas en tablas de neuroimagen | Apache 2.0 | Hugging Face (neurostuff) |
| numind/NuExtract3 (base) | no disponible | no disponible | Extraccion de informacion estructurada multimodal | no disponible | Hugging Face |
| paragraph-peak-picker-nuextract3 | no disponible | no disponible | Extraccion de coordenadas en texto narrativo | no disponible | Hugging Face (neurostuff) |

## Limitaciones y advertencias

- La v24 pierde 0,7 puntos de recall frente a la v23 con reintento en la mitad de test; la mayor parte de la perdida se concentra en tablas cuyos bloques comparten un sub-encabezado ("t x y z") mientras la fila superior nombra un contraste distinto para cada bloque.
- En un paper de tuning (24814646) entra en bucle incluso con reintento y pierde 108 coordenadas.
- Pierde algunos signos menos impresos solo como relleno.
- Ambos modelos desplazan las filas cortas una columna.
- La v24 confunde en ocasiones clusters de componentes EEG, coloca un punto en el bloque equivocado o interpreta una tabla de distancias como coordenadas.
- Los pesos son fusionados: cargar solo un adaptador LoRA produciria resultados incorrectos por los 177 tensores de las capas Mamba.
- El dataset de entrenamiento es privado; solo se publica el commit exacto en `provenance.json`.
- No hay informacion publicada sobre sesgos, idiomas soportados ni cuantizaciones disponibles.
- El modelo esta especializado en un dominio muy estrecho (tablas de neuroimagen); su uso fuera de ese ambito no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdkent/nuextract3-neuro-tables (redirige a neurostuff/table-peak-plucker-nuextract3)
- Modelo base: https://huggingface.co/numind/NuExtract3
- Modelo hermano para coordenadas en texto: https://huggingface.co/neurostuff/paragraph-peak-picker-nuextract3
- Dataset de entrenamiento: https://huggingface.co/datasets/neurostuff/table-peak-plucker-nuextract3
- Repositorio ns-pond: https://github.com/neurostuff/ns-pond-ingestion-workflow
