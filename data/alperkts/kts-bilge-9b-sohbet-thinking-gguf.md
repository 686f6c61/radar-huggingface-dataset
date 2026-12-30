# AlperKTS/KTS-Bilge-9B-Sohbet-Thinking-GGUF

## Resumen

KTS-Bilge-9B-Sohbet-Thinking-GGUF es la version cuantizada en formato GGUF del modelo KTS-Bilge-9B-Reasoning (v3 Apex), un modelo de 9.031.693.312 parametros con arquitectura Qwen3ForCausalLM y una ventana de contexto de 40.960 tokens. Lo desarrolla el autor independiente AlperKTS sobre la base BILGEM-AI/Bilge-9B-base, y se distribuye como una publicacion comunitaria no oficial de TUBITAK / BILGEM.

El modelo esta disenado para razonamiento bilingue turco-ingles con modo de pensamiento activable (etiquetas think), tool calling y generacion de texto conversacional. La relevancia practica de esta ficha GGUF radica en que permite ejecutar el modelo en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M ocupan entre 5,15 y 6,00 GiB y alcanzan 98,5 y 124,8 t/s en una RTX 3090, con la cuantizacion calibrada mediante un imatrix especifico turco-ingles.

El repo ocupa 109,1 GB e incluye BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M, junto con el fichero imatrix_tr.gguf. Se publica bajo la licencia bilge-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (recomendado), Q4_K_M; tambien FP8 y MLX 4-bit/8-bit en repos separados |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (license_name: bilge-community-1.0) |
| Formato de pesos | GGUF (llama.cpp b12977); BF16 en repositorio separado |
| Modelo base | AlperKTS/KTS-Bilge-9B-Reasoning, BILGEM-AI/Bilge-9B-base |
| Imatrix | imatrix_tr.gguf (89 chunks, c=512, PPL=5.7826 ± 0.09920) |
| Tokenizer embebido | tokenizer.ggml.pre = llama-bpe, penalty_repeat = 1.0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3ForCausalLM, un transformer decoder-only de 9.031.693.312 parametros con 40.960 tokens de contexto. La conversion a GGUF se realizo con llama.cpp b12977 y la cuantizacion emplea un imatrix bilingue turco-ingles (89 chunks, ventana c=512, perplejidad 5,7826 ± 0,0992) calibrado con un texto de 210,9 KiB y 45.509 tokens que cubre comprension lectora, matematicas, codigo, seguimiento de instrucciones, preguntas de opcion multiple y ejemplos de tool calling. Para maximizar la compatibilidad con llama.cpp, Ollama y LM Studio se embebieron tokenizer.ggml.pre = llama-bpe y general.sampling.penalty_repeat = 1.0.

El ajuste se realizo sobre un conjunto amplio de datasets turcos de SFT, razonamiento, DPO, RLVR y seguridad: MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, barandinho/turkish-reasoning-distilled-sft, bugrabilge/Bilge-Turkish-CoT-50K, AlicanKiraz0/Turkce-Atlas-Instruct, ytu-ce-cosmos/gsm8k_tr, ituperceptron/turkish-tool-calling, bilalabic/turkish-tool-calling, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, erenfazlioglu/turkish-instruct-reasoning-dpo-3.4m, yusufbaykaloglu/helpsteer3-tr, barandinho/DAPO-Math-14k-Turkish y barandinho/turkish-mcq-rlvr. La composicion exacta de tokens de entrenamiento y el detalle de las fases de RLHF/DPO/RLVR no se especifican en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento en modo de pensamiento activable mediante etiquetas think, con razonamiento paso a paso antes de responder.
- Razonamiento matematico (GSM8K-TR y GSM8K-EN) y resolucion de preguntas de opcion multiple (TurkishMMLU, ARC-Challenge-TR, Belebele-TR).
- Generacion de codigo (evaluado en HumanEval con modo de pensamiento).
- Tool calling / function calling con salida JSON estricta (strict_json).
- Conocimiento basado en dominios de ciberseguridad (CyberMetric-2000, Turkish Cyber Controls).
- Bilingue: entrada y salida en turco e ingles con calidad diferencial hacia el turco.
- Compatibilidad directa con endpoints de inferencia y con el ecosistema GGUF (llama.cpp, Ollama, LM Studio).

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto y produce respuestas en turco natural gracias al ajuste sobre datasets conversacionales turcos como Marul-SFT-TR y turkish-chat-sft-v4.
- Integracion en pipelines de agentes con tool calling: la evaluacion interna reporta 81,27% en Turkish Tool-Use Eval con modo pensamiento desactivado y strict_json 95,27%, lo que permite invocar funciones de forma fiable en orquestadores de agentes en produccion.
- Generacion asistida de codigo: HumanEval con pensamiento activo alcanza 44,97% en avg@4; es util para autocompletado y generacion de snippets en turco o ingles dentro de IDE con backend local GGUF.
- Razonamiento matematico asistido: GSM8K-TR 78,09% y GSM8K-EN 72,10% con pensamiento activo permiten usarlo como tutor o resolutor de problemas en contextos educativos en turco.
- Analisis de ciberseguridad: CyberMetric-2000 74,75% y Turkish Cyber Controls 34,00%, apto para tareas de clasificacion y respuestas de opcion multiple sobre controles y conceptos de seguridad, con una advertencia manifiesta de no usar los resultados como sustituto de auditoria real.
- Despliegue en estaciones locales o entornos con restricciones de red: la cuantizacion Q4_K_M cabe en GPU de 8 GB y Q5_K_M en GPU de 10-12 GB, ofreciendo 116,8 y 98,5 t/s respectivamente en RTX 3090, viable para inferencia on-premise sin depender de la nube.
- Chat bilingue de asistente general: combinacion de contexto largo y soporte de tool calling para flujos de asistencia personal y productividad con modelos ejecutados en Ollama o LM Studio.

## Benchmarks y rendimiento

Resultados estandarizados BF16 con protocolo ipekbayrak/bilge-benchmark-audit (lm-eval + vLLM), think=OFF, greedy, repetition_penalty=1.0:

| Benchmark | Metrica / Ajuste | v3 Apex (BF16) |
|---|---|---:|
| HellaSwag-TR | acc_norm (0-shot) | 64,74% |
| TurkishMMLU | 0-shot / 5-shot | 41,44% / 48,44% |
| Belebele-TR | 0-shot | 74,22% |
| PIQA-TR | acc_norm (0-shot) | 73,07% |
| ARC-TR | MC / acc_norm (0-shot) | 71,16% / 46,50% |
| GSM8K-TR | 5-shot base (strict / flex) | 59,67% / 60,05% |
| IFEval-TR | prompt / inst (strict) | 40,29% / 50,57% |

Resultados internos con vLLM (seed=42, rp=1.0), over KTS-Bilge-9B-Reasoning v3 Apex BF16:

| Benchmark | Modo | N | v3 Apex | Notas |
|---|---|---:|---:|---|
| GSM8K-TR | Thinking ON | 1319 | 78,09% | 1030/1319; 82,07% con etiqueta think cerrada |
| ARC-Challenge-TR | Thinking ON | 1172 | 77,39% | 907/1172 |
| GSM8K-EN | Thinking ON | 1319 | 72,10% | 951/1319 |
| TurkishMMLU | Thinking ON | 900 | 53,33% | 480/900 |
| HumanEval | Thinking ON | 164 | 44,97% | avg@4 (k=4) |
| Turkish Tool-Use Eval | Thinking ON | 785 | 75,16% | 590/785; strict_json 80,95%, no_call 75,86% |
| CyberMetric-2000 | thinking off | 2000 | 74,75% | 1495/2000 |
| Turkish Cyber Controls | thinking off | 100 | 34,00% | official_titles 63,00%, annotated_tr 100,00% |
| Turkish Tool-Use Eval | thinking off | 785 | 81,27% | 638/785; strict_json 95,27% |
| Apex UX, Safety & Neg-RAG | Hibrido | 22 | 100,00% | 22/22, 0 fugas de identidad |

Protocolo: Thinking ON con #reasoning_effort=medium, T=0,6, top_p=0,95, top_k=20, pp=0,5, rp=1,0, max_tokens=4096; Thinking OFF con greedy (T=0,0, rp=1,0). Todos los resultados corresponden al modelo BF16; no hay benchmarks propios medidos sobre los ficheros GGUF, mas alla del PPL 5,7826 del imatrix.

## Requisitos de hardware

- VRAM recomendada segun fichero GGUF: BF16 20 GB+, Q8_0 12 GB+, Q6_K 10 GB+, Q5_K_M 8-12 GB (recomendado), Q4_K_M 8 GB.
- GPU recomendadas: RTX 3090 como referencia de medicion (tambien utilizable en RTX 4090, L40S, A100, H100 segun el presupuesto de VRAM y throughput). Para BF16, A100 40 GB o H100; para Q4_K_M, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 3090 24 GB.
- Cabe en GPU de consumo: si, con Q4_K_M y Q5_K_M en GPUs de 8-12 GB; Q8_0 requiere al menos 12 GB.
- Throughput medido en RTX 3090: Q8_0 71,9 t/s (pensamiento off) y 75,9 t/s (etiquetas think); Q6_K 96,3 t/s (6,56 BPW); Q5_K_M 98,5 t/s (5,70 BPW); Q4_K_M 124,8 t/s (pensamiento off) y 116,8 t/s (etiquetas think, 4,89 BPW).
- Opciones de despliegue: llama.cpp (b12977 o superior), Ollama, LM Studio, servidores compatibles con GGUF. Para BF16: vLLM segun el protocolo de los benchmarks. Tambien existen variantes FP8 y MLX 4-bit/8-bit para Apple Silicon.
- Latencias y throughput en GPU no medidas (A100, H100) no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet-Thinking-GGUF (este) | 9,03B | 40.960 | bilge-community-1.0 | GGUF, BF16, FP8, MLX | Hugging Face |
| AlperKTS/KTS-Bilge-9B-Reasoning (BF16 base) | 9,03B | 40.960 | bilge-community-1.0 | BF16 | Hugging Face |
| AlperKTS/KTS-Bilge-9B-Sohbet-GGUF | no disponible | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-8B / Qwen3-9B (referencia de arquitectura Qwen3ForCausalLM) | ~8-9B | no disponible en esta busqueda | Apache 2.0 (referencia general) | GGUF, BF16, etc. | Hugging Face |

La comparativa cuantitativa con otros modelos turcos de 9B no esta disponible en la informacion proporcionada; no se han encontrado benchmarks publicados de terceros en el material consultado.

## Limitaciones y advertencias

- El modelo es una publicacion comunitaria independiente de KTS (AlperKTS) sobre Bilge-9B-base; no es una publicacion oficial de TUBITAK / BILGEM, segun la propia model card.
- Licencia bilge-community-1.0: el uso comercial esta sujeto al LICENSE del modelo base en bilge.gov.tr/license; debe revisarse antes de cualquier despliegue productivo.
- Todos los benchmarks publicados corresponden al modelo BF16; los ficheros GGUF no tienen evaluaciones especificas documentadas, mas alla del PPL 5,7826 del imatrix turco-ingles.
- El modelo esta optimizado para turco, con soporte adicional de ingles; no hay evaluacion publicada para otros idiomas.
- Riesgo de alucinacion en tareas abiertas: en TurkishMMLU se situa en 53,33% con pensamiento activo, y en HumanEval en 44,97% (avg@4); conviene validar las salidas antes de su uso en produccion.
- IFEval-TR estricto indica 40,29% en seguimiento de instrucciones a nivel de prompt y 50,57% a nivel de instruccion; el cumplimiento estricto de instrucciones no es su punto fuerte.
- Turkish Cyber Controls obtiene 34,00%, por lo que el modelo no debe usarse como fuente unica para decisiones o auditorias de ciberseguridad.
- En modo de pensamiento, el modelo genera etiquetas think internas; aunque en el dataset publicado de 6.157 respuestas no se documenta fallo de cierre, el limite max_tokens=4096 se uso en las evaluaciones y debe contemplarse en despliegues con salidas largas.
- El propio autor advierte que para calidad en turco con morfologia aglutinante se prefiere Q5_K_M sobre Q4_K_M; usar Q4_K_M solo cuando la restriccion de VRAM (8 GB) lo imponga.
- La consistencia en modo tool calling puede variar entre pensamiento activo (75,16%) y desactivado (81,27%); la configuracion afecta directamente a la fiabilidad de la salida JSON.

## Enlaces

- Pagina de Hugging Face (GGUF Sohbet Thinking): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-Thinking-GGUF
- Modelo base BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Repositorio GGUF de referencia: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Archivo v1 GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF/tree/v1
- Version FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Version MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Version Sohbet GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Notebook Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Banner del modelo: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF/resolve/main/banner.jpg
