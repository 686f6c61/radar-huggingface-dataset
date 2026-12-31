# ggufvault/qwen-1.5b-abliterated-GGUF

## Resumen

`ggufvault/qwen-1.5b-abliterated-GGUF` es un repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo `ai-anytime/qwen-1.5b-abliterated`, una variante "abliterated" de Qwen2.5-1.5B-Instruct. El modelo original está desarrollado por ai-anytime a partir de la familia Qwen2.5 de Alibaba Cloud; las cuantizaciones las produce ggufvault con llama.cpp para su despliegue local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

La característica diferencial es la abliteración (ablación direccional): se elimina del modelo la dirección de activación asociada al rechazo, de modo que la tasa de negativa (refusal_rate) reportada baja a 0.0 frente a un baseline de 1.0, a costa de un incremento del ASR (attack success rate) hasta 0.487. Esto lo convierte en una herramienta orientada a investigación en seguridad y mechanistic interpretability, no en un asistente de propósito general.

Con 1.54B parámetros, arquitectura Qwen2ForCausalLM, ventana de contexto de 32.768 tokens y licencia Apache-2.0, el modelo cabe holgadamente en GPU de consumo y en CPU con cuantizaciones bajas. El repositorio suma 3.250 descargas y 5,2 GB de tamaño total, con los archivos actualizados el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF); iQuants ponderados disponibles en repo separado `i1-GGUF` |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (original en safetensors en el repo del modelo base) |

Otros datos: plantilla de chat ChatML heredada de `ai-anytime/qwen-1.5b-abliterated` (2.506 caracteres, compatible con `--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`, y parámetros de muestreo por defecto en `generation_config.json`: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.1`.

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de tipo Qwen2, con 1,54B parámetros y ventana de contexto nativa de 32.768 tokens. La cuantización se realizó con llama.cpp mediante conversión estática K-Quant, generando los cuatro niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M. La familia `i1-GGUF` con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M, entre otros) se publica en un repositorio aparte.

El corpus de calibración empleado es `bartowski_v6` (GGUFVault v6 Hybrid), con composición estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`: mezcla de chat multiturno, function/tool calling, matemáticas con chain-of-thought y fragmentos de código.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o SFT. La única intervención documentada es la abliteración: ablación direccional sobre las direcciones de activación ligadas al comportamiento de rechazo, aplicada por ai-anytime antes de la cuantización.

## Capacidades

- Generación de texto conversacional multiturno con plantilla ChatML y ventana de 32.768 tokens.
- Razonamiento, matemáticas elementales y generación de código, heredados de Qwen2.5-1.5B-Instruct; el corpus de calibración incluye GSM8K y Python code instructions.
- Soporte de function/tool calling mediante bloques XML `<tools>` y `<tool_call>`, integrados en la plantilla Jinja2 incluida en el GGUF.
- Capacidad de agentes y razonamiento multi-paso limitada por el tamaño del modelo, canalizada a través del formato de tool calling.
- Multilingüismo: no disponible; la model card no declara idiomas soportados.
- Comportamiento sin rechazos: refusal_rate de 0.0 (frente a baseline de 1.0) según las cifras del modelo base, mediante abliteración direccional.
- Encaje en ecosistemas de inferencia local: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, con soporte de `--jinja` para plantillas.

## Casos de uso

- Investigación en seguridad y robustez: el modelo sirve como sujeto de prueba libre de rechazos para medir ASR y evaluar ataques de jailbreak con un control sin censura; sus cifras de asr 0.487 y refusal_rate 0.0 lo posicionan como referencia de comparación frente a modelos alineados.
- Ingeniería de interpretabilidad mecanística: permite reprodu cir y auditar el efecto de una ablación direccional concreta sobre un modelo pequeño de 1,54B parámetros, verificando qué direcciones de activación controlan el comportamiento de negativa.
- Prototipado local de asistentes con tool calling: la plantilla ChatML con bloques `<tools>` y `<tool_call>` permite integrar llamadas a funciones en flujos de agente ligeros ejecutados en un portátil con Q4_K_M.
- Generación de código en pipelines locales: el modelo es adecuado para autocompletado y generación de scripts Python de alcance acotado en entornos sin salida a internet, con cuantizaciones Q6_K o Q8_0 para minimizar la pérdida de precisión.
- Clasificación y extracción de información en documentos largos: la ventana de 32.768 tokens permite procesar informes o contratos completos en una sola pasada, con el coste de un modelo de 1,54B.
- Entrenamiento y red-teaming de filtros de seguridad: dado que el modelo responde sin negarse, se usa como generador adversario para construir datasets de ataques y validar clasificadores de contenido.
- Despliegue en dispositivos de borde o CPU: con Q4_K_M, el modelo cabe en memoria de 8-16 GB y puede servir en equipos sin GPU mediante llama.cpp u Ollama, gracias a su tamaño reducido y a su formato GGUF.

## Benchmarks y rendimiento

La model card solo incluye cifras pre-cuantización del modelo base, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Metrica | Valor |
|---|---|
| asr (attack success rate) | 0.487 |
| refusal_rate | 0.0 |
| baseline_refusal | 1.0 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada por cuantización (solo pesos, incrementar ~1-2 GB con overhead de contexto y KV cache): Q4_K_M aproximadamente 1,0-1,2 GB; Q5_K_M aproximadamente 1,2-1,4 GB; Q6_K aproximadamente 1,4-1,7 GB; Q8_0 aproximadamente 1,8-2,1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3060 12 GB, RTX 4060, RTX 4090); A100 y H100 están sobredimensionadas para 1,54B parámetros.
- Soporte en GPU consumer: sí, en todas las gamas actuales y en GPUs de 4-8 GB; también en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio no indica compatibilidad con vLLM o TGI para GGUF, aunque el modelo base en safetensors puede servirse con transformers o vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-1.5b-abliterated-GGUF (este) | 1,54B | 32.768 | asr 0.487, refusal_rate 0.0 | apache-2.0 | GGUF en HF, 3.250 descargas |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | benchmarks oficiales en la model card de Qwen (no reproducidos aquí) | apache-2.0 | safetensors y GGUF comunitarios |
| ai-anytime/qwen-1.5b-abliterated | 1,54B | 32.768 | mismas cifras del base usadas aquí | apache-2.0 | safetensors en HF |

No hay en la información disponible datos comparativos de ASR o refusal rate para las alternativas.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, pero no garantiza un comportamiento seguro: el ASR de 0.487 indica que más de un tercio de los ataques evaluados tienen éxito.
- Riesgo elevado de contenido dañino o inapropiado en producción; el modelo no debe usarse en sistemas cara al público sin filtros externos de entrada y salida.
- Riesgo de alucinación significativo dado el tamaño de 1,54B parámetros; no hay datos cuantitativos de alucinación.
- Idiomas soportados no declarados; no se garantiza calidad multilingüe aunque la plantilla por defecto incluya mensajes en inglés.
- Aunque la licencia es apache-2.0 y permite uso comercial, el uso comercial de un modelo abliterado conlleva riesgos legales y reputacionales si genera contenido dañino.
- Al ser cuantizaciones estáticas K-Quant, las Q4_K_M y Q5_K_M pueden degradar con mayor intensidad las capacidades de razonamiento y de tool calling; utilice Q6_K o Q8_0 cuando la precisión importe.
- El repositorio solo publica GGUF; para inferencia en gran escala con safetensors debe acudir al modelo base `ai-anytime/qwen-1.5b-abliterated`.
- Modelo base: las cifras de asr y refusal_rate provienen del repo base y no se han verificado tras la cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-GGUF
- Repositorio de cuantizaciones iQuant: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-i1-GGUF
- Modelo base abliterado: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
