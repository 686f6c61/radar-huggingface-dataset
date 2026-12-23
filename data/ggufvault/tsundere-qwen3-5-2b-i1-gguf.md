# ggufvault/tsundere-qwen3.5-2b-i1-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-i1-GGUF` es un paquete de cuantizaciones GGUF generadas con llama.cpp a partir del modelo `tinyopsec/tsundere-qwen3.5-2b`, un ajuste fino de Qwen3.5-2B orientado a conversación con personalidad "tsundere" (roleplay y chat). El modelo base pertenece a la familia Qwen3.5 de Alibaba, con arquitectura `Qwen3_5ForCausalLM` y 1.880 millones de parámetros. Esta variante i1-GGUF emplea cuantizaciones no lineales compactas (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) calibradas con un corpus híbrido (chat, tool calling, código y chain-of-thought) y protección de tensores de salida/embedding en `Q8_0`.

Su relevancia práctica radica en que permite ejecutar un modelo conversacional de 1,88B parámetros con ventana de contexto declarada de 262.144 tokens en hardware de consumo, mediante Ollama, llama.cpp o LM Studio. El repo ocupa 4,0 GB y acumula 2.532 descargas. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque el ajuste fino está especializado en un registro de personalidad concreto y solo declara inglés como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), transformer causal |
| Parametros totales | 1,88B (según la model card; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) según la model card |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edición i1, con iMatrix y protección `sota_protect`; tensores de salida/embedding en Q8_0) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Modelo base | tinyopsec/tsundere-qwen3.5-2b (a su vez derivado de Qwen/Qwen3.5-2B) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repo | 4,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de la familia Qwen3.5 (`Qwen3_5ForCausalLM`), con 1,88B parámetros y una ventana de contexto declarada de 262.144 tokens. La variante cuantizada conserva la plantilla ChatML de Qwen con soporte de modo "thinking" y de tool calling mediante bloques `<tool_call>` con JSON. La plantilla Jinja embebida incluye además referencias a marcadores de visión (`<|vision_start|>`, `<|image_pad|>`), aunque el modelo se distribuye como modelo de texto y no se documentan capacidades multimodales efectivas.

El ajuste fino `tinyopsec/tsundere-qwen3.5-2b` se entrenó con SFT y LoRA sobre tres datasets: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`, todos orientados a conversación con personalidad tsundere. La cuantización i1-GGUF se calibró con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, function calling, razonamiento matemático y código. No se han publicado detalles sobre el número de tokens de entrenamiento del ajuste fino ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con un registro de personalidad tsundere definido por el ajuste fino.
- Chat multi-turno con plantilla ChatML y tokens de parada explícitos.
- Soporte declarado de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Compatibilidad con modo "thinking" a nivel de plantilla (etiquetas think de Qwen), aunque no se documenta su comportamiento efectivo tras el ajuste fino.
- Capacidad de razonamiento matemático y generación de código heredada del modelo base Qwen3.5-2B, sin benchmarks publicados que la respalden en esta variante.
- Ejecución local en CPU y GPU mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingües: solo inglés declarado; no se documenta soporte de español ni de otros idiomas.

## Casos de uso

- Chatbots de personaje para aplicaciones de entretenimiento o roleplay: el ajuste fino sobre datasets de personalidad tsundere permite mantener un registro consistente en conversaciones multi-turno, con la ventaja de que el modelo cabe en hardware de consumo.
- Asistentes conversacionales en inglés con contexto largo: la ventana declarada de 262.144 tokens permite mantener historiales extensos o documentación de referencia en la misma sesión, aunque en la práctica la calidad con contextos muy largos no está verificada.
- Integración en pipelines de agentes simples: el soporte de tool calling con bloques `<tool_call>` permite conectar el modelo a funciones externas (búsqueda, cálculo, APIs) en flujos de un solo paso o de pocos pasos.
- Prototipado local de aplicaciones de chat: gracias a los GGUF IQ4/IQ3, se puede desplegar con Ollama o LM Studio en un portátil o una GPU de consumo para validar prompts y plantillas antes de pasar a modelos mayores.
- Generación de código asistida en entornos con recursos limitados: el calibrado incluye instrucciones de código Python, por lo que el modelo puede usarse para autocompletado o explicación de fragmentos simples, siempre con revisión humana.
- Educación y experimentación con cuantizaciones: el repo sirve como caso práctico para comparar IQ4_NL, IQ4_XS e IQ3_M y evaluar el impacto de la cuantización iMatrix en un modelo de 1,88B.
- Filtrado o clasificación de conversaciones en inglés: el modelo puede etiquetar o resumir diálogos cortos en pipelines de moderación, aunque su tamaño limita la fiabilidad en tareas de razonamiento complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta el corpus de calibración (`bartowski_v6`) y el perfil de protección de tensores, sin métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 4,0 GB e incluye varias cuantizaciones. Como referencia orientativa, un modelo de 1,88B en IQ4 ronda los 1,1-1,3 GB de pesos, en IQ3 alrededor de 0,9-1,0 GB, y en Q8_0 unos 2 GB, más el espacio de contexto KV.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre es suficiente para las cuantizaciones IQ4/IQ3; modelos como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU recientes pueden ejecutarlo. Para contextos muy largos (decenas o cientos de miles de tokens) la caché KV crece y puede requerir GPUs con más memoria (A100, H100) o técnicas de offload.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con al menos 2 GB de VRAM para cuantizaciones IQ3/IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es posible usar el formato GGUF con servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/tsundere-qwen3.5-2b-i1-GGUF (este) | 1,88B | 262.144 tokens (declarado) | Chat/roleplay tsundere, cuantizado IQ | Apache 2.0 | GGUF en HF |
| ggufvault/tsundere-qwen3.5-2b-GGUF | 1,88B | 262.144 tokens (declarado) | Mismo base, cuantizaciones K estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | GGUF en HF |
| tinyopsec/tsundere-qwen3.5-2b | 1,88B | 262.144 tokens (declarado) | Modelo base del ajuste fino, pesos sin cuantizar | Apache 2.0 | HF |
| Qwen/Qwen3.5-2B | ~2B | no disponible en esta ficha | Modelo generalista de la familia Qwen3.5 | no disponible en esta ficha | HF |

La comparativa se limita a variantes del mismo linaje; no se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de tamaño similar.

## Limitaciones y advertencias

- El ajuste fino está especializado en una personalidad tsundere concreta; puede degradar el rendimiento en tareas generales frente al Qwen3.5-2B original.
- Solo se declara inglés como idioma; el comportamiento en español no está verificado y probablemente sea deficiente.
- Riesgo de alucinación propio de un modelo de 1,88B: no es fiable para tareas factuales o de razonamiento complejo sin verificación.
- La ventana de 262.144 tokens es una especificación declarada; la calidad efectiva con contextos muy largos no está documentada y el coste de memoria KV puede ser prohibitivo en hardware de consumo.
- El soporte de tool calling se documenta a nivel de plantilla; no hay evaluación publicada de su fiabilidad en producción.
- La plantilla Jinja incluye marcadores de visión, pero el modelo se distribuye como texto; no debe asumirse capacidad multimodal.
- El recuento de parámetros del repo no está verificado; el dato de 1,88B proviene de la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de ajuste fino pueden tener condiciones adicionales que conviene revisar antes de desplegar.
- No hay benchmarks publicados, por lo que cualquier decisión de producción debería basarse en evaluaciones propias.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Repositorio GGUF con cuantizaciones K estándar: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Modelo base del ajuste fino: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset arskaz/Tsundere-AI: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset maomao88/anime-waifu-personality-chat-with-questions: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset beyoru/psychology-tsundere-goo: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
