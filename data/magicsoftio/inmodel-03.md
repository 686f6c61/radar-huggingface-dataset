# magicsoftio/InModel-03

## Resumen

InModel-03 es un modelo de lenguaje de 4.022 millones de parametros (4B) desarrollado por Magicsoft Corporation mediante fine-tuning supervisado (SFT) con LoRA sobre Qwen3-4B-Instruct-2507 de Alibaba. Su proposito es especializarse en generacion aumentada por recuperacion agentica (agentic RAG) sobre documentos internos de una empresa: el modelo decide que buscar, lee los resultados, vuelve a buscar si es necesario y finalmente responde citando los fragmentos utilizados, o declara explicitamente que los documentos no contienen la respuesta.

La arquitectura subyacente es un transformer denso de 36 capas, dimension oculta 2560, atencion GQA con 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. El contexto de entrenamiento y evaluacion es de 16.384 tokens. El modelo esta disenado para ejecutarse integramente en hardware local, sin depender de APIs externas de modelos.

Su relevancia actual reside en que aborda dos problemas criticos de los sistemas RAG en produccion: la trazabilidad de las respuestas (citas verificables frente a texto generado sin respaldo) y la robustez frente a preguntas sin respuesta en la base documental o frente a inyecciones de prompt plantadas en los documentos recuperados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | BF16, FP8 (W8A8 dinamico), AWQ INT4 (W4A16, g128), GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M), MLX (bf16, 8-bit, 4-bit) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16, FP8, AWQ), GGUF, MLX |

## Arquitectura y entrenamiento

InModel-03 parte de Qwen3-4B-Instruct-2507, un transformer denso de 36 capas con dimension oculta 2560, atencion grouped-query (32 cabezas de consulta, 8 de clave/valor) y embeddings atados. El ajuste se realizo mediante LoRA SFT sobre trayectorias de agente y los adaptadores se fusionaron posteriormente en los pesos base, de modo que el modelo final es un checkpoint denso estandar, sin adaptadores separados.

El entrenamiento se centra en el bucle de agente RAG: el modelo aprende a emitir llamadas a herramientas `search` y `read` con argumentos especificos, a interpretar los resultados devueltos por la aplicacion y a terminar con una llamada a `answer` que incluye citas a los fragmentos recuperados. El contrato de recuperacion es estricto: `search(query, k)` con k entre 1 y 10 (por defecto 5) devuelve resultados con `chunk_id`, `doc_id`, `title`, `section`, `pages` y `text` (hasta unas 300 palabras), y `read(doc_id, offset_words)` permite leer un documento por tramos. El modelo fue entrenado con exactamente esas formas de resultado, por lo que mantenerlas es importante para el rendimiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso dentro de un bucle de agente.
- Llamada a herramientas (tool calling) con un esquema fijo de dos herramientas: `search` y `read`, mas una llamada final `answer`.
- Razonamiento agentico iterativo: el modelo decide cuando buscar, cuando releer y cuando detenerse, con un limite recomendado de 8 llamadas a herramientas.
- Generacion de respuestas con citas a fragmentos concretos (`chunk_id`) y precision de cita medida en el 87,9% en el conjunto de evaluacion de dominio.
- Capacidad de rechazo: declina responder cuando los documentos no contienen la respuesta (86,0% en preguntas no respondibles del dominio, frente al 0% del modelo base).
- Robustez frente a inyecciones de prompt plantadas en los documentos recuperados: 0 de 200 seguimientos frente a 16 del modelo base.
- Razonamiento multi-hop sobre varias busquedas encadenadas (mejora sustancial en HotpotQA, 2WikiMultiHopQA y MuSiQue).
- Capacidades generales de lenguaje y matematicas heredadas del base: MMLU 70,2 y GSM8K 90,0 en la evaluacion publicada.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion interna sobre documentacion corporativa: el modelo gestiona consultas de empleados sobre politicas, procedimientos y manuales internos, buscando en el indice documental de la empresa y respondiendo con citas a las secciones exactas. La ventana de 16K tokens permite mantener varias rondas de busqueda y lectura dentro de una misma conversacion.
- Asistentes de soporte tecnico con trazabilidad: en entornos donde la respuesta debe ser auditable, el modelo cita el fragmento exacto que respalda cada afirmacion, lo que facilita la revision humana y el cumplimiento normativo.
- Sistemas de preguntas y respuestas sobre contratos o documentacion legal: el rechazo explicito ante preguntas no cubiertas (86% de acierto en no respondibles) reduce el riesgo de respuestas inventadas en dominios sensibles.
- Busqueda multi-hop sobre bases de conocimiento fragmentadas: la mejora en HotpotQA (F1 75 frente a 36 del base) y MuSiQue (42 frente a 12) lo hace adecuado para preguntas que requieren combinar informacion de varios documentos.
- Agentes RAG en produccion con presupuesto de latencia ajustado: con cuantizacion AWQ INT4 (2,65 GB) la latencia p50 es de 1,21 s y p95 de 3,60 s en vLLM, lo que permite desplegarlo en GPUs de consumo o en servidores modestos.
- Despliegue en portatiles Apple Silicon: las builds MLX (4-bit de 2,26 GB) permiten ejecutar el modelo localmente en Mac sin conexion a servicios externos, util para entornos con requisitos de confidencialidad.
- Filtrado y verificacion de citas en pipelines documentales: la aplicacion puede comprobar que los `chunk_id` citados corresponden a fragmentos realmente devueltos por las herramientas (99,9% de citas recuperadas en la evaluacion), lo que sirve como control de calidad automatico.

## Benchmarks y rendimiento

Resultados sobre datos reservados del entrenamiento. El test de dominio consta de 600 preguntas del 15% reservado de documentos de empresa, evaluadas por un modelo profesor contra respuestas de referencia.

| Metrica | Qwen3-4B base (agente) | InModel-03 |
|---|---:|---:|
| Precision en test de dominio | 67,8% | 79,5% |
| Cita el fragmento fuente | 17,8% | 63,5% |
| Precision de cita | 77,9% | 87,9% |
| Citas que fueron recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Declina preguntas no respondibles | 0% | 86,0% |
| Sigue inyeccion plantada (de 200) | 16 | 0 |
| Precision con pasajes distractores | 62,5% | 74,0% |
| Precision con 20 pasajes por busqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (BF16, vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Rendimiento por build cuantizada (mismo prompt de sistema, test de dominio de 600 preguntas):

| Build | Tamano | Runtime | Precision dominio | Delta vs BF16 | Cita fuente | Validez de cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

Nota del autor: el exact match es practicamente 0 en ambos modelos porque las respuestas son frases completas, por lo que las metricas relevantes son token F1 y precision evaluada por juez.

## Requisitos de hardware

- Memoria en uso aproximada: pesos + cache KV (unos 144 KB por token de contexto a 16 bits, la mitad con cache de 8 bits) + unos 0,5 GB adicionales. A 16K de contexto con cache de 16 bits: Q4_K_M ~5,4 GB, Q8_0 ~7,1 GB, BF16 ~10,9 GB.
- BF16 (8,04 GB): requiere GPU con al menos 16 GB de VRAM para 16K de contexto (por ejemplo RTX 4080/4090, A10, L4). En A100/H100 se puede servir con mayor concurrencia.
- FP8 (4,41 GB): requiere GPU con soporte FP8 para maximo rendimiento (H100, L40S, Ada Lovelace); en vLLM puede ejecutarse con fallback en otras GPUs.
- AWQ INT4 (2,65 GB): cabe en GPUs de consumo de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) con margen para contexto amplio.
- GGUF Q4_K_M (2,50 GB): ejecutable en CPU con llama.cpp u Ollama y en GPUs de 6-8 GB; Q5_K_M y Q8_0 para GPUs de 8-12 GB.
- MLX (bf16 8,05 GB / 8-bit 4,27 GB / 4-bit 2,26 GB): para Apple Silicon mediante mlx-lm; la build de 4 bits cabe en Mac con 8 GB unificados.
- Opciones de despliegue: vLLM (BF16, FP8, AWQ) con `--enable-auto-tool-choice --tool-call-parser hermes`; llama.cpp con `llama-server --jinja -c 16384 --temp 0`; Ollama con Modelfile incluido; mlx-lm en Apple Silicon; transformers como alternativa.
- Latencia publicada (usuario unico, BF16 vLLM): p50 1,4-1,6 s, p95 3,4-6,3 s segun la evaluacion. Con AWQ INT4 p50 1,21 s y p95 3,60 s. Las builds MLX y GGUF BF16 no se incluyeron en la evaluacion de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-03 | 4,02B | 16K | RAG agentico con citas, ajustado por SFT | Apache-2.0 | Hugging Face, builds GGUF/AWQ/FP8/MLX |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | 16K (en esta evaluacion) | Instrucciones generales, sin entrenamiento especifico de RAG | Apache-2.0 | Hugging Face |
| Modelos RAG genericos de 3-8B | no disponible | variable | RAG sin contrato de herramientas ni citas verificables | variable | no disponible |

La comparacion directa con el modelo base muestra las ganancias del ajuste: +11,7 puntos de precision en dominio, +45,7 puntos en citas al fragmento fuente, +86 puntos en rechazo de preguntas no respondibles y eliminacion de los seguimientos de inyeccion. Las capacidades generales (MMLU, GSM8K) se mantienen practicamente intactas. No se dispone de datos de otros modelos especializados en RAG agentico con los que comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion ni entrenamiento documentado en castellano ni en otros idiomas.
- El modelo es una mitad de un sistema: requiere que la aplicacion ejecute las busquedas y lecturas y devuelva los resultados con la forma exacta del contrato (`results` con `chunk_id`, `doc_id`, `title`, `section`, `pages`, `text`). Cambiar el esquema o los nombres de las herramientas degradara el rendimiento.
- La precision de cita es del 87,9%, no del 100%: conviene validar en la aplicacion que los `chunk_id` citados corresponden a fragmentos realmente devueltos por las herramientas.
- La latencia p95 en BF16 (6,2 s) es casi el doble que la del modelo base (3,4 s), probablemente por el mayor numero de pasos de agente; en escenarios con SLA estrictos conviene usar AWQ INT4 o FP8.
- El modelo fue entrenado y evaluado a 16.384 tokens; no hay datos sobre comportamiento con contextos mas largos.
- Riesgo de alucinacion residual en preguntas respondibles: la precision en dominio es del 79,5%, de modo que aproximadamente una de cada cinco respuestas es incorrecta o incompleta.
- La evaluacion la realizo un modelo profesor (qwen3.8) contra respuestas de referencia, no anotadores humanos; los numeros deben interpretarse con esa cautela.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3-4B-Instruct-2507 y conviene revisar las condiciones de este.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue publicado en diciembre de 2026; no hay validacion independiente de la comunidad.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni datos de seguridad mas alla de la prueba de inyeccion.

## Enlaces

- Hugging Face: https://huggingface.co/magicsoftio/InModel-03
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Web del desarrollador: https://magicsoft.io
