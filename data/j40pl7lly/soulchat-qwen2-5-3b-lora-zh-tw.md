# j40pl7lly/SoulChat-Qwen2.5-3B-LoRA-zh-TW

## Resumen

SoulChat-Qwen2.5-3B-LoRA-zh-TW es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, publicado por el usuario j40pl7lly. Su objetivo es especializar un modelo de 3.000 millones de parametros en conversaciones de apoyo emocional y empatia en chino tradicional (zh-TW), mediante un ajuste fino con QLoRA sobre el corpus SoulChatCorpus, originalmente en chino simplificado y convertido a chino tradicional taiwanes con OpenCC (`s2tw`).

El adaptador forma parte del proyecto personal "Personal AI", donde actua como nucleo conversacional combinado con ajustes de personalidad, deteccion emocional, memoria a largo plazo y una estrategia de playbook denominada ACE-lite. El repositorio contiene unicamente el adaptador (unos 60 MB en safetensors), no memorias ni historiales personales.

Es relevante porque ilustra un caso de ajuste fino ligero y reproducible (2.000 conversaciones, 1 epoca, 250 pasos, entrenado en una GPU Tesla T4 de 16 GB de Google Colab) orientado a un dominio concreto: la escucha empatica y la contencion emocional en chino tradicional. Su uso esta restringido a investigacion y evaluacion no comercial por la Qwen Research License y por la licencia del corpus de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 3B en el modelo base; adaptador LoRA de rango 16 (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (max_length de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | Entrenado con 4-bit NF4 y double quantization (bitsandbytes); soporta las cuantizaciones del modelo base (GGUF, AWQ, GPTQ, etc. segun el ecosistema Qwen2.5) |
| Idiomas soportados | Chino (zh), orientado a chino tradicional (zh-TW) |
| Licencia | Qwen Research License (solo investigacion y evaluacion no comercial); el corpus SoulChatCorpus tambien es solo para investigacion no comercial |
| Formato de pesos | safetensors (adaptador PEFT, `adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros con atencion causal y RoPE. El ajuste se realizo con QLoRA: el modelo base se cuantizo a 4-bit NF4 con double quantization (bitsandbytes) y se anadieron matrices LoRA con rango r = 16, alpha = 32, dropout = 0,05 y bias = none sobre las capas `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento uso TRL `SFTTrainer` con optimizador `paged_adamw_8bit`, tasa de aprendizaje 2e-4 con planificacion coseno, warmup de 8 pasos (3 % del total), batch efectivo de 8 (1 por dispositivo con acumulacion de gradientes de 8), longitud maxima de 1024 tokens sin packing, gradient checkpointing y semilla 42.

Los datos provienen de SoulChatCorpus (ModelScope `YIRONGCHEN/SoulChatCorpus`), un corpus de conversaciones multi-turno de empatia del equipo SoulChat de la Universidad Politecnica del Sur de China. Se limpio para conservar solo mensajes user/assistant, se convirtio de simplificado a chino tradicional taiwanes con OpenCC (`s2tw`) y se dividio con un 2 % para validacion (semilla 42), tomando 2.000 conversaciones de entrenamiento y 200 de validacion. El entrenamiento fue de 1 epoca y 250 pasos en una NVIDIA Tesla T4 (16 GB) durante unos 251 minutos. Como mejora respecto a la version anterior (2026-11), el calculo del warmup se corrigio para usar el numero real de pasos de entrenamiento, de modo que la tasa de aprendizaje alcanza su pico de 2e-4 en el paso 10; en la version previa el warmup se calculaba sobre unas 240.000 muestras y la tasa nunca superaba 5,5e-5. Se registro `bfloat16` como precision de computo, emulada por software en la T4 (que no soporta bf16 nativo), lo que explica parte de la lentitud del entrenamiento.

## Capacidades

- Generacion de texto conversacional en chino tradicional con estilo empatico, de escucha activa y contencion emocional.
- Dialogo multi-turno con plantilla de chat de Qwen (`apply_chat_template`), incluyendo mensaje de sistema para definir personalidad.
- Ajuste de tono hacia respuestas de acompanamiento emocional gracias al corpus SoulChat.
- Capacidades heredadas de Qwen2.5-3B-Instruct (razonamiento basico, codigo, matematicas, tool calling y function calling), aunque el ajuste LoRA se centro en el dominio conversacional y puede degradar ligeramente otras capacidades.
- Soporte multilingue limitado al chino; la model card solo declara `zh`.
- No incluye vision, audio ni modo de razonamiento extendido (etiquetas think) especifico.

## Casos de uso

- Asistente de acompanamiento emocional en chino tradicional: el adaptador responde con tono de escucha y contencion en conversaciones multi-turno, adecuado para prototipos de bienestar emocional no clinico.
- Nucleo conversacional de un asistente personal: se integra con modulo de personalidad, deteccion emocional y memoria a largo plazo (arquitectura ACE-lite) para mantener coherencia entre sesiones.
- Investigacion en dialogo empatico: permite reproducir y comparar ajustes LoRA sobre SoulChatCorpus en chino tradicional con un coste de entrenamiento muy bajo (una T4, 250 pasos).
- Evaluacion de estrategias de memoria y playbook: sirve como componente base en experimentos A/B donde se compara el adaptador con y sin memoria (39 preguntas x 4 combinaciones segun la model card).
- Chatbot de apoyo en comunidades o foros: puede gestionar conversaciones de contencion en zh-TW, con la advertencia de no usarse en crisis ni contextos clinicos.
- Generacion de respuestas empaticas para revision humana: util como borrador de respuestas en herramientas de atencion no clinica, siempre con supervision.
- Prototipado rapido en local: al ser un adaptador de 60 MB sobre un modelo de 3B, se puede desplegar en una GPU de consumo para demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Train loss (paso 10) | 2,509 |
| Train loss (paso 250, final) | 1,873 |
| Eval loss (paso 50) | 1,930 |
| Eval loss (paso 100) | 1,903 |
| Eval loss (paso 150) | 1,888 |
| Eval loss (paso 200) | 1,881 |
| Eval loss (paso 250, final) | 1,880 |
| Eval loss version anterior (2026-11) | 1,914 |
| Train loss medio | 1,958 |
| Precision media por token (eval final) | 0,564 |

La evaluacion de sistema (39 preguntas x 4 combinaciones con y sin ACE-lite) no se ha completado en esta version.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6-7 GB en fp16 para el modelo base de 3B mas el adaptador; unos 3-4 GB con cuantizacion 4-bit (NF4 o GGUF Q4).
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) fue suficiente para el entrenamiento QLoRA; para inferencia bastan GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; en servidor, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16 y desde 4 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers + PEFT (metodo oficial de la model card), vLLM (fusionando el adaptador o con soporte LoRA), llama.cpp/Ollama (convirtiendo el modelo fusionado a GGUF), TGI.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo en T4 tardo unos 251 minutos para 250 pasos, dato que no permite extrapolar inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoulChat-Qwen2.5-3B-LoRA-zh-TW | 3B (base) + LoRA r=16 | No disponible (entrenado a 1024) | Empatia en chino tradicional | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (segun Qwen) | Instrucciones generales | Qwen Research | Amplia, muy usado |
| SoulChat (modelo original, Baichuan/Llama) | 7B/13B segun variante | No disponible | Empatia en chino simplificado | No comercial (segun proyecto) | ModelScope |
| Qwen2.5-7B-Instruct | 7B | 128.000 tokens | Instrucciones generales | Qwen Research / Apache segun variante | Amplia |

Nota: los datos de contexto y licencia de los modelos comparados provienen de conocimiento general de sus respectivas familias y no de la informacion proporcionada en esta busqueda; deben verificarse en sus model cards.

## Limitaciones y advertencias

- Ajuste fino ligero: solo 2.000 conversaciones de las aproximadamente 240.000 del corpus y 1 epoca (250 pasos), por lo que el efecto del dominio es limitado.
- El corpus original esta en chino simplificado y se convirtio con OpenCC; el vocabulario y el estilo pueden conservar matices del chino continental.
- El modelo puede emitir ocasionalmente caracteres simplificados; la model card recomienda postprocesar con OpenCC (`s2tw`).
- Riesgo de alucinacion en preguntas factuales, propio de un modelo de 3B.
- Estilo de respuesta sesgado hacia el tono de consulta del dataset, lo que puede resultar repetitivo o poco natural fuera de contextos de apoyo emocional.
- No apto para uso medico, psicoterapeutico ni de gestion de crisis; ante riesgo de autolesion debe derivarse a servicios profesionales (en Taiwan, linea 1925).
- Licencia Qwen Research: solo investigacion y evaluacion no comercial; el uso comercial requiere permisos adicionales de Qwen y del proyecto SoulChat.
- No se ha publicado evaluacion de sistema ni benchmarks externos; el rendimiento real en produccion no esta validado.
- El repositorio tiene 0 descargas y 0 likes, sin comunidad que haya reportado incidencias.

## Enlaces

- Hugging Face: https://huggingface.co/j40pl7lly/SoulChat-Qwen2.5-3B-LoRA-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset SoulChatCorpus (ModelScope): https://www.modelscope.cn/datasets/YIRONGCHEN/SoulChatCorpus
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper SoulChat (EMNLP 2023 Findings): https://aclanthology.org/2023.findings-emnlp.202/ (referencia de la cita BibTeX incluida en la model card)
