# mangaba-ai/Mangaba-Telecom-8B

## Resumen

Mangaba-Telecom-8B es un adaptador LoRA de la serie "Especialistas setoriais" de Mangaba AI, construido sobre el modelo base Qwen/Qwen3-8B (8.000 millones de parametros) y orientado a la legislacion brasilena de telecomunicaciones. Lo desarrolla Mangaba AI, empresa brasilena que comercializa modelos propios para despliegue on-premises en datacenters de Brasil. El adaptador cubre cinco normas: la Lei Geral de Telecomunicacoes (Lei 9.472/1997), el Marco Civil da Internet (Lei 12.965/2014), la LGPD (Lei 13.709/2018), la Lei das Antenas (Lei 13.116/2015) y la Ley del FUST (Lei 9.998/2000), junto con un corpus de busqueda sobre el texto vigente recopilado del Planalto el 19 de octubre de 2026.

El problema que resuelve es el de las consultas normativas en el sector de proveedores de internet (ISP), atencion al cliente, NOC y departamentos juridicos: el modelo no responde solo con conocimiento parametrico, sino que depende de un pipeline RAG que le suministra fragmentos recuperados y le exige citar articulo y norma. La evaluacion declarada por el autor sobre 60 preguntas fuera del conjunto de entrenamiento muestra una mejora sustancial frente al modelo base sin adaptador, pasando del 0 % al 78 % en respuestas correctas con busqueda activada.

Es relevante ahora por su enfoque de especializacion por sectores sobre modelos abiertos de 8B: el adaptador ocupa 0,4 GB en el repositorio (frente a varios GB del modelo base completo), se sirve con vLLM en modo LoRA y permite a un operador brasileño obtener un asistente normativo con contexto de dominio acotado sin depender de APIs externas. La licencia del adaptador es Apache-2.0, heredada de la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B base) con adaptador LoRA; rango 32, alpha 64 |
| Parametros totales | ~8.000 millones (modelo base Qwen/Qwen3-8B); adaptador LoRA de tamano reducido |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) y portugues de Brasil (pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo no es una arquitectura nueva, sino un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones lineales del Qwen3-8B. El entrenamiento se hizo en dos etapas: en la primera, 3 epocas con pares de pregunta y respuesta generados a partir de cada articulo de las cinco normas, con recuperacion del texto del articulo por su numero; en la segunda, 1 epoca en la que la pregunta se acompanaba de fragmentos recuperados, mezclando el dispositivo correcto con fragmentos parecidos, con el objetivo de ensenar al modelo a responder a partir del contexto recuperado y a citar la etiqueta exacta del articulo. Se uso hardware de 2 x NVIDIA L40S en servidores de Mangaba en Brasil. No se informa del numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La busqueda se apoya en el corpus `busca/corpus/` con articulos codificados con embeddings bge-m3 de BAAI, mas el reranker bge-reranker-v2-m3 del mismo proveedor. En inferencia, la model card recomienda `vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules telecom=mangaba-ai/Mangaba-Telecom-8B` y el parametro `chat_template_kwargs={"enable_thinking": false}`, es decir, desactivar el modo de razonamiento explicito (etiquetas think) del Qwen3 base.

## Capacidades

- Generacion de texto y respuesta a preguntas en portugues de Brasil, muy focalizada en legislacion de telecomunicaciones.
- Respuesta condicionada a contexto recuperado (RAG): el modelo espera recibir fragmentos de texto y debe responder a partir de ellos.
- Citado estructurado de articulo y norma: identifica la norma y el articulo concreto que respalda la respuesta.
- Razonamiento normativo sobre cinco leyes brasileñas: LGT, Marco Civil, LGPD, Lei das Antenas y FUST.
- Modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Desactivacion de modo de razonamiento explicito (`enable_thinking: false`) recomendada para su uso en produccion.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni matematica avanzada.

## Casos de uso

- Atencion al cliente en ISP: responder preguntas de usuarios sobre derechos de privacidad, portabilidad, suspension de servicio o net neutrality, con cita del articulo exacto de la LGPD o el Marco Civil, siempre que el backend RAG suministre el fragmento pertinente.
- Soporte juridico interno de operadores: redactar borradores de respuestas a requerimientos de la ANATEL o de clientes, con respaldo normativo trazable y articulo citado, para revision posterior por un abogado.
- Formacion y onboarding: crear fichas de referencia y simulacros de preguntas de examen interno sobre LGT, Antenas y FUST a partir del corpus vigente, con respuestas verificables.
- NOC y compliance operativo: consultar obligaciones aplicables a una infraestructura (por ejemplo, requisitos de instalacion de antenas bajo la Lei das Antenas o regimen de aportes al FUST) en el momento de configurar o documentar un despliegue.
- Auditoria documental: cotejar contratos o politicas internas de un ISP contra obligaciones legales, usando el modelo para localizar la norma aplicable y el articulacion exacto tras la recuperacion.
- Asistente en mesa de ayuda de datos personales: orientar sobre bases legales, derechos del titular y retencion de datos bajo LGPD, con respuestas limitadas al texto vigente y citas verificables.
- Despliegue on-premises en Brasil: al venir sobre un modelo de 8B con adaptador de 0,4 GB, encaja en servidores locales del operador, evitando enviar consultas juridicas a APIs externas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card. La evaluacion se realizo sobre 60 preguntas fuera del conjunto de entrenamiento, del dominio de la base `mangaba-ai/mangaba-especialistas-legislacao` (split test), usando "Mangaba Titan 122B" como juez LLM. Los resultados **no estan verificados** por un tercero (`verified: false`).

Tabla del autor:

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Telecom 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 50 % | 78 % |
| Correcta y con el articulo exacto | 0 % | 35 % | 75 % |
| Cita el articulo correcto | 2 % | 87 % | 93 % |
| Cita la norma correcta | 18 % | 95 % | 97 % |
| Nota media de contenido (1–5) | 1,13 | 3,63 | 4,33 |

Valores del `model-index` para la tarea "Perguntas sobre legislacao (com busca, juiz LLM)": accuracy de respuesta correcta 78, accuracy de cita del articulo correcto 93.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en disco; el modelo base Qwen3-8B debe cargarse completo (~16 GB en BF16, ~9 GB en una cuantizacion de 4 bits).
- Entrenamiento realizado con 2 x NVIDIA L40S; no se publica cifra de VRAM por tarjeta.
- VRAM estimada para inferencia en BF16: en torno a 18–20 GB considerando pesos, KV cache y overhead de vLLM; en cuantizacion de 4 bits puede caber en GPUs consumer de 24 GB (RTX 4090, RTX 3090).
- Recomendado en GPU profesional (L40S, A100 40/80 GB, H100) para concurrencia; en consumer cabe en tarjetas de 24 GB con cuantizacion.
- Despliegue indicado en la model card: vLLM con `--enable-lora --max-lora-rank 32` y `chat_template_kwargs={"enable_thinking": false}`. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Enlace |
|---|---|---|---|---|---|
| Mangaba-Telecom-8B | ~8B (base) + adaptador LoRA | no disponible | Apache-2.0 | Legislacion brasilena de telecomunicaciones (pt-br) | Hugging Face |
| Qwen/Qwen3-8B | ~8B | no disponible en esta ficha | Apache-2.0 | Modelo base generalista multilingue | Hugging Face |
| Otros Mangaba Especialistas (coleccion) | ~8B (base) | no disponible | Apache-2.0 | Otros sectores de la serie del mismo autor | Coleccion en Hugging Face |
| Modelos legales en portugues de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos legales de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte del RAG: sin el fragmento correcto en la busqueda, la calidad cae drasticamente, segun el propio autor. Con busqueda, el modelo base pasa de 0 % a 50 % de respuestas correctas, y el adaptador agrega hasta el 78 %; pero el adaptador por si solo no proporciona conocimiento fiable.
- Cobertura normativa restringida: solo cinco normas (LGT, Marco Civil, LGPD, Lei das Antenas, FUST). No cubre normas infralegales de la ANATEL ni jurisprudencia; el texto se recopilo del Planalto el 19/10/2026 y puede quedar desactualizado.
- No sustituye asesoramiento juridico profesional; los resultados requieren revision humana en contextos legales.
- Idioma: entrenado solo en portugues (pt-br); el rendimiento en otros idiomas no esta garantizado ni se documenta.
- Riesgo de alucinacion: aunque la metrica de cita del articulo correcto es 93 % y la de la norma 97 %, la respuesta correcta completa solo alcanza el 78 %, lo que implica un 22 % de respuestas incorrectas aunque citen bien; se requiere verificacion.
- Restricciones de licencia: el adaptador y el modelo base son Apache-2.0; la model card reclama propiedad intelectual del ajuste para Mangaba AI, pero no impone terminos adicionales explicados sobre uso comercial. No obstante, se recomienda revisar la licencia del corpus normativo (textos oficiales del Planalto) y de los embeddings bge-m3 (BAAI) usados en la busqueda.
- Desactivar el modo de razonamiento (`enable_thinking: false`) es requisito recomendado para produccion; con el modo activo el comportamiento puede diferir.
- No se documentan evaluaciones por sesgos sociales, seguridad ni robustez frente a prompts adversarios.
- Verificacion de benchmarks: los resultados estan marcados como no verificados y proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Telecom-8B
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: `mangaba-ai/mangaba-especialistas-legislacao` (mencionado en la model card; no se proporciona URL directa)
- Coleccion de especialistas setoriais: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Lista de modelos Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio de Mangaba AI: https://mangaba.ia.br y https://www.mangaba.ia.br
- Embeddings bge-m3 (BAAI): no se proporciona URL en la informacion disponible
- Reranker bge-reranker-v2-m3 (BAAI): no se proporciona URL en la informacion disponible
