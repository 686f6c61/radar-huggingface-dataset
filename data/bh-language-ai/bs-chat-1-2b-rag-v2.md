# BH-Language-AI/bs-chat-1.2b-rag-v2

## Resumen

`bs-chat-1.2b-rag-v2` es un modelo de lenguaje de 1,23B parametros desarrollado por BH-Language-AI, entrenado desde cero para el serbocroata-bosnio (BCS: bosnio, croata y serbio) y especializado como lector extractivo de RAG (*Retrieval-Augmented Generation*). Su funcion es responder unicamente a partir de un fragmento de texto proporcionado, anadir la cita literal del fragmento en formato `[chunk_id]` y rechazar la respuesta con la frase exacta `Nema odgovora u tekstu.` cuando la informacion no esta presente en el contexto.

El modelo parte de la linea publicada `bs-chat-1.2b-v4` y se ha afinado mediante SFT sobre 39.000 filas (20.000 respondibles, 15.000 no respondibles y 4.000 de replay conversacional), con supervision de EOS y sobremuestreo 3x de ejemplos no respondibles. La innovacion practica de la v2 frente a la v1 es la mejora de la tasa de rechazo en preguntas sin respuesta (de 1/80 a 52/80 en el conjunto dev), lo que lo hace mucho mas util en pipelines reales donde la abstenccion correcta es critica.

Es relevante ahora porque cubre un nicho poco atendido: un lector RAG compacto, de bajo coste y con ventana de 1024 tokens, pensado para desplegarse en CPU o GPU de gama baja delante de un recuperador hibrido (por ejemplo, Qdrant) en aplicaciones en lenguas eslavas del sur. No es un modelo de chat general ni tiene conocimiento de mundo cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only propio (`BsLlmForCausalLM`, 17 capas, hidden 2304) |
| Parametros totales | 1.233.992.448 (1,23B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bf16, ~2,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 17 capas con dimension oculta 2304 y contexto de 1024 tokens, implementado con codigo propio (`configuration_bs_llm.py`, `modeling_bs.py`, `modeling_bs_llm.py`) y un tokenizador BCS de vocabulario 65.536. Se inicializa desde `bs-chat-1.2b-v4` (`sft_chat_v26/final.pt`) y se afina mediante SFT sobre el dataset `rag_cite_train_v2` (39.000 filas): 20.000 respondibles (pregunta a respuesta literal mas `[chunk_id]`), 15.000 no respondibles (5.000 unicas repetidas 3x, con preguntas sobre terminos ausentes del fragmento) y 4.000 de replay conversacional (`chat_v21_balans`). La fuente de los fragmentos es Wikipedia en bosnio y croata bajo CC-BY-SA-4.0.

El entrenamiento se realizo en LUMI MI250X (proyecto 465003886, solo particiones GPU), con 600 pasos, batch 4 x acumulacion 2 x 8 GCD, secuencia 1024, LR 1e-5 con schedule WSD (warmup 30), bf16 y supervision de EOS anadida en el objetivo del asistente. No se aplico DPO en esta version porque los experimentos previos resultaron inestables. La correccion clave frente a la v1 fue precisamente anadir EOS al objetivo del asistente y sobremuestrear las filas no respondibles: esto elevo la tasa de rechazo correcto de 1/80 a 52/80 y el joint answer+citation de 37,5 % a 62,0 % en dev200.

## Capacidades

- Generacion de texto en bosnio, croata y serbio, restringida a respuesta extractiva sobre el texto proporcionado.
- Question answering anclado al contexto (*grounded QA*) con un solo fragmento por consulta.
- Cita literal del fragmento fuente en el formato `[chunk_id]` usando el ID exacto del encabezado.
- Abstenccion explicita: devuelve exactamente `Nema odgovora u tekstu.` cuando la respuesta no esta en el texto.
- Seguimiento de un formato de prompt fijo (`Korisnik: ... ID: ... Pitanje: ... Tekst: ... Asistente:`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No dispone de modo de pensamiento (*thinking*) ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- No tiene conocimiento de mundo cerrado ni chat general: fuera de alcance.

## Casos de uso

- Atencion al cliente sobre base documental: el modelo actua como lector final de un pipeline RAG que recupera un fragmento de FAQ o manual y devuelve la respuesta literal con su cita `[chunk_id]`, permitiendo auditar la fuente. Adecuado por su coste bajo y su contexto de 1024 tokens, suficiente para fragmentos cortos.
- Asistente de documentacion interna en empresas de la region BCS: se encadena un recuperador hibrido (por ejemplo, Qdrant) con este modelo para responder consultas sobre politicas, procedimientos o normativa, con abstenccion cuando el fragmento no contiene la respuesta.
- Busqueda con evidencia en portales de administracion publica: el requisito de cita exacta y la abstenccion controlada encajan con escenarios donde no se tolera inventar informacion y se exige trazabilidad del fragmento.
- Verificacion de citas en pipelines editoriales: el modelo puede usarse para comprobar si una afirmacion aparece literalmente en un fragmento dado y devolver el `[chunk_id]` correspondiente, integrándose en un verificador determinista posterior.
- Despliegue en el borde o en CPU: con 1,23B parametros y 1024 tokens de contexto, es viable en servidores modestos o incluso en portatiles, sirviendo como lector de bajo coste delante de un recuperador mas pesado.
- Filtro de abstenccion en asistentes conversacionales: al devolver `Nema odgovora u tekstu.` cuando el fragmento no responde, puede actuar como puerta (*gate*) que decide si escalar la consulta a un modelo mayor (por ejemplo, el 2.4B RAG v1) o a un humano.
- Evaluacion comparativa de recuperadores: al estar especializado en responder solo a partir del fragmento, sirve para medir la calidad del recuperador midiendo la tasa de respuestas correctas con cita.

## Benchmarks y rendimiento

Resultados publicados en el benchmark interno DocQA-BHS (evaluacion con respuesta literal mas `[chunk_id]` exacto; las no respondibles exigen rechazo y ausencia de `[ID]`; decodificacion greedy, `max_new=128`):

| Modelo / conjunto | Items | Joint answer+citation % | Answer ok | Citation ok | Refusal ok (no resp.) |
|---|---:|---:|---:|---:|---:|
| 1.2B RAG v2 — dev200 | 200 (120+80) | 62,0 % (72/120) | 74/120 | 118/120 (98,3 %) | 52/80 (65,0 %) |
| 1.2B RAG v2 — sealed250 | 250 (150+100) | 58,4 % (78/150) | 79/150 | 133/150 (88,7 %) | 68/100 (68,0 %) |
| 1.2B RAG v1 — dev200 (anterior) | 200 | 37,5 % (74/120) | 76/120 | 118/120 | 1/80 (1,3 %) |
| 2.4B RAG v1 — sealed250 (escala) | 250 | 81,2 % | 119/150 | 144/150 (96,0 %) | 85/100 (85,0 %) |

Notas: los documentos del conjunto sealed se reservaron por hash y quedaron excluidos del entrenamiento (0 solapamiento). sealed250 es un benchmark interno, no de terceros, con n=250 y margen aproximado de ±5 puntos porcentuales. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,6 GB en bf16 para los pesos; con overhead de activaciones y cache KV para 1024 tokens, el consumo practico ronda los 3-4 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y MI250X (entrenado en MI250X).
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en bf16/fp16; en cuantizacion de 8 bits o 4 bits cabria en GPUs de 2-3 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y codigo propio incluido en el repo; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible y requeririan conversion o soporte del codigo custom.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Joint answer+citation (sealed250) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-chat-1.2b-rag-v2 | 1,23B | 1024 | 58,4 % | CC-BY-SA-4.0 | Hugging Face (48 descargas) |
| bs-chat-1.2b-rag-v1 | 1,23B | 1024 | no disponible (37,5 % en dev200) | CC-BY-SA-4.0 | Hugging Face |
| 2.4B RAG v1 (misma familia) | ~2,4B | no disponible | 81,2 % | CC-BY-SA-4.0 | Hugging Face |
| bs-chat-1.2b-v4 (base) | 1,23B | 1024 | no aplica (chat general) | CC-BY-SA-4.0 | Hugging Face |

La comparativa se limita a la propia familia del autor; no se han identificado en la informacion disponible modelos comparables de otros desarrolladores especializados en RAG extractivo con cita para BCS.

## Limitaciones y advertencias

- Solo extractivo: responde a partir de un unico fragmento de 1024 tokens; no sintetiza informacion de varios documentos ni resuelve preguntas multi-salto. Requiere recuperacion externa y control de fragmento y de puerta.
- Precision inferior al 2.4B RAG v1 (58,4 % frente a 81,2 % en sealed joint): elegir 1.2B por coste y latencia, 2.4B por calidad.
- Rechazos falsos y alucinaciones en preguntas no respondibles: la tasa de rechazo correcto es del 68 % en sealed y del 65 % en dev; la tasa de cita correcta es del 88,7 % en sealed. Conviene combinarlo con un verificador determinista de cita e ID y con una puerta de abstenccion.
- Sin conocimiento de mundo cerrado ni chat general: fuera de alcance; no debe usarse como asistente conversacional abierto.
- Benchmark interno: DocQA-BHS; las comparaciones solo son validas bajo el mismo prompt y el mismo scorer.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a atribucion (contribuyentes de Wikipedia en bosnio y croata) y a compartir derivados bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- Sesgos: al entrenarse sobre Wikipedia en bosnio y croata, hereda los sesgos y la cobertura desigual de esas fuentes; el serbio queda cubierto de forma indirecta.
- Codigo custom: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor y revisar `modeling_bs.py` antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-rag-v2
- Modelo base: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v4
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales del modelo.
