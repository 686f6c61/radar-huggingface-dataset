# Ceistheslug/Taiwan-RP-NSFW-8B-128k-v1-GGUF

## Resumen

Taiwan-RP-NSFW-8B-128k-v1 es un ajuste fino (fine-tuning) del modelo yentinglin/Llama-3-Taiwan-8B-Instruct-128k, desarrollado por el usuario Ceistheslug y publicado en Hugging Face. Se trata de un modelo de 8.030 millones de parametros orientado a generacion de texto conversacional en chino tradicional de Taiwan, especializado en roleplay (juego de rol) de tematica adulta (NSFW) y con soporte de contexto largo de hasta 131.072 tokens. La version distribuida en este repositorio es exclusivamente en formato GGUF, con cinco niveles de cuantizacion.

El modelo parte de la arquitectura Llama 3 de Meta (transformer decoder-only) y ha sido adaptado mediante QLoRA de 4 bits sobre las capas lineales del transformer, con una sola epoca de entrenamiento supervisado (SFT) sobre 9.086 conversaciones multirrowo que suman aproximadamente 34 millones de tokens. La innovacion principal es la preservacion integra del contexto de 128K del modelo base (manteniendo max_position_embeddings = 131072 y rope.freq_base = 15296098.0) tras la fusion de los adaptadores LoRA en BF16, algo que no siempre se garantiza en ajustes finos de este tipo.

Su relevancia actual radica en que cubre un nicho muy concreto: la generacion de dialogos de rol largos y coherentes en chino tradicional taiwanes, un idioma con menos oferta de modelos especializados que el chino simplificado. El autor declara un enfasis explicito en evitar la contaminacion por chino simplificado y en reducir la tasa de rechazo (refusal rate) sin recurrir a tecnicas de abliteration, manteniendo la fluidez linguistica del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.277.632 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K); entrenado con secuencias de hasta 8.192 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Chino tradicional de Taiwan (zh); el modelo base podria conservar capacidades multilingues residuales, no documentadas |
| Licencia | Meta Llama 3 Community License (llama3) |
| Formato de pesos | GGUF (exclusivamente en este repositorio) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3, con 8.030 millones de parametros y un cabezal de atencion estandar. Sobre el modelo base yentinglin/Llama-3-Taiwan-8B-Instruct-128k se aplico un ajuste fino QLoRA de 4 bits con rango r=16 y lora_alpha=32, cubriendo todas las capas lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento se realizo con precision bf16 y el optimizador adamw_8bit, una sola epoca, 568 pasos, batch efectivo de 16, tasa de aprendizaje coseno con pico 1.5e-4 y una perdida final de 1.065. Los adaptadores se fusionaron de vuelta a BF16 en CPU mediante merge_and_unload, verificando que los parametros RoPE de 128K se conservaban intactos.

El dataset de entrenamiento consta de 9.086 segmentos de conversacion multirrowo (unos 34 millones de tokens; mediana de 3.824 tokens por segmento, todos por debajo de 8.192 tokens). La composicion es 81,4 % de chino tradicional nativo (5.794 segmentos de RX5950XT/silicon-based-girlfriend-dataset, 800 de Johnson8187/role-play-chinese y 800 de Tarklanse/Traditional_Chinese_roleplay_chat_Dataset) y 18,6 % de material traducido y localizado desde japones e ingles (1.200 + 321 + 171 segmentos de los datasets de Aratako y sinhal). Todo el material paso por conversion OpenCC s2twp, sustitucion de terminos del chino continental, filtrado de rechazos, bucles, fugas de prompt y kana sin traducir, y deduplicacion cruzada. Durante el SFT solo se calculo la perdida sobre las respuestas del asistente (train_on_responses_only), lo que concentra el aprendizaje en el estilo de respuesta.

## Capacidades

- Generacion de texto conversacional multirrowo en chino tradicional de Taiwan, con registro narrativo y de dialogo.
- Roleplay de personajes (character roleplay) con mantenimiento de personalidad y contexto a lo largo de conversaciones largas.
- Soporte de contexto largo: ventana nativa de 131.072 tokens, con entrenamiento efectivo hasta 8.192 tokens por secuencia.
- Reduccion de la tasa de rechazo sin abliteration, segun declara el autor, manteniendo la fluidez del modelo base.
- Generacion de contenido NSFW (ficcion adulta) para usuarios adultos, con advertencia explicita del autor.
- Soporte de plantilla de chat Llama-3-Instruct (begin_of_text, start_header_id, eot_id, im_end) y compatibilidad con endpoints tipo OpenAI (LM Studio Chat Completions).
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades de vision o audio: no disponibles (modelo solo texto).

## Casos de uso

- Roleplay conversacional en chino tradicional: el modelo mantiene personajes coherentes en dialogos de varios turnos gracias al ajuste sobre 9.086 conversaciones multirrowo y a la ventana de 128K, adecuado para plataformas de entretenimiento conversacional.
- Ficcion interactiva adulta: creacion de narrativa ramificada y novelas visuales para publico adulto, donde el modelo genera prosa y dialogo en chino taiwanes con baja tasa de rechazo declarada.
- Simulacion de personajes para escritura asistida: autores que necesitan generar dialogos con voz propia de un personaje en chino tradicional, usando el contexto largo para mantener la continuidad de tramas extensas.
- Prototipado de chatbots de personaje en local: con las cuantizaciones Q4_K_M (4,58 GB) o Q5_K_M (5,34 GB) se puede desplegar en GPU de consumo (6-12 GB de VRAM) mediante llama.cpp, Ollama o LM Studio, util para pruebas de concepto sin infraestructura cloud.
- Investigacion sobre localizacion linguistica: analisis de como un ajuste fino sobre datos traducidos con OpenCC s2twp afecta al registro y a la coherencia del chino tradicional frente al simplificado.
- Evaluacion de degradacion por cuantizacion: el repositorio ofrece cinco niveles (F16 a Q4_K_M) sobre el mismo ajuste, lo que permite estudiar la perdida de calidad narrativa segun la cuantizacion en tareas de generacion creativa.
- Integracion en frontends tipo SillyTavern: el autor documenta la conexion via API compatible con OpenAI en localhost:1234/v1, lo que facilita su uso en interfaces de rol ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de entrenamiento (perdida final de 1.065, 568 pasos, una epoca) y no incluye evaluaciones en MMLU, HumanEval, GSM8K ni conjuntos de evaluacion de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia (segun los tamanos de archivo declarados por el autor):
  - Q4_K_M: 4,58 GB de pesos; recomendado para 6-8 GB de VRAM.
  - Q5_K_M: 5,34 GB; recomendado para 8-12 GB de VRAM.
  - Q6_K: 6,14 GB; recomendado como opcion principal para 12 GB o mas.
  - Q8_0: 7,95 GB; recomendado para 12 GB o mas con contexto corto o medio.
  - F16: 14,97 GB; requiere 16 GB o mas y se plantea como referencia sin perdida.
- GPU recomendadas: no especificadas por el autor. Por tamano, las cuantizaciones Q4-Q6 encajan en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; la F16 requiere GPUs de 16 GB o mas (RTX 4090, A100, H100). No hay datos oficiales de compatibilidad con A100/H100.
- Cabe en GPU de consumo: si, al menos con Q4_K_M y Q5_K_M en tarjetas de 8-12 GB. El autor sugiere usar KV Cache en Q8_0 y ajustar la longitud de contexto (8.192-32.768 tokens) segun la VRAM disponible.
- Opciones de despliegue: llama.cpp, LM Studio (API Chat Completions en localhost:1234/v1), SillyTavern como frontend, y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI (estos no consumen GGUF de forma nativa).
- Latencia y throughput: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Taiwan-RP-NSFW-8B-128k-v1 (este) | 8,03 B | 131.072 | Llama 3 Community | GGUF | Ajuste QLoRA para roleplay NSFW en chino tradicional |
| yentinglin/Llama-3-Taiwan-8B-Instruct-128k (base) | 8,03 B | 131.072 | Llama 3 Community | safetensors | Modelo instructivo general en chino tradicional, sin especializacion en roleplay |
| Llama 3 8B Instruct (Meta) | 8,03 B | 8.192 | Llama 3 Community | safetensors, GGUF | Referencia general multilingue; contexto mucho menor y sin ajuste en chino tradicional |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo de este ajuste frente a alternativas especializadas en roleplay en chino tradicional. La comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta entrenado con material adulto y el autor restringe su uso a adultos en contextos de ficcion legal. No es apto para entornos laborales, educativos ni para menores.
- Sesgos: al entrenarse mayoritariamente con datos de roleplay (81,4 % nativo y 18,6 % traducido), puede reproducir estereotipos de personaje, roles de genero y topicos narrativos presentes en esos corpus. No se han publicado evaluaciones de sesgo.
- Riesgo de alucinacion: como todo modelo generativo de 8B, puede inventar hechos, nombres o detalles de contexto; no se documenta ninguna mitigacion especifica.
- Limitacion de idioma: el ajuste esta orientado al chino tradicional de Taiwan; el rendimiento en chino simplificado, castellano u otros idiomas no esta documentado y podria degradarse respecto al modelo base.
- Contexto: aunque la ventana nativa es de 131.072 tokens, el entrenamiento solo cubrio secuencias de hasta 8.192 tokens; el comportamiento mas alla de esa longitud no esta validado por el autor.
- Licencia: hereda la Meta Llama 3 Community License, que impone restricciones de uso comercial (incluida la clausula de 700 millones de usuarios mensuales) y obligaciones de atribucion; es necesario revisar los terminos antes de un despliegue en produccion.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M pueden degradar la calidad narrativa y la coherencia en contextos largos; el autor recomienda Q6_K como opcion principal.
- Repositorio solo en GGUF: no se distribuyen pesos safetensors en este repositorio, lo que limita el uso con frameworks que no aceptan GGUF (por ejemplo, vLLM o TGI sin conversion previa).
- Fecha de publicacion: el repositorio figura creado el 2026-12-10, dato que conviene verificar en la pagina de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ceistheslug/Taiwan-RP-NSFW-8B-128k-v1-GGUF
- Modelo base: https://huggingface.co/yentinglin/Llama-3-Taiwan-8B-Instruct-128k
- Dataset RX5950XT/silicon-based-girlfriend-dataset: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Dataset Johnson8187/role-play-chinese: https://huggingface.co/datasets/Johnson8187/role-play-chinese
- Dataset Tarklanse/Traditional_Chinese_roleplay_chat_Dataset: https://huggingface.co/datasets/Tarklanse/Traditional_Chinese_roleplay_chat_Dataset
- Dataset Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-4.5s-3.5k-formatted: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-4.5s-3.5k-formatted
- Dataset Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-3.5s-15.3k-formatted: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-3.5s-15.3k-formatted
- Dataset sinhal/Charcard-Roleplay-ShareGPT-NSFW: https://huggingface.co/datasets/sinhal/Charcard-Roleplay-ShareGPT-NSFW
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license/
