# 0xBakeer/TandemLLM-MiniCPM-o-5_5-EXL3-3.60

## Resumen
TandemLLM-MiniCPM-o-5_5-EXL3-3.60 es una cuantizacion en formato EXL3 (libreria exllamav3) del modelo multimodal MiniCPM-o 5.5 de OpenBMB, publicada por el usuario 0xBakeer. El pack ofrece aproximadamente 3,60 bits por peso en las capas del decodificador de lenguaje, con un total de 22,07 GB que incluye todas las torres multimodales y los activos del vocoder causal. El checkpoint base tiene 9.980.664.018 parametros y soporta el pipeline any-to-any con capacidades de texto, vision y audio.

La relevancia de esta publicacion radica en que permite ejecutar un modelo omni (any-to-any) de casi 10.000 millones de parametros en hardware consumer o en GPUs de gama alta con menor huella de memoria, manteniendo los tensores multimodales criticos en BF16 canonico. El autor proporciona un parche para exllamav3 1.6.7 que anade soporte nativo de la arquitectura MiniCPM-o 5.5, junto con informes de calidad que comparan la salida de la version cuantizada frente al checkpoint BF16 original mediante divergencia KL y acuerdo top-1.

El modelo esta orientado a inferencia de baja latencia y despliegues locales, con licencia Apache 2.0 y soporte documentado para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (30), capas de atencion completa GQA (10) y MoE (40 capas de lenguaje, 256 expertos por capa, 8 activos por token); torres multimodales (vpm, resampler, apm, audio_projection_layer, tts) |
| Parametros totales | 9.980.664.018 |
| Parametros activos | no disponible (8 de 256 expertos activos por token en las capas MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibracion uso secuencias de hasta 2.048 tokens) |
| Tipos de cuantizacion | EXL3 a 3,5 bits en matrices de expertos enrutados, 6 bits en proyecciones densas y expertos compartidos; BF16 canonico en embeddings, lm_head, routers, gates, normas y todas las torres multimodales |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 + BF16 canonico), vocoder en safetensors FP32 con weight_norm plegado |

## Arquitectura y entrenamiento
La arquitectura del modelo base MiniCPM-o 5.5 combina 30 capas Gated DeltaNet con 10 capas de atencion completa GQA en el tronco del decodificador de lenguaje, mas 40 capas MoE con 256 expertos por capa y 8 activos por token (30.720 matrices de expertos enrutados). El vocabulario del lm_head no esta atado (untied) y tiene 248.168 tokens. El modelo incorpora cinco torres multimodales (vpm, resampler, apm, audio_projection_layer, tts) que suman 1.028 tensores, mas un vocoder causal para sintesis de audio.

El proceso de cuantizacion se realizo con exllamav3 1.6.7 usando el codebook `mul1`, opciones `--scaled_hessian --out_scales auto`, y un corpus de calibracion bilingue deterministico de 1.024 filas de hasta 2.048 tokens (1.797.985 tokens activos) que cubre conversaciones, prosa, trazas de razonamiento con etiquetas think, codigo, dialogos XML de tool calls y transcripciones omni. Se aplicaron comprobaciones de disjointness con n-gramas de 16 tokens (stride 1) y shingles de 64 caracteres contra los conjuntos de evaluacion y WikiText-2. Todos los 10.240 expertos registrados tuvieron al menos 55 hits y ESS minimo de 53,8, sin caidas al Hessian compartido.

## Capacidades
- Generacion de texto en ingles y chino.
- Razonamiento con modo thinking (etiquetas think nativas).
- Generacion de codigo.
- Aritmetica y razonamiento numerico (verificado en smoke test con 17 * 23 = 391).
- Tool calling nativo en formato XML (etiquetas tool_call).
- Capacidades multimodales omni (vision y audio) mediante las torres vpm, resampler, apm y audio_projection_layer.
- Sintesis de voz (tts) con vocoder causal incluido.
- Conversacion full-duplex (segun tags del autor).
- Pipeline any-to-any.
- Operacion multi-turno.
- Inferencia con exllamav3 (requiere parche `convert/exllamav3-1.6.7-minicpm-o55.patch`).

## Casos de uso
- Asistentes conversacionales multimodales locales: el modelo acepta entradas de texto, vision y audio en un unico pipeline any-to-any, adecuado para interfaces de asistencia en escritorio con GPU consumer (22 GB en total).
- Atencion al cliente en ingles y chino: soporta conversaciones multi-turno con tool calling XML nativo, lo que permite integrar APIs externas (consultas de pedidos, cambios de estado) sin capas intermedias de parseo.
- Razonamiento asistido con modo thinking: las trazas de razonamiento nativas permiten resolver problemas matematicos y logicos antes de emitir la respuesta final, util en entornos educativos o de soporte tecnico.
- Generacion de codigo en local: el modelo produce codigo verificado en smoke tests y puede servir en editores con autocompletado o generacion de funciones sin enviar datos a la nube.
- Transcripcion y respuesta por voz: las torres de audio (apm, audio_projection_layer) mas el vocoder causal permiten construir asistentes de voz extremo a extremo en local.
- Analisis de imagenes con descripcion textual: la torre de vision (vpm + resampler) habilita tareas de VQA o extraccion de informacion de capturas y documentos escaneados.
- Agentes con multiples pasos: la combinacion de tool calling, modo thinking y conversacion multi-turno permite orquestar flujos de agente con llamadas a herramientas encadenadas.
- Despliegue en edge devices con GPU de 24 GB: al reducir el decodificador a ~3,6 bits por peso, el pack completo cabe en tarjetas consumer de gama alta, habilitando inferencia omni sin servidor remoto.

## Benchmarks y rendimiento
Los datos disponibles no son benchmarks estandar (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de la cuantizacion frente al checkpoint BF16 original, medidas con logits FP32 y suma KL en FP64 sobre el vocabulario completo (248.168 tokens).

| Slice de evaluacion | Tokens | KL media | KL mediana | KL p99 | Top-1 BF16 | Top-1 pico | PPL EXL3 (BF16) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pooled held-out assistant (6 dominios) | 74.285 | 0,009185 | 0,001940 | 0,108704 | 96,33 % | 98,84 % | 4,4615 (4,4431) |
| XML tool calls (assistant_all) | 1.679 | 0,001425 | 0,000000 | 0,024847 | 99,40 % | 99,61 % | 1,8140 (1,8118) |
| XML tool calls (assistant_tool_call) | 798 | 0,000066 | 0,000000 | 0,000300 | 100,00 % | 100,00 % | 1,0697 (1,0731) |
| Thinking (assistant_all) | 18.813 | 0,003622 | 0,000470 | 0,036673 | 97,75 % | 98,89 % | 2,3250 (2,3410) |
| Thinking (assistant_reasoning) | 16.530 | 0,003704 | 0,000527 | 0,037309 | 97,69 % | 98,86 % | 2,3913 (2,4111) |
| Code (assistant_all) | 10.430 | 0,005412 | 0,000231 | 0,069874 | 97,81 % | 99,11 % | 2,3002 (2,2886) |
| Conversation (assistant_all) | 13.296 | 0,006104 | 0,001068 | 0,065045 | 97,23 % | 98,93 % | 2,9434 (2,9290) |
| Omni-grounded (assistant_all) | 2.414 | 0,007968 | 0,001694 | 0,071066 | 96,44 % | 99,40 % | 6,8159 (6,7800) |
| Templated prose (assistant_all) | 27.653 | 0,016451 | 0,005950 | 0,174969 | 9... (truncado en la informacion) | no disponible | no disponible |

Comprobaciones adicionales documentadas:
- Auditoria estructural: 125.271/125.271 tensores, 30.970/30.970 marcadores `mul1` (0x83DCD12D), 1.391/1.391 tensores BF16 SHA-256 verificados, 0 problemas.
- End-of-turn check: 10/10 superados (p(EOT) entre 0,9982 y 1,0000 en turnos completados; <= 1e-6 en turnos incompletos).
- Greedy generation smoke: 4/4 superados (QA factual en ingles, QA factual en chino, razonamiento aritmetico con think, generacion XML tool_call).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 22,07 GB de peso en disco (19,98 GB de tronco EXL3 + BF16 omni, 2,02 GB de vocoder); con overhead de KV cache y activaciones, se necesita una GPU con al menos ~24 GB de VRAM para el pack completo.
- GPU recomendadas: RTX 4090 / RTX 5090 (24-32 GB) para ejecucion consumer completa; A6000 (48 GB), L40S (48 GB), A100 (40/80 GB) o H100 (80 GB) para mayor margen y mayor longitud de contexto.
- Cabe en consumer GPU de gama alta con 24 GB o superior (RTX 4090, RTX 5090, RTX 3090 Ti). No cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: exllamav3 1.6.7 con el parche `convert/exllamav3-1.6.7-minicpm-o55.patch` incluido por el autor. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TandemLLM-MiniCPM-o-5_5-EXL3-3.60 | 9.980.664.018 | no disponible | apache-2.0 | EXL3 + BF16 safetensors | Cuantizacion EXL3 a 3,6 bpw; requiere exllamav3 parcheado |
| openbmb/MiniCPM-o-5_5 (BF16) | 9.980.664.018 | no disponible | apache-2.0 (segun metadatos del base) | BF16 safetensors | Checkpoint original; mayor huella de memoria (aprox. 20 GB solo del tronco en BF16, no verificado) |
| Otros MiniCPM-o cuantizados (GGUF/AWQ) | no disponible | no disponible | no disponible | no disponible | No se referencia ningun modelo comparable concreto en la informacion disponible |

No se dispone de comparaciones con alternativas equivalentes (mismo tamano o misma tarea omni) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al estar entrenado con datos bilingues en/zh, es probable sesgo hacia esos idiomas y culturas (no cuantificado).
- Riesgo de alucinacion: el autor documenta fidelidad alta frente al BF16 (KL media de 0,0092 en pooled), pero no se evalua la tasa de alucinacion intrinseca del modelo base.
- Limitaciones de contexto o idioma: solo en y zh declarados; la calibracion se hizo con secuencias de hasta 2.048 tokens, pero el contexto maximo del modelo base no se indica en la ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor del modelo base (OpenBMB) puede imponer condiciones adicionales no verificadas aqui.
- Caveat critico de produccion: el pack requiere exllamav3 1.6.7 parcheado manualmente (`convert/exllamav3-1.6.7-minicpm-o55.patch`); la version stock no carga la arquitectura MiniCPM-o 5.5, por lo que integrarlo en pipelines existentes exige aplicar el parche.
- La verificacion estructural esta documentada, pero no se proporcionan resultados de benchmarks publicos independientes, por lo que se recomienda validar el rendimiento en tareas propias antes de produccion.
- El rendimiento en idiomas distintos de en/zh no esta evaluado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la comunidad de usuarios es practicamente nula.

## Enlaces
- Hugging Face del pack EXL3: https://huggingface.co/0xBakeer/TandemLLM-MiniCPM-o-5_5-EXL3-3.60
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Libreria exllamav3: no disponible (no se proporciona URL)
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
