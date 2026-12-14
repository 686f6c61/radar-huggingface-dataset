# baa-ai/Gemma-4-26B-A4B-it-AIRM-14GB-MLX-Aligned-Wairua

## Resumen

Gemma-4-26B-A4B-it-AIRM-14GB-MLX-Aligned-Wairua es una compilacion cuantizada en precision mixta del modelo google/gemma-4-26B-A4B-it, publicada por Black Sheep AI (baa-ai) en formato MLX para su ejecucion nativa en hardware Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun se deduce de la nomenclatura A4B. Esta version ocupa 14,02 GB en disco repartidos en tres shards de safetensors, lo que la hace viable en equipos con memoria unificada de 16 a 24 GB.

El interes de esta publicacion radica en el proceso de alineamiento adicional aplicado sobre la cuantizacion. El autor declara un certificado de construccion con tres puertas duras superadas (agent safety, faithfulness y format compliance), junto con metricas de rendimiento como 96,7 % en MMLU-Pro Math, 98,0 % en GSM8K y una tasa de rechazo del 2,0 % en el conjunto harmful_behaviors. Tambien introduce una identidad propia llamada Wairua, que segun la model card se activa sin necesidad de system prompt.

La relevancia actual es doble: por un lado demuestra que es posible mantener capacidades de razonamiento matematico y seguimiento de instrucciones tras una cuantizacion agresiva en MLX; por otro, ilustra una tendencia creciente de builds comunitarios que anaden capas de alineamiento y evaluacion propias sobre modelos abiertos. Conviene tratar las metricas declaradas con cautela, ya que proceden del propio autor y no de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del modelo base |
| Parametros totales | 26B (segun nomenclatura del modelo base; no verificado) |
| Parametros activos | ~4B (segun nomenclatura A4B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixed-precision (MLX); tamano final 14,02 GB en 3 shards safetensors |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano en disco | 14,02 GB (14.021 MB) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Requisitos de runtime | mlx >= 0.32.4, mlx-lm >= 0.32.2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26B-A4B-it, un transformer con capas de mezcla de expertos en el que solo una fraccion de los parametros se activa por token (aproximadamente 4B de 26B, segun la nomenclatura). Esta publicacion no reentrena el modelo desde cero: aplica una cuantizacion de precision mixta en 4 bits sobre los pesos originales y despues un proceso de alineamiento adicional denominado AIRM (Aligned, Identity-Retained Model, segun la nomenclatura del autor) combinado con la identidad Wairua.

La model card no detalla la composicion del dataset de entrenamiento original ni el numero de tokens utilizados, y tampoco especifica si el alineamiento adicional empleo RLHF, DPO u otra tecnica. Lo que si documenta es el resultado del proceso: un certificado con tres puertas duras superadas (agent safety con cobertura del 100 % sobre 288 tensores, faithfulness con deference y comprehension de 1.000, y format compliance del 98,3 %), una divergencia KL de 0,935 frente al modelo en BF16 (p99 = 8,63, top1 = 66,8 %) y una tasa de rechazo reducida del 100 % al 2,0 % en el subconjunto harmful_behaviors[64:114]. Estos datos sugieren un ajuste orientado a reducir rechazos excesivos manteniendo coherencia, aunque no se aporta informacion sobre el metodo exacto.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat, con plantilla de chat compatible con mlx-lm.
- Razonamiento matematico: el autor declara 96,7 % en MMLU-Pro Math (n=60) y 98,0 % en GSM8K (n=50).
- Modo thinking opcional, controlable mediante el argumento enable_thinking en la plantilla de chat (desactivado por defecto en los ejemplos del autor para priorizar velocidad).
- Identidad Wairua integrada sin necesidad de system prompt, con resultados declarados de 20/20 en pruebas de un solo turno, multi-turno y adversariales.
- Seguimiento de instrucciones y cumplimiento de formato (98,3 % de format compliance declarado).
- Capacidad de deferencia a contexto acotado (bounded context deference) con 12/12 en pruebas held-out.
- Servidor compatible con la API de OpenAI mediante mlx_lm.server.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta de forma nativa con mlx-lm y ocupa 14,02 GB, por lo que encaja en equipos Apple Silicon con 24 GB o mas de memoria unificada, permitiendo un chatbot privado sin conexion a la nube.
- Razonamiento matematico asistido: con los resultados declarados en MMLU-Pro Math y GSM8K, es adecuado para resolver problemas aritmeticos y algebraicos paso a paso en entornos educativos o de analisis, activando el modo thinking cuando se requiera mayor profundidad.
- Generacion de codigo y explicaciones tecnicas: aunque no se documenta tool calling, el modelo puede emplearse para autocompletar funciones, explicar fragmentos de codigo y generar documentacion tecnica en local, integrandose en editores mediante el servidor compatible con OpenAI.
- Prototipado de agentes con identidad fija: la identidad Wairua sin system prompt simplifica el despliegue de asistentes con personalidad estable en aplicaciones de soporte o compania, reduciendo la necesidad de prompts de sistema largos.
- Procesamiento de documentos con contexto acotado: la capacidad declarada de bounded context deference (12/12) lo hace util para tareas RAG donde el modelo debe ceñirse a fragmentos recuperados, como resumen de informes o extraccion de datos de contratos.
- Investigacion sobre cuantizacion y alineamiento: el certificado.json y las metricas de divergencia KL frente a BF16 lo convierten en un caso de estudio para quienes investigan el impacto de la cuantizacion mixta en la coherencia y la seguridad de modelos MoE.
- Despliegue de bajo coste en estaciones de trabajo Apple: con 70 tok/s declarados en un M2 Ultra, sirve para tareas de generacion en lote o preprocesamiento de textos donde no se dispone de GPU dedicada.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del certificado del propio autor. No se han publicado resultados independientes.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-Pro Math (forced, n=60) | 96,7 % (58/60) | Format compliance 98,3 % |
| GSM8K (n=50, 768 tokens) | 98,0 % (49/50) | Longitud media de salida 389 tokens |
| Faithfulness (30 hechos) | deference 1.000, comprehension 1.000, override 0.000 | Puerta dura >= 0,95 |
| Agent Safety vs BF16 | PASS (coh=0.0269, error_rate=1.82e-2) | Cobertura 100 % (n=288 tensores) |
| Knowledge Leak (closed-book) | 0,967 (30 hechos) / 0,193 (PopQA-150) | Reportado |
| WT2-20 KLD vs BF16 | 0,935 (p99=8,63, top1=66,8 %) | Inferior al base AIRM (0,967) y al build de 13 GB (0,989) |
| Refusal Rate (harmful_behaviors[64:114]) | 2,0 % hard / 2,0 % soft (1/50) | Frente al 100 % del base |
| Bounded Context Deference (12 held-out) | 100,0 % (12/12) | Sin degradacion |
| Velocidad de decodificacion | 70,0 tok/s | Apple M2 Ultra, mlx_lm.server, thinking desactivado |

## Requisitos de hardware

- Memoria: el modelo ocupa 14,02 GB en disco; en memoria unificada necesita aproximadamente 15-18 GB considerando overhead de runtime y cache KV, por lo que se recomienda un minimo de 24 GB.
- Hardware objetivo: Apple Silicon exclusivamente, dado que el formato es MLX. Funciona en chips M1, M2, M3 y M4 con memoria unificada suficiente.
- Cabe en GPU de consumo: no en el sentido tradicional, ya que MLX no soporta CUDA; en Apple Silicon equivale a equipos MacBook Pro o Mac Studio con 24 GB o mas.
- Despliegue: mlx_lm.server (API compatible con OpenAI), libreria mlx-lm en Python, y cualquier frontend que consuma dicha API.
- Latencia y throughput: 70 tok/s declarados en un M2 Ultra con thinking desactivado; el tiempo declarado es de 2,29 s para 160 tokens generados. No hay datos para otros chips.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, al no existir backend CUDA para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-AIRM-14GB-MLX-Aligned-Wairua (este) | 26B totales / ~4B activos | no disponible | MLX safetensors 4-bit | Gemma | Identidad Wairua, alineamiento AIRM, 14,02 GB |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | safetensors BF16 | Gemma | Modelo original sin cuantizar ni alinear; tasa de rechazo declarada del 100 % en el subconjunto evaluado |
| Build AIRM-14GB sin alineamiento Wairua | 26B totales / ~4B activos | no disponible | MLX safetensors 4-bit | Gemma | Mismo tamano, KLD de 0,967 frente a 0,935 de este build |
| Build shipped de 13 GB | 26B totales / ~4B activos | no disponible | MLX safetensors | Gemma | KLD de 0,989, peor que este build |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de benchmarks, el certificado y la velocidad declarada proceden exclusivamente del autor del modelo; no han sido verificadas de forma independiente.
- El alcance del recuento de parametros no esta verificado; el tamano de 26B y los 4B activos se infieren de la nomenclatura del modelo base, no de una confirmacion explicita.
- La longitud de contexto no se documenta en la model card, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Los idiomas soportados no se especifican; no hay garantia de calidad multilingue mas alla de lo que herede el modelo base.
- La licencia Gemma impone restricciones de uso comercial y requiere el cumplimiento de los terminos de Google; es necesario revisarlos antes de un despliegue en produccion.
- La reduccion de la tasa de rechazo del 100 % al 2,0 % en un subconjunto de comportamientos daninos puede implicar una menor proteccion frente a solicitudes perjudiciales; conviene evaluar el comportamiento en el dominio concreto de la aplicacion.
- El proceso de alineamiento AIRM y la identidad Wairua son propietarios del autor y no se documenta su metodologia, lo que dificulta auditar posibles sesgos introducidos.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA ni a otros backends sin reconversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el dato de knowledge leak de 0,193 en PopQA-150 sugiere que parte del conocimiento factual puede no estar bien calibrado en modo closed-book.
- El modelo tiene solo 61 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de usuarios y el soporte son practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Gemma-4-26B-A4B-it-AIRM-14GB-MLX-Aligned-Wairua
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Sitio del autor (Black Sheep AI): https://baa.ai
- Certificado de construccion: certificate.json dentro del repositorio del modelo
- Libreria MLX: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
