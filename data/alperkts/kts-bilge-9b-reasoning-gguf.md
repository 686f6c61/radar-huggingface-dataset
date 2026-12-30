# AlperKTS/KTS-Bilge-9B-Reasoning-GGUF

## Resumen

KTS-Bilge-9B-Reasoning-GGUF es la distribucion cuantizada en formato GGUF del modelo KTS-Bilge-9B-Reasoning (version v3 Apex), un modelo de 9.031 millones de parametros derivado de BILGEM-AI/Bilge-9B-base y ajustado por el autor independiente AlperKTS. Esta disenado especificamente para razonamiento hibrido bilingue turco-ingles, con modo de razonamiento explicito (etiquetas think), soporte de tool calling y especializacion en matematicas, seguridad informatica e instrucciones en turco.

El modelo parte de la arquitectura Qwen3ForCausalLM en la variante de 9B y ofrece una ventana de contexto de 40.960 tokens. La version GGUF se ha generado con llama.cpp b12977 y cuantizacion calibrada mediante un imatrix bilingue turco-ingles (89 chunks, c=512, perplejidad 5,7826 +- 0,09920). Incluye ajustes embebidos para compatibilidad con llama.cpp, Ollama y LM Studio, como tokenizer.ggml.pre=llama-bpe y penalty_repeat=1.0.

Su relevancia actual radica en cubrir un nicho poco atendido: modelos de razonamiento de 9B con buen rendimiento en turco y capacidad de tool calling (81,27% strict_json en modo thinking off), ademas de refuerzo especifico en dominio de ciberseguridad (CyberMetric-2000 con 74,75%). La licencia bilge-community-1.0 impone condiciones adicionales que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (recomendada), Q4_K_M, mas variantes FP8 y MLX 4-bit/8-bit publicadas aparte |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (other; ver bilge.gov.tr/license) |
| Formato de pesos | GGUF (tambien safetensors/MLX/FP8 en repos hermanos) |

| Fichero GGUF | Tamano | BPW | VRAM recomendada |
|---|---:|---:|---|
| BF16 | 16,83 GiB | - | 20 GB+ |
| Q8_0 | 8,94 GiB | - | 12 GB+ |
| Q6_K | 6,91 GiB | 6,56 | 10 GB+ |
| Q5_K_M | 6,00 GiB | 5,70 | 8-12 GB |
| Q4_K_M | 5,15 GiB | 4,89 | 8 GB |

## Arquitectura y entrenamiento

El modelo base es BILGEM-AI/Bilge-9B-base con arquitectura Qwen3ForCausalLM de 9.031 millones de parametros y 40.960 tokens de contexto. Sobre el se aplico el ajuste KTS-Bilge-9B-Reasoning (v3 Apex) y posteriormente la cuantizacion con llama.cpp b12977 usando un imatrix generado con 89 chunks de calibracion bilingue turco-ingles (perplejidad 5,7826 +- 0,09920), construido con texto de comprension lectora, matematicas, codigo, seguimiento de instrucciones, preguntas de opcion multiple y ejemplos de tool calling.

El pipeline de fine-tuning emplea un conjunto amplio de datasets turcos: SFT conversacional (Marul-SFT-TR, turkish-chat-sft-v4, Turkce-Atlas-Instruct, turkish-reasoning-distilled-sft, Bilge-Turkish-CoT-50K), matematicas y razonamiento con cadenas de pensamiento (gsm8k_tr, DAPO-Math-14k-Turkish, turkish-mcq-rlvr), tool calling (ituperceptron y bilalabic), ciberseguridad (Trendyol Cybersecurity y Fenrir-v2.1) y ajuste por preferencias (turkhish-instruct-reasoning-dpo-3.4m, helpsteer3-tr). La combinacion de SFT y DPO junto con datos de razonamiento con CoT y RLVR sugiere un proceso en fases que refuerza la generacion de cadenas de razonamiento de forma explicita. La cuantizacion conserva tokenizacion llama-bpe y sampling repetido embebido para uso directo en llama.cpp, Ollama y LM Studio.

## Capacidades

- Generacion de texto bilingue turco-ingles de alta calidad con contexto largo (40.960 tokens).
- Razonamiento explicito mediante etiquetas think con un modo thinking ON/OFF conmutable; con thinking activo mejora en GSM8K-TR (78,09% frente a 59,67% en 5-shot base) y ARC-Challenge-TR (77,39%).
- Razonamiento matematico: GSM8K-TR y GSM8K-EN con CoT; apto para problemas de aritmetica multietapa.
- Generacion de codigo con soporte de HumanEval (44,97% avg@4), orientado a Python pero sin datos especificos de otros lenguajes.
- Tool calling / function calling con salida JSON estricta: 81,27% en Turkish Tool-Use Eval en modo thinking off (strict_json 95,27%), y 75,16% con thinking on.
- Razonamiento de multiples pasos y agentes: combina tool calling y CoT, apropiado para flujos multi-turno con estado.
- Conocimiento especializado en ciberseguridad: CyberMetric-2000 (74,75%) y Turkish Cyber Controls (34% global, 63% official_titles).
- Seguridad de instrucciones y robustez conversacional: 22/22 en Apex UX, Safety & Neg-RAG sin fugas de identidad.
- Modo conversacional con plantilla de chat compatible con endpoints Hub.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con 40.960 tokens de contexto, ideal para historicos largos de tickets, historial de pedidos e instrucciones de politica de servicio. Su ajuste en SFT conversacional turco (Marul-SFT-TR, turkish-chat-sft-v4) reduce la tasa de respuestas incoherentes en turco.
- Agentes de automatizacion con tool calling: su 95,27% strict_json con thinking off permite integrarlo como orquestador de funciones (consultas a API, creacion de registros, envio de correos) en pipelines donde la precision del esquema JSON es critica y la latencia importa.
- Asistente de analisis de seguridad: con el ajuste en Trendyol Cybersecurity y Fenrir-v2.1 y su resultado de 74,75% en CyberMetric-2000, sirve como copiloto para clasificar alertas, sugerir comandos de mitigacion o responder preguntas sobre normativa de seguridad en turco.
- Tutoria matematica paso a paso: en modo thinking activo alcanza 78,09% en GSM8K-TR; util para plataformas educativas que necesitan explicar el razonamiento en turco a estudiantes de secundaria.
- Generacion de codigo asistida en IDEs: pese a su HumanEval moderado (44,97%), es adecuado para autocompletado y explicacion de fragmentos en turco cuando el usuario prefiere comentarios y documentacion en ese idioma.
- Evaluacion automatica y generacion de examenes: el modelo puede redactar preguntas de opcion multiple, calibrar dificultad y justificar respuestas gracias a la ventana de 40K tokens para incluir el material de estudio completo.
- Despliegue en portatiles: la variante Q4_K_M (5,15 GiB) cabe en GPUs consumer de 8 GB y funciona en Ollama/LM Studio, lo que permite asistentes locales privados con datos confidenciales en turco.

## Benchmarks y rendimiento

Resultados BF16 (protocolo estandarizado ipekbayrak/bilge-benchmark-audit, thinking off, greedy, repetition_penalty=1.0):

| Benchmark | Metrica | v3 Apex BF16 |
|---|---|---:|
| HellaSwag-TR | acc_norm (0-shot) | 64,74% |
| TurkishMMLU | 0-shot / 5-shot | 41,44% / 48,44% |
| Belebele-TR | 0-shot | 74,22% |
| PIQA-TR | acc_norm (0-shot) | 73,07% |
| ARC-TR | MC / acc_norm | 71,16% / 46,50% |
| GSM8K-TR | 5-shot base strict / flex | 59,67% / 60,05% |
| IFEval-TR | prompt / inst (strict) | 40,29% / 50,57% |

Resultados internos con thinking activo (vLLM, seed=42, rp=1.0, T=0,6, top_p=0,95, top_k=20, max_tokens=4096):

| Benchmark | Modo | N | Aciertos | Resultado |
|---|---|---:|---:|---:|
| GSM8K-TR | thinking on | 1319 | 1030 | 78,09% |
| ARC-Challenge-TR | thinking on | 1172 | 907 | 77,39% |
| GSM8K-EN | thinking on | 1319 | 951 | 72,10% |
| TurkishMMLU | thinking on | 900 | 480 | 53,33% |
| HumanEval | thinking on (avg@4) | 164 | - | 44,97% |
| Turkish Tool-Use Eval | thinking on | 785 | 590 | 75,16% (strict_json 80,95%) |
| Turkish Tool-Use Eval | thinking off | 785 | 638 | 81,27% (strict_json 95,27%) |
| CyberMetric-2000 | thinking off | 2000 | 1495 | 74,75% |
| Turkish Cyber Controls | thinking off | 100 | 34 | 34,00% (official_titles 63%, annotated_tr 100%) |
| Apex UX Safety Neg-RAG | hibrido | 22 | 22 | 100,00% |

Throughput medido en RTX 3090 (según model card):

| Cuantizacion | Velocidad (t/s) |
|---|---:|
| Q8_0 (thinking off / on) | 71,9 / 75,9 |
| Q6_K (off) | 96,3 |
| Q5_K_M (off) | 98,5 |
| Q4_K_M (off / on) | 124,8 / 116,8 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~8 GB (5,15 GiB de pesos + cache KV), Q5_K_M 8-12 GB, Q6_K 10 GB+, Q8_0 12 GB+, BF16 20 GB+.
- GPU recomendadas: RTX 3090 (valores medidos), RTX 4090, A10, L4, A100 40/80 GB, H100 para mayor throughput.
- Cabe en GPU consumer: si, RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080, RTX 4090 y cualquier GPU con 8 GB o mas usando Q4_K_M.
- Opciones de despliegue: llama.cpp (b12977), Ollama, LM Studio, vLLM (para BF16 y variantes FP8), TGI (safetensors) y MLX en Apple Silicon (repos MLX 4-bit y 8-bit).
- Latencia y throughput: 124,8 t/s en Q4_K_M y 71,9 t/s en Q8_0 con thinking off sobre RTX 3090; el modo thinking incrementa la latencia efectiva porque genera tokens internos antes de responder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Notas |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning (v3 Apex) | 9B | 40.960 | bilge-community-1.0 | razonamiento turco-ingles, tool calling, ciberseguridad | foco turco |
| Qwen3-8B | 8B | 32.768-40.960 (segun variante) | Apache 2.0 | generalista multilingue con thinking | referencia arquitectonica |
| Llama 3.1 8B Instruct | 8B | 131.072 | Llama 3.1 Community | generalista | soporte turco menos especifico |
| Gemma 2 9B IT | 9B | 8.192 | Gemma Terms | generalista | contexto corto |

Datos comparativos detallados de rendimiento frente a estos modelos con protocolo equivalente: no disponibles en la informacion proporcionada. La ventaja especifica del modelo KTS-Bilge es su especializacion turca (Belebele-TR 74,22%, Turkish Tool-Use 81,27%), que no suele estar optimizada en modelos generalistas.

## Limitaciones y advertencias

- Licencia bilge-community-1.0: no es Apache ni MIT. Revisar condiciones de atribucion y uso comercial en bilge.gov.tr/license antes de integrarlo en produccion.
- No es una publicacion oficial de TUBITAK / BILGEM; es una version comunitaria independiente de KTS.
- Riesgo de alucinacion: como cualquier LLM 9B, en matematicas y hechos factuales turcos puede inventar; los 78% en GSM8K-TR son consistentes con error ~22%.
- TurkishMMLU 41,44% (0-shot) indica conocimiento general limitado; no recomendado como fuente de consulta factual sin verificacion.
- Modo thinking con cierre incompleto de etiqueta think: la model card advierte de casos sin cierre; conviene validar en produccion que la etiqueta finalice correctamente.
- HumanEval 44,97%: no apto como generador de codigo autonomo en contexto profesional; usar como asistencia con revision humana.
- Turkish Cyber Controls 34%: rendimiento bajo en controles de ciberseguridad; no usar como unico filtro en politicas de seguridad.
- Contexto largo (40.960) nominal: en la practica el modelo puede degradarse en tareas de recuperacion de informacion mas alla de 16-32K; evaluar con datos propios.
- Solo turco e ingles; no se han publicado datos para otros idiomas.
- La cuantizacion Q4_K_M introduce degradacion respecto a BF16 en turco aglutinante; la model card recomienda Q5_K_M para mejor calidad morfologica.
- Los benchmarks internos usan protocolo distinto al estandarizado y no son directamente comparables con la primera tabla.
- El modelo no tiene vision ni audio; solo texto.

## Enlaces

- Modelo GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Modelo BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Version FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Version Sohbet: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Version archivada v1: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF/tree/v1
- Modelo base BILGEM: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Cuaderno Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Licencia: https://bilge.gov.tr/license
- Benchmark audit (referencia externa): ipekbayrak/bilge-benchmark-audit
