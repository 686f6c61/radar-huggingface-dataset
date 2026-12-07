# AtomicChat/medgemma-2-26B-A4B-it-AD-Q4_K_M-GGUF

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en el dominio sanitario, capaz de procesar texto e imagenes medicas (radiologia, histologia, informes de laboratorio, etc.). Emplea una arquitectura Mixture of Experts (MoE) con 25.233 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La variante aqui descrita es una cuantizacion GGUF Q4_K_M realizada por AtomicChat, pensada para ejecucion local en GPU de consumo y estaciones de trabajo.

El modelo base es la version instruction-tuned de MedGemma 2, publicada por Google bajo la licencia Health AI Developer Foundations (HAI-DEF). Esta cuantizacion concreta incluye un proyector de vision BF16 sin modificar y emplea calibracion imatrix sobre corpus medico (PubMedQA) y de dominio mixto, manteniendo atencion y proyecciones compartidas en Q8 y el embedding atado en Q6_K.

Su relevancia practica radica en que permite desplegar un modelo medico multimodal de 26B en una sola GPU con unos 16 GiB de VRAM, manteniendo una fidelidad al BF16 del orden del 80-81 % en acuerdo de siguiente token sobre PubMedQA. El repositorio acumula 2.277 descargas desde su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal texto-imagen, transformer |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | aproximadamente 4B (sufijo A4B) |
| Longitud de contexto | 4.096 tokens en la configuracion de referencia probada; maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (esta variante); atencion y FFN compartida en Q8, embedding atado en Q6_K, expert gate/up en Q4_K, expert down en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), con restricciones de uso en la seccion 3.2 |
| Formato de pesos | GGUF (modelo de 14,21 GiB + proyector de vision BF16 de 1,11 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture of Experts: de los 25,2B parametros totales solo se activan aproximadamente 4B por token, repartidos entre expertos enrutados y proyecciones compartidas. La torre de vision se conecta mediante un proyector multimodal que en esta cuantizacion se mantiene en BF16 sin modificar respecto al GGUF original de ggml-org. La calibracion de la cuantizacion uso 592 ventanas de 512 tokens procedentes de PubMedQA, un corpus de dominio mixto y prompts de vocabulario especifico, excluyendo el material etiquetado de PubMedQA del split de calibracion medica. Se observaron 3.836 de las 3.840 combinaciones capa/experto; las cuatro restantes usaron pesos de importancia uniformes.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card de esta cuantizacion se limita a describir el proceso de cuantizacion y las metricas de fidelidad frente a BF16, no el preentrenamiento.

## Capacidades

- Generacion de texto conversacional en el dominio medico y general.
- Comprension de imagenes medicas y texto asociado (image-text-to-text): radiologia, histologia, informes, graficos y tablas.
- Transcripcion estructurada de informes: en la prueba sintetica de ocho campos de laboratorio reprodujo nombres y valores tanto desde texto como desde imagen.
- Razonamiento clinico y respuesta a preguntas medicas (evaluado sobre PubMedQA).
- Procesamiento multimodal conjunto texto-imagen en una sola peticion.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el servidor multimodal de llama.cpp mediante `--jinja`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de imagenes radiologicas en entornos de investigacion: el modelo recibe una radiografia junto a un prompt textual y devuelve una descripcion estructurada; su proyector BF16 y su naturaleza multimodal permiten integrarlo en pipelines de prelectura, siempre con supervision clinica.
- Extraccion estructurada de informes de laboratorio: a partir de una imagen o texto de analitica, el modelo reproduce campos y valores; util para poblar bases de datos o sistemas de historia clinica electronica con validacion posterior.
- Asistente de documentacion clinica: generacion de resumenes y notas a partir de conversaciones o informes, aprovechando el contexto de 4.096 tokens para cubrir documentos de extension moderada.
- Apoyo a la formacion medica: preguntas y respuestas sobre literatura y casos, con capacidad de razonar sobre figuras y tablas incluidas en articulos.
- Investigacion biomedica asistida: busqueda y sintesis sobre corpus tipo PubMedQA, donde el modelo ha sido evaluado y calibrado.
- Despliegue local en estacion de trabajo sanitaria: al ocupar unos 16 GiB de VRAM con todas las capas en GPU, permite inferencia on-premise sin enviar datos de pacientes a servicios externos, lo que facilita el cumplimiento de requisitos de privacidad.
- Prototipado de aplicaciones medicas multimodales: la variante GGUF se integra en llama.cpp y en clientes compatibles con endpoints, lo que acelera la experimentacion antes de migrar a la version BF16 en produccion.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16 (no son benchmarks de capacidad del modelo, sino de degradacion por cuantizacion):

| GGUF | KL PubMedQA (menor mejor) | Acuerdo PubMedQA (mayor mejor) | KL neutral | Acuerdo neutral |
|---|---:|---:|---:|---:|
| AtomicChat AD-Q4_K_M | 0,465 | 80,1 % | 0,342 | 81,2 % |
| Unsloth UD-Q4_K_XL | 0,381 | 82,8 % | 0,304 | 83,0 % |

Rendimiento medido en una RTX A6000 (48 GiB), todas las capas en GPU, flash attention activada, contexto de 4.096 tokens:

| GGUF | Tamano en disco (GiB) | VRAM pico con vision (GiB) | Prompt (tokens/s) | Generacion (tokens/s) |
|---|---:|---:|---:|---:|
| AtomicChat AD-Q4_K_M | 14,21 | 16,33 | 4.561 | 117,9 |
| Unsloth UD-Q4_K_XL | 15,84 | 17,96 | 4.310 | 111,6 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,33 GiB con todas las capas en GPU y contexto de 4.096 tokens (medido en RTX A6000); 14,66 GiB con 27 capas en GPU en el mismo contexto.
- GPU recomendadas: RTX A6000 (48 GiB) como referencia de las mediciones; tarjetas con 24 GiB o mas (RTX 4090, RTX 3090, A5000, L40S) son suficientes para la configuracion completa.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GiB) con margen; en tarjetas de 16 GiB es necesario descargar capas a CPU o reducir contexto.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj` y `--jinja`), clientes compatibles con endpoints; vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: 4.561 tokens/s en procesamiento de prompt y 117,9 tokens/s en generacion en RTX A6000 con 512 tokens de prompt y 128 de generacion.
- Build de referencia de llama.cpp: commit `2d4f84836c8c1d1722496b9eb3d5d99dd1ed1ba5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat medgemma-2-26B-A4B-it AD-Q4_K_M | 25,2B totales / ~4B activos | 4.096 (config. probada) | GGUF Q4_K_M + proyector BF16 | HAI-DEF | Menor VRAM (16,33 GiB) y mayor throughput que la alternativa Unsloth |
| Unsloth medgemma-2-26B-A4B-it UD-Q4_K_XL | 25,2B totales / ~4B activos | 4.096 (config. probada) | GGUF Q4_K_XL | HAI-DEF | Mejor fidelidad a BF16 (82,8 % de acuerdo en PubMedQA), mayor VRAM (17,96 GiB) |
| google/medgemma-2-26B-A4B-it (BF16) | 25,2B totales / ~4B activos | no disponible | safetensors / GGUF BF16 | HAI-DEF | Referencia de calidad; requiere mucha mas VRAM |

No se dispone de datos de benchmarks de capacidad que permitan comparar con modelos medicos de otros desarrolladores.

## Limitaciones y advertencias

- No es un dispositivo medico: la model card advierte que la prueba de transcripcion sintetica no aporta ninguna estimacion de precision diagnostica; el modelo no debe usarse para diagnostico o decision clinica sin validacion.
- Licencia HAI-DEF con restricciones de uso en la seccion 3.2: es imprescindible revisar los terminos antes de cualquier uso comercial o distribucion de derivados.
- La cuantizacion Q4 introduce degradacion medible: 80,1 % de acuerdo con BF16 en PubMedQA y KL de 0,465, peor que la variante Unsloth; en dominios sensibles conviene evaluar la version BF16.
- Riesgo de alucinacion en contenido medico, especialmente en valores numericos, dosis o referencias; requiere verificacion humana.
- El contexto probado es de 4.096 tokens; documentos clinicos largos pueden requerir truncado o estrategias de troceado.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles.
- Sesgos conocidos: no documentados en la informacion disponible.
- En la prueba de transcripcion el modelo envolvio la salida en un bloque de codigo Markdown, lo que rompio el parseo directo a JSON; es necesario limpiar la respuesta o usar prompts que fuercen formato estricto.
- El proyector de vision debe descargarse por separado y coincidir con la revision del modelo; sin el, el modelo solo procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/medgemma-2-26B-A4B-it-AD-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- GGUF BF16 de origen y proyector: https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF/tree/45b0d6b03715c0b5616e54c66ea91f3aa46830ee
- Comparativa Unsloth: https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF/tree/355d36e82e0e1758b3c956f283d9352ea75d6d15
- Corpus de evaluacion neutral: https://huggingface.co/datasets/AtomicChat/calib-corpora/blob/7c6e80da63170ebabb3110800b377309240f79de/eval/neutral/eval_neutral.txt
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use
- Build de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/2d4f84836c8c1d1722496b9eb3d5d99dd1ed1ba5
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
