# ggufvault/LFM2.5-2.6B-GGUF

## Resumen

LFM2.5-2.6B-GGUF es la versión cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-2.6B, un modelo de lenguaje de 2,70 mil millones de parámetros desarrollado por Liquid AI y empaquetado por el repositorio ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La arquitectura subyacente es Lfm2ForCausalLM, con una ventana de contexto máxima de 131.072 tokens y una plantilla de chat compatible con ChatML (estilo Qwen) y con modo de razonamiento.

El modelo está pensado para entornos de borde (edge) y despliegue en local, ofreciendo cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que permiten ejecutarlo en hardware de consumo. Su relevancia actual radica en que combina un tamaño reducido con capacidades de conversación multi-turno, llamada a herramientas (tool calling) y razonamiento en cadena, además de soporte para ocho idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio e italiano).

La cuantización se ha calibrado con un corpus híbrido (bartowski_v6) que combina datos de chat, tool calling, código y razonamiento matemático, buscando preservar el rendimiento del modelo original en tareas de agente e instrucción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal) |
| Parametros totales | 2.697.198.592 (2,70B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it |
| Licencia | other (heredada del modelo base LiquidAI/LFM2.5-2.6B) |
| Formato de pesos | GGUF (también safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Lfm2ForCausalLM, un transformer causal de 2,70B parámetros con una ventana de contexto de 131.072 tokens. La plantilla de chat es ChatML (compatible con Qwen) y está preparada para modo de razonamiento (etiquetas think), con tokens de parada `<|im_end|>` y `<|im_start|>`. Los parámetros de muestreo por defecto del `generation_config.json` son `temperature=0.1`, `top_k=50` y `repetition_penalty=1.1`.

La cuantización GGUF fue realizada mediante conversión estática K-Quant con llama.cpp. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, function/tool calling, matemáticas con cadena de pensamiento y fragmentos de código. Los detalles completos del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 131.072 tokens).
- Razonamiento y matemáticas (modo de cadena de pensamiento con etiquetas think).
- Generación y comprensión de código (evaluado en LiveCodeBenchv6).
- Soporte de tool calling / function calling con formato `<tool_call>` y plantilla Jinja2 embebida.
- Capacidades de agente y razonamiento multi-paso (evaluado en BFCLv4, ToolSandbox, τ³-Bench Banking, BrowseComp+).
- Seguimiento de instrucciones y formato estructurado (IFBench, Multi-IF, IFStruct).
- Multilingüismo en ocho idiomas: árabe, chino, inglés, francés, alemán, hindi, indonesio e italiano.
- Compatibilidad con modo de razonamiento (thinking-ready) mediante la variable `preserve_thinking` de la plantilla Jinja2.
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede gestionar conversaciones multi-turno con contexto largo (131.072 tokens) ejecutándose en Ollama o LM Studio sobre una GPU de consumo, sin depender de la nube.
- Agente con tool calling en pipelines internos: gracias a la plantilla Jinja2 con soporte de `<tool_call>` y a su rendimiento en BFCLv4 (56,88) y ToolSandbox (77,83), puede integrarse en flujos de automatización que invocan APIs o funciones externas.
- Generación de código asistida en IDE: con Q4_K_M o Q5_K_M puede ejecutarse en local para autocompletado y explicación de código, aprovechando su rendimiento en LiveCodeBenchv6 (59,41).
- Razonamiento matemático y resolución de problemas: el modo de razonamiento y los resultados en AIME25 (51,87) lo hacen adecuado para tutoría o verificación de cálculos en entornos educativos.
- Atención al cliente multilingüe: el soporte de ocho idiomas permite desplegar un chatbot en árabe, chino, inglés, francés, alemán, hindi, indonesio e italiano con una sola instancia local.
- Extracción de información estructurada: su rendimiento en IFStruct (85,49) facilita tareas de parsing y generación de JSON o formatos estructurados a partir de texto libre.
- Evaluación de agentes de navegación web: los resultados en BrowseComp+ (26,89) lo hacen útil como componente de agentes que consultan fuentes externas en entornos controlados.

## Benchmarks y rendimiento

Los siguientes datos proceden del modelo base LiquidAI/LFM2.5-2.6B (cifras previas a la cuantización) y se comparan con modelos de tamaño similar:

| Benchmark | LFM2.5-2.6B (2,6B) | gemma-4-E2B-it (5,1B) | gemma-4-E4B-it (8B) | Qwen3.5-4B (4,7B) | Qwen3.5-9B (9,7B) |
|---|---:|---:|---:|---:|---:|
| AA-Omni-Public Index | -29,50 | -74,47 | -49,03 | -54,30 | -50,43 |
| AA-Omni-Public Acc | 8,13 | 6,37 | 8,33 | 17,63 | 21,30 |
| AA-Omni-Public Non-hallu | 59,04 | 13,67 | 37,42 | 12,66 | 8,84 |
| AIME25 | 51,87 | 26,33 | 34,27 | 49,33 | 56,07 |
| LiveCodeBenchv6 | 59,41 | 54,92 | 63,77 | 60,85 | 69,86 |
| IFBench | 59,17 | 34,08 | 39,24 | 48,40 | 56,47 |
| Multi-IF | 80,07 | 69,44 | 77,35 | 55,67 | 62,55 |
| IFStruct | 85,49 | 64,85 | 76,65 | 36,25 | 78,50 |
| BFCLv4 | 56,88 | 36,98 | 46,39 | 50,56 | 60,13 |
| ToolSandbox | 77,83 | 52,40 | 65,00 | 75,55 | 76,44 |
| τ³-Bench Banking | 5,67 | 3,35 | 4,12 | 5,45 | 5,15 |
| Claw-Eval average (EN) | 62,85 | 53,14 | 58,02 | 62,28 | 66,53 |
| PinchBench | 68,22 | 44,24 | 55,09 | 71,26 | 71,45 |
| BrowseComp+ (OpenClaw) | 26,89 | 8,31 | 15,90 | 24,46 | 27,23 |

Nota: estas cifras corresponden al modelo base sin cuantizar; la cuantización GGUF puede degradar ligeramente el rendimiento según el nivel elegido.

## Requisitos de hardware

- VRAM estimada para inferencia (2,70B parámetros):
  - Q8_0: ~2,9-3,2 GB de pesos + overhead de contexto.
  - Q6_K: ~2,3-2,6 GB.
  - Q5_K_M: ~2,0-2,3 GB.
  - Q4_K_M: ~1,7-2,0 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M. Para Q8_0 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB), e incluso en GPUs integradas o Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); también es compatible con endpoints de Hugging Face por la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-GGUF | 2,70B | 131.072 | other | GGUF en HF (ggufvault) | Cuantizaciones K-Quant estáticas; orientado a edge |
| LiquidAI/LFM2.5-2.6B | 2,70B | 131.072 | other | Safetensors en HF | Modelo base original sin cuantizar |
| Qwen3.5-4B | 4,7B | no disponible | no disponible | HF | Mejor en AA-Omni-Public Acc y LiveCodeBenchv6; peor en IFStruct |
| gemma-4-E4B-it | 8B | no disponible | no disponible | HF | Mayor tamaño; mejor en LiveCodeBenchv6, peor en tool calling |

LFM2.5-2.6B destaca en tareas de instrucción estructurada (IFStruct 85,49, Multi-IF 80,07) y tool calling (ToolSandbox 77,83, BFCLv4 56,88) frente a modelos de mayor tamaño como Qwen3.5-4B y gemma-4-E4B-it, aunque queda por detrás en benchmarks de código y razonamiento general.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado con datos web, es probable que herede sesgos de dichos corpus.
- Riesgo de alucinación: presente como en cualquier LLM de 2,7B; el índice AA-Omni-Public Non-hallu (59,04) sugiere un comportamiento razonable, pero no elimina el riesgo en producción.
- Limitaciones de contexto o idioma: aunque soporta 131.072 tokens, el rendimiento efectivo en contextos muy largos puede degradarse; el multilingüismo se limita a los ocho idiomas listados.
- Restricciones de licencia: la licencia es `other`, heredada del modelo base; es imprescindible revisar los términos de LiquidAI/LFM2.5-2.6B antes de uso comercial.
- Caveats para producción: las cuantizaciones Q4_K_M y Q5_K_M pueden introducir pérdida de precisión frente al modelo original; se recomienda validar en el caso de uso concreto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La plantilla de chat requiere `--jinja` en llama.cpp para el soporte completo de tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-2.6B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base (upstream lineage): https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Repositorio de cuantizaciones i1 (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/LFM2.5-2.6B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
