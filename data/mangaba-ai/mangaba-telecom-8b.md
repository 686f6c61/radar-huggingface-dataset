# mangaba-ai/Mangaba-Telecom-8B

## Resumen
Mangaba Telecom 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen3-8B, especializado en legislación brasileña del sector de telecomunicaciones. El modelo responde en portugués de Brasil a partir de fragmentos normativos recuperados mediante una base de búsqueda, y cita de forma explícita el artículo y la norma correspondientes. Está orientado a proveedores de internet (ISPs), equipos de atención al cliente, centros de operaciones de red (NOC) y departamentos jurídicos del sector.

El adaptador se entrenó sobre un corpus de texto vigente extraído del portal Planalto el 19 de octubre de 2026, que cubre la Ley General de Telecomunicaciones (LGT, Ley 9.472/1997), el Marco Civil de Internet (Ley 12.965/2014), la LGPD (Ley 13.709/2018), la Ley de Antenas (Ley 13.116/2015) y el FUST (Ley 9.998/2000). Su relevancia radica en que combina un ajuste fino con una etapa de entrenamiento sobre fragmentos recuperados, lo que permite que el modelo base con búsqueda pase de un 50 % de respuestas correctas a un 78 % cuando se aplica el adaptador.

El repositorio ocupa 0,4 GB, se distribuye bajo licencia Apache 2.0 y depende de la librería PEFT para cargar los pesos del adaptador sobre Qwen3-8B. La arquitectura subyacente es la del transformer denso de Qwen3-8B, sin cambios estructurales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | No aplica: modelo denso, no es MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Portugues de Brasil (pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, 0,4 GB) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 32 y alfa 64 aplicado sobre todas las proyecciones lineales del transformer denso Qwen3-8B. El entrenamiento se realizó en dos etapas con dos GPU NVIDIA L40S alojadas en servidores de Mangaba AI en Brasil. La primera etapa consistió en 3 épocas sobre pares de pregunta y respuesta generados por artículo, con recuperación del texto de cada artículo a partir de su número. La segunda etapa consistió en 1 época en la que la pregunta se acompaña de fragmentos recuperados, mezclando deliberadamente el dispositivo correcto con fragmentos similares, para enseñar al adaptador a responder a partir de los fragmentos proporcionados y a citar la etiqueta exacta.

No se menciona el uso de RLHF, DPO ni de técnicas de decodificación especulativa en la información proporcionada. El modelo base Qwen3-8B pertenece a Qwen y se distribuye bajo licencia Apache 2.0. La base de búsqueda asociada emplea embeddings bge-m3 y el reranker bge-reranker-v2-m3 de BAAI, e incluye el corpus de artículos vigentes en el directorio `busca/corpus/` del repositorio.

## Capacidades
- Generación de texto en portugués de Brasil con foco en legislación de telecomunicaciones.
- Respuesta a preguntas jurídicas a partir de fragmentos normativos recuperados, con cita del artículo y de la norma.
- Recuperación aumentada (RAG) sobre la base de búsqueda suministrada por el autor.
- Conversación multi-turno (pipeline tag `conversational`).
- Citación verificable: la métrica de citación del artículo correcto alcanza el 93 % en la evaluación del autor.
- Modo thinking desactivado mediante `chat_template_kwargs={"enable_thinking": false}`, según las instrucciones de uso de la model card.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso
- Atención al cliente de un ISP: el modelo responde consultas sobre derechos y obligaciones de usuarios y operadores (portabilidad, calidad del servicio, cancelación) citando el artículo de la LGT o del Marco Civil a partir de los fragmentos recuperados por la base de búsqueda.
- Departamento jurídico de telecomunicaciones: redacción de notas internas y resúmenes de normativa aplicable, con la cita textual del artículo correspondiente, reduciendo el tiempo de búsqueda manual en el texto vigente.
- Cumplimiento de la LGPD en operadores: el modelo asiste en la identificación de obligaciones de tratamiento de datos personales aplicables a servicios de conectividad, remitiendo a los artículos pertinentes de la Ley 13.709/2018.
- Centro de operaciones de red (NOC): consulta rápida sobre requisitos regulatorios para despliegue de infraestructura, cobertura y plazos, apoyándose en la Ley de Antenas (Ley 13.116/2015).
- Gestión de proyectos financiados por FUST: consulta sobre condiciones y finalidades del fondo (Ley 9.998/2000) y su encaje en proyectos de expansión de red.
- Formación interna: generación de materiales de capacitación para equipos de atención, con respuestas ancladas en el texto normativo citado y trazabilidad del artículo.
- Integración en pipelines de RAG corporativo: el adaptador se sirve con vLLM (`--enable-lora --max-lora-rank 32 --lora-modules telecom=mangaba-ai/Mangaba-Telecom-8B`) para atender consultas sobre el corpus normativo en producción.

## Benchmarks y rendimiento
Los siguientes resultados proceden del model-index declarado por el autor y no están verificados de forma independiente. La evaluación se realizó con 60 preguntas fuera del conjunto de entrenamiento del dominio de legislación, con el modelo Mangaba Titan 122B actuando como juez.

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Telecom 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 50 % | 78 % |
| Correcta y con el articulo exacto | No disponible | No disponible | 75 % |
| Cita el articulo correcto | 2 % | 87 % | 93 % |
| Cita la norma correcta | 18 % | 95 % | 97 % |
| Nota media de contenido (1-5) | 1,13 | 3,63 | 4,33 |

En el model-index del repositorio figuran como métricas oficiales la precisión de "Respuesta correcta" (78 %) y de "Cita el artículo correcto" (93 %) sobre el conjunto de test del dataset `mangaba-ai/mangaba-especialistas-legislacao`.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base Qwen3-8B en precisión BF16 requiere aproximadamente 16 GB de VRAM para los pesos y unos márgenes adicionales para la caché KV; el adaptador LoRA añade una cantidad marginal de memoria (el repositorio pesa 0,4 GB). Con cuantización de 4 bits, la estimación habitual para un modelo de 8B es de aproximadamente 6-8 GB, aunque el autor no publica cifras de cuantización.
- GPU recomendadas: el autor empleó NVIDIA L40S para el entrenamiento. Para inferencia en producción, GPU como A100, H100 o L40S son adecuadas; una RTX 4090 (24 GB) permite cargar el modelo base en BF16 completo.
- GPU de consumo: cabe en GPUs de consumo con 24 GB (RTX 4090, RTX A6000) y, con cuantizaciones de 4 y 8 bits, en GPUs de 12 GB o superiores.
- Opciones de despliegue: el autor documenta vLLM con soporte de LoRA (`--enable-lora --max-lora-rank 32 --lora-modules telecom=mangaba-ai/Mangaba-Telecom-8B`). Al ser un adaptador sobre Qwen3-8B, puede servirse igualmente con TGI, llama.cpp u Ollama tras fusionar el adaptador o cargarlo como LoRA según soporte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Telecom 8B | 8B (base Qwen3-8B) + LoRA | No disponible | Legislacion de telecomunicaciones pt-br | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Generico multilingue | Apache 2.0 | Hugging Face |
| Mangaba Tributario 8B | 8B (base Qwen3-8B) | No disponible | Derecho tributario pt-br | No disponible | Catalogo Mangaba AI |
| Otros especialistas legales pt-br | No disponible | No disponible | No disponible | No disponible | No disponible |

En el catálogo del autor figura el modelo Mangaba Tributario 8B, especializado en derecho tributario, de la misma línea de especialistas sectoriales sobre Qwen3-8B. Para el resto de alternativas del sector no hay datos comparables en la información disponible.

## Limitaciones y advertencias
- La calidad cae significativamente si el fragmento correcto no está presente en el conjunto recuperado por la búsqueda; el adaptador depende de que la base de búsqueda acompañe a la consulta.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento, por lo que el modelo no puede citarlas ni responder sobre ellas.
- El modelo solo está entrenado y evaluado en portugués de Brasil; no hay datos de rendimiento en castellano ni en otros idiomas.
- No sustituye un dictamen profesional: la model card lo indica explícitamente y su uso en contextos regulados debe revisarse por personal cualificado.
- La evaluación declarada en el model-index no está verificada de forma independiente y emplea un juez LLM (Mangaba Titan 122B), lo que introduce el sesgo propio del juez.
- La licencia Apache 2.0 del adaptador y del modelo base permite uso comercial; la titularidad declarada por el autor del ajuste y de los pesos resultantes corresponde a Mangaba AI, con registro provisional a nombre del fundador hasta la constitución del CNPJ.
- Existe riesgo de alucinación en preguntas cuyo artículo no esté recuperado; la métrica de respuesta correcta se sitúa en el 78 %, por lo que cerca de una de cada cinco respuestas no alcanza la nota máxima de contenido.
- En la información disponible no se detallan sesgos conocidos ni restricciones adicionales de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Telecom-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Catalogo de modelos Mangaba AI: https://www.mangaba.ia.br/modelos
- Coleccion de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Organizacion en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio web: https://www.mangaba.ia.br
- Dataset de evaluacion y entrenamiento: mangaba-ai/mangaba-especialistas-legislacao (referenciado en la model card)
