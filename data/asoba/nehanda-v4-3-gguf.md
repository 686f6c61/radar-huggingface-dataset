# asoba/nehanda-v4.3-GGUF

## Resumen

Nehanda-v4.3-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo asoba/nehanda-v4.3-27B, un modelo de lenguaje causal de 27B parametros especializado en sintesis de informacion con anclaje en evidencia (evidence-grounded synthesis). El modelo esta desarrollado por el usuario asoba y toma como punto de partida una variante abliterated de Qwen3.8-27B (huihui-ai/Huihui-Qwen3.8-27B-abliterated) sobre la que se aplica un curriculum de cinco etapas con QLoRA (SFT + DPO) y fusion final del adaptador.

El problema que resuelve es la generacion de tesis factuales a partir de registros de fuentes ordenados por credibilidad: el modelo corrige premisas falsas antes de responder, pondera la evidencia segun su credibilidad, preserva conflictos no resueltos entre fuentes y declara explicitamente cuando las fuentes no contienen la respuesta. Esta orientacion hacia la disciplina epistemica lo hace relevante para pipelines de RAG y flujos de investigacion que requieren citas en linea y trazabilidad del conflicto de fuentes.

Esta version GGUF esta pensada para despliegue local en una estacion de trabajo con GPU unica o maquina de memoria unificada, usando llama.cpp o aplicaciones compatibles (LM Studio, Jan, Ollama). La cuantizacion principal es Q4_K_M (4 bits, K-quant), con Q3_K_L tambien listado en las etiquetas del repositorio. El export es solo texto, sin proyector de vision. El tamano del repositorio es de 65,8 GB y los pesos completos declarados en los metadatos del Hub son 27.320.697.856 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (transformers), exportado en GGUF; la model card no detalla configuracion interna adicional |
| Parametros totales | 27.320.697.856 (aprox. 27B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 2.048 tokens (etapas de entrenamiento 1, 2 y 5) y 4.096 tokens (etapas 3 y 4); ejemplo de despliegue con -c 8192 |
| Tipos de cuantizacion | Q4_K_M (por defecto) y Q3_K_L; exportado con Unsloth save_pretrained_gguf |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | GGUF (texto unicamente, sin proyector de vision) |

## Arquitectura y entrenamiento

El modelo es un causal language model de 27B parametros derivado de huihui-ai/Huihui-Qwen3.8-27B-abliterated mediante un curriculum QLoRA de cinco etapas que combina SFT y DPO, con fusion posterior del adaptador sobre los pesos en 16 bits. La base abliterated se eligio, segun la model card, para que el comportamiento de rechazo heredado de los desarrolladores originales no constrinase el trabajo de investigacion. La exportacion a GGUF se realizo desde el checkpoint fusionado en 16 bits con la funcion save_pretrained_gguf de Unsloth, con el tipo q4_k_m.

El entrenamiento utilizo secuencias de hasta 2.048 tokens en las etapas 1, 2 y 5, y de hasta 4.096 tokens en las etapas 3 y 4. El formato de entrenamiento es texto plano con Cabeceras ### Task y ### Response, sin plantilla de chat y sin token BOS, lo que implica que el endpoint de Completions reproduce de forma mas fiel la configuracion de entrenamiento y evaluacion. Tambien admite el servidor OpenAI-compatible de llama.cpp con --jinja y el parametro enable_thinking a false. No hay datos disponibles sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso especifico de RLHF mas alla del DPO mencionado.

## Capacidades

- Sintesis de informacion anclada en evidencia a partir de registros de fuentes ordenados por credibilidad.
- Correccion de premisas falsas o no respaldadas antes de responder.
- Separacion explicita entre lo conocido, lo inferido y lo desconocido.
- Ponderacion de evidencia segun credibilidad, prefiriendo fuentes mas solidas frente a priors mas debiles.
- Preservacion de conflictos entre fuentes en lugar de forzar una unica respuesta.
- Citas en linea de titulos de fuente entre corchetes cuadrados.
- Declaracion directa de cuando las fuentes no contienen la respuesta.
- Capacidad conversacional de un solo turno / formato Task-Response; el pipeline declarado es text-generation.
- Compatible con endpoints OpenAI (Completions y servidor llama.cpp con --jinja).
- No incluye vision: el export es solo texto y no incorpora proyector de vision.
- No hay informacion sobre soporte de tool calling, function calling, agentes o modo thinking mas alla de la opcion enable_thinking del servidor.

## Casos de uso

- Sintesis de investigacion para analistas: el modelo procesa bloques de registros de fuentes ordenados por credibilidad y produce una tesis factual con citas en linea, corrigiendo premisas erroneas introducidas por el usuario y preservando los conflictos no resueltos.
- Pipelines RAG sobre noticias y datos economicos: integrar el modelo como paso final de un pipeline que recupera articulos y resumentes economicos y necesita que el modelo pondere la credibilidad de cada fuente y no invente cifras ni fechas.
- Auditoria de afirmaciones en informes: usar el modelo para revisar borradores y señalar que afirmaciones no estan respaldadas por las fuentes suministradas, distinguiendo lo inferido de lo desconocido.
- Asistencia a due diligence documental: con ventanas de hasta 8.192 tokens en despliegue (las fuentes mas el bloque de respuesta de hasta 1.024 tokens), el modelo permite sintetizar expedientes de fuentes heterogeneas y dejar explicitos los desacuerdos entre documentos.
- Flujos de investigacion con control de datos: el despliegue local via llama.cpp mantiene los datos en la maquina del operador, adecuado para entornos donde no se puede enviar informacion a APIs externas.
- Evaluacion de sistemas de recuperacion: como generador de respuestas ancladas, sirve para medir si un retriever aporta evidencia suficiente y si el modelo detecta correctamente la ausencia de informacion en las fuentes.
- Prototipado en cuadernos y estaciones de trabajo: carga directa desde el Hub con llama-server -hf asoba/nehanda-v4.3-GGUF:Q4_K_M o en Ollama mediante ollama run hf.co/asoba/nehanda-v4.3-GGUF:Q4_K_M, con temperatura recomendada de 0.1 y top_p 0.95.

## Benchmarks y rendimiento

La model card reporta la evaluacion del checkpoint base fusionado en 16 bits (asoba/nehanda-v4.3-27B), no de las cuantizaciones GGUF:

| Benchmark | Modelo | Puntuacion | Notas |
|---|---|---|---|
| google/FACTS-grounding-public | asoba/nehanda-v4.3-27B (16 bits) | 87,21 % (750 / 860) | Voto mayoritario de 3 jueces: gemini-3.5-flash-lite 95,93 %, gpt-4o-mini 73,60 %, claude-sonnet-5 63,72 %; 48,49 % unanime |
| google/FACTS-grounding-public | Nehanda v3.1 (referencia de la model card) | 82,21 % | Mejora de +5,00 pp respecto a v3.1 |

La model card indica explicitamente que FACTS Grounding no se ha evaluado de forma separada sobre las cuantizaciones Q4_K_M ni Q3_K_L. No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, no confirmada en la model card): un modelo de 27B en Q4_K_M suele ocupar del orden de 15-17 GB de pesos, mas overhead de contexto; Q3_K_L reduce esta cifra. El repositorio completo ocupa 65,8 GB porque incluye varias cuantizaciones.
- El ejemplo oficial usa -ngl 99 para descargar todas las capas en GPU, con indicacion de reducirlo si se agota la VRAM.
- GPU recomendadas: no se detallan modelos concretos en la informacion disponible; la model card apunta a una GPU de estacion de trabajo unica o a una maquina de memoria unificada.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; dado el tamano en Q4_K_M, cabe esperar que requiera GPUs de gama alta con 16 GB o mas de VRAM o memoria unificada, aunque la model card no lo afirma.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), LM Studio, Jan y Ollama (ollama run hf.co/asoba/nehanda-v4.3-GGUF:Q4_K_M). Para los pesos completos en 16 bits, el repositorio original asoba/nehanda-v4.3-27B soporta Transformers y vLLM.
- Comando de referencia: llama-server -hf asoba/nehanda-v4.3-GGUF:Q4_K_M --alias nehanda-v4.3-27b -c 8192 -ngl 99 --host 127.0.0.1 --port 8080 --jinja --chat-template-kwargs '{"enable_thinking": false}'.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asoba/nehanda-v4.3-GGUF (Q4_K_M) | 27B | Entrenamiento 2.048 / 4.096 tokens; ejemplo de servicio con 8.192 | FACTS Grounding 87,21 % medido en el base 16 bits, no en GGUF | No disponible | Hugging Face, GGUF para llama.cpp y Ollama |
| asoba/nehanda-v4.3-27B | 27B | Igual que el anterior | 87,21 % en FACTS Grounding | No disponible | Hugging Face, pesos fusionados 16 bits para Transformers/vLLM |
| Nehanda v3.1 (version anterior citada) | No disponible | No disponible | 82,21 % en FACTS Grounding | No disponible | No disponible |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (base) | 27B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone en la informacion proporcionada de modelos comparables de terceros con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo deriva de una base abliterated, orientacion que la model card justifica para no verse limitado por rechazos heredados.
- Riesgo de alucinacion: el modelo esta disenado explicitamente para no inventar hechos, citas, fechas ni estadisticas, pero no se proporcionan tasas de error ni evaluaciones independientes al margen de FACTS Grounding.
- Limitacion de contexto: el entrenamiento uso secuencias de hasta 2.048 tokens en tres etapas y 4.096 en dos etapas; el ejemplo de servicio con -c 8192 es una recomendacion de despliegue, no una garantia de calidad en ventanas tan largas.
- Formato de uso: el entrenamiento no uso plantilla de chat ni token BOS; usar el endpoint de Completions con el formato ### Task / ### Response y detener en los tokens de fin de turno reproduce mejor el setup original.
- Licencia: no disponible en la informacion proporcionada; no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas: no disponibles; no se puede confirmar la calidad multilingue.
- Sin vision: el export es solo texto y no incorpora proyector de vision.
- Evaluacion de cuantizaciones: las puntuaciones de FACTS Grounding corresponden al modelo base en 16 bits; el rendimiento real de Q4_K_M y Q3_K_L no esta documentado.
- Comportamiento abliterated: al eliminar restricciones de rechazo, el operador asume la responsabilidad sobre el filtrado de contenido en produccion.
- Metadatos incompletos: la ficha del Hub no declara licencia ni idiomas, lo que complica la evaluacion de cumplimiento.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/asoba/nehanda-v4.3-GGUF
- Modelo base 16 bits: https://huggingface.co/asoba/nehanda-v4.3-27B
- Seccion Design Choice (abliterated base) del modelo base: https://huggingface.co/asoba/nehanda-v4.3-27B#design-choice-abliterated-base
- Base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmark google/FACTS-grounding-public: https://huggingface.co/datasets/google/FACTS-grounding-public
