# ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF

## Resumen
Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF es una cuantizacion en formato GGUF del modelo DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de ~9.090 millones de parametros derivado de la familia Qwen3.6, ajustado mediante tecnicas de "abliteration" (heretic) para eliminar restricciones de contenido, y orientado a la generacion creativa, escritura de ficcion y generacion de tramas. Incorpora un modo de razonamiento basado en etiquetas think.

La relevancia practica del repositorio esta en su formato: ofrece ficheros IQ* con calibracion iMatrix (corpus bartowski_v6) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con proteccion de tensores de embedding/salida en Q8_0. El tamaño del repositorio es de 6,1 GB y la cuantizacion principal listada es IQ4_XS, lo que permite despliegue local en GPU de consumo de gama media-alta.

El modelo base pertenece a la linea heredada trohrbaugh/Qwen3.6-27B-heretic-ara y usa la arquitectura declarada Qwen3_5ForConditionalGeneration. Su licencia es Apache 2.0, con soporte declarado solo para ingles y chino. No presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso, segun la model card) |
| Parametros totales | 8.631.101.056 (~9,09B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix i1-GGUF); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |

## Arquitectura y entrenamiento
La model card declara la arquitectura Qwen3_5ForConditionalGeneration, es decir, un transformer denso de ~9,09B parametros perteneciente a la familia Qwen3.6. No se indica el numero de capas, dimensiones, atencion o configuracion exacta, ni la longitud de contexto nativa. El proceso de cuantizacion emplea metodos no lineales IQ* con proteccion en Q8_0 de los tensores de embedding y de salida, calibrados con el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil de tensores indicado es kaggle_27b_q8.

Del modelo base hereda una plantilla de chat ChatML con soporte de razonamiento (etiquetas think), seccion de herramientas para tool calling y un sampler por defecto documentado (temperature=1.0, top_p=0.95, top_k=20). No se detalla el proceso de entrenamiento original del modelo DavidAU (tokens, RLHF, DPO ni composicion del dataset), ni el metodo exacto de abliteracion aplicado en la linea heretic. El origen de referencia citado es trohrbaugh/Qwen3.6-27B-heretic-ara.

## Capacidades
- Generacion de texto conversacional con plantilla ChatML y modo de razonamiento (etiquetas think).
- Escritura creativa: ficcion, generacion de tramas y subtramas (plot y sub-plot generation), segun los tags del repositorio.
- Razonamiento paso a paso en modo thinking y cadenas de razonamiento (CoT).
- Tool calling / function calling mediante bloque `<tool_call>` con XML/JSON en la plantilla.
- Capacidad de seguir instrucciones de sistema y prompts largos dentro de la ventana de contexto (longitud no especificada).
- Multilingue limitado a ingles y chino (en, zh).
- Soporte de inferencia local via GGUF en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- El modelo base declara soporte de vision en la plantilla Jinja (bloques image/video), aunque esta cuantizacion no especifica pesos visuales incluidos.
- No censurado ("uncensored"/"abliterated"), orientado a contenido sin filtro.

## Casos de uso
- Escritura de ficcion generativa: el modelo esta afinado para generacion de tramas y subtramas, por lo que resulta adecuado para autores que necesitan asistencia en desarrollo de novelas, worldbuilding o guiones.
- Despliegue local offline en escritorio: al estar en GGUF IQ4_XS con iMatrix, puede correrse en estaciones de trabajo sin GPU de datacenter mediante llama.cpp, Ollama o LM Studio.
- Asistente creativo en IDE o编辑器 de texto: integrable como backend en pipelines de generacion de prosa, brainstorming y continuacion de textos con el sampler recomendado (temp 1.0, top_p 0.95, top_k 20).
- Prototipado de agentes con tool calling: la plantilla ChatML con bloque de herramientas permite construir agentes que invocan API o funciones en escenarios de razonamiento multi-paso.
- Experimentos de investigacion sobre ablacion de alineamiento: util para estudiar efectos de la elimininacion de rechazos (heretic/abliterated) en la calidad generativa y en la tendencia a la alucinacion.
- Bots conversacionales tematicos y personajes de rol en ingles o chino: el modo thinking permite separar el razonamiento interno del texto visible en respuestas.
- Generacion aumentada en notebook/entornos educativos con presupuesto de VRAM reducido: IQ4_XS de ~9B cabe en tarjetas de 8-12 GB.
- Evaluacion de cuantizaciones: por disponer de version iMatrix se puede comparar calidad frente a K-quants estandar en un mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de "figures" copiada del modelo base cuyo contenido no corresponde a metricas de LLM (parece texto corrupto o irrelevante sobre flujo solar/temperatura) y no debe interpretarse como evaluacion valida. No hay datos de MMLU, HumanEval, GSM8K ni otros.

## Requisitos de hardware
- VRAM estimada (inferencia): ~6-7 GB para IQ4_XS de ~9,09B (el repo pesa 6,1 GB en GGUF); ~9-10 GB para Q8_0 completo.
- GPU recomendadas: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4080, RTX 4090; en datacenter: A10, L4, A100, H100 (no se requiere calibre de datacenter).
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas usando IQ4_XS/Q4_K_M; con 6 GB requiere contextos cortos o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers en el modelo base (no en este repo).
- Latencia y throughput: no disponible (no se publican cifras).
- Requisito de RAM del sistema: al menos ~8-10 GB para cargar el modelo en CPU/offload parcial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF | ~9,09B | no disponible | apache-2.0 | GGUF IQ4_XS | Este modelo; uncensored, en/zh |
| DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness | ~9,09B | no disponible | apache-2.0 | transformers | Modelo base sin cuantizar |
| ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF | ~9,09B | no disponible | apache-2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Version estandar sin iMatrix |
| trohrbaugh/Qwen3.6-27B-heretic-ara | 27B (declarado) | no disponible | no disponible | no disponible | Linea upstream, mayor tamaño |

## Limitaciones y advertencias
- Modelo "uncensored"/"abliterated": se ha modificado para eliminar rechazos, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o peligroso sin salvaguardas.
- Riesgo elevado de alucinacion, potenciado por la eliminacion de capas de moderacion; requiere supervision humana en produccion.
- Soporte idiomatico limitado a en y zh; no se garantiza buen rendimiento en castellano.
- La model card no especifica longitud de contexto, datos de entrenamiento ni evaluacion de calidad de la cuantizacion.
- No se documentan sesgos especificos; no obstante, al derivar de Qwen y de un fine-tune creativo, hereda los sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el propio modelo se presenta como sin filtro, lo que puede implicar responsabilidad legal del desplegador por contenido.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de popularidad o estabilidad.
- La tabla de benchmarks incluida en la model card no contiene metricas de LLM fiables; no debe usarse para comparar rendimiento.
- Dependencia de la plantilla ChatML y del bloque `<tool_call>`: herramientas que no respeten esa plantilla pueden degradar el comportamiento.

## Enlaces
- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-i1-GGUF
- Autor ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness
- Repositorio GGUF K-quants estandar: https://huggingface.co/ggufvault/Qwen3.6-9B-Heretic-Uncensored-Thinking-Sweet-Madness-GGUF
- Linea upstream citada: https://huggingface.co/trohrbaugh/Qwen3.6-27B-heretic-ara
- llama.cpp: https://github.com/ggml-org/llama.cpp
