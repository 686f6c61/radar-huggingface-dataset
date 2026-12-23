# cooler8/yejin-korean-8b-v4-instruct

## Resumen

Yejin-Korean-8B-v4-Instruct es un modelo de lenguaje de 7.241.740.288 parámetros (aproximadamente 7,24B) desarrollado por cooler8 (Yejin AI R&D) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo instructivo y de razonamiento especializado en coreano, construido sobre la base cooler8/yejin-korean-8b-v4-base, que según el autor fue entrenada desde cero con 212,17B de tokens. El modelo emplea una arquitectura basada en Qwen3 (según los tags del repositorio) y soporta coreano e inglés.

El modelo destaca por incorporar un modo de razonamiento nativo en coreano denominado KoThink, con bloques de etiquetas think que generan cadenas de razonamiento antes de responder, y por haber sido ajustado mediante RLVR (reinforcement learning con recompensas verificables) y DR-GRPO, además de fusiones TIES. Su relevancia radica en ser una propuesta de "soberanía de IA" coreana: un modelo entrenado íntegramente desde cero (sin partir de un modelo occidental) y optimizado para tareas de evaluación específicamente coreanas como KMMLU-Pro, CLIcK, Ko-MuSR, Com2-Ko, KoBALT-700 e IFEval-Ko.

El autor declara un 0,000% de contaminación en benchmarks (0 coincidencias de 13-gramas sobre 1.170.030 comprobaciones) y presenta resultados comparativos frente a Kanana-1.5-8B-Instruct-2505 en el mismo arnés de evaluación. El modelo está disponible en formato safetensors y también en GGUF (Q4_K_M y Q8_0) para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (según tags del Hub) |
| Parametros totales | 7.241.740.288 (aproximadamente 7,24B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings; rope_theta=500.000) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 disponibles en repositorio separado; BF16 para vLLM |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo cooler8/yejin-korean-8b-v4-instruct-GGUF) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer de tipo Qwen3, según los tags del repositorio, con 7.241.740.288 parámetros. La model card indica que procede de una línea de entrenamiento "100% from-scratch" a partir del modelo base cooler8/yejin-korean-8b-v4-base, entrenado con 212,17B de tokens (seed=20261030). No se detalla en la información disponible la composición exacta del dataset de pretraining ni si hubo fases de RLHF o DPO convencionales.

El post-entrenamiento se describe como un proceso de 56 fases autónomas (más de 112 bucles) que incluye SFT y RLVR (reinforcement learning con recompensas verificables) mediante DR-GRPO, así como fusiones de checkpoints con TIES (el identificador de release es l87b_asymTies_onL86a_dn38_gu15). El autor señala que todos los pools de prompts de pretraining, SFT y RLVR pasaron una descontaminación estricta de 13-gramas con stride 1, con 0 coincidencias sobre 1.170.030 comparaciones frente a benchmarks. También se menciona una actualización v4.1 con chat_template.jinja reforzada (soporte de listas de content-parts de OpenAI, rol developer y valores None), eos_token alineado a <|end|> y generation_config.json limpio sin conflicto de max_new_tokens.

Como innovación destacable, el modelo incorpora KoThink, un modo de razonamiento conciso en coreano nativo (más del 97% en hangul, longitud mediana concisa y 0,0% de truncamiento descontrolado) que emite bloques de etiquetas think antes de la respuesta estructurada.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con plantilla de chat compatible con la API OpenAI de vLLM.
- Razonamiento multi-paso en coreano mediante el modo KoThink (bloques de etiquetas think).
- Razonamiento matemático y de tipo STEM: el autor reporta 35,40% en Hard-STEM-500.
- Comprensión de sentido común coreano (Com2-Ko: 76,80%) y lingüística coreana (KoBALT-700 Strict: 17,86%).
- Seguimiento de instrucciones en coreano (IFEval-Ko Prompt Strict: 64,33%; mean4 68,52%).
- Conocimiento general y profesional en coreano (KMMLU-Pro: 34,27%; CLIcK: 57,59%).
- Capacidad de razonamiento multi-paso evaluada en Ko-MuSR (56,80%).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: el modo KoThink cubre razonamiento multi-paso, pero no se documenta soporte explícito de agentes o tool calling.
- Capacidades multilingües limitadas a coreano e inglés según los metadatos.
- Capacidades de visión, audio o multimodalidad: no disponibles.
- Modo de pensamiento (thinking mode): sí, KoThink con etiquetas think nativas en coreano.

## Casos de uso

- Asistente conversacional en coreano para atención al cliente: el modelo gestiona diálogos multi-turno con una ventana de 32.768 tokens y un modo KoThink que produce razonamiento conciso antes de responder, adecuado para consultas de soporte que requieren pasos intermedios de verificación.
- Evaluación y generación de contenido lingüístico coreano: con 76,80% en Com2-Ko y 57,59% en CLIcK, puede emplearse en tareas de comprensión lectora, sentido común y clasificación semántica en coreano dentro de pipelines de anotación o control de calidad.
- Razonamiento matemático y STEM en entornos educativos coreanos: el rendimiento de 35,40% en Hard-STEM-500 y 56,80% en Ko-MuSR lo hace utilizable como tutor o generador de explicaciones paso a paso en problemas de varios pasos, siempre con supervisión humana.
- Despliegue local en estaciones de trabajo o portátiles con GPU de consumo: las versiones GGUF Q4_K_M (6-8 GB de VRAM) y Q8_0 (12-16 GB) permiten ejecutar el modelo en llama.cpp o ZeliDesk zLM sin infraestructura en la nube, útil para aplicaciones de privacidad de datos en coreano.
- Servicio de inferencia compatible con la API OpenAI mediante vLLM: el chat_template reforzado y la configuración de generación limpia permiten integrar el modelo como backend en aplicaciones existentes que ya consumen la API de OpenAI, con contexto de hasta 32.768 tokens.
- Seguimiento de instrucciones estructuradas en coreano: con 64,33% en IFEval-Ko Prompt Strict y 99,43% de cumplimiento estricto de formato en KoBALT-700, es adecuado para generar respuestas con formato controlado (JSON, listas, plantillas) en flujos de automatización documental.
- Investigación en modelos soberanos y ajuste con RLVR: al ser un modelo entrenado desde cero con licencia Apache 2.0 y con el modelo base publicado, sirve como punto de partida para experimentos de post-entrenamiento, fusiones TIES o estudios de descontaminación de benchmarks en coreano.

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor del modelo (no verificados de forma independiente) y medidos en el mismo arnés local (eval8, 8.209 ítems, max_tokens=1792, max_model_len=4096, decodificación greedy con temperature=0.0, vLLM BF16), según la model card:

| Benchmark (N items) | Yejin-Korean-8B-v4-Instruct (v4.1) | Kanana-1.5-8B-Instruct-2505 (mismo arnés) | Delta |
|---|---|---|---|
| K-AI 7-Bench Average (kai7_strict) | 44,38% | 34,09% | +10,29 pp |
| K-AI 7-Bench Mean4 (kai7_mean4) | 44,98% | 34,81% | +10,17 pp |
| Core 4-Bench Average (mean4) | 56,36% | 42,96% | +13,40 pp |
| KMMLU-Pro (2.822) | 34,27% | 32,67% | +1,60 pp |
| CLIcK (1.995) | 57,59% | 61,90% | -4,31 pp |
| Ko-MuSR (750) | 56,80% | 13,87% | +42,93 pp |
| Com2-Ko (500) | 76,80% | 63,40% | +13,40 pp |
| KoBALT-700 Strict (700) | 17,86% (fmt 99,43%) | 2,71% (fmt 13,4%) | +15,15 pp |
| IFEval-Ko Prompt Strict | 64,33% (mean4 68,52%) | 61,11% (mean4 66,11%) | +3,22 pp |
| Hard-STEM-500 | 35,40% | no disponible | no disponible |
| ZeliDesk Local Practical Audit (Jelly12) | 10/12 (83,3%) | 6/12 (50,0%) | +33,3 pp |

Nota: todos los valores de métricas son "accuracy" según el model-index del Hub y figuran con verified: false.

## Requisitos de hardware

- VRAM estimada para inferencia: 6-8 GB en cuantización GGUF Q4_K_M; 12-16 GB en GGUF Q8_0; aproximadamente 14-16 GB en BF16 (según el peso de 7,24B parámetros).
- GPU recomendadas: el autor indica que funciona en una única GPU de consumo; para BF16 con contexto completo de 32.768 tokens se recomienda al menos una GPU con 16 GB o superior (por ejemplo RTX 4090, A100 o H100 para mayor throughput).
- Compatibilidad con GPU de consumo: sí, en Q4_K_M (6-8 GB) cabe en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070; en Q8_0 (12-16 GB) requiere RTX 4080/4090 o similar.
- Opciones de despliegue: vLLM (BF16, con API compatible OpenAI y chat_template reforzado), llama.cpp y ZeliDesk zLM mediante los GGUF publicados en cooler8/yejin-korean-8b-v4-instruct-GGUF; también transformers y text-generation-inference según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yejin-Korean-8B-v4-Instruct | 7,24B | 32.768 tokens | K-AI 7-Bench Strict 44,38%; Ko-MuSR 56,80%; Com2-Ko 76,80% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Kanana-1.5-8B-Instruct-2505 | no disponible en la información | no disponible | K-AI 7-Bench Strict 34,09%; Ko-MuSR 13,87%; Com2-Ko 63,40% (mismo arnés) | no disponible en la información | referenciado en la model card |
| Qwen3 (familia base de la arquitectura) | no disponible en la información | no disponible | no disponible | no disponible en la información | no disponible en la información |

La única comparativa con datos concretos en la información proporcionada es frente a Kanana-1.5-8B-Instruct-2505, donde Yejin-Korean-8B-v4-Instruct supera en 9 de 10 benchmarks del arnés eval8 y solo pierde en CLIcK (-4,31 pp). No se dispone de datos de otros modelos comparables de 8B especializados en coreano en la información suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado desde cero con foco en coreano, cabe esperar un sesgo hacia el dominio cultural coreano y un rendimiento inferior en otras lenguas.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo LLM de 7B, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento (KMMLU-Pro 34,27% y KoBALT-700 17,86% indican margen amplio de error en conocimiento profesional y lingüística).
- Limitaciones de contexto o idioma: contexto máximo de 32.768 tokens; idiomas soportados únicamente coreano e inglés según los metadatos. El rendimiento en inglés no se reporta con benchmarks propios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: los benchmarks son declarados por el autor y figuran como no verificados (verified: false) en el model-index; la comparación con Kanana se realizó con el arnés propio del autor, no con evaluaciones independientes. El modelo tiene 103 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopción muy limitada. El soporte de tool calling y agentes no está documentado. El rendimiento en CLIcK (57,59%) es inferior al de Kanana-1.5-8B-Instruct-2505 en el mismo arnés.

## Enlaces

- Hugging Face (modelo instruct): https://huggingface.co/cooler8/yejin-korean-8b-v4-instruct
- Hugging Face (modelo base): https://huggingface.co/cooler8/yejin-korean-8b-v4-base
- Hugging Face (GGUF Q4_K_M / Q8_0): https://huggingface.co/cooler8/yejin-korean-8b-v4-instruct-GGUF
