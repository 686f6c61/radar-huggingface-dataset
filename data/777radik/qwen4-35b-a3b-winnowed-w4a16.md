# 777Radik/Qwen4-35B-A3B-Winnowed-W4A16

## Resumen

Qwen4-35B-A3B-Winnowed-W4A16 es una cuantizacion de 4 bits (W4A16, solo pesos) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario 777Radik. Se distribuye en formato AWQ GEMM con grupo de 64 canales y punto cero, y esta pensada para su despliegue con vLLM. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35 000 millones de parametros totales y aproximadamente 3000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B.

La particularidad de esta version, denominada "Winnowed", es una correccion sobre la cuantizacion estandar: se han ajustado las escalas de salida de cinco expertos enrutados de la ultima capa (capa 39) para reducir el fenomeno de "sustitucion de palabras", en el que el modelo inserta palabras en ingles o caracteres chinos dentro de respuestas redactadas en otro idioma (por ejemplo, "судна构成" o "Ограничение并发"). No se han reentrenado pesos; el ajuste se aplica multiplicando una ganancia por canal en las escalas de grupo de `down_proj`, por lo que no anade coste en inferencia.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de correccion post-cuantizacion orientada a un problema concreto de confusion linguistica en modelos multilingues; por otro, advierte de que el checkpoint esta incompleto en el momento de su publicacion, ya que los shards de embeddings n-gram PLE (`model-ple-*.safetensors`, unos 41 GB) aun no se habian subido al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 40 capas de decoder, con embeddings n-gram PLE |
| Parametros totales | 35 000 millones (35B, segun nomenclatura) |
| Parametros activos | aproximadamente 3000 millones (A3B, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (4 bits solo pesos), AWQ GEMM, grupo de 64, con punto cero |
| Idiomas soportados | en, ru, zh, ja, ko, ar, hi, de, es, fr, it, pt, tr, vi, id |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AWQ, `quant_method: awq` en `config.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de decoder y enrutamiento por expertos. La nomenclatura indica 35B parametros totales con unos 3B activos por token, lo que situa el coste de inferencia en el rango de un modelo denso de 3B pese a la capacidad total de 35B. El checkpoint incluye embeddings n-gram PLE en shards separados (`model-ple-*.safetensors`, aproximadamente 41 GB), un componente adicional de representacion de tokens que forma parte del modelo base.

Esta version concreta no reentrena el modelo: aplica cuantizacion AWQ de 4 bits a todos los pesos de los expertos enrutados de las 40 capas del decoder y, sobre esa base, introduce una correccion en la capa 39. Se identificaron tres expertos (61, 109 y 175) cuya salida empujaba el siguiente token hacia el sistema de escritura de la respuesta y, en ocasiones, con demasiada poca fuerza, lo que provocaba inserciones de palabras en otro idioma. A cinco expertos de la capa 39 (61, 109, 122, 175 y 186) se les aplico una ganancia entrenada por canal de salida (2048 canales cada uno), multiplicada en las escalas de grupo de `down_proj`. Las ganancias medias aplicadas fueron 1,50 para los expertos 61, 109 y 175, y 1,00 para 122 y 186. No hay datos disponibles sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en 15 idiomas: ingles, ruso, chino, japones, coreano, arabe, hindi, aleman, espanol, frances, italiano, portugues, turco, vietnamita e indonesio.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que implica capacidades multimodales de entrada.
- Modo de razonamiento con etiquetas think, desactivable en generacion (las pruebas del autor usan thinking off).
- Generacion de codigo y matematicas: no se documenta de forma explicita en la informacion disponible, aunque es esperable en un modelo de esta familia; no hay datos que lo confirmen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad multilingue con correccion especifica de confusion linguistica en ruso, arabe, hindi, coreano, chino, japones, aleman, espanol, frances, italiano, portugues, turco, vietnamita e indonesio.

## Casos de uso

- Generacion de contenido multilingue de calidad: el ajuste de la capa 39 reduce las inserciones de palabras en ingles o caracteres chinos en respuestas en ruso (WPR del 76,0 % en crosslingual frente al 45,3 % de la cuantizacion estandar), lo que lo hace adecuado para redaccion en ruso, arabe o hindi sin contaminacion de script.
- Atencion al cliente en mercados no angloparlantes: con 15 idiomas soportados y una mejora medible en la tasa de respuestas integramente en el idioma solicitado, puede gestionar conversaciones multi-turno en ruso, espanol, frances o italiano con menor riesgo de mezclar idiomas.
- Traduccion y localizacion asistida: la reduccion de sustituciones de palabras lo hace util para generar borradores de traduccion en idiomas de script no latino (ruso, arabe, hindi, coreano, japones), donde el problema era mas acusado.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse en extraccion y descripcion de contenido a partir de imagenes combinadas con instrucciones textuales.
- Despliegue en produccion con vLLM: el formato AWQ W4A16 y la ausencia de coste adicional en inferencia de la correccion (la ganancia se absorbe en las escalas de grupo) permiten servirlo con vLLM en GPUs de capacidad media-alta sin penalizacion de latencia respecto a la cuantizacion estandar.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para investigar correcciones post-cuantizacion sobre modelos MoE, comparando el comportamiento de W4 estandar, Winnowed y NVFP4 con los mismos scripts de evaluacion.
- Generacion de texto multimodal en entornos con restricciones de memoria: la cuantizacion de 4 bits reduce la huella de los 35B parametros totales, aunque los shards PLE de 41 GB deben tenerse en cuenta en el presupuesto de almacenamiento y carga.

## Benchmarks y rendimiento

Los resultados proceden del Language Confusion Benchmark (LCB), con 6586 prompts en 15 idiomas, decodificacion greedy, thinking off y limite de 768 tokens nuevos. Aproximadamente el 43 % de las respuestas alcanzaron el limite de tokens en todos los brazos. Las metricas son LPR (line-level pass rate: proporcion de respuestas con todas las lineas en el idioma solicitado) y WPR (word-level pass rate: proporcion de respuestas sin palabras en ingles, solo para idiomas de script no latino).

Resultados crosslingual (prompt en ingles, respuesta en el idioma objetivo), seleccion de idiomas:

| Idioma | W4 LPR | W4 WPR | Winnowed LPR | Winnowed WPR | NVFP4 LPR | NVFP4 WPR |
|---|---|---|---|---|---|---|
| ru | 86,7 | 45,3 | 90,1 | 76,0 | 85,4 | 55,1 |
| ar | 87,0 | 58,6 | 89,6 | 68,9 | 87,0 | 68,4 |
| hi | 80,5 | 45,8 | 80,9 | 50,3 | 81,0 | 41,0 |
| ko | 82,3 | 57,8 | 82,3 | 57,8 | 83,0 | 57,1 |
| zh | 59,9 | 74,5 | 57,2 | 77,1 | 59,5 | 77,9 |
| ja | 72,6 | 51,8 | 71,4 | 42,7 | 69,2 | 46,4 |
| todos | 75,1 | 55,6 | 75,7 | 62,1 | 75,3 | 57,7 |

Resultados monolingues (prompt y respuesta en el mismo idioma), seleccion:

| Idioma | W4 LPR | W4 WPR | Winnowed LPR | Winnowed WPR | NVFP4 LPR | NVFP4 WPR |
|---|---|---|---|---|---|---|
| ru | 91,0 | 69,2 | 96,0 | 89,6 | 93,0 | 64,5 |
| ar | 94,0 | 76,9 | 91,3 | 84,1 | 95,0 | 74,9 |
| ko | 98,0 | 75,5 | 95,0 | 81,1 | 91,0 | 82,4 |
| ja | 86,0 | 51,2 | 84,0 | 57,1 | 82,0 | 65,9 |
| todos | 85,5 | 69,5 | 85,1 | 73,8 | 85,7 | 72,0 |

El propio autor advierte de un ruido entre ejecuciones de 1 a 13 puntos en los subconjuntos de chino y japones (media de 3 repeticiones), por lo que diferencias de pocos puntos entre ejecuciones individuales no son significativas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los 35B parametros en W4A16 ocupan aproximadamente 17,5 GB de pesos, mas overhead de activaciones, cache KV y los shards PLE. El modelo completo requiere ademas cargar los embeddings n-gram PLE de unos 41 GB, lo que eleva el requisito de almacenamiento y memoria de forma significativa.
- El autor indica que el modelo base en BF16 no cabe en su host de pruebas como modelo completo en vLLM, lo que sugiere requisitos de memoria superiores a los de una GPU consumer unica para la version sin cuantizar.
- GPU recomendadas: no disponible de forma explicita. Por el tamano, una GPU de 24 GB (RTX 4090) podria alojar los pesos cuantizados, pero la carga de los shards PLE y las activaciones hacen probable que se necesiten GPUs de 40-80 GB (A100 40/80 GB, H100) para un despliegue completo en vLLM.
- Despliegue: vLLM es la libreria indicada (`library_name: vllm`), con carga como AWQ (`quant_method: awq`). No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Winnowed-W4A16 | 35B totales, ~3B activos | no disponible | AWQ W4A16, grupo 64 | Apache 2.0 | Hugging Face, checkpoint incompleto (faltan shards PLE) |
| Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| NVFP4 "Basalt" (tercero) | 35B totales, ~3B activos | no disponible | NVFP4 | no disponible | Hugging Face |

La comparativa de rendimiento entre estas variantes se limita al LCB descrito arriba: Winnowed mejora el WPR agregado crosslingual (62,1 frente a 55,6 de W4 y 57,7 de NVFP4) y el monolingue (73,8 frente a 69,5 y 72,0), con un LPR practicamente identico entre las tres variantes. No hay datos de benchmarks de capacidades generales para comparar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Checkpoint incompleto en el momento de la publicacion: los shards `model-ple-*.safetensors` (unos 41 GB) aun no estaban subidos, por lo que el modelo no cargara hasta que esten disponibles, aunque `model.safetensors.index.json` ya los referencia.
- Confusion linguistica persistente: la correccion mejora el WPR pero no elimina el problema; en japones crosslingual el WPR de Winnowed (42,7) es peor que el de W4 (51,8), y en chino el LPR baja ligeramente (57,2 frente a 59,9).
- Ruido de evaluacion: el autor reporta una dispersion de 1 a 13 puntos entre repeticiones en chino y japones, por lo que las diferencias pequenas entre ejecuciones no deben interpretarse como mejoras reales.
- Truncamiento: cerca del 43 % de las respuestas alcanzaron el limite de 768 tokens y se puntuaron sobre texto truncado, lo que puede infraestimar la calidad real en respuestas largas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos de esta escala.
- Limitaciones de contexto: la longitud de contexto no se documenta, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0, permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y de los componentes PLE antes de produccion.
- Ausencia de benchmarks de capacidades generales (razonamiento, codigo, matematicas): no se puede evaluar el rendimiento del modelo fuera del ambito de confusion linguistica con los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/777Radik/Qwen4-35B-A3B-Winnowed-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Language Confusion Benchmark: https://github.com/for-ai/language-confusion
