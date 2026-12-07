# GresAI-Lab/Gres-Grain-1.2.2-GGUF

## Resumen

Grès Grain 1.2.2 es un modelo multimodal (texto, visión y audio) afinado por Grès (GresAI-Lab), un laboratorio francés, a partir de los pesos abiertos de `google/gemma-4-E4B-it`. Se distribuye en formato GGUF cuantizado y está pensado para inferencia local en GPU de consumo, con un enfoque explícito hacia tareas profesionales: extracción JSON estricta, lectura OCR de facturas, redacción concisa, llamadas a herramientas disciplinadas y respuestas que evitan inventar datos ausentes.

El modelo parte de una arquitectura Gemma 4 de tipo MoE con Per-Layer Embeddings, con unos 7.518 millones de parámetros totales y aproximadamente 4.500 millones activos según la model card, y una ventana de contexto nativa de 128.000 tokens. El ajuste se realizó mediante QLoRA (SFT y una pasada DPO suave) sobre 258 capas de lenguaje, orientado a mejorar la disciplina agéntica y la honestidad ante errores o permisos denegados.

Es relevante ahora porque ocupa el segmento ligero de la gama Grès: cabe en 8-12 GB de VRAM, alcanza cifras de ~100 tok/s en una RTX 5070 según el autor y se publica bajo licencia Apache 2.0, lo que lo hace atractivo para despliegues privados en pymes, despachos y equipos de desarrollo que no quieren enviar documentos a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con Per-Layer Embeddings; proyector multimodal separado (`mmproj`) para visión y audio |
| Parametros totales | 7.518.069.290 |
| Parametros activos | ~4.500 millones (según model card) |
| Longitud de contexto | 128.000 tokens nativos; 8.192-32.768 recomendados en local, hasta 128.000 con KV cache cuantizado |
| Tipos de cuantizacion | Q4_K_M (pesos principales), BF16 (proyector multimodal) |
| Idiomas soportados | Francés (fr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gres-grain-1.2.2-Q4_K_M.gguf` ~4,97 GB; `mmproj-gres-grain-1.2.2-BF16.gguf` ~0,92 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-E4B-it`: un transformer con mezcla de expertos (MoE) y Per-Layer Embeddings, con unos 8.000 millones de parámetros totales y alrededor de 4.500 millones activos por token. El contexto nativo es de 128.000 tokens. La parte multimodal se sirve mediante un proyector (`mmproj`) independiente en BF16 que habilita visión y audio sobre los pesos de lenguaje.

El ajuste se hizo con QLoRA (`r=16`, `alpha=32`) sobre las 258 capas de lenguaje, en dos fases: una SFT de 2,5 épocas sobre un dataset curado y verificado mediante ejecución de Python/Node/Chromium, seguida de una pasada DPO suave de 1 época para alinear disciplina de herramientas, concisión y honestidad sin sobreajuste. La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en francés e inglés, con estilo profesional y conciso.
- Razonamiento y extracción estructurada: salida JSON estricta para datos de facturas, devis y formularios.
- Visión: lectura directa de facturas, presupuestos, capturas y documentos escaneados sin OCR externo, a través del proyector multimodal.
- Audio: la model card menciona soporte de audio mediante el mismo proyector, aunque sin detallar tareas concretas.
- Llamadas a herramientas nativas: `tool_call` y `tool_response` para agenda, CRM, correo, búsqueda web y ejecución de Python.
- Comportamiento agéntico: no itera indefinidamente sobre herramientas fallidas, no inventa herramientas ausentes del contexto y se detiene ante errores o permisos denegados.
- Generación de documentos reales (`.docx`, `.xlsx`, `.pdf`) mediante ejecución de Python.
- Cálculos comerciales multi-TVA y tareas aritméticas intermedias, con recomendación de delegar tablas largas a un calculador externo.
- Honestidad calibrada: se abstiene cuando falta un dato o un archivo es ilegible, y pide confirmación ante ambigüedad.

## Casos de uso

- Extracción de datos de facturas y presupuestos: el modelo lee el documento por visión (sin OCR externo) y devuelve JSON estricto con los campos solicitados, adecuado para pipelines contables en pymes que necesitan privacidad local.
- Agente de atención al cliente con herramientas: gestiona conversaciones multi-turno y llama a CRM, agenda o correo mediante `tool_call`, con parada limpia ante errores y sin inventar herramientas inexistentes.
- Automatización de tareas administrativas: generación de presupuestos, respuestas a correos y documentos `.docx`/`.xlsx`/`.pdf` mediante ejecución de Python, útil para despachos y gestorías.
- Asistente de desarrollador en local: extracción de campos de logs, generación de scripts cortos y llamadas a herramientas de CI/CD, con la ventaja de que el código y los datos no salen de la máquina.
- Búsqueda web calibrada: el modelo formula consultas cortas por palabras clave y evita el spam, lo que encaja en flujos de investigación ligera con un buscador conectado como herramienta.
- Soporte a estudiantes y formación: resumen y explicación de documentos con ventana de 128.000 tokens, útil para apuntes y materiales extensos en francés o inglés.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 8-12 GB de VRAM en Q4_K_M, sirve para prototipos y herramientas internas sin infraestructura cloud.

## Benchmarks y rendimiento

La model card solo publica una evaluación interna propia, no benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con terceros. Los datos disponibles son:

| Prueba | Resultado | Condiciones |
|---|---|---|
| Evaluación interna (25 pruebas) | 21/25 PASS estricto (22/25 real) | Q4_K_M, RTX 5070, ~100,3 tok/s, 3,4 GB VRAM, 100 % GPU |
| Bloque profesional, agéntico y de fiabilidad | 14/14 (100 %) | Tool calling nativo, JSON estricto, cálculos comerciales, honestidad ante errores, búsqueda web calibrada, generación de documentos, ritmo conversacional |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~3,4 GB en Q4_K_M según el autor (pesos de 4,97 GB más proyector de 0,92 GB, con offload parcial o KV cache ajustado); el autor indica funcionamiento al 100 % en GPU con 8-12 GB de VRAM.
- GPU recomendadas: RTX 5070 (referencia del autor, ~100 tok/s), RTX 4090, A100 y H100 para mayor throughput; tarjetas de 8 GB en adelante son suficientes en Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y RTX 5070, entre otras.
- Opciones de despliegue: LM Studio, Bionic, Ollama (con `Modelfile` que combine pesos y `mmproj`), `llama.cpp` (`llama-server` con `--mmproj` y `-ngl 99`). No se menciona soporte de vLLM o TGI para este formato GGUF.
- Latencia y throughput: ~100,3 tok/s en RTX 5070 con Q4_K_M según la evaluación interna; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Grès Grain 1.2.2 | 7,5B totales / ~4,5B activos | 128K | Apache 2.0 | GGUF | Multimodal, ajuste francés, orientado a agentes y herramientas |
| google/gemma-4-E4B-it | ~8B totales / ~4,5B activos | 128K | Apache 2.0 | safetensors | Modelo base sin ajuste específico de agentes; disponible en Hugging Face |
| Gemma 3 4B IT (generación anterior) | ~4B | 128K | Gemma license | safetensors, GGUF | Alternativa ligera de Google, sin el ajuste agentique de Grès |
| Qwen2.5-VL 7B | ~7-8B | 128K | Apache 2.0 | safetensors, GGUF | Multimodal con buena visión, sin ajuste específico en francés |

La comparativa se limita a datos públicos de los respectivos modelos; no hay benchmarks cruzados publicados por el autor de Grès Grain.

## Limitaciones y advertencias

- Tamaño 4B: el propio autor reconoce que es el palier ligero de la gama; para proyectos multi-fichero complejos o razonamiento científico pesado recomienda modelos mayores (Grès Strate / Grès Massif).
- Cálculos multi-línea: en tablas financieras largas conviene conectar un calculador o Python para garantizar cero errores aritméticos.
- Conocimiento desactualizado sin herramientas: sin búsqueda web conectada, el modelo se abstiene en lugar de inventar, lo que puede resultar en respuestas incompletas para hechos recientes.
- Idiomas: solo francés e inglés declarados; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: el ajuste busca reducirlo, pero no lo elimina; conviene validar datos críticos (SIRET, cifras, referencias) en producción.
- Sesgos: no se documentan análisis de sesgo en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E4B-it` y las dependencias del proyector multimodal.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa aún incipientes.
- La model card está redactada en francés; la documentación en castellano es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/GresAI-Lab/Gres-Grain-1.2.2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Sitio del autor: https://greslabs.ai
