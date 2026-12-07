# jdkent/nuextract3-neuro-tables

## Resumen

`jdkent/nuextract3-neuro-tables` es un ajuste fino del modelo multimodal `numind/NuExtract3` (4.539 millones de parametros) especializado en la extraccion de coordenadas cerebrales a partir de tablas de resultados en articulos de neuroimagen. Desarrollado por el usuario `jdkent` en el ecosistema neurostuff, el modelo resuelve un problema muy concreto: identificar cada coordenada impresa en una tabla, decidir a que analisis estadistico pertenece y reportar el espacio de coordenadas junto con las etiquetas de cada estadistico. Es relevante porque automatiza una fase del pipeline de ingesta de `ns-pond`, sustituyendo la lectura manual de tablas en meta-analisis de neuroimagen.

El modelo hereda la arquitectura de NuExtract3, que combina capas transformer con capas Mamba (hibrida), y se distribuye como pesos fusionados (no como adaptador LoRA). El autor advierte de que el ajuste tambien actualiza tensores que un adaptador LoRA no cubriria (`A_log`, `dt_bias`, convoluciones y normalizaciones de las capas Mamba), por lo que cargar solo el adaptador produciria resultados silenciosamente incorrectos.

La version actual (v23) se entrena sobre el dataset privado `neurostuff/table-peak-plucker-nuextract3` y se sirve con vLLM bajo el nombre versionado `nu-v23`. El repositorio tiene 27,3 GB y 68 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer + Mamba (heredada de NuExtract3) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `numind/NuExtract3` (revision `c99dc8f5641b866aa0192b6ea78f84bf9f3535f1`), un modelo image-text-to-text con arquitectura hibrida que combina atencion transformer con capas de estado (Mamba). El ajuste fino se realizo con LoRA mas el entrenamiento directo de los tensores Mamba (2 epocas, learning rate 1e-4, batch global de aproximadamente 33) sobre 3 GPU A100. Los pesos publicados son fusionados (merged weights), no adaptadores.

La version v23 se entrena sobre `neuro-tables` v23 (commit `56f8fd2`), que parte de los datos de v22 con dos cambios: (1) toda fila de tres numeros impresa se conserva como punto, independientemente de su rol (semillas, centros de ROI, picos de otros estudios, indices de voxel, objetivos de estimulacion), delegando la asignacion de roles a un paso posterior; de 4.006 tablas reales releidas, 935 cambiaron, con 2.811 coordenadas anadidas y 360 lecturas erroneas eliminadas; (2) los centros de semilla reciben un analisis propio denominado `Seed: <nombre>`, aunque solo 65 filas imprimen centro. Los pesos corresponden al paso 1.800 de 1.997, elegido sobre la mitad de tuning de neurometabench antes de puntuar la mitad de test. Cada release incluye un `provenance.json` que fija el commit exacto del dataset.

## Capacidades

- Extraccion de coordenadas cerebrales impresas en tablas de resultados de neuroimagen.
- Asignacion de cada coordenada a su analisis estadistico correspondiente (agrupacion).
- Deteccion del espacio de coordenadas (MNI, Talairach, etc.) y etiquetado de cada estadistico.
- Comprension de tablas con estructura variable, incluyendo filas de tres numeros con distintos roles.
- Procesamiento image-text-to-text, lo que permite tratar tablas como imagen ademas de texto.
- Salida estructurada compatible con gramaticas JSON (usada en el reintento con `structured_outputs` de vLLM).
- Capacidad conversacional multi-turno (tag `conversational`).
- No se documentan capacidades de tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Ingesta automatizada en pipelines de meta-analisis de neuroimagen: el modelo actua como etapa `analyses` de `ns-pond`, procesando una peticion por tabla mediante `coordinate_parsing.py` y devolviendo coordenadas agrupadas por analisis.
- Extraccion de picos de activacion en revisiones sistematicas: permite poblar bases de datos como BrainMap o Neurosynth a partir de tablas de articulos, reduciendo la lectura manual.
- Normalizacion de espacios de coordenadas: al reportar el espacio (MNI/Talairach), facilita la conversion y armonizacion posterior entre estudios.
- Control de calidad de tablas publicadas: la deteccion de lecturas erroneas (areas de Brodmann leidas como x, columnas desplazadas, copias en segundo espacio) sirve para auditar tablas antes de su publicacion.
- Extraccion de centros de semilla en estudios de conectividad: aunque la regla `Seed:` no se aplico correctamente en v23, el modelo separa tablas de semilla por semilla, util para estudios de conectividad funcional.
- Procesamiento por lotes con vLLM: el modelo se sirve bajo nombre versionado (`nu-v23`) y admite reintentos con decodificacion restringida por gramatica y `repetition_penalty` 1.1, adecuado para ejecuciones de gran volumen.
- Integracion en herramientas de curacion de datos neurocientificos: el formato de salida estructurado permite encadenar el modelo con validadores y pasos de asignacion de roles.

## Benchmarks y rendimiento

Resultados sobre la mitad de test de neurometabench (204 articulos, 451 tablas), bajo el prompt de produccion, decodificacion greedy y tolerancia de 2 mm:

| Modelo | Recall | Agrupacion | Bucles | Tablas de semilla nuevas (exactas) | Tablas de anatomia nuevas (exactas) |
|---|---|---|---|---|---|
| v21 | 73,0% | 93,6% | 0 | 24,0% | 100% |
| v22 | 73,7% | 94,5% | 0 | 87,3% | 100% |
| v23 | 74,0% | 94,8% | 1 | 86,7% | 100% |
| v23 con reintento restringido | 74,5% | 94,8% | 0 | no disponible | no disponible |

En coordenadas extraidas manualmente, v23 empata con v22 (diferencias dentro del ruido). En la mitad de tuning, v23 alcanzo 65,3% de recall frente al 63,4% de v22. El unico bucle detectado se recupera con decodificacion restringida por gramatica y `repetition_penalty` 1.1 (a 1.05 tambien funciona; a 1.2 se pierden puntos).

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parametros, en FP16 requiere aproximadamente 9 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: el autor entreno sobre 3 A100; para inferencia en produccion se usa vLLM, por lo que se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 o cuantizado; en GPUs de 8-12 GB requeriria cuantizacion agresiva.
- Opciones de despliegue: vLLM (usado en produccion por ns-pond, con `structured_outputs` para gramaticas); compatible con transformers (`AutoModelForCausalLM.from_pretrained`); no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| table-peak-plucker-nuextract3 (v23) | 4.539 M | no disponible | Extraccion de coordenadas en tablas de neuroimagen | apache-2.0 | Hugging Face |
| paragraph-peak-picker-nuextract3 | no disponible | no disponible | Extraccion de coordenadas en texto narrativo | no disponible | Hugging Face (neurostuff) |
| numind/NuExtract3 (base) | no disponible | no disponible | Extraccion estructurada generica | no disponible | Hugging Face |

El modelo hermano `neurostuff/paragraph-peak-picker-nuextract3` cubre el caso de coordenadas escritas en frases, complementario a este, que se centra en tablas. No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La regla de centros de semilla no funciono: en ninguna de las 28 tablas nuevas de semilla que imprimen centro, v23 emite un analisis `Seed:`; los centros se incluyen entre los picos conectados de la semilla, por lo que deben tratarse como posiblemente contaminantes.
- Riesgo de bucles: se detecto un caso en el que el modelo repite puntos hasta el limite de tokens; requiere reintento con gramatica y penalizacion de repeticion.
- Los pesos son fusionados y actualizan tensores Mamba que un adaptador LoRA no cubriria; cargar solo el adaptador produce resultados incorrectos sin aviso.
- Los pesos corresponden al paso 1.800 de 1.997, no al final del entrenamiento; los pesos finales pueden comportarse peor en tablas held-out.
- En coordenadas extraidas manualmente, la mejora respecto a v22 esta dentro del ruido estadistico.
- No se documentan sesgos, cobertura idiomatica ni rendimiento fuera del dominio de neuroimagen; el modelo esta especializado y no debe usarse como extractor generico.
- Licencia apache-2.0 permite uso comercial, pero el dataset de entrenamiento es privado y no se detalla su composicion completa.
- El modelo depende de un prompt de produccion concreto y de vLLM para el reintento estructurado; otros entornos pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdkent/nuextract3-neuro-tables
- Repositorio redirigido: https://huggingface.co/neurostuff/table-peak-plucker-nuextract3
- Modelo base: https://huggingface.co/numind/NuExtract3
- Modelo hermano (texto narrativo): https://huggingface.co/neurostuff/paragraph-peak-picker-nuextract3
- Dataset de entrenamiento: https://huggingface.co/datasets/neurostuff/table-peak-plucker-nuextract3/tree/v23
- Pipeline ns-pond: https://github.com/neurostuff/ns-pond-ingestion-workflow
