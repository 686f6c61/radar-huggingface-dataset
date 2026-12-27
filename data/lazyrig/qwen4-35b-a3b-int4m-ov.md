# LazyRig/Qwen4-35B-A3B-int4m-ov

## Resumen

Qwen4-35B-A3B-int4m-ov es una exportacion cuantizada en OpenVINO del modelo Qwen4-35B-A3B de Qwen, un modelo de mezcla de expertos (MoE) multimodal de la familia Qwen4. La exportacion la ha realizado LazyRig con cuantizacion de solo pesos en precision mixta: INT4 asimetrico con tamano de grupo 128 para los expertos enrutados y precisiones seleccionadas por proyeccion (INT8 y BF16) para el resto de componentes. El paquete completo ocupa aproximadamente 38,51 GiB e incluye el modelo de lenguaje, los embeddings, los grafos de vision y un borrador MTP opcional.

El modelo resuelve el problema de desplegar un MoE multimodal de ~35B de parametros en hardware Intel (CPU, iGPU, NPU y GPU Arc) mediante OpenVINO y OpenVINO GenAI, sin necesidad de GPUs con gran cantidad de VRAM y manteniendo una fidelidad considerable respecto al BF16 original. Segun las pruebas del autor sobre 16.376 posiciones, la exportacion alcanza un 92,36% de coincidencia top-1 con el BF16 de referencia y una perplejidad de 3,23977.

Su relevancia actual radica en que demuestra que una cuantizacion por capas bien calibrada puede superar en calidad a la cuantizacion INT4 uniforme de Intel (92,36% frente a 77,28% de top-1 en la misma suite) manteniendo un tamano reducido, lo que facilita la inferencia local de modelos MoE multimodales en equipos de escritorio con GPU Arc Pro B60 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal de tipo transformer (image-text-to-text), exportada a grafos OpenVINO |
| Parametros totales | 35B (segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nombre del modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico (grupo 128) en expertos enrutados; INT8 con escalas FP16 en LM head y embeddings N-gram; precision mixta con overrides INT8/BF16 en proyecciones seleccionadas; BF16 en pesos de norma y tensores pequenos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (exportacion OpenVINO; biblioteca `openvino`) |
| Tamano del paquete | ~38,51 GiB (~61,8 GB en repositorio) |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 35B de parametros totales y 3B activos por token, segun la nomenclatura del repositorio. La exportacion de LazyRig conserva el modelo de lenguaje, los embeddings (incluidos embeddings N-gram en INT8 simetrico con escalas FP16), los grafos del codificador de vision y un borrador MTP (multi-token prediction) opcional para decodificacion especulativa. La cuantizacion es de solo pesos: la precision INT4 describe unicamente los pesos almacenados, y las operaciones de computo y la cache K/V no se ven afectadas por esa precision. El autor indica que los pesos de norma seleccionados y otros tensores pequenos se mantienen en BF16 original, con excepciones documentadas en el archivo de receta.

La receta de cuantizacion por capa, junto con los hashes de grafo, esta publicada en `quantization-recipe.json`. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO o refuerzo) no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): el paquete incluye los grafos de vision para entradas de imagen junto a texto.
- Razonamiento y cumplimiento estricto de formato: la suite de calidad del autor evalua problemas de eleccion invertida y tareas JSON estrictas, lo que indica capacidad para salidas estructuradas.
- Razonamiento multi-paso y tareas de siguiente token en contextos largos, con evaluacion sobre 16.376 posiciones.
- Decodificacion especulativa opcional mediante borrador MTP incluido en el export.
- Integracion como exportacion OpenVINO existente en LazyRig Server y en el ecosistema OpenVINO GenAI.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Modos especiales (thinking mode, audio, vision): vision confirmada; audio y thinking mode no disponibles.

## Casos de uso

- Inferencia multimodal local en equipos con GPU Intel Arc Pro B60 (24 GB): el paquete de ~38,5 GiB es compatible con el caso verificado por el autor en Windows con OpenVINO GenAI, permitiendo procesar entradas de imagen y texto en un equipo de escritorio sin GPU de centro de datos.
- Servidores de bajo coste con aceleradores Intel (CPU/GPU/NPU): el uso de OpenVINO IR permite ejecutar el modelo en hardware Intel sin CUDA, aprovechando la cuantizacion mixta para reducir huella de memoria frente al BF16.
- Asistentes de imagen-a-texto y analisis documental: la inclusion de grafos de vision habilita tareas como descripcion de imagenes, extraccion de informacion de capturas o escaneos y conversaciones sobre ellas.
- Generacion de salidas JSON estrictas: la evaluacion sobre tareas JSON estrictas (15/32 exactas) hace al modelo utilizable para pipelines que requieren respuestas parseables, como extraccion de campos o clasificacion estructurada, si bien con advertencias de fiabilidad.
- Despliegue como servicio gestionado con LazyRig Server: el autor indica que el repo se importa directamente como exportacion OpenVINO existente, lo que simplifica la puesta en produccion y la gestion de revisiones fijadas.
- Comparativas y validacion de cuantizaciones: el conjunto de pruebas de calidad (suite de 108 entradas y comparacion KL sobre 16.376 posiciones) sirve para validar experimentalmente cuantizaciones alternativas sobre Qwen4-35B-A3B.
- Uso en investigacion de MoE y cuantizacion mixta: la receta por capas y los hashes de grafo permiten reproducir y auditar experimentalmente la asignacion de precision.

## Benchmarks y rendimiento

Resultados de calidad publicados por el autor:

| Export | Direct pairs ↑ | GenAI pairs ↑ | Exact JSON ↑ | Mean KL ↓ | P95 KL ↓ | Top-1 ↑ | PPL ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Intel INT4 | 4/32 | 7/32 | 12/32 | 0,51320 | 2,44921 | 77,28% | 4,68612 |
| LazyRig INT4M (este export) | 11/32 | 11/32 | 15/32 | 0,03961 | 0,16854 | 92,36% | 3,23977 |
| LazyRig INT8 | 10/32 | 9/32 | 15/32 | 0,02164 | 0,08502 | 94,35% | 3,21700 |

Notas metodologicas: un par se considera correcto solo si ambas ordenaciones de respuesta son correctas. El JSON debe coincidir en valor y tipos. Las ultimas cuatro columnas comparan 16.376 posiciones con las predicciones guardadas del BF16 de referencia (Qwen4-35B-A3B en `849378c`); la KL va de BF16 a cada export en nats. El INT8 uso 2.048 tokens por llamada y 70% de offload de expertos; los dos INT4 usaron 512 tokens por llamada y sin offload de expertos. El autor advierte de que estos resultados describen configuraciones probadas y no aislan el efecto del ancho de bits. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: ~38,51 GiB para el paquete completo; repositorio de 61,8 GB en Hugging Face.
- VRAM estimada para inferencia: no se especifica valor exacto; el autor la valida en una GPU Intel Arc Pro B60 de 24 GB junto con el resto de componentes en memoria (OpenVINO GenAI), lo que indica que el modelo cabe en 24 GB en esa configuracion.
- GPU recomendadas: Intel Arc Pro B60 (24 GB) verificada por el autor; otras GPU Intel compatibles con OpenVINO GenAI no estan documentadas en la informacion disponible.
- Cabe en GPU de consumo: el autor no reporta pruebas en GPUs de consumo (RTX 4090, etc.). El caso confirmado es una GPU profesional Intel de 24 GB. Con 38,5 GiB en disco, el modelo no cabe por completo en una GPU de 24 GB sin offload de memoria o streaming; el autor menciona que el export INT8 uso 70% de offload de expertos y que los INT4 corrieron sin offload.
- Opciones de despliegue: OpenVINO GenAI (nightlies del 11 de diciembre de 2026) y LazyRig Server importando el export como OpenVINO existente. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Sistema operativo verificado: Windows con OpenVINO y OpenVINO GenAI nightlies coincidentes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Export | Tamano | Licencia | Precision efectiva | Top-1 vs BF16 | PPL | Disponibilidad |
|---|---|---|---|---|---|---|
| LazyRig INT4M (este export) | ~38,51 GiB | Apache-2.0 | INT4 asim. (experts) + precision mixta | 92,36% | 3,23977 | HF: LazyRig/Qwen4-35B-A3B-int4m-ov |
| Intel INT4 | no disponible en la info | presumiblemente Apache-2.0 (heredada) | INT4 uniforme | 77,28% | 4,68612 | HF: OpenVINO/Qwen4-35B-A3B-int4-ov (`78cfc0cd`) |
| LazyRig INT8 | no disponible en la info | Apache-2.0 | INT8 | 94,35% | 3,21700 | HF: LazyRig/Qwen4-35B-A3B-int8-ov (`72171de3`) |
| Qwen4-35B-A3B (BF16) | no disponible en la info | Apache-2.0 | BF16 | referencia | referencia | HF: Qwen/Qwen4-35B-A3B (`849378c`) |

En la misma suite de 108 entradas, el INT4M de LazyRig supera al INT4 de Intel en pares directos (11/32 frente a 4/32), pares GenAI (11/32 frente a 7/32) y JSON exacto (15/32 frente a 12/32), con una KL media 13 veces menor (0,03961 frente a 0,51320). Frente al INT8 de LazyRig, el INT4M queda ligeramente por debajo en top-1 (92,36% frente a 94,35%) y KL media (0,03961 frente a 0,02164), pero empata en JSON exacto (15/32) y gana en pares directos (11/32 frente a 10/32). El autor advierte de que estas comparaciones no aislan el efecto del ancho de bits, pues las configuraciones de inferencia difirieron (offload de expertos, tokens por llamada).

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: frente al BF16 de referencia pierde un 7,64% de coincidencia top-1 y eleva la KL media a 0,03961 nats.
- El rendimiento en tareas estrictas es limitado en terminos absolutos: solo 11/32 pares directos y 15/32 JSON exactos, muy lejos de la fiabilidad necesaria para pipelines criticos sin validacion posterior.
- Las pruebas de calidad se ejecutaron con configuraciones distintas entre exports (INT8 con 70% de offload de expertos y 2.048 tokens por llamada; INT4 sin offload y 512 tokens), por lo que las comparativas deben interpretarse con cautela.
- La exportacion se verifico unicamente en Windows con OpenVINO y OpenVINO GenAI nightlies del 11 de diciembre de 2026; el comportamiento en Linux, otras versiones o CPUs/NPUs no esta documentado y las nightlies pueden cambiar sin garantias de estabilidad.
- El requisito de usar nightlies concretas de OpenVINO y GenAI es un riesgo para produccion: conviene fijar versiones y revisiones del repositorio.
- La precision INT4 solo afecta a los pesos almacenados; la cache K/V y las operaciones de computo no son INT4, de modo que el consumo real de memoria en inferencia dependera de la implementacion.
- La arquitectura MoE con 3B activos y la cuantizacion pueden producir errores en tareas de razonamiento largo o de formato estricto; se recomienda validacion de salidas en produccion.
- La licencia Apache-2.0 permite uso comercial, pero la exportacion hereda las obligaciones de atribucion del modelo base; los datos de entrenamiento y el origen de datos del modelo base no se detallan en la informacion disponible.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.
- El repo tiene solo 100 descargas y 0 likes; se trata de una exportacion reciente (diciembre de 2026) con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int4m-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
- Receta de cuantizacion: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int4m-ov/blob/main/quantization-recipe.json
- Revision anterior del export: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int4m-ov/tree/9878b0fae3fe31a878d1f69ac43e191d4565d473
- Suite de tests de calidad: https://huggingface.co/datasets/LazyRig/qwen4-quant-quality-tests/tree/7118f0be8bece5cc2b29999a6e7f1a2bab7e7543
- Predicciones de referencia BF16: https://huggingface.co/datasets/eidonix/Qwen4-35B-A3B-KLD-Reference/tree/fce0a8fd16402b8b9d89015aaac6afcb2c353c16
- Export INT4 de Intel: https://huggingface.co/OpenVINO/Qwen4-35B-A3B-int4-ov/tree/78cfc0cd7567ba7bb1d5b8823bb7de06d1ecde15
- Export INT8 de LazyRig: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int8-ov/tree/72171de3d10726dc124f16b240e5ba0d48308f74
