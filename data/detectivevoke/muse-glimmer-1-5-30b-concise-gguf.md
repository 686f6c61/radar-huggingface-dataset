# detectivevoke/Muse-Glimmer-1.5-30B-Concise-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Concise-GGUF es la version cuantizada en formato GGUF del modelo Muse-Glimmer-1.5-30B-Concise, un ajuste del modelo base Muse-Glimmer-1.5-30B orientado a reducir el numero de tokens de razonamiento sin perder precision. Lo publica el usuario detectivevoke en Hugging Face bajo licencia Apache 2.0, y esta pensado para su uso con llama.cpp y servidores compatibles con el formato GGUF.

El modelo resuelve un problema concreto: los modelos con modo de razonamiento extendido generan cadenas de pensamiento muy largas que encarecen la inferencia y aumentan la latencia. Segun la model card, esta variante "concise" reduce el consumo de tokens un 56% en HumanEval, un 57% en GSM8K y un 49% en llamadas a herramientas, manteniendo la precision del modelo original en las tres tareas.

El repositorio incluye cuantizaciones desde IQ1_M (7,1 GB) hasta BF16 (55,7 GB), ademas de un codificador de vision separado (mmproj) de 3,9 GB para entrada de imagenes. Los pesos completos declarados en los metadatos del Hub son 27.854.794.240 parametros, lo que corresponde a un modelo denso de aproximadamente 27,9B de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer con codificador de vision y modo de razonamiento, inferido de la pipeline image-text-to-text y de las etiquetas reasoning) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 32768, pero no se especifica el maximo del modelo) |
| Tipos de cuantizacion | IQ1_M, Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en dos partes dentro de la carpeta BF16/ |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B-Concise. Los metadatos indican que es un modelo de tipo image-text-to-text con capacidades de razonamiento y conversacion, con un codificador de vision independiente (mmproj) cuyos pesos, segun la model card, no han sido modificados respecto al modelo original. El modelo emplea etiquetas think para el modo de razonamiento y admite distintos niveles de esfuerzo de razonamiento (low, medium, high y xhigh), aunque solo se han evaluado los resultados con el nivel xhigh por defecto.

El ajuste "Concise" se centro en reducir la longitud de las cadenas de pensamiento manteniendo la precision. Segun la model card, las llamadas a herramientas se evaluaron sobre 250 preguntas de ToolACE no utilizadas en el entrenamiento, lo que sugiere que el ajuste incluyo datos de tool calling. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las cuantizaciones de IQ1_M a Q5_K_M se generaron con una importance matrix (imatrix) calculada sobre el conjunto de entrenamiento de wikitext-2, mientras que Q6_K y Q8_0 se produjeron sin imatrix. Las mediciones de perplejidad y divergencia KL se realizaron con llama-perplexity sobre el conjunto de test de wikitext-2 (100 fragmentos de 512 tokens).

## Capacidades

- Generacion de texto y razonamiento paso a paso con modo de pensamiento configurable (niveles low, medium, high y xhigh; solo xhigh fue evaluado).
- Generacion de codigo: en HumanEval el modelo Concise obtiene 162/162 respuestas correctas en dos semillas, frente a 161,0 de media del original.
- Razonamiento matematico: en GSM8K obtiene 246,0 de media sobre 250 preguntas, frente a 245,0 del original.
- Llamadas a herramientas (tool calling / function calling): 189,5 de media eligiendo la herramienta correcta sobre 200 preguntas, con 0 casos de JSON invalido o herramientas desconocidas.
- Capacidad de responder sin llamar a herramientas cuando la pregunta no lo requiere (28,5 de media sobre 50 preguntas).
- Entrada de imagenes: la pipeline es image-text-to-text y el repositorio incluye el codificador de vision mmproj, aunque la model card indica que la entrada de imagen y video no fue probada.
- Conversacion multi-turno: etiqueta conversational en los metadatos del Hub.
- Capacidades multilingues: no disponibles; la model card indica explicitamente que otros idiomas no fueron probados.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene la precision de HumanEval (162/162) consumiendo un 56% menos de tokens de razonamiento, lo que reduce coste y latencia en pipelines de CI/CD o asistentes de programacion integrados via llama-server.
- Agentes con llamadas a herramientas: con un 49% menos de tokens en tool calls y cero JSON invalidos en las pruebas, es adecuado para agentes que encadenan function calling en entornos con presupuesto de tokens ajustado.
- Razonamiento matematico en aplicaciones educativas o de calculo: GSM8K con 246,0 de media y cadenas de pensamiento mucho mas cortas, util para tutores automaticos que necesitan respuestas rapidas y verificables.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (16,9 GB) cabe en una GPU de 24 GB y Q3_K_M (13,7 GB) en una de 16 GB, lo que permite ejecutar un modelo de 27,9B en equipos de escritorio con llama.cpp.
- Asistente multimodal en local: con el mmproj de 3,9 GB se puede habilitar entrada de imagenes en llama-server, aunque la model card advierte de que esta capacidad no fue evaluada.
- Servidores de inferencia autoalojados: el formato GGUF y la compatibilidad con llama-server (-ngl 999, -c 32768, --jinja) facilitan el despliegue en entornos sin GPU de datacenter.
- Evaluacion comparativa de tecnicas de razonamiento conciso: el repositorio documenta metodologia de medicion (perplejidad, KL-divergence, top-token match) util para investigadores que estudian la eficiencia del razonamiento.

## Benchmarks y rendimiento

Resultados del modelo Concise frente al original, ejecutados en BF16 con vLLM 0.35.0, sampling recomendado (temperature 1.0, top_p 0.95, top_k 64), esfuerzo de razonamiento xhigh y dos semillas:

| Benchmark | Original | Concise |
|---|---|---|
| HumanEval (164), respuestas correctas | 161,0 | 162,0 |
| GSM8K (250), respuestas correctas | 245,0 | 246,0 |
| Tool calls, coincidencia exacta (200) | 174,5 | 172,5 |
| Tool calls, herramienta correcta (200) | 189,0 | 189,5 |
| Preguntas sin llamada respondidas sin herramienta (50) | 28,5 | 28,5 |
| JSON invalido o herramientas desconocidas | 0 | 0 |

Tokens consumidos (media de dos semillas, pensamiento y respuesta):

| Benchmark | Original | Concise | Cambio |
|---|---|---|---|
| HumanEval | 324.516 | 142.480 | -56% |
| GSM8K | 217.911 | 93.946 | -57% |
| Tool calls (250) | 122.860 | 62.181 | -49% |

Calidad de las cuantizaciones (perplejidad en wikitext-2, KL-divergence y coincidencia de token superior frente a BF16):

| Cuantizacion | Tamano | Perplejidad | KL-divergence | Top token match |
|---|---|---|---|---|
| IQ1_M | 7,1 GB | 15,62 | 0,969 | 62,6% |
| Q2_K | 10,7 GB | 7,63 | 0,178 | 83,5% |
| Q3_K_M | 13,7 GB | 7,08 | 0,065 | 89,7% |
| Q4_K_M | 16,9 GB | 6,76 | 0,017 | 94,6% |
| Q5_K_M | 19,8 GB | 6,73 | 0,005 | 96,9% |
| Q6_K | 22,9 GB | 6,73 | 0,003 | 97,7% |
| Q8_0 | 29,6 GB | 6,71 | 0,001 | 98,8% |
| BF16 | 55,7 GB | 6,71 | 0,000 | 100,0% |

La model card indica que las diferencias de precision entre original y Concise estan dentro del ruido entre ejecuciones. No se han publicado resultados de MMLU ni de otros benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,1 GB (IQ1_M) y 55,7 GB (BF16) segun cuantizacion; Q4_K_M ocupa 16,9 GB y Q3_K_M 13,7 GB.
- GPU recomendadas: para Q4_K_M, una GPU de 24 GB (por ejemplo RTX 4090 o A5000); para Q3_K_M, una GPU de 16 GB. Con BF16 se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: si, con Q3_K_M en 16 GB y Q4_K_M en 24 GB. La model card recomienda Q4_K_M como mejor equilibrio para una tarjeta de 24 GB y Q3_K_M para 16 GB.
- Opciones de despliegue: llama.cpp (build del 19 de diciembre de 2026 o posterior), llama-server con los flags -ngl 999 -c 32768 --jinja, y descarga con hf download. La model card cita vLLM 0.35.0 para las pruebas en BF16. No se mencionan Ollama ni TGI.
- Codificador de vision: mmproj-Muse-Glimmer-1.5-30B-Concise-BF16.gguf (3,9 GB), necesario solo para entrada de imagenes.
- Latencia y throughput estimados: no disponibles. La reduccion de tokens (49-57%) implica un ahorro proporcional en coste de generacion, pero no se publican cifras absolutas de latencia.
- Sampling recomendado: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es con el modelo original Muse-Glimmer-1.5-30B-Concise, del que este repositorio es una cuantizacion GGUF: mismos parametros (27,9B), misma licencia Apache 2.0 y mismo rendimiento en benchmarks, con la diferencia de que el formato GGUF permite ejecucion local en llama.cpp y reduce el tamano de pesos hasta 7,1 GB en IQ1_M.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Concise-GGUF | 27,9B | no disponible | Apache 2.0 | GGUF | HumanEval 162,0; GSM8K 246,0 |
| Muse-Glimmer-1.5-30B-Concise (original) | 27,9B | no disponible | Apache 2.0 | no disponible | HumanEval 161,0; GSM8K 245,0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; como todo modelo generativo, existe riesgo, especialmente en tareas fuera de los benchmarks evaluados.
- Capacidades no probadas: la model card indica explicitamente que no se probaron la entrada de imagen y video, los contextos largos, las ejecuciones largas de agentes multi-paso, otros idiomas ni los niveles de esfuerzo low, medium y high.
- Idiomas: no se especifican idiomas soportados y no se han probado otros idiomas distintos del ingles de los benchmarks.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- Cuantizaciones agresivas: IQ1_M (62,6% de coincidencia de token con BF16) y Q2_K (83,5%) degradan notablemente la calidad; la model card las desaconseja para uso productivo.
- Dependencia de version: los archivos requieren una build de llama.cpp del 19 de diciembre de 2026 o posterior.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.
- El modelo base es un ajuste de un tercero (detectivevoke) sobre Muse-Glimmer-1.5-30B; la procedencia y el entrenamiento del modelo original no se detallan en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/detectivevoke/Muse-Glimmer-1.5-30B-Concise-GGUF
- Modelo base: https://huggingface.co/detectivevoke/Muse-Glimmer-1.5-30B-Concise
- llama.cpp: no se proporciona enlace en la informacion disponible
- vLLM: no se proporciona enlace en la informacion disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
