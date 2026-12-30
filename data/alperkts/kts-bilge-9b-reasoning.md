# AlperKTS/KTS-Bilge-9B-Reasoning

## Resumen

KTS-Bilge-9B-Reasoning (v3 Apex) es un ajuste fino de razonamiento en turco construido por el desarrollador independiente AlperKTS sobre el modelo base BILGEM-AI/Bilge-9B-base, una arquitectura Qwen3ForCausalLM de 9.031.693.312 parametros con una ventana de contexto de 40.960 tokens. El modelo esta disenado como un hibrido de respuesta directa y razonamiento explicito, con soporte nativo de llamada a herramientas (tool calling) y un modo de pensamiento conmutable mediante las etiquetas think.

El problema que aborda es la escasez de modelos de 9B con buen rendimiento en turco para tareas de razonamiento, matematicas, uso de herramientas y ciberseguridad. Se entrena en cuatro fases encadenadas (Full-SFT, Micro-SFT, DPO APO-zero y RLVR con Dr.GRPO) sobre un conjunto de datos compuesto casi integramente por conjuntos turcos publicados en Hugging Face, lo que lo convierte en una referencia util para desarrolladores que necesitan un modelo de tamano medio desplegable en una sola GPU A100 80 GB.

Su relevancia actual radica en que combina contexto largo (40.960 tokens), tool calling en formato JSON estricto y un modo de razonamiento activable sin necesidad de cambiar de modelo, con licencia comunitaria especifica (bilge-community-1.0) y versiones BF16 y GGUF para despliegue en llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF con cuantizaciones imatrix en AlperKTS/KTS-Bilge-9B-Reasoning-GGUF |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer decoder-only de tipo Qwen3ForCausalLM con 9.031.693.312 parametros y 40.960 tokens de contexto. Sobre esa base se aplica una cadena de cuatro etapas de entrenamiento ejecutadas en una unica NVIDIA A100 80 GB, con un total registrado de 2.777 pasos y 24 horas y 5 minutos (86.700 segundos):

| Etapa | Metodo / parametros | Datos | Pasos | Duracion registrada |
|---|---|---|---:|---:|
| 1. Full-SFT | BF16 completo, lr=2e-5, eff_bs=32, max_len=4096, 1 epoch | 300.346 ejemplos (~168M tokens) | 1.288 | 13 h 11 min (segmento 500 a 1.288) |
| 1.5. Micro-SFT | LoRA r=64, alpha=128, fusion a BF16, lr=1.5e-5, 1.5 epochs | 7.796 (on/off) | 366 | 1 h 2 min |
| 2. APO-zero DPO | LoRA r=64, alpha=128, apo_zero+sft, lr=2.5e-6, beta=0.1 | 24.722 pares | 773 | 5 h 54 min |
| 3A. Dr.GRPO hibrido | LoRA r=32, alpha=64, dr_grpo, lr=2e-6, beta=0.04, G=8 | 50.000 RLVR | 350 | 3 h 58 min |

Los datos proceden de conjuntos turcos del Hub: MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, barandinho/turkish-reasoning-distilled-sft, bugrabilge/Bilge-Turkish-CoT-50K, AlicanKiraz0/Turkce-Atlas-Instruct, ytu-ce-cosmos/gsm8k_tr, ituperceptron/turkish-tool-calling, bilalabic/turkish-tool-calling, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, erenfazlioglu/turkish-instruct-reasoning-dpo-3.4m, yusufbaykaloglu/helpsteer3-tr, barandinho/DAPO-Math-14k-Turkish y barandinho/turkish-mcq-rlvr.

La innovacion tecnica principal es el doble modo de pensamiento: con enable_thinking=False responde de forma directa y con enable_thinking=True (reasoning_effort="medium") genera un bloque con etiquetas think antes de la respuesta. El modo de llamada a herramientas se activa con el parametro tools y emite un esquema de etiquetas tool_call y tool_response. El autor midio que en 6.157 respuestas con bloque de pensamiento, el 6,09% (375) no cerro correctamente la etiqueta de cierre think.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con modo directo o modo de razonamiento explicito.
- Razonamiento matematico: GSM8K-TR y GSM8K-EN evaluados tanto en modo de pensamiento activado como desactivado.
- Llamada a herramientas (tool calling): funcionamiento con el parametro tools y un esquema de etiquetas tool_call y tool_response; consiste en un 95,27% de JSON estricto con el modo de pensamiento desactivado.
- Agentes y razonamiento multi-paso: RLVR con Dr.GRPO sobre 50.000 muestras y 350 pasos, con G=8.
- Comprension lectora y eleccion multiple en turco (HellaSwag-TR, Belebele-TR, PIQA-TR, ARC-TR).
- Conocimiento de ciberseguridad en turco, especificamente entrenado con CyberMetric-2000 y controles de ciberseguridad.
- Seguimiento de instrucciones (IFEval-TR).
- Multilingue limitado a tr y en; no se declara soporte de otros idiomas.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite mantener el historial de la sesion y documentacion de producto en el mismo prompt sin recortes frecuentes.
- Asistente de matematicas para educacion en turco: el modo de pensamiento activado eleva GSM8K-TR del 59,67% (5-shot, modo directo) al 78,09% sobre las 1.319 preguntas del conjunto, lo que lo hace util para explicar ejercicios paso a paso.
- Orquestacion de agentes con APIs: el modo tool calling con un 95,27% de JSON estricto con pensamiento desactivado permite integrarlo en pipelines de ejecucion de funciones donde el coste de un JSON mal formado es alto.
- Analisis y triaje de seguridad en turco: el modelo puntua 74,75% en CyberMetric-2000 (2.000 preguntas de eleccion multiple) en modo directo, adecuado para respuestas rapidas sobre conceptos de seguridad.
- Generacion de codigo asistida: HumanEval avg@4 del 44,97% con pensamiento activado permite usarlo en autocompletado con revision humana, aunque los resultados no son competitivos frente a modelos especializados de codigo.
- Clasificacion y atencion en multiples opciones: TurkishMMLU sube de 48,44% (5-shot, modo directo) a 53,33% con pensamiento activado, lo que sirve para tareas de cuestionario interno y formacion.
- Evaluacion de instrucciones en produccion turca: IFEval-TR da un 40,29% en prompt y un 50,57% en instruccion en modo estricto, util para tareas de seguimiento de formato moderadamente complejas.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en BF16.

Protocolo estandarizado de ipekbayrak/bilge-benchmark-audit (lm-eval con vLLM, modo think=OFF, decodificacion greedy, temperature=0.0, repetition_penalty=1.0):

| Benchmark | Metrica / ajuste | v3 Apex (BF16) |
|---|---|---:|
| HellaSwag-TR | acc_norm, 0-shot | 64,74% |
| TurkishMMLU | 0-shot / 5-shot | 41,44% / 48,44% |
| Belebele-TR | 0-shot | 74,22% |
| PIQA-TR | acc_norm, 0-shot | 73,07% |
| ARC-TR | MCQ / acc_norm, 0-shot | 71,16% / 46,50% |
| GSM8K-TR | 5-shot base, strict / flex | 59,67% / 60,05% |
| IFEval-TR | prompt / inst, strict | 40,29% / 50,57% |

Resultados internos del autor en vLLM (seed=42, rp=1.0) con conjuntos de test completos:

| Benchmark | Modo | N | v3 Apex | Detalle |
|---|---|---:|---:|---|
| GSM8K-TR | Thinking ON | 1.319 | 78,09% | 1.030/1.319; 82,07% con la etiqueta think cerrada |
| ARC-Challenge-TR | Thinking ON | 1.172 | 77,39% | 907/1.172 |
| GSM8K-EN | Thinking ON | 1.319 | 72,10% | 951/1.319 |
| TurkishMMLU | Thinking ON | 900 | 53,33% | 480/900 |
| HumanEval | Thinking ON | 164 | 44,97% | avg@4 (k=4) |
| Turkish Tool-Use Eval | Thinking ON | 785 | 75,16% | 590/785; strict_json 80,95%, no_call 75,86% |
| CyberMetric-2000 | Thinking OFF | 2.000 | 74,75% | 1.495/2.000 |
| Turkish Cyber Controls | Thinking OFF | 100 | 34,00% | 34/100; official_titles 63,00%, annotated_tr 100,00% |
| Turkish Tool-Use Eval | Thinking OFF | 785 | 81,27% | 638/785; strict_json 95,27% |
| Apex UX, Safety & Neg-RAG | Hibrido | 22 | 100,00% | 22/22, 0 fugas de identidad |

Ajustes de muestreo declarados para el modo con pensamiento activado: T=0,6, top_p=0,95, top_k=20, pp=0,5, rp=1,0, max_tokens=4096. No se han publicado comparativas frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 18 GB de pesos (9,03B parametros a 2 bytes), mas margen para KV cache; con 40.960 tokens de contexto completo el consumo de KV cache crece de forma significativa y no se publican cifras exactas.
- GPU de entrenamiento declarada por el autor: 1x NVIDIA A100 80 GB para toda la cadena de las cuatro fases (24 h 5 min registradas).
- En consumer GPU: el BF16 completo no cabe en tarjetas de 16-24 GB con contexto largo; las cuantizaciones GGUF del repo AlperKTS/KTS-Bilge-9B-Reasoning-GGUF estan pensadas para llama.cpp, Ollama y LM Studio y permiten uso en GPU de consumo, aunque no se detallan tamaños de fichero ni cuantizaciones concretas.
- Opciones de despliegue: transformers (BF16, repo principal), text-generation-inference y endpoints compatibles (tags del Hub), vLLM (usado por el autor en sus evaluaciones), llama.cpp, Ollama y LM Studio (via GGUF).
- Latencia y throughput: no disponibles.
- Tamano del repo en el Hub: 54,2 GB (incluye BF16 y artefactos adicionales).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---:|---:|---|---|---|
| KTS-Bilge-9B-Reasoning (v3 Apex) | 9,03B | 40.960 | tr, en | bilge-community-1.0 | GSM8K-TR 78,09% (Thinking ON), Turkish Tool-Use 81,27% (Thinking OFF) |
| BILGEM-AI/Bilge-9B-base | 9,03B | 40.960 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion (modelo base, sin ajuste instruct) |
| Alternativa de 9B turco instruct | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa de 9B multilingual Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de terceros pertinentes en la informacion proporcionada; la unica comparativa interna posible es frente al modelo base, que no estan cuantificadas en terminos de benchmarks.

## Limitaciones y advertencias

- El autor indica que el modelo no es una publicacion oficial de TUBITAK o BILGEM, sino una version comunitaria independiente construida por AlperKTS sobre el modelo base.
- El 6,09% de las respuestas (375 de 6.157) con pensamiento activado no cierra correctamente la etiqueta think, lo que puede truncar el razonamiento en produccion; conviene validar los cierres y limitar max_tokens.
- El modelo cierra el tramo intermedio del prompt en griego (256 tokens sin compilar); el propio autor lo advierte en la model card.
- El ajuste SFT se limita a una epoca y 168M tokens de datos: el riesgo de olvido catastrófico del chat general y del ingles basico no esta evaluado.
- No se ha publicado validacion de sesgos, toxicidad ni red-teaming esperado por经济活动s empresariales.
- Contexto maximo de 40960 tokens: el KV cache puede consumir VRAM rapidamente en GPU pequenas.
- Uso comercial: sujeto a bilge-community-1.0; falta de claridad sobre condiciones de uso generativo en produccion y entrenamiento derivado.
- Riesgo de respuestas inventadas en Turco-English mix, por datos de entrenamiento en su mayoria turcos.
- Caso de uso sensible: ciberseguridad; el rendimiento en "Turkish Cyber Controls" (34%) indica limitaciones de verificacion rigurosa de controles tecnicos.**

## Enlaces

- Modelo BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Version v1 (archivo): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning/tree/v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Cuaderno Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Benchmark audit (iperkbayrak): https://huggingface.co/ipekbayrak/bilge-benchmark-audit
