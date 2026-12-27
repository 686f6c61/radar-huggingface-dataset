# LazyRig/Qwen4-35B-A3B-int8-ov

## Resumen

Qwen4-35B-A3B-int8-ov es una conversión a formato OpenVINO IR del modelo multimodal Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B), un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). La exportación la firma el autor LazyRig y aplica compresión de pesos simétrica INT8 (INT8_SYM) con ratio 1.0 sobre la revisión BF16 oficial.

El interés de esta variante radica en que permite ejecutar un MoE multimodal de gran tamaño sobre hardware Intel (CPU, GPU Arc y NPU) mediante OpenVINO y OpenVINO GenAI, con una ocupación de 53,33 GiB en disco y un impacto de cuantización bajo medido frente al BF16 de referencia: KL media de 0,02164 nats, 94,35 % de coincidencia en el token más probable y una perplejidad de 3,217 frente a 4,686 de la exportación INT4 de Intel.

La ficha se publica bajo Apache-2.0, igual que el modelo base, y su relevancia inmediata es que ofrece una alternativa de despliegue oficializada para entornos Intel con calidad de cuantización documentada y reproducible, aunque con validación restringida a hardware y versiones de runtime muy concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, modalidad imagen-texto (según tags del modelo base: qwen4_moe) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simétrica con cuantización solo de pesos (INT8_SYM, ratio 1.0); tokenizador y detokenizador fuera del alcance de la cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (exportación de 53,33 GiB); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token en inferencia frente a un modelo denso del mismo tamaño. La pipeline declarada es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto. No se dispone de detalles sobre el número de expertos, el mecanismo de enrutamiento, la composición del dataset de entrenamiento, el número de tokens vistos ni sobre si se aplicaron fases de RLHF o DPO: esos datos no están disponibles en la información proporcionada.

La variante aquí descrita es exclusivamente una conversión de formato y cuantización, no un reentrenamiento. Se generó desde la revisión BF16 oficial `849378c` con Optimum Intel (commit `c38cbc0`), Transformers 5.26.0 y NNCF 3.5.0, aplicando compresión de pesos simétrica INT8. La exportación resultante ocupa 53,33 GiB en disco (el repositorio completo, 58,1 GiB, incluye ficheros adicionales). El autor valida el modelo con OpenVINO 2027.0.0-24178 y OpenVINO GenAI 2027.0.0.0-1, y recomienda usar el nightly del 4 de diciembre de 2026 o posterior para los paquetes precompilados.

## Capacidades

- Generación de texto y razonamiento conversacional en modo multimodal (imagen y texto como entrada).
- Procesamiento de imagen combinado con texto (image-text-to-text), según la pipeline declarada.
- Cuantización con bajo impacto medido frente al BF16: 94,35 % de coincidencia top-1 y KL media de 0,02164 nats en 16.376 posiciones.
- Respuesta fiable en tareas de JSON estricto: 15/32 aciertos exactos, el mejor valor de las tres exportaciones comparadas.
- Ejecución sobre hardware Intel (CPU, GPU Arc, NPU) a través de OpenVINO y OpenVINO GenAI.
- Soporte de offload de expertos en el runtime de pruebas (70 % de offload de expertos usado en la suite de tareas).
- Tool calling, function calling, modo thinking, audio y capacidades de agente: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en estaciones de trabajo Intel: el modelo permite procesar entradas de imagen y texto con OpenVINO GenAI sobre GPU Intel Arc Pro B60 de 24 GB usando offload de expertos, sin necesidad de GPU NVIDIA.
- Asistentes conversacionales locales en entornos corporativos con hardware Intel: la cuantización INT8 reduce el requisito de memoria frente al BF16 y mantiene una perplejidad de 3,217 frente al BF16 de referencia.
- Extracción estructurada de información a JSON: el export obtiene 15/32 en tareas de JSON estricto, el mejor resultado de la comparativa publicada, lo que lo hace apto para pipelines que requieren salidas con tipos y valores exactos.
- Procesamiento de documentos con imagen y texto: la pipeline image-text-to-text permite alimentar capturas, escaneos o diagramas junto con instrucciones textuales para generar descripciones o resúmenes.
- Despliegue en Windows con OpenVINO: el autor lo ha probado en Windows con Intel Arc Pro B60 de 24 GB (build LazyRig v0.43-dev `20261204.22`), lo que habilita prototipos y demos en ese sistema operativo.
- Evaluación comparativa de cuantizaciones: el repositorio incluye tests de calidad de cuantización (pares de elección invertida, JSON estricto y fidelidad de siguiente token) que permiten decidir entre INT8, INT4M e INT4 de Intel con datos reproducibles.

## Benchmarks y rendimiento

La model card publica resultados de calidad de cuantización frente al BF16 de referencia `849378c` (dataset qwen4-quant-quality-tests y referencia KLD de eidonix):

| Export | Direct pairs ↑ | GenAI pairs ↑ | Exact JSON ↑ | Mean KL ↓ | P95 KL ↓ | Top-1 ↑ | PPL ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Intel INT4 | 4/32 | 7/32 | 12/32 | 0,51320 | 2,44921 | 77,28 % | 4,68612 |
| LazyRig INT4M | 11/32 | 11/32 | 15/32 | 0,03961 | 0,16854 | 92,36 % | 3,23977 |
| LazyRig INT8 (este export) | 10/32 | 9/32 | 15/32 | 0,02164 | 0,08502 | 94,35 % | 3,21700 |

Condiciones de la medición: la suite de 108 entradas usa pares de elección invertida y JSON estricto; un par solo cuenta si ambos órdenes de respuesta son correctos; una respuesta JSON debe coincidir en valor y tipos. Las cuatro últimas columnas comparan 16.376 posiciones frente a predicciones guardadas del BF16. La ejecución INT8 usó 70 % de offload de expertos, 2.048 tokens por llamada; las dos ejecuciones INT4 usaron 512 tokens por llamada sin offload de expertos. El autor advierte que estos resultados describen las configuraciones probadas y no aíslan el efecto del ancho de bits por sí solo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Espacio en disco: 53,33 GiB para la exportación OpenVINO IR (58,1 GiB de repositorio completo).
- Validación oficial: Windows con GPU Intel Arc Pro B60 de 24 GB, usando offload de expertos del 70 % en la suite de tareas.
- VRAM estimada para inferencia sin offload: no disponible en la información proporcionada. Con 35B de parámetros totales en INT8, el peso bruto ronda los 35 GB, por lo que no cabe íntegro en una GPU de 24 GB sin descarga de expertos a RAM.
- Compatibilidad con GPU consumer: el autor solo documenta la Arc Pro B60 (24 GB); no hay datos sobre RTX 4090 ni otras GPU consumer.
- GPUs recomendadas: no disponible más allá de la Intel Arc Pro B60 validada.
- Opciones de despliegue: OpenVINO 2027.0.0-24178 y OpenVINO GenAI 2027.0.0.0-1 (nightly del 4 de diciembre de 2026 o posterior para paquetes precompilados); el autor usó el build LazyRig v0.43-dev `20261204.22`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion (KL media) | Top-1 | Licencia | Formato |
|---|---|---|---|---|---|---|
| LazyRig Qwen4-35B-A3B-int8-ov (este) | 35B MoE (3B activos) | no disponible | 0,02164 | 94,35 % | Apache-2.0 | OpenVINO IR INT8 |
| LazyRig Qwen4-35B-A3B-int4m-ov | 35B MoE (3B activos) | no disponible | 0,03961 | 92,36 % | Apache-2.0 | OpenVINO IR INT4 |
| OpenVINO Qwen4-35B-A3B-int4-ov (Intel) | 35B MoE (3B activos) | no disponible | 0,51320 | 77,28 % | Apache-2.0 | OpenVINO IR INT4 |
| Qwen/Qwen4-35B-A3B (BF16, referencia) | 35B MoE (3B activos) | no disponible | referencia | referencia | Apache-2.0 | BF16 safetensors |

Las tres cuantizaciones comparadas derivan del mismo modelo base y comparten licencia. La INT8 de este repositorio obtiene la mejor KL media y la mejor coincidencia top-1, mientras que LazyRig INT4M lidera en pares de elección invertida (11/32 frente a 10/32 en directo). La INT4 de Intel queda muy por detrás en todas las métricas de fidelidad.

## Limitaciones y advertencias

- Las métricas publicadas provienen de una suite propia de 108 entradas y de 16.376 posiciones frente al BF16; no sustituyen a evaluaciones de benchmarks estándar, que no están disponibles.
- El autor advierte explícitamente de que los resultados no aíslan el efecto del ancho de bits: INT8 se midió con 70 % de offload de expertos y 2.048 tokens por llamada, mientras que los INT4 se midieron sin offload y con 512 tokens por llamada.
- La validación se restringe a Windows con Intel Arc Pro B60 (24 GB) y a versiones concretas de OpenVINO y OpenVINO GenAI; otros entornos no están documentados.
- Requiere versiones muy recientes del runtime: OpenVINO 2027.0.0-24178, OpenVINO GenAI 2027.0.0.0-1 y, para paquetes precompilados, el nightly del 4 de diciembre de 2026 o posterior.
- No hay información sobre idiomas soportados, sesgos, tasa de alucinación ni longitud de contexto, por lo que no se pueden evaluar esos riesgos con datos.
- El tamaño en disco (53,33 GiB) impide su despliegue en equipos con almacenamiento o memoria limitados sin offload.
- Licencia Apache-2.0: permite uso comercial siempre que se mantengan los avisos de licencia del modelo base y de esta derivación.
- Popularidad muy baja en el momento de la consulta (248 descargas, 1 like), sin comunidad de usuarios que haya reportado incidencias en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int8-ov
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
- Revisión BF16 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Tests de calidad de cuantización: https://huggingface.co/datasets/LazyRig/qwen4-quant-quality-tests/tree/7118f0be8bece5cc2b29999a6e7f1a2bab7e7543
- Predicciones de referencia KLD: https://huggingface.co/datasets/eidonix/Qwen4-35B-A3B-KLD-Reference/tree/fce0a8fd16402b8b9d89015aaac6afcb2c353c16
- Export INT4 de Intel: https://huggingface.co/OpenVINO/Qwen4-35B-A3B-int4-ov/tree/78cfc0cd7567ba7bb1d5b8823bb7de06d1ecde15
- Export INT4M del autor: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int4m-ov/tree/56630b9fe390ef6b771a26482818b06567af343c
- Commit de Optimum Intel usado: https://github.com/huggingface/optimum-intel/commit/c38cbc0d79968547d5a1aac43d3432129c5cec1b
